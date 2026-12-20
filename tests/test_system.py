import asyncio
import json
import sys
import pytest
from jsonschema import ValidationError
from app.registry import Registry
from app.storage import Store
from app.workflow import run_workflow
from app.schemas import RunInput

@pytest.fixture
def store(tmp_path):return Store(tmp_path/'test.db')

def request(sid,**updates):
    return RunInput(session_id=sid,message='优先轻量化与安全',**updates).model_dump()

def test_demo_two_rounds_and_memory_isolation(store):
    a=store.session('A');b=store.session('B');reg=Registry()
    rid=store.create_run(a,request(a))
    asyncio.run(run_workflow(store,reg,rid,request(a),'demo'))
    data=store.run(rid)
    assert data['status']=='completed'
    assert len(data['result']['outputs'])==12
    assert {e['round'] for e in data['result']['outputs']}=={1,2}
    for step in data['result']['outputs']:
        expected='needs_input' if step['skill_id']=='performance' else 'not_implemented'
        assert step['result']['status']==expected
    assert store.memory(b)=={}
    assert store.memory(a)['requirements']['goals']=={}
    assert store.memory(a)['requirements']['scenario']==''
    assert [e['level'] for e in data['events'] if e['type']=='disclosure'][:3]==['L1','L2','L3']
    newer=request(a,goals={'tensile':350,'yield_strength':200,'elongation':15})
    rid2=store.create_run(a,newer)
    asyncio.run(run_workflow(store,reg,rid2,newer,'demo'))
    assert store.memory(a)['requirements']['goals']['tensile']==350
    restarted=Store(store.path)
    assert restarted.memory(a)['last_summary']['run_id']==rid2
    restarted.clear_memory(a)
    assert restarted.history(a)==[] and restarted.memory(a)=={}
    assert restarted.run(rid)['result'] is not None

def test_schema_and_planned_contract():
    reg=Registry()
    assert len(reg.catalog())==10
    assert reg.items['web-search']['status']=='ready'
    assert reg.items['alloy-literature-search']['status']=='ready'
    assert reg.items['performance']['status']=='ready'
    assert reg.items['materials-knowledge-graph']['status']=='ready'
    assert 'instructions' not in reg.catalog()[0]
    with pytest.raises(ValidationError):asyncio.run(reg.execute('performance',{}))
    with pytest.raises(ValueError):request('test',goals={'tensile':100,'yield_strength':200,'elongation':101})
    with pytest.raises(ValueError):request('../escape')

def test_mcp_real_subprocess():
    from app.mcp_bridge import call_tool
    spec={'mcp':{'type':'stdio','command':sys.executable,'args':['-m','app.mcp_server'],'tool':'interface_check'}}
    payload={k:v for k,v in request('test').items() if k in ('scenario','goals','message')}
    payload.update(round=1,previous=[],scenario='',goals={})
    result=asyncio.run(call_tool(spec,payload))
    assert result['data']['transport']=='mcp'
    assert result['status']=='not_implemented'

def test_workflow_failure_is_saved(store):
    class Broken(Registry):
        async def execute(self,*args):raise ValueError('fake')
    sid=store.session('error');req=request(sid);rid=store.create_run(sid,req)
    asyncio.run(run_workflow(store,Broken(),rid,req,'demo'))
    assert store.run(rid)['status']=='failed'
    assert store.run(rid)['events'][-1]['type']=='error'

class SlowRegistry(Registry):
    def __init__(self,slow=()):
        super().__init__()
        self.slow=set(slow)
        self.calls=[]

    async def execute(self,skill_id,payload):
        self.calls.append(skill_id)
        if skill_id in self.slow:
            await asyncio.sleep(1)
        return {'status':'not_implemented','skill_id':skill_id,'data':{},'evidence':[],'warnings':[]}

def suspend_args(monkeypatch):
    from app import workflow
    monkeypatch.setattr(workflow,'SKILL_TIMEOUT',0.01)
    monkeypatch.setattr(workflow,'SKILL_SUSPEND_GRACE',0.01)

