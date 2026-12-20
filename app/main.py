import asyncio
import logging
import time
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from .config import ROOT, DB, MODE, MODEL
from .schemas import RunInput, NewSession, PlanConfirmation, ModelConfiguration, RunResume, normalize_run_request
from .storage import Store
from .registry import Registry
from .workflow import run_workflow
from .workbench import router as workbench_router

store=Store(DB)
registry=Registry()
tasks={}
run_tasks={}
cancel_requested=set()
background_tasks={}
ready_backgrounds={}
PLAN_TIMEOUT=90
GENERIC_TITLES={'材料设计对话','新对话','铝合金设计会话'}
logger=logging.getLogger(__name__)

class SessionRename(BaseModel):
    title: str = Field(min_length=1, max_length=100)

def derive_title(message):
    text=' '.join((message or '').split()).lstrip('#>-* ')
    text=text.split('\n')[0].strip('，,。.;；:：')
    if not text:return '材料设计对话'
    return text[:26]+('…' if len(text)>26 else '')

def auto_title(sid,message):
    if store.title_locked(sid):return
    current=store.title(sid)
    if current is None or not current.strip() or current in GENERIC_TITLES:
        store.rename_session(sid,derive_title(message),lock=False)

@asynccontextmanager
async def lifespan(app):
    yield
    unique={id(t):t for t in [*tasks.values(),*run_tasks.values()]}
    for entry in background_tasks.values():
        for task in (entry.get('task'),entry.get('watcher')):
            if task is not None:unique[id(task)]=task
    for task in unique.values():task.cancel()
    await asyncio.gather(*unique.values(),return_exceptions=True)
    background_tasks.clear()
    ready_backgrounds.clear()

app=FastAPI(title='AlloyPilot · 铝合金设计智能体',version='0.1.0',lifespan=lifespan)
@app.middleware('http')
async def no_cache_static(request,call_next):
    response=await call_next(request)
    if request.url.path=='/' or request.url.path.startswith('/static'):
        response.headers['Cache-Control']='no-cache'
    return response
app.include_router(workbench_router)
app.mount('/static',StaticFiles(directory=ROOT/'app/static'),name='static')
@app.get('/')
def home():return FileResponse(ROOT/'app/static/index.html')
@app.get('/api/config')
def config():
    from . import config as settings
    mode=settings.active_mode()
    return {'mode':mode,'model':settings.model_settings.model_name if mode=='openai' else MODEL if mode=='google' else '本地流程演示','domain':'新能源汽车用铝合金'}
@app.get('/api/skills')
def skills():return registry.catalog()
@app.get('/api/skills/{skill_id}')
def skill_detail(skill_id:str):
    if skill_id not in registry.items:raise HTTPException(404,'Skill 不存在')
    item=registry.items[skill_id]
    meta={k:item.get(k) for k in ('id','name','description','stage','status','transport','version')}
    return {**meta,**registry.detail(skill_id)}
@app.post('/api/sessions',status_code=201)
def session(body:NewSession):return {'id':store.session(body.title)}
@app.get('/api/sessions')
def sessions():
    result=[]
    for s in store.sessions():
        running=s['id'] in tasks
        suspended=(not running) and any(r['status']=='suspended' for r in store.runs(s['id']))
        result.append({**s,'running':running,'suspended':suspended,'background':store.session_background(s['id'])})
    return result
def check(sid):
    if not store.exists(sid):raise HTTPException(404,'会话不存在')
@app.get('/api/sessions/{sid}')
def session_detail(sid:str):
    check(sid)
    runs=store.runs(sid)
    return {
        'title':store.title(sid),
        'memory':store.memory(sid),
        'timeline':store.timeline(sid),
        'runs':runs,
        'running':sid in tasks,
        'running_run':next((r['id'] for r in runs if r['status']=='running'),None),
        'suspended_run':next((r['id'] for r in runs if r['status']=='suspended'),None),
        'background':store.session_background(sid),
    }
@app.patch('/api/sessions/{sid}')
def rename_session(sid:str,body:SessionRename):
    check(sid)
    title=' '.join(body.title.split())
    store.rename_session(sid,title)
    return {'id':sid,'title':title}
