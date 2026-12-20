import asyncio
import logging
import time
import uuid
from datetime import datetime, timezone
from .config import SKILL_TIMEOUT, SKILL_SUSPEND_GRACE
from .schemas import normalize_run_request

STAGES=[('requirements','需求建模'),('composition','成分设计'),('microstructure','组织与相设计'),('performance','性能评估'),('process','制备与工艺'),('decision','多目标决策')]

class SkillTimeout(Exception):
    def __init__(self,seconds,task=None):
        self.seconds=seconds
        self.task=task
        super().__init__(f'Skill 执行超时（等待上限 {seconds:g} 秒）')

def _consume_task(task):
    if task.cancelled():return
    if task.done():
        try:task.exception()
        except BaseException:pass
        return
    def drain(done):
        if not done.cancelled():
            try:done.exception()
            except BaseException:pass
    task.add_done_callback(drain)

async def execute_skill(registry,skill_id,payload,timeout,grace=None):
    """隔离单个 Skill 的等待上限：超时后把任务交还调用方，由调用方决定后台续跑到结果或挂起。"""
    grace=SKILL_SUSPEND_GRACE if grace is None else grace
    task=asyncio.create_task(registry.execute(skill_id,payload))
    try:
        done,_=await asyncio.wait({task},timeout=timeout)
    except asyncio.CancelledError:
        task.cancel()
        await asyncio.wait({task},timeout=grace)
        _consume_task(task)
        raise
    if task in done:
        return task.result()
    logging.getLogger(__name__).warning('Skill %s 超过等待上限 %.2fs，转入后台继续等待结果',skill_id,timeout)
    raise SkillTimeout(timeout,task)

def resolve_timeout(registry,skill_id,override=None):
    if override:return float(override)
    declared=None
    try:declared=registry.timeout(skill_id)
    except Exception:declared=None
    return float(declared or SKILL_TIMEOUT)