def test_skill_timeout_suspends_run_without_failing(store,monkeypatch):
    suspend_args(monkeypatch)
    sid=store.session('timeout')
    req={**request(sid),'steps':['composition','performance'],'rounds':1}
    rid=store.create_run(sid,req)
    reg=SlowRegistry(['performance'])
    asyncio.run(run_workflow(store,reg,rid,req,'demo'))

    run=store.run(rid)
    stages=[event for event in run['events'] if event['type']=='stage']
    assert run['status']=='suspended'
    assert run['error']=='第 1 轮「铝合金性能预测」Skill 调用超时（等待上限 0.01 秒），任务已自动挂起'
    assert [stage['status'] for stage in stages]==['running','completed','running','suspended']
    assert stages[-1]['skill_id']=='performance' and stages[-1]['index']==2 and stages[-1]['total']==2
    assert not any(event['type']=='error' for event in run['events'])
    assert not any(event['type']=='done' for event in run['events'])
    assert run['result']['partial'] is True
    assert run['result']['suspended']['skill_id']=='performance'
    assert run['result']['suspended']['can_resume'] and run['result']['suspended']['can_skip']
    assert len(run['result']['outputs'])==1
    assert 'checkpoint' not in run
    messages=store.messages(sid)
    assert any(m['role']=='assistant' and m['ref']==f'run:{rid}' and '已自动挂起' in m['content'] for m in messages)
    assert store.memory(sid)['last_summary']['status']=='suspended'
    assert store.checkpoint(rid)['step_pos']==1
    restarted=Store(store.path)
    assert restarted.run(rid)['status']=='suspended'
    assert restarted.checkpoint(rid)['suspended']['skill_id']=='performance'

def test_resume_completes_without_rerunning_finished_steps(store,monkeypatch):
    suspend_args(monkeypatch)
    sid=store.session('resume')
    req={**request(sid),'steps':['composition','performance'],'rounds':1}
    rid=store.create_run(sid,req)
    reg=SlowRegistry(['performance'])
    asyncio.run(run_workflow(store,reg,rid,req,'demo'))
    assert store.run(rid)['status']=='suspended'
    checkpoint=store.checkpoint(rid)
    assert store.claim_resume(rid)
    assert not store.claim_resume(rid)
    reg.slow.clear();reg.calls.clear()
    asyncio.run(run_workflow(store,reg,rid,req,'demo',resume=checkpoint))
    run=store.run(rid)
    assert reg.calls==['performance']
    assert run['status']=='completed'
    assert len(run['result']['outputs'])==2
    assert 'partial' not in run['result']
    assert store.checkpoint(rid) is None
    assert [e['status'] for e in run['events'] if e['type']=='stage'][-2:]==['running','completed']
    assert len([m for m in store.messages(sid) if m['role']=='user'])==1

def test_resume_timeout_moves_checkpoint_forward(store,monkeypatch):
    suspend_args(monkeypatch)
    sid=store.session('resume-again')
    req={**request(sid),'steps':['composition','performance'],'rounds':1}
    rid=store.create_run(sid,req)
    reg=SlowRegistry(['composition','performance'])
    asyncio.run(run_workflow(store,reg,rid,req,'demo'))
    assert store.checkpoint(rid)['step_pos']==0
    checkpoint=store.checkpoint(rid)
    assert store.claim_resume(rid)
    reg.slow={'performance'}
    asyncio.run(run_workflow(store,reg,rid,req,'demo',resume=checkpoint))
    run=store.run(rid)
    assert run['status']=='suspended'
    assert len(run['result']['outputs'])==1
    moved=store.checkpoint(rid)
    assert moved['step_pos']==1 and moved['round']==1
    assert moved['suspended']['skill_id']=='performance'
    assert 'duration_ms' in moved and moved['duration_ms']>=checkpoint['duration_ms']

def test_skip_suspended_step_completes_without_executing_it(store,monkeypatch):
    suspend_args(monkeypatch)
    sid=store.session('skip')
    req={**request(sid),'steps':['composition','performance'],'rounds':1}
    rid=store.create_run(sid,req)
    reg=SlowRegistry(['performance'])
    asyncio.run(run_workflow(store,reg,rid,req,'demo'))
    checkpoint=store.checkpoint(rid)
    assert store.claim_resume(rid)
    reg.calls.clear()
    asyncio.run(run_workflow(store,reg,rid,req,'demo',resume=checkpoint,skip_step=True))
    run=store.run(rid)
    assert reg.calls==[]
    assert run['status']=='completed'
    assert len(run['result']['outputs'])==2
    skipped=run['result']['outputs'][1]
    assert skipped['result']['status']=='skipped'
    assert '已按用户选择跳过' in skipped['note']
    assert any(o['result']['status']=='skipped' for o in run['result']['outputs'])
    assert '跳过' in run['result']['conclusion'] and '跳过' in run['result']['next_steps'][0]
    assert store.checkpoint(rid) is None