@app.delete('/api/sessions/{sid}')
def delete_session(sid:str):
    check(sid)
    if sid in tasks:raise HTTPException(409,'当前会话有任务正在运行，请先停止后再删除')
    _invalidate_session_backgrounds(sid)
    store.delete_session(sid)
    return {'ok':True}
@app.delete('/api/sessions/{sid}/memory')
def clear(sid:str):
    check(sid)
    if sid in tasks:raise HTTPException(409,'当前会话有任务正在运行，请先停止后再清空记忆')
    _invalidate_session_backgrounds(sid)
    store.clear_memory(sid)
    return {'ok':True}
@app.get('/api/knowledge-graph')
def knowledge_graph(limit:int=Query(500,ge=1,le=1000)):
    """Expose a read-only Neo4j snapshot for the built-in graph viewer."""
    from skills.materials_kg_skill.visualization import graph_snapshot,Neo4jNotConfigured
    try:return graph_snapshot(limit)
    except (ImportError,ModuleNotFoundError):
        raise HTTPException(503,'知识图谱缺少运行依赖') from None
    except Neo4jNotConfigured:
        raise HTTPException(503,'知识图谱未配置 Neo4j 连接：请在 .env 填写 NEO4J_PASSWORD（可参照 .env.example）') from None
    except Exception:
        raise HTTPException(503,'知识图谱暂时不可用，请确认 Neo4j 已启动') from None

def _background_error(exc,stage):
    detail=str(exc).strip()
    allowed=isinstance(exc,RuntimeError) and detail.startswith(('Google 模式需要','检索失败 ['))
    if allowed:return detail[:1000]
    if isinstance(exc,TimeoutError):
        title=stage.get('title') or '步骤'
        return f'第 {stage.get("round")} 轮「{title}」Skill 调用超时'
    return f'运行失败（{type(exc).__name__}），请检查服务日志、模型配置或 Skill 输入输出'

def _invalidate_background(rid):
    ready_backgrounds.pop(rid,None)
    entry=background_tasks.pop(rid,None)
    if not entry:return
    task=entry.get('task')
    watcher=entry.get('watcher')
    if watcher is not None and not watcher.done():watcher.cancel()
    if task is not None and not task.done():task.cancel()

def _invalidate_session_backgrounds(sid):
    for rid,entry in list(background_tasks.items()):
        if entry.get('sid')==sid:_invalidate_background(rid)
    for rid,rsid in list(ready_backgrounds.items()):
        if rsid==sid:ready_backgrounds.pop(rid,None)

def _mark_background_ready(rid,checkpoint):
    stage=checkpoint.get('suspended') or {}
    if not stage:return
    payload={'type':'stage','status':'suspended','reason':'timeout','background_status':'ready',
             **{k:stage.get(k) for k in ('round','skill_id','title','index','total')},
             'note':'后台已返回结果，当前有其他任务占用执行名额，空闲后会自动继续剩余步骤；也可在卡片中跳过此步骤或停止任务。'}
    store.event(rid,payload)

def _try_background_resume(rid,sid=None):
    data=store.run(rid)
    if not data or data['status']!='suspended':
        ready_backgrounds.pop(rid,None)
        return False
    sid=data['session_id']
    if sid in tasks or len(tasks)>=4:return False
    from . import config
    if config.active_mode() not in ('demo','google','openai'):
        ready_backgrounds.pop(rid,None)
        return False
    checkpoint=store.checkpoint(rid)
    bg=(checkpoint or {}).get('background') or {}
    if not checkpoint or bg.get('status')!='ready':
        ready_backgrounds.pop(rid,None)
        return False
    request={**(data['input'] or {})}
    if not request.get('steps') or not request.get('rounds'):
        ready_backgrounds.pop(rid,None)
        return False
    if not store.claim_resume(rid):
        ready_backgrounds.pop(rid,None)
        return False
    request.pop('silent',None)
    ready_backgrounds.pop(rid,None)
    start_run(sid,request,rid=rid,resume=checkpoint)
    return True

def _schedule_ready_backgrounds():
    for rid in list(ready_backgrounds):
        if len(tasks)>=4:break
        _try_background_resume(rid)

