import asyncio
import logging
import time
import uuid
from datetime import datetime, timezone
from .config import SKILL_TIMEOUT, SKILL_SUSPEND_GRACE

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
        from .model import CompatibleBackend
        # 自然语言为任务来源，未指定指标不注入默认值。
        request={**request,'scenario':request.get('scenario') or '', 'goals':request.get('goals') or {}}
        steps=request.get('steps',[s[0] for s in STAGES])
        rounds=request['rounds']
        total=len(steps)*rounds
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
                payload={'scenario':request['scenario'],'goals':request['goals'],'message':request['message'],'round':round_no,'previous':outputs[-6:]}
                emit('disclosure',level='L3',skill_id=skill_id,round=round_no)
                timeout=resolve_timeout(registry,skill_id,timeout_override)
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
                if skipped:
                    note=f'第 {round_no} 轮 · {title}：执行超时（等待上限 {timeout:g} 秒），已按用户选择跳过该步骤；后续结论不包含其输出。'
                else:
                    context={'memory':previous,'history':history,'current_round':round_no,'recent_outputs':outputs[-6:],'skill_result':result,'execution_payload':payload}
                    phase='阶段总结'
                    if backend:
                        note=await backend.stage(request,context,registry,skill_id,emit)
                    elif skill_id=='performance' and result['status']=='needs_input':
                        note=result['warnings'][0]
                    elif skill_id=='performance' and result['status']=='ok':
                        pred=result['data']['pred']
                        note=(f"抗拉强度 {pred['UTS']:.2f} MPa，屈服强度 {pred['YS']:.2f} MPa，"
                              f"伸长率 {pred['EL']:.2f}%。模型预测，未经实验验证。"
                              + ' '.join(result['warnings']))
                    else:
                        note=f'第 {round_no} 轮 · {title}：已加载接口与指令；领域功能待接入。'
                        if skill_id=='requirements' and request['goals']:
                            g=request['goals'];note+=f"目标：抗拉 >{g['tensile']} MPa、屈服 >{g['yield_strength']} MPa、伸长率 >{g['elongation']}%。"
                        if round_no>1:note+=' 本轮携带上一轮结果；尚无预测数据，不能认定性能改进。'
                duration_ms=bg_duration_ms if bg_duration_ms is not None else round((time.monotonic()-stage_started)*1000)
                output={'round':round_no,'skill_id':skill_id,'title':title,'index':step_index,'total':total,
                        'duration_ms':duration_ms,'result':result,'note':note}
                outputs.append(output)
                emit('stage',status='completed',**output)
                active_stage=None
                await asyncio.sleep(0)
        pending=any(o['result']['status']=='not_implemented' for o in outputs)
        skipped_any=any(o['result']['status']=='skipped' for o in outputs)
        conclusion='工作流执行结束；部分领域 Skill 尚未实现，不能判定材料达标。' if pending else '已完成所选工作流，请结合各阶段证据审查结果。'
        if skipped_any:conclusion='已完成所选工作流；部分步骤因执行超时被跳过，结论不包含其输出，不能判定材料达标。'
        next_steps=['实现至少三个候选成分及元素约束校验','接入有来源的组织、性能与工艺模型','用两轮真实候选和评估结果进行透明排序']
        if skipped_any:next_steps.insert(0,'被跳过的步骤未参与结论；如需完整结果请重新规划或补跑该步骤')
        summary={'mode':mode,'requirements':{'message':request['message'],'scenario':request['scenario'],'goals':request['goals']},'outputs':outputs,'conclusion':conclusion,'next_steps':next_steps,'duration_ms':prior_ms+round((time.monotonic()-started)*1000)}
        predictions=[o for o in outputs if o['skill_id']=='performance' and o['result'].get('status')!='skipped']
        if predictions:
            last=predictions[-1]
            if last['result']['status']=='needs_input':
                if not skipped_any:summary.update(conclusion=last['result']['warnings'][0],next_steps=['补充确定的成分与工艺后重新预测'])
            elif last['result']['status']=='ok':
                summary['next_steps']=['核对模型适用范围、成分单位与热处理条件','以同工艺、同标距拉伸试验复核三项预测']
                if len(predictions)==len(outputs) and not skipped_any:
                    summary['conclusion']=last['note']
        store.remember(sid,'last_summary',{'run_id':rid,'mode':mode,'scenario':request['scenario'],'rounds':rounds,'conclusion':summary['conclusion']})
        store.message(sid,'assistant',summary['conclusion'],ref=f'run:{rid}')
        store.finish(rid,summary)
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
        allowed=isinstance(exc,RuntimeError) and detail.startswith(('Google 模式需要','检索失败 ['))
        message=detail[:1000] if allowed else f'运行失败（{type(exc).__name__}），请检查服务日志、模型配置或 Skill 输入输出'
        if active_stage:
            if isinstance(exc,TimeoutError):
                message=f'第 {round_no} 轮「{title}」{phase}超时'
                if phase=='Skill 调用':
                    message+=f'（等待上限 {SKILL_TIMEOUT:g} 秒）'
            emit('stage',status='failed',**active_stage)
        store.finish(rid,error=message)
        emit('error',message=message)