class GateRegistry(Registry):
    def __init__(self):
        super().__init__()
        self.calls=[]
        self.gates={}

    async def execute(self,skill_id,payload):
        self.calls.append(skill_id)
        gate=self.gates.get(skill_id)
        if gate is not None and not gate.is_set():
            while not gate.is_set():
                await asyncio.sleep(0.005)
        return {'status':'not_implemented','skill_id':skill_id,'data':{},'evidence':[],'warnings':[]}

class FailingRegistry(GateRegistry):
    async def execute(self,skill_id,payload):
        if skill_id not in self.gates:
            return await super().execute(skill_id,payload)
        self.calls.append(skill_id)
        gate=self.gates[skill_id]
        while not gate.is_set():
            await asyncio.sleep(0.005)
        raise RuntimeError('后台 Skill 失败')

def api_harness(tmp_path,monkeypatch,reg):
    import threading
    import time
    import app.main as main
    from app import config, planner
    from fastapi.testclient import TestClient
    async def planned(*args):
        return {'kind':'workflow','reply':'测试方案','planner':'测试模型','candidates':[{'id':'comprehensive','name':'离线测试方案','reason':'测试','steps':[s[0] for s in __import__('app.workflow',fromlist=['STAGES']).STAGES],'rounds':2}]}
    monkeypatch.setattr(planner,'generate_plan',planned)
    monkeypatch.setattr(config,'active_mode',lambda:'demo')
    suspend_args(monkeypatch)
    monkeypatch.setattr(main,'registry',reg)
    monkeypatch.setattr(main,'store',Store(tmp_path/'api-resume.db'))
    def wait(client,rid,predicate,timeout=8):
        if isinstance(predicate,str):
            expected=predicate
            predicate=lambda d:d['status']==expected
        deadline=time.time()+timeout
        data=None
        while time.time()<deadline:
            data=client.get('/api/runs/'+rid).json()
            if predicate(data):return data
            time.sleep(0.01)
        raise AssertionError(data)
    def start(client,title,sid=None):
        sid=sid or client.post('/api/sessions',json={'title':title}).json()['id']
        plan_id=client.post('/api/runs',json=request(sid)).json()['id']
        confirm=client.post('/api/plans/'+plan_id+'/confirm',json={'candidate_id':'comprehensive'})
        assert confirm.status_code==202
        return sid,confirm.json()['id']
    def gate(client,rid,timeout=8):
        return wait(client,rid,lambda d:d['status']=='suspended' and (d.get('result') or {}).get('suspended',{}).get('background',{}).get('status')=='running',timeout)
    return main,threading,TestClient,wait,start,gate