async def _watch_background(rid,token,task,sid):
    entry=background_tasks.get(rid)
    started=entry['started'] if entry else time.monotonic()
    try:
        result=await task
    except asyncio.CancelledError:
        current=background_tasks.get(rid)
        if current and current.get('token')==token:background_tasks.pop(rid,None)
        if not task.done():task.cancel()
        return
    except Exception as exc:
        current=background_tasks.get(rid)
        if not current or current.get('token')!=token:return
        background_tasks.pop(rid,None)
        stage={}
        try:
            stage=(store.checkpoint(rid) or {}).get('suspended') or {}
        except Exception:stage={}
        message=_background_error(exc,stage)
        logger.warning('后台 Skill 执行失败 run=%s: %s',rid,type(exc).__name__)
        store.fail_background(rid,token,message)
        return
    current=background_tasks.get(rid)
    if not current or current.get('token')!=token:return
    background_tasks.pop(rid,None)
    wait_ms=round((time.monotonic()-started)*1000)
    checkpoint=store.background_complete(rid,token,result=result,wait_ms=wait_ms)
    if checkpoint is None:return
    if not _try_background_resume(rid,sid):
        ready_backgrounds[rid]=sid
        _mark_background_ready(rid,checkpoint)

def register_background(rid,token,task,sid):
    watcher=asyncio.create_task(_watch_background(rid,token,task,sid))
    background_tasks[rid]={'token':token,'task':task,'watcher':watcher,'sid':sid,'started':time.monotonic()}
    task.add_done_callback(lambda t: t.exception() if not t.cancelled() else None)

def start_run(sid,request,rid=None,resume=None,skip_step=False,timeout_override=None):
    rid=rid or store.create_run(sid,request)
    cancel_requested.discard(rid)
    async def execute():
        try:
            await run_workflow(store,registry,rid,request,cancel_flag=lambda:rid in cancel_requested,resume=resume,skip_step=skip_step,timeout_override=timeout_override,register_background=register_background)
        finally:
            data=store.run(rid)
            if data and data['status']=='running':
                stopped=rid in cancel_requested
                store.finish(rid,error='已停止执行' if stopped else '运行中断',status='cancelled' if stopped else 'failed')
            cancel_requested.discard(rid)
            run_tasks.pop(rid,None)
            current=asyncio.current_task()
            if tasks.get(sid) is current:tasks.pop(sid,None)
            _schedule_ready_backgrounds()
    task=asyncio.create_task(execute())
    tasks[sid]=task
    run_tasks[rid]=task
    return rid

@app.post('/api/plans',status_code=201)
@app.post('/api/runs',status_code=201)
async def plan(body:RunInput,request:Request):
    check(body.session_id)
    sid=body.session_id
    if sid in tasks:raise HTTPException(409,'当前会话已有任务运行，请等待完成或先停止')
    target_turn=None
    if body.regenerate_of:
        turn_id=body.regenerate_of
        has_turn=any(p.get('turn_id')==turn_id for p in store.plans(sid)) or any(m.get('turn_id')==turn_id for m in store.messages(sid))
        if not has_turn:raise HTTPException(404,'待重新生成的轮次不存在')
        if store.turn_status(turn_id):raise HTTPException(409,'该轮方案已确认执行，不能重新生成')
        target_turn=turn_id
    elif body.replaces_plan:
        old=store.plan(body.replaces_plan)
        if old is None or old['session_id']!=sid:raise HTTPException(404,'待重新规划的方案不存在')
        if old['status']=='confirmed':raise HTTPException(409,'该方案已确认执行，不能重新规划')
        target_turn=old.get('turn_id')
        if not target_turn:raise HTTPException(409,'该方案缺少轮次信息，无法重新规划')
    catalog=sorted(registry.catalog(),key=lambda x:x.get('stage',0))
    from .planner import generate_plan
    history=store.history(sid,16,exclude_turn=target_turn)
    memory=store.memory(sid)
    memory['current_form']={
        'scenario':body.scenario,'goals':body.goals.model_dump() if body.goals else {},
    }
    last_run_id=(memory.get('last_summary') or {}).get('run_id')
    last_run=store.run(last_run_id) if last_run_id else None
    if last_run and last_run['session_id']==sid and last_run['status']=='completed':
        result=last_run['result']
        memory['recent_execution']={
            'requirements':result['requirements'],
            'performance_designs':[
                {'profile':data['profile'],'targets':data['targets'],
                 'candidates':[{'input':c['input'],'pred':c['pred']} for c in data['candidates']]}
                for output in result['outputs'][-6:]
                if output['skill_id']=='performance' and (data:=output['result']['data']).get('mode')=='inverse'
            ],
        }
    try:
        generated=await asyncio.wait_for(generate_plan(body.message,catalog,history,memory),PLAN_TIMEOUT)
    except asyncio.TimeoutError:
        raise HTTPException(504,'模型规划超时，请稍后重试') from None
    except RuntimeError as exc:
        if str(exc).startswith('请先在模型设置'):raise HTTPException(503,str(exc)) from None
        raise HTTPException(502,'模型规划失败，请检查模型配置后重试') from None
    except Exception:
        raise HTTPException(502,'模型规划失败或返回的方案无效，请重试或检查模型配置') from None
    try:
        disconnected=await request.is_disconnected()
    except Exception:
        disconnected=False
    if disconnected:
        return {'cancelled':True}
    if not body.silent and not target_turn:
        auto_title(sid,body.message)
    req=body.model_dump()
    req.pop('regenerate_of',None)
    req.pop('replaces_plan',None)
    payload={'request':req,'catalog':catalog,**generated}
    user_message=None if (body.silent or target_turn) else body.message
    pid,turn_id=store.commit_plan_turn(sid,payload,user_message=user_message,turn_id=target_turn,supersedes=target_turn)
    plan_id=pid if generated['kind']=='workflow' else None
    result={'id':plan_id,'turn_id':turn_id,'supersedes':target_turn,**payload}
    if plan_id:
        result['plan']={'id':plan_id,'turn_id':turn_id,'status':'pending','created':store.plan(plan_id)['created'],'chosen':None}
    return result