async def run_workflow(store,registry,rid,request,mode=None,cancel_flag=None,resume=None,skip_step=False,timeout_override=None,register_background=None):
    from . import config
    sid=request['session_id']
    def emit(kind,**data):store.event(rid,{'type':kind,**data})
    active_stage=None
    round_no=0
    title=''
    phase=''
    started=time.monotonic()
    try:
        from .model import GoogleBackend
        from .model import CompatibleBackend, prepare_skill_input
        # 自然语言为任务来源，未指定指标不注入默认值。
        request=normalize_run_request(request)
        request.update(scenario=request.get('scenario') or '',goals=request.get('goals') or {})
        steps=request.get('steps',[s[0] for s in STAGES])
        rounds=request['rounds']
        total=len(steps)*rounds
        inherited=[]
        if request.get('source_run_id'):
            source=store.run(request['source_run_id'])
            if source and source['session_id']==sid and source['status']=='completed':
                inherited=[o for o in source['result']['outputs'] if o['result']['status']=='ok'][-6:]
        if resume:
            # 恢复使用挂起时的快照，避免挂起期间的新提问污染该运行；不重复写入用户消息与记忆。
            mode=resume.get('mode') or mode or config.active_mode()
            previous=resume.get('previous') or {}
            history=resume.get('history') or []
            outputs=list(resume.get('outputs') or [])
            start_round=int(resume.get('round') or 1)
            start_pos=int(resume.get('step_pos') or 0)
            prior_ms=int(resume.get('duration_ms') or 0)
            bg=resume.get('background')
            bg_pending=dict(bg) if isinstance(bg,dict) and bg.get('status')=='ready' else None
            if bg_pending:prior_ms+=int(bg_pending.get('wait_ms') or 0)
        else:
            mode=mode or config.active_mode()
            previous=store.memory(sid)
            history=store.history(sid,8)
            store.remember(sid,'requirements',{'message':request['message'],'scenario':request['scenario'],'goals':request['goals']})
            if not request.get('plan_id') and not request.get('retry_of'):store.message(sid,'user',request['message'])
            emit('memory',keys=list(previous),history_count=len(history))
            emit('disclosure',level='L1',catalog=registry.catalog())
            outputs=[]
            start_round=1
            start_pos=0
            prior_ms=0
            bg_pending=None
        backend=CompatibleBackend(config.model_settings) if mode=='openai' else GoogleBackend() if mode=='google' else None
        pending_skip=bool(skip_step and resume)
        for round_no in range(start_round,rounds+1):
            for pos,skill_id in enumerate(steps):
                if round_no==start_round and pos<start_pos:continue
                step_index=(round_no-1)*len(steps)+pos+1
                is_resume_target=round_no==start_round and pos==start_pos
                title=registry.items[skill_id]['name']
                active_stage={'round':round_no,'skill_id':skill_id,'title':title,'index':step_index,'total':total}
                phase='Skill 调用'
                emit('stage',status='running',**active_stage)
                stage_started=time.monotonic()
                detail=registry.detail(skill_id)
                emit('disclosure',level='L2',skill_id=skill_id,round=round_no)
                payload={'scenario':request['scenario'],'goals':request['goals'],'message':request['message'],'round':round_no,'previous':(inherited+outputs)[-6:]}
                payload.update(request['skill_inputs'].get(skill_id,{}))
                timeout=resolve_timeout(registry,skill_id,timeout_override)
                saved_payload=resume.get('execution_payload') if is_resume_target and resume else None
                if saved_payload is not None:
                    payload=saved_payload
                skipped=False
                bg_duration_ms=None
                if is_resume_target and pending_skip:
                    pending_skip=False
                    bg_pending=None
                    skipped=True
                    seconds=(resume.get('suspended') or {}).get('timeout_seconds') or timeout
                    result={'status':'skipped','skill_id':skill_id,'data':{},'evidence':[],
                            'warnings':[f'「{title}」执行超时（等待上限 {seconds:g} 秒），已按用户选择跳过。']}
                elif is_resume_target and bg_pending is not None:
                    result=bg_pending.get('result')
                    if not isinstance(result,dict):
                        message=f'第 {round_no} 轮「{title}」后台返回结果缺失，无法继续执行'
                        emit('stage',status='failed',**active_stage)
                        store.finish(rid,error=message)
                        emit('error',message=message)
                        return
                    bg_duration_ms=int((resume.get('suspended') or {}).get('elapsed_ms') or 0)+int(bg_pending.get('wait_ms') or 0)
                    bg_pending=None
                    emit('stage',status='running',**active_stage,background_status='ready',
                         note=f'已接收后台返回结果（等待 {bg_duration_ms/1000:.1f} 秒），继续剩余步骤。')
                else:
                    if backend and saved_payload is None and registry.items[skill_id]['status']=='ready':
                        phase='Skill 参数准备'
                        confirmed=registry.items[skill_id].get('confirmed_inputs',())
                        editable=[
                            key for key in detail['input_schema'].get('properties',{})
                            if key not in confirmed
                            and (key not in payload or (key in ('scenario','goals') and not payload[key]))
                        ]
                        payload=await prepare_skill_input(backend,payload,detail,history,previous,editable)
                    phase='Skill 调用'
                    emit('disclosure',level='L3',skill_id=skill_id,round=round_no)
                    try:
                        result=await execute_skill(registry,skill_id,payload,timeout)
                    except SkillTimeout as exc:
                        elapsed_ms=round((time.monotonic()-stage_started)*1000)
                        elapsed_total=prior_ms+elapsed_ms
                        token=uuid.uuid4().hex
                        started_at=datetime.now(timezone.utc).isoformat()
                        can_background=callable(register_background)
                        bg_status='running' if can_background else 'interrupted'
                        if can_background:
                            suspend_message=(f'第 {round_no} 轮「{title}」Skill 调用超时（等待上限 {exc.seconds:g} 秒），任务已转入后台继续执行')
                            note=(f'等待超过 {exc.seconds:g} 秒未返回，已转入后台继续运行，返回结果后会自动继续剩余步骤；'
                                  f'已完成 {len(outputs)}/{total} 步已保存，期间可继续其他提问。')
                            conclusion=(f'第 {round_no} 轮「{title}」执行超过 {exc.seconds:g} 秒尚未返回，已转入后台继续执行。'
                                        f'已完成 {len(outputs)}/{total} 步；后台返回结果后会自动继续剩余步骤，你可以先继续其他提问，也可在卡片中跳过此步骤或停止任务。')
                            next_steps=['后台返回结果后会自动继续剩余步骤','也可点击「跳过此步骤」或「停止任务」']
                        else:
                            suspend_message=(f'第 {round_no} 轮「{title}」Skill 调用超时（等待上限 {exc.seconds:g} 秒），任务已自动挂起')
                            note=(f'等待超过 {exc.seconds:g} 秒未返回，后台执行不可用，已自动挂起；'
                                  f'已完成 {len(outputs)}/{total} 步已保存，可稍后恢复重试或跳过该步骤。')
                            conclusion=(f'第 {round_no} 轮「{title}」执行超时（超过 {exc.seconds:g} 秒），任务已自动挂起。'
                                        f'已完成 {len(outputs)}/{total} 步；你可以继续其他提问，稍后点击「恢复执行」重试该步骤，或点击「跳过此步骤」继续剩余阶段。')
                            next_steps=['稍后点击「恢复执行」重试挂起的步骤','或点击「跳过此步骤」继续剩余阶段']
                        emit('stage',status='suspended',**active_stage,reason='timeout',timeout_seconds=exc.seconds,duration_ms=elapsed_ms,
                             background_status=bg_status,note=note)
                        suspended_info={'round':round_no,'skill_id':skill_id,'title':title,'index':step_index,'total':total,
                                        'timeout_seconds':exc.seconds,'elapsed_ms':elapsed_ms,'reason':'timeout'}
                        bg_info={'status':bg_status,'started_at':started_at}
                        partial={'mode':mode,'partial':True,
                                 'requirements':{'message':request['message'],'scenario':request['scenario'],'goals':request['goals']},
                                 'outputs':outputs,'conclusion':conclusion,'next_steps':next_steps,
                                 'suspended':{**suspended_info,'can_resume':True,'can_skip':True,'background':bg_info},
                                 'duration_ms':elapsed_total}
                        checkpoint={'version':1,'mode':mode,'round':round_no,'step_pos':pos,'outputs':outputs,
                                    'previous':previous,'history':history,'duration_ms':elapsed_total,
                                    'execution_payload':payload,
                                    'suspended':suspended_info,
                                    'background':{'token':token,'status':bg_status,'started_at':started_at},
                                    'created_at':datetime.now(timezone.utc).isoformat()}
                        suspended=store.suspend(rid,partial,suspend_message,checkpoint)
                        store.remember(sid,'last_summary',{'run_id':rid,'mode':mode,'scenario':request['scenario'],'rounds':rounds,'status':'suspended','conclusion':conclusion})
                        store.message(sid,'assistant',conclusion,ref=f'run:{rid}')
                        if suspended and can_background and exc.task is not None:
                            register_background(rid,token,exc.task,sid)
                        elif exc.task is not None:
                            exc.task.cancel()
                            _consume_task(exc.task)
                        return
                if result['status']=='error':
                    error=result.get('error') or {}
                    raise RuntimeError(f"Skill 执行失败 [{error.get('code','Unknown')}]: {error.get('message','技能未返回详细错误。')}")
                if skipped:
                    note=f'第 {round_no} 轮 · {title}：执行超时（等待上限 {timeout:g} 秒），已按用户选择跳过该步骤；后续结论不包含其输出。'
                else:
                    context={'memory':previous,'history':history,'current_round':round_no,'recent_outputs':(inherited+outputs)[-6:],'skill_result':result,'execution_payload':payload,'skill_detail':detail}
                    phase='阶段总结'
                    status=result['status']
                    skill_summary=result['data'].get('summary')
                    warnings=result['warnings']
                    if isinstance(skill_summary,str) and skill_summary.strip():
                        note=skill_summary
                    elif status=='needs_input':
                        note=warnings[0] if warnings else '请补充技能所需的输入。'
                    else:
                        note=(warnings[0] if warnings and status=='not_implemented'
                              else f"返回 {len(result['evidence'])} 条证据。")
                        if backend:
                            try:
                                note=await backend.stage(request,context,registry,skill_id,emit)
                            except Exception as exc:
                                logging.getLogger(__name__).warning('Stage report for %s/%s failed: %s',
                                                                     rid,skill_id,type(exc).__name__)
                duration_ms=bg_duration_ms if bg_duration_ms is not None else round((time.monotonic()-stage_started)*1000)
                output={'round':round_no,'skill_id':skill_id,'title':title,'index':step_index,'total':total,
                        'duration_ms':duration_ms,'result':result,'note':note}
                outputs.append(output)
                emit('stage',status='completed',**output)
                active_stage=None
                await asyncio.sleep(0)
        latest={o['skill_id']:o for o in outputs}
        labels={'not_implemented':'尚未实现','skipped':'已跳过','needs_input':'待补充输入'}
        findings=[]
        next_steps=[]
        for output in latest.values():
            result=output['result']
            status=result['status']
            title=output['title']
            if status=='ok':
                findings.append(f"「{title}」{' '.join(output['note'].split())[:240].rstrip('。')}。")
            else:
                findings.append(f"「{title}」{labels.get(status,'未产出结果')}。")
            if status=='needs_input':
                next_steps.extend(result['warnings'][:1])
            elif status=='ok':
                next_steps.extend(result['data'].get('next_steps',[]))
        skipped_any=any(o['result']['status']=='skipped' for o in outputs)
        if skipped_any:
            findings.append('有步骤因超时被跳过。')
            next_steps.insert(0,'如需补齐结果，可重新安排被跳过的步骤。')
        conclusion=' '.join(findings) or '本轮没有可汇总的步骤结果。'
        if len(latest)==1 and not skipped_any:
            final_output=next(iter(latest.values()))
            if final_output['result']['status'] in ('ok','needs_input'):
                conclusion=final_output['note']
                next_steps=[step for step in next_steps if step!=conclusion]
        summary={'mode':mode,'requirements':{'message':request['message'],'scenario':request['scenario'],'goals':request['goals']},'outputs':outputs,'conclusion':conclusion,'next_steps':list(dict.fromkeys(next_steps)),'duration_ms':prior_ms+round((time.monotonic()-started)*1000)}
        next_plan=None
        if request.get('plan_id') and backend:
            from .planner import generate_plan

            emit('phase',name='summary_and_next_plan')
            catalog=[skill for skill in registry.catalog() if skill['status']=='ready']
            execution={
                'conclusion':summary['conclusion'],
                'scenario':request['scenario'], 'goals':request['goals'],
                'steps':steps, 'rounds':rounds,
                'results':[
                    {'skill_id':o['skill_id'],'round':o['round'],'status':o['result']['status'],
                     'note':o['note'][:1200]} for o in outputs
                ],
            }
            try:
                follow_up=await asyncio.wait_for(
                    generate_plan(request['message'],catalog,history,previous,execution=execution),
                    timeout=min(config.TIMEOUT,45),
                )
                if conclusion_text:=(follow_up.pop('summary',None) or '').strip():
                    summary['conclusion']=conclusion_text
                if follow_up['kind']=='workflow':
                    summary['next_steps']=[]
                    next_plan={
                        'id':uuid.uuid4().hex,**follow_up,'catalog':catalog,'source_run_id':rid,
                        'request':{'session_id':sid,'message':request['message'],
                                   'scenario':request['scenario'],'goals':request['goals'],
                                   'source_run_id':rid},
                    }
                    summary['next_plan']=next_plan
                else:
                    summary['follow_up']=follow_up['reply']
            except Exception as exc:
                logging.getLogger(__name__).warning('Next plan for %s failed: %s',rid,type(exc).__name__)
            summary['duration_ms']=prior_ms+round((time.monotonic()-started)*1000)
        store.remember(sid,'last_summary',{'run_id':rid,'mode':mode,'scenario':request['scenario'],'rounds':rounds,'conclusion':summary['conclusion']})
        store.message(sid,'assistant',summary['conclusion'],ref=f'run:{rid}')
        store.finish(rid,summary,next_plan=next_plan)
        emit('done',status='completed')
    except asyncio.CancelledError:
        cancelled=bool(cancel_flag and cancel_flag())
        if active_stage:
            emit('stage',status='cancelled' if cancelled else 'failed',**active_stage)
        store.finish(rid,error='已停止执行' if cancelled else '服务关闭，运行中断',status='cancelled' if cancelled else 'failed')
        raise
    except Exception as exc:
        # 对客户端不回显包含密钥或请求头的第三方异常。
        detail=str(exc).strip()
        logging.getLogger(__name__).exception('Run %s failed: %s: %s',rid,type(exc).__name__,detail)
        allowed=isinstance(exc,RuntimeError) and detail.startswith(('Google 模式需要','检索失败 [','Skill 执行失败 ['))
        message=detail[:1000] if allowed else f'运行失败（{type(exc).__name__}），请检查服务日志、模型配置或 Skill 输入输出'
        if active_stage:
            if isinstance(exc,TimeoutError):
                message=f'第 {round_no} 轮「{title}」{phase}超时'
                if phase=='Skill 调用':
                    message+=f'（等待上限 {SKILL_TIMEOUT:g} 秒）'
            elif phase=='Skill 参数准备' and not allowed:
                message=f'第 {round_no} 轮「{title}」未能准备有效的 Skill 参数，请检查模型配置或重试。'
            emit('stage',status='failed',**active_stage)
        store.finish(rid,error=message)
        emit('error',message=message)