def test_api_background_result_auto_continues_without_rerunning(tmp_path,monkeypatch):
    reg=GateRegistry()
    main,threading,TestClient,wait,start,gate=api_harness(tmp_path,monkeypatch,reg)
    with TestClient(main.app) as client:
        gate_composition=threading.Event()
        reg.gates={'composition':gate_composition}
        sid,rid=start(client,'background-auto')
        suspended=gate(client,rid)
        assert suspended['error']=='第 1 轮「成分设计」Skill 调用超时（等待上限 0.01 秒），任务已转入后台继续执行'
        stage=[e for e in suspended['events'] if e['type']=='stage'][-1]
        assert stage['status']=='suspended' and stage['reason']=='timeout' and stage['background_status']=='running'
        detail=client.get('/api/sessions/'+sid).json()
        assert detail['running'] is False and detail['suspended_run']==rid and detail['background']=='running'
        listed=next(s for s in client.get('/api/sessions').json() if s['id']==sid)
        assert listed['running'] is False and listed['suspended'] is True and listed['background']=='running'
        assert client.post('/api/runs/'+rid+'/retry').status_code==409
        assert client.post('/api/runs/'+rid+'/cancel').status_code==200
        wait(client,rid,'cancelled')
        gate_composition.set()
        assert main.background_tasks=={}

        reg.gates={'composition':threading.Event()}
        reg.calls.clear()
        sid2,rid2=start(client,'background-fresh')
        gate(client,rid2)
        reg.gates['composition'].set()
        done=wait(client,rid2,'completed')
        outputs=done['result']['outputs']
        assert len(outputs)==12
        assert reg.calls==['requirements','composition','microstructure','performance','process','decision','requirements','composition','microstructure','performance','process','decision']
        assert outputs[1]['skill_id']=='composition' and outputs[1]['result']['status']=='not_implemented'
        assert outputs[1]['duration_ms']>=0
        assert 'partial' not in done['result']
        events=[e for e in done['events'] if e['type']=='stage']
        ready=[e for e in events if e.get('background_status')=='ready']
        assert ready and ready[0]['skill_id']=='composition'
        assert not any(e['type']=='error' for e in done['events'])
        assert len([m for m in main.store.messages(sid2) if m['role']=='user'])==1
        assert main.store.checkpoint(rid2) is None

def test_api_background_result_queues_while_session_busy_then_auto_continues(tmp_path,monkeypatch):
    reg=GateRegistry()
    main,threading,TestClient,wait,start,gate=api_harness(tmp_path,monkeypatch,reg)
    with TestClient(main.app) as client:
        composition_gate=threading.Event()
        requirements_gate=threading.Event()
        reg.gates={'composition':composition_gate}
        sid,rid=start(client,'background-queue')
        gate(client,rid)
        # 会话空闲后启动另一个任务占用会话执行名额。
        reg.gates={'requirements':requirements_gate}
        from app import workflow
        monkeypatch.setattr(workflow,'SKILL_TIMEOUT',30)
        _,rid2=start(client,'background-queue',sid=sid)
        wait(client,rid2,lambda d:d['status']=='running' and 'requirements' in reg.calls)
        composition_gate.set()
        ready=wait(client,rid,lambda d:d['status']=='suspended' and d['result']['suspended']['background']['status']=='ready')
        assert ready['result']['suspended']['background'].get('wait_ms',0)>=0
        listed=next(s for s in client.get('/api/sessions').json() if s['id']==sid)
        assert listed['running'] is True and listed['background']=='ready'
        assert rid in main.ready_backgrounds
        requirements_gate.set()
        wait(client,rid2,'completed')
        done=wait(client,rid,'completed',timeout=10)
        assert len(done['result']['outputs'])==12
        assert main.ready_backgrounds=={}
        assert main.background_tasks=={}

def test_api_background_failure_fails_run(tmp_path,monkeypatch):
    reg=FailingRegistry()
    main,threading,TestClient,wait,start,gate=api_harness(tmp_path,monkeypatch,reg)
    with TestClient(main.app) as client:
        failure_gate=threading.Event()
        reg.gates={'composition':failure_gate}
        sid,rid=start(client,'background-fail')
        gate(client,rid)
        failure_gate.set()
        failed=wait(client,rid,'failed')
        assert '运行失败（RuntimeError）' in failed['error']
        assert failed['result'] is None
        assert any(e['type']=='error' for e in failed['events'])
        assert main.background_tasks=={} and main.ready_backgrounds=={}
        assert client.get('/api/sessions/'+sid).json()['background'] is None