@app.get('/api/plans/{pid}')
def plan_detail(pid:str):
    data=store.plan(pid)
    if data is None:raise HTTPException(404,'方案不存在')
    return data

@app.post('/api/plans/{pid}/dismiss')
def dismiss_plan(pid:str):
    data=store.plan(pid)
    if data is None:raise HTTPException(404,'方案不存在')
    if data['status']=='pending':store.dismiss_plan(pid)
    return {'ok':True,'status':store.plan(pid)['status']}

@app.post('/api/plans/{pid}/confirm',status_code=202)
async def confirm(pid:str,body:PlanConfirmation):
    data=store.plan(pid)
    if data is None:raise HTTPException(404,'方案不存在')
    sid=data['session_id']
    if sid in tasks:raise HTTPException(409,'当前会话已有任务运行，请等待完成或先停止')
    if len(tasks)>=4:raise HTTPException(429,'最多同时运行四个会话，请稍后再试')
    from . import config
    if config.active_mode() not in ('demo','google','openai'):
        raise HTTPException(503,'AGENT_MODE 仅支持 demo / google / openai，请检查 .env 中的 AGENT_MODE')
    if data['status']!='pending':raise HTTPException(409,'该方案已经确认或已忽略，不能重复执行')
    candidate=next((c for c in data['payload']['candidates'] if c['id']==body.candidate_id),None)
    if candidate is None:raise HTTPException(422,'候选方案不存在')
    request={**data['payload']['request'],'steps':candidate['steps'],'rounds':candidate['rounds'],'plan_id':pid}
    if 'web-search' in candidate['steps'] and candidate.get('search_query'):
        request['search_query']=candidate['search_query']
    if 'performance' in candidate['steps'] and candidate.get('inverse_design'):
        request['inverse_design']=candidate['inverse_design']
    request.pop('silent',None)
    request=normalize_run_request(request)
    rid=store.create_run(sid,request,confirmation=(pid,candidate))
    if rid is None:raise HTTPException(409,'该方案已经确认，不能重复执行')
    start_run(sid,request,rid=rid)
    return {'id':rid}
@app.get('/api/runs/{rid}')
def run_detail(rid:str):
    data=store.run(rid)
    if data is None:raise HTTPException(404,'运行不存在')
    return data