def test_api_suspend_skip_cancel_delete_and_guards(tmp_path,monkeypatch):
    reg=GateRegistry()
    main,threading,TestClient,wait,start,gate=api_harness(tmp_path,monkeypatch,reg)
    with TestClient(main.app) as client:
        assert client.get('/api/runs/missing-id/resume').status_code==405
        assert client.post('/api/runs/missing/resume',json={'action':'retry'}).status_code==404

        # 手动重试：取消后台任务并重新执行当前步骤。
        retry_gate=threading.Event()
        reg.gates={'composition':retry_gate}
        sid0,rid0=start(client,'manual-retry')
        gate(client,rid0)
        reg.gates.pop('composition')
        assert client.post('/api/runs/'+rid0+'/resume',json={'action':'retry'}).status_code==202
        wait(client,rid0,'completed')
        assert reg.calls.count('composition')==3
        retry_gate.set()

        # 跳过挂起的步骤：取消后台任务，本轮不重新执行该步骤，只继续剩余阶段和下一轮。
        reg.calls.clear()
        gate_composition=threading.Event()
        reg.gates={'composition':gate_composition}
        sid,rid=start(client,'skip')
        gate(client,rid)
        reg.gates.pop('composition')
        reg.calls.clear()
        assert client.post('/api/runs/'+rid+'/resume',json={'action':'skip'}).status_code==202
        done=wait(client,rid,'completed')
        assert done['result']['outputs'][1]['result']['status']=='skipped'
        assert reg.calls[:4]==['microstructure','performance','process','decision']
        assert reg.calls[4:6]==['requirements','composition']
        assert len(done['result']['outputs'])==12
        assert main.background_tasks=={}
        gate_composition.set()
        assert client.get('/api/runs/'+rid).json()['status']=='completed'

        # 挂起状态下停止：立即取消后台任务并清理检查点。
        gate_composition=threading.Event()
        reg.gates={'composition':gate_composition}
        sid4,rid4=start(client,'cancel')
        gate(client,rid4)
        cancelled=client.post('/api/runs/'+rid4+'/cancel')
        assert cancelled.status_code==200 and cancelled.json()=={'ok':True,'status':'cancelled'}
        state=client.get('/api/runs/'+rid4).json()
        assert state['status']=='cancelled'
        assert state['result']['conclusion'].startswith('已停止执行')
        assert [e for e in state['events'] if e['type']=='stage'][-1]['status']=='cancelled'
        assert main.store.checkpoint(rid4) is None
        assert main.background_tasks=={}
        assert client.post('/api/runs/'+rid4+'/resume',json={'action':'retry'}).status_code==409
        assert client.post('/api/runs/'+rid4+'/cancel').status_code==200
        gate_composition.set()
        assert client.get('/api/runs/'+rid4).json()['status']=='cancelled'

        # 挂起期间删除会话后，恢复请求返回 404。
        reg.gates={'composition':threading.Event()}
        sid5,rid5=start(client,'delete')
        gate(client,rid5)
        assert client.delete('/api/sessions/'+sid5).status_code==200
        assert client.post('/api/runs/'+rid5+'/resume',json={'action':'retry'}).status_code==404
        assert main.background_tasks=={}
        reg.gates['composition'].set()

def test_restart_marks_background_interrupted_and_manual_resume_works(store,monkeypatch):
    suspend_args(monkeypatch)
    sid=store.session('restart')
    req={**request(sid),'steps':['composition','performance'],'rounds':1}
    rid=store.create_run(sid,req)
    reg=SlowRegistry(['composition'])
    registered={}
    def register(rid_arg,token,task,sid_arg):registered.update(rid=rid_arg,token=token,task=task)
    asyncio.run(run_workflow(store,reg,rid,req,'demo',register_background=register))
    run=store.run(rid)
    assert run['status']=='suspended'
    assert run['result']['suspended']['background']['status']=='running'
    assert store.checkpoint(rid)['background']['status']=='running'
    restarted=Store(store.path)
    assert restarted.run(rid)['status']=='suspended'
    checkpoint=restarted.checkpoint(rid)
    assert checkpoint['background']['status']=='interrupted'
    assert restarted.run(rid)['result']['suspended']['background']['status']=='interrupted'
    assert restarted.claim_resume(rid)
    checkpoint.pop('background',None)
    reg.slow.clear();reg.calls.clear()
    asyncio.run(run_workflow(restarted,reg,rid,req,'demo',resume=checkpoint))
    done=restarted.run(rid)
    assert done['status']=='completed'
    assert reg.calls==['composition','performance']
    assert len(done['result']['outputs'])==2
    # 挂起时注册的后台任务未被回收，直接关闭事件循环。
    if not registered['task'].done():registered['task'].cancel()


def test_workflow_surfaces_literature_resource_error(store):
    class Broken(Registry):
        async def execute(self,*args):
            raise RuntimeError('检索失败 [FileNotFoundError]: 语义检索运行资源未就绪；请运行 git lfs pull')
    sid=store.session('literature-error');req=request(sid);rid=store.create_run(sid,req)
    asyncio.run(run_workflow(store,Broken(),rid,req,'demo'))
    assert store.run(rid)['status']=='failed'
    assert 'git lfs pull' in store.run(rid)['error']

def test_google_missing_key_is_explicit(store,monkeypatch):
    monkeypatch.delenv('GOOGLE_API_KEY',raising=False)
    sid=store.session('google');req=request(sid);rid=store.create_run(sid,req)
    asyncio.run(run_workflow(store,Registry(),rid,req,'google'))
    assert 'GOOGLE_API_KEY' in store.run(rid)['error']

def test_adk_runner_tools_and_response(monkeypatch):
    # 使用已安装的真实 ADK Agent/Session/RunConfig，替换唯一网络边界 Runner 事件流。
    from types import SimpleNamespace
    import google.adk.runners
    from app.model import GoogleBackend
    from google.genai import types
    monkeypatch.setenv('GOOGLE_API_KEY','offline-test-placeholder')
    class OfflineRunner:
        def __init__(self,agent,**kwargs):
            assert agent.name=='alloy_designer';assert len(agent.tools)==2
            self.agent=agent
        async def run_async(self,**kwargs):
            assert kwargs['run_config'].max_llm_calls==6
            tool1,tool2=self.agent.tools
            assert (await tool2('performance','{}'))['error']
            assert (await tool1('composition'))['error']
            await tool1('performance')
            assert (await tool2('performance','{}'))['status']=='not_implemented'
            yield SimpleNamespace(is_final_response=lambda:True,content=types.Content(parts=[types.Part(text='当前性能模型尚未实现')]))
    monkeypatch.setattr(google.adk.runners,'Runner',OfflineRunner)
    text=asyncio.run(GoogleBackend().stage({}, {'execution_payload':{},'skill_result':{'status':'not_implemented'}},Registry(),'performance',lambda *a,**kw:None))
    assert text=='当前性能模型尚未实现'

def test_api_roundtrip_and_invalid_input(tmp_path,monkeypatch):
    import app.main as main
    from app import config, planner
    async def planned(*args):
        return {'kind':'workflow','reply':'测试方案','planner':'测试模型','candidates':[{'id':'comprehensive','name':'离线测试方案','reason':'测试','steps':[s[0] for s in __import__('app.workflow',fromlist=['STAGES']).STAGES],'rounds':2}]}
    monkeypatch.setattr(planner,'generate_plan',planned)
    monkeypatch.setattr(config,"active_mode",lambda:"demo")
    from fastapi.testclient import TestClient
    monkeypatch.setattr(main,'store',Store(tmp_path/'api.db'))
    with TestClient(main.app) as client:
        assert client.get('/').status_code==200
        catalog=client.get('/api/skills').json()
        assert len(catalog)==10
        assert next(skill for skill in catalog if skill['id']=='web-search')['status']=='ready'
        assert next(skill for skill in catalog if skill['id']=='alloy-literature-search')['status']=='ready'
        assert next(skill for skill in catalog if skill['id']=='materials-knowledge-graph')['status']=='ready'
        sid=client.post('/api/sessions',json={'title':'API test'}).json()['id']
        assert client.post('/api/runs',json=request('unknown')).status_code==404
        assert client.post('/api/runs',json={**request(sid),'rounds':1}).status_code==422
        result=client.post('/api/runs',json=request(sid))
        assert result.status_code==201
        pid=result.json()['id']
        assert client.get('/api/sessions/'+sid).json()['runs']==[]
        assert client.post('/api/plans/'+pid+'/confirm',json={'candidate_id':'missing'}).status_code==422
        result=client.post('/api/plans/'+pid+'/confirm',json={'candidate_id':'comprehensive'})
        assert result.status_code==202
        assert client.post('/api/plans/'+pid+'/confirm',json={'candidate_id':'comprehensive'}).status_code==409
        # 等待后台任务；TestClient 的事件循环继续调度。
        import time
        for _ in range(100):
            state=client.get('/api/runs/'+result.json()['id']).json()
            if state['status']!='running':break
            time.sleep(.01)
        assert state['status']=='completed'
        assert len(state['result']['outputs'])==12
        assert client.get('/api/sessions/'+sid).json()['memory']
        assert client.delete('/api/sessions/'+sid+'/memory').status_code==200
        assert client.get('/api/runs/missing').status_code==404