@app.post('/api/runs/{rid}/resume',status_code=202)
async def resume_run(rid:str,body:RunResume|None=None):
    body=body or RunResume()
    data=store.run(rid)
    if data is None:raise HTTPException(404,'运行不存在')
    sid=data['session_id']
    check(sid)
    if data['status']!='suspended':raise HTTPException(409,'只有已挂起的任务可以恢复执行')
    if sid in tasks:raise HTTPException(409,'当前会话已有任务运行，请等待完成或先停止')
    if len(tasks)>=4:raise HTTPException(429,'最多同时运行四个会话，请稍后再试')
    from . import config
    if config.active_mode() not in ('demo','google','openai'):
        raise HTTPException(503,'AGENT_MODE 仅支持 demo / google / openai，请检查 .env 中的 AGENT_MODE')
    checkpoint=store.checkpoint(rid)
    request={**(data['input'] or {})}
    if not checkpoint or not request.get('steps') or not request.get('rounds'):
        raise HTTPException(409,'该任务缺少恢复点，无法恢复；请重新规划')
    # 手动恢复不消费后台结果：跳过步骤直接跳过，重试则重新执行该步骤。
    checkpoint.pop('background',None)
    if not store.claim_resume(rid):raise HTTPException(409,'该任务已被恢复或状态已变化，请刷新后重试')
    _invalidate_background(rid)
    request.pop('silent',None)
    start_run(sid,request,rid=rid,resume=checkpoint,skip_step=body.action=='skip',timeout_override=body.timeout_seconds)
    return {'id':rid}
@app.post('/api/runs/{rid}/cancel')
async def cancel_run(rid:str):
    data=store.run(rid)
    if data is None:raise HTTPException(404,'运行不存在')
    if data['status']=='suspended':
        if store.cancel_suspended(rid) is None:raise HTTPException(409,'任务状态已变化，请刷新后重试')
        _invalidate_background(rid)
        return {'ok':True,'status':'cancelled'}
    if data['status']!='running':return {'ok':True,'status':data['status']}
    task=run_tasks.get(rid)
    if task is None or task.done():return {'ok':True,'status':data['status']}
    cancel_requested.add(rid)
    _invalidate_background(rid)
    task.cancel()
    return {'ok':True,'status':'cancelling'}
@app.post('/api/runs/{rid}/retry',status_code=202)
async def retry_run(rid:str):
    data=store.run(rid)
    if data is None:raise HTTPException(404,'运行不存在')
    sid=data['session_id']
    check(sid)
    if data['status']=='running':raise HTTPException(409,'该任务仍在运行，请先停止')
    if data['status']=='suspended':raise HTTPException(409,'该任务已挂起，请使用恢复执行或跳过步骤')
    if sid in tasks:raise HTTPException(409,'当前会话已有任务运行，请等待完成或先停止')
    if len(tasks)>=4:raise HTTPException(429,'最多同时运行四个会话，请稍后再试')
    request={**(data['input'] or {})}
    if not request.get('steps') or not request.get('rounds'):raise HTTPException(409,'该运行缺少方案参数，无法重试')
    request['retry_of']=rid
    request.pop('silent',None)
    return {'id':start_run(sid,request)}


@app.get('/api/model-settings')
def get_model_settings():
    from . import config
    s=config.model_settings
    return {'base_url':s.base_url,'model_name':s.model_name,'has_api_key':bool(s.api_key),'mode':config.active_mode()}

def resolved_settings(body):
    from .config import model_settings, ModelSettings
    key=body.api_key or model_settings.api_key
    if not key:raise HTTPException(422,'请填写 API Key')
    return ModelSettings(body.base_url,key,body.model_name)

@app.post('/api/model-settings/test')
async def test_model_settings(body:ModelConfiguration):
    from .model import CompatibleBackend
    settings=resolved_settings(body)
    try:
        await CompatibleBackend(settings).complete([{'role':'user','content':'请回复 OK。'}],32)
        return {'ok':True,'message':'模型连通性测试成功'}
    except Exception as exc:
        # 不返回服务商响应、地址或异常文本，防止回显密钥。
        import urllib.error
        status=exc.code if isinstance(exc,urllib.error.HTTPError) else None
        raise HTTPException(502,f'模型测试失败'+(f'（HTTP {status}）' if status else '，请检查地址、模型名称和网络')) from None

@app.post('/api/model-settings')
def update_model_settings(body:ModelConfiguration):
    from . import config
    settings=resolved_settings(body)
    try:config.save_model_settings(settings)
    except OSError:raise HTTPException(500,'无法保存 .env，请检查文件写入权限') from None
    return {**get_model_settings(),'message':'配置已保存并立即生效；正在执行的任务继续使用原配置'}