def test_materials_knowledge_graph_adapter_reports_setup(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import integration

    monkeypatch.setattr(
        integration,
        'get_settings',
        lambda refresh=False: SimpleNamespace(neo4j_configured=False),
    )
    result = asyncio.run(
        Registry().execute(
            'materials-knowledge-graph',
            {'message': '查询 6082-T6 强度', 'scenario': '', 'goals': {}, 'round': 1, 'previous': []},
        )
    )
    assert result['status'] == 'error'
    assert result['error']['code'] == 'Neo4jNotConfigured'


def test_confirmed_workflow_continues_with_a_new_confirmable_plan(tmp_path, monkeypatch):
    import time
    from fastapi.testclient import TestClient
    from app import config, main
    from app.model import CompatibleBackend

    db = Store(tmp_path / 'cycle.db')
    monkeypatch.setattr(main, 'store', db)
    monkeypatch.setattr(config, 'model_settings', config.ModelSettings('https://example.com/v1', 'test', 'test'))
    executed = []

    async def skill(skill_id, payload):
        if skill_id == 'web-search':
            assert payload['query'] == '6xxx 挤压铝合金 拉伸性能'
        executed.append((skill_id, payload['previous']))
        return {'status': 'ok', 'data': {'finding': '测试证据'}, 'evidence': [], 'warnings': []}

    async def stage(self, request, context, registry, skill_id, emit):
        return '本阶段获得测试证据'

    async def complete(self, messages, max_tokens):
        context = json.loads(messages[1]['content'])
        if 'editable' in context:
            assert context['skill']['instructions']
            return '{}'
        execution = context['execution']
        if execution and execution['steps'] == ['performance']:
            return json.dumps({'kind': 'chat', 'summary': '已完成后续验证', 'reply': '任务结束。'})
        step = 'performance' if execution else 'web-search'
        return json.dumps({
            'kind': 'workflow', 'reply': '请选择方案。',
            'summary': '已收集第一轮证据' if execution else None,
            'candidates': [{'name': '测试方案', 'reason': '测试', 'steps': [step], 'rounds': 1,
                            **({'search_query': '6xxx 挤压铝合金 拉伸性能'} if step == 'web-search' else {})}],
        })

    monkeypatch.setattr(main.registry, 'execute', skill)
    monkeypatch.setattr(CompatibleBackend, 'stage', stage)
    monkeypatch.setattr(CompatibleBackend, 'complete', complete)

    def confirm_and_wait(client, plan):
        response = client.post(f"/api/plans/{plan['id']}/confirm",
                               json={'candidate_id': plan['candidates'][0]['id']})
        assert response.status_code == 202
        rid = response.json()['id']
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            run = client.get(f'/api/runs/{rid}').json()
            if run['status'] != 'running':
                assert run['status'] == 'completed', run
                return run
            time.sleep(0.01)
        pytest.fail('Workflow did not finish')

    with TestClient(main.app) as client:
        sid = client.post('/api/sessions', json={'title': '循环测试'}).json()['id']
        plan = client.post('/api/plans', json=request(sid)).json()
        assert executed == []
        first = confirm_and_wait(client, plan)
        next_plan = first['result']['next_plan']
        assert first['result']['conclusion'] == '已收集第一轮证据'
        assert next_plan['source_run_id'] == first['id']
        timeline = client.get(f'/api/sessions/{sid}').json()['timeline']
        assert [item['id'] for item in timeline if item['type'] in ('plan', 'run')] == [
            plan['id'], first['id'], next_plan['id'],
        ]
        assert all(item['kind'] == item['type'] for item in timeline)
        assert [item['kind'] for item in timeline if item['type'] in ('plan', 'run')] == ['plan', 'run', 'plan']
        assert [skill_id for skill_id, _ in executed] == ['web-search']
        second = confirm_and_wait(client, next_plan)
        assert executed[1][0] == 'performance'
        assert executed[1][1][0]['result']['data']['finding'] == '测试证据'
        assert second['result']['conclusion'] == '已完成后续验证'
        assert 'next_plan' not in second['result']
