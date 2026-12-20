import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path

def stamp():
    return datetime.now(timezone.utc).isoformat()

class Store:
    """SQLite 会话、消息、运行轨迹和结构化记忆；每次操作独立连接。"""
    def __init__(self, path):
        self.path = str(path)
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            db.executescript("""
            PRAGMA journal_mode=WAL;
            CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY,title TEXT,created TEXT,title_locked INTEGER DEFAULT 0);
            CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY,session_id TEXT,role TEXT,content TEXT,created TEXT,ref TEXT,turn_id TEXT,superseded INTEGER DEFAULT 0);
            CREATE TABLE IF NOT EXISTS memories(session_id TEXT,key TEXT,value TEXT,updated TEXT,PRIMARY KEY(session_id,key));
            CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY,session_id TEXT,status TEXT,input TEXT,result TEXT,error TEXT,created TEXT,checkpoint TEXT,turn_id TEXT);

            CREATE TABLE IF NOT EXISTS plans(id TEXT PRIMARY KEY,session_id TEXT,payload TEXT,status TEXT,created TEXT,chosen TEXT,turn_id TEXT,supersedes TEXT,superseded INTEGER DEFAULT 0);
            CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY,run_id TEXT,payload TEXT);
            """)
            # 旧库升级：补齐后加的列。
            for table, column, decl in [
                ('sessions', 'title_locked', 'INTEGER DEFAULT 0'),
                ('messages', 'created', 'TEXT'),
                ('messages', 'ref', 'TEXT'),
                ('messages', 'turn_id', 'TEXT'),
                ('messages', 'superseded', 'INTEGER DEFAULT 0'),
                ('plans', 'created', 'TEXT'),
                ('plans', 'chosen', 'TEXT'),
                ('plans', 'turn_id', 'TEXT'),
                ('plans', 'supersedes', 'TEXT'),
                ('plans', 'superseded', 'INTEGER DEFAULT 0'),
                ('runs', 'checkpoint', 'TEXT'),
                ('runs', 'turn_id', 'TEXT'),
            ]:
                if not any(r['name'] == column for r in db.execute(f'PRAGMA table_info({table})')):
                    db.execute(f'ALTER TABLE {table} ADD COLUMN {column} {decl}')
            db.execute("UPDATE messages SET created=(SELECT created FROM sessions WHERE sessions.id=messages.session_id) WHERE created IS NULL")
            db.execute("UPDATE plans SET created=(SELECT created FROM sessions WHERE sessions.id=plans.session_id) WHERE created IS NULL")
            # 上次进程异常终止时不会把遗留任务显示为持续运行。
            db.execute("UPDATE runs SET status='failed', error='服务重启，运行已中断，请重新提交' WHERE status='running'")
            # 进程内后台续跑任务随重启丢失，挂起任务的背景状态标记为已中断。
            for row in db.execute("SELECT id,checkpoint,result FROM runs WHERE status='suspended' AND checkpoint IS NOT NULL").fetchall():
                try:
                    checkpoint = json.loads(row['checkpoint'])
                    result = json.loads(row['result']) if row['result'] else None
                except (TypeError, ValueError):
                    continue
                bg = checkpoint.get('background') if isinstance(checkpoint, dict) else None
                if not isinstance(bg, dict) or bg.get('status') not in ('running', 'ready'):
                    continue
                bg['status'] = 'interrupted'
                checkpoint['background'] = bg
                if isinstance(result, dict) and isinstance(result.get('suspended'), dict):
                    result['suspended']['background'] = {**(result['suspended'].get('background') or {}), 'status': 'interrupted'}
                db.execute("UPDATE runs SET checkpoint=?,result=? WHERE id=? AND status='suspended'",
                           (json.dumps(checkpoint, ensure_ascii=False), json.dumps(result, ensure_ascii=False) if result is not None else None, row['id']))
    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        return db
    def session(self, title):
        sid = uuid.uuid4().hex
        with self.connect() as db:
            db.execute('INSERT INTO sessions(id,title,created) VALUES(?,?,?)',(sid,title,stamp()))
        return sid
    def sessions(self):
        with self.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM sessions ORDER BY created DESC')]
    def exists(self, sid):
        with self.connect() as db:
            return db.execute('SELECT 1 FROM sessions WHERE id=?',(sid,)).fetchone() is not None
    def title(self, sid):
        with self.connect() as db:
            row = db.execute('SELECT title FROM sessions WHERE id=?',(sid,)).fetchone()
            return row['title'] if row else None
    def rename_session(self, sid, title, lock=True):
        with self.connect() as db:
            return db.execute('UPDATE sessions SET title=?,title_locked=? WHERE id=?',(title,1 if lock else 0,sid)).rowcount == 1
    def title_locked(self, sid):
        with self.connect() as db:
            row = db.execute('SELECT title_locked FROM sessions WHERE id=?',(sid,)).fetchone()
            return bool(row['title_locked']) if row else False
    def delete_session(self, sid):
        with self.connect() as db:
            db.execute('DELETE FROM events WHERE run_id IN (SELECT id FROM runs WHERE session_id=?)',(sid,))
            for table in ('messages','memories','runs','plans'):
                db.execute(f'DELETE FROM {table} WHERE session_id=?',(sid,))
            return db.execute('DELETE FROM sessions WHERE id=?',(sid,)).rowcount == 1
    def turn_messages(self, turn_id):
        with self.connect() as db:
            return [dict(r) for r in db.execute("SELECT id,role,content,ref FROM messages WHERE turn_id=? ORDER BY id",(turn_id,))]
    def message(self,sid,role,content,ref=None,turn_id=None,superseded=0):
        with self.connect() as db:
            cur=db.execute('INSERT INTO messages(session_id,role,content,created,ref,turn_id,superseded) VALUES(?,?,?,?,?,?,?)',(sid,role,content,stamp(),ref,turn_id,superseded))
            return cur.lastrowid
    def history(self,sid,limit=8,exclude_turn=None):
        query=("SELECT role,content FROM messages WHERE session_id=? AND role IN ('user','assistant') "
               "AND COALESCE(superseded,0)=0 AND (ref IS NULL OR ref='' OR ref LIKE 'plan:%') "
               "AND NOT EXISTS (SELECT 1 FROM plans p WHERE p.session_id=messages.session_id AND p.superseded=1 AND messages.ref='plan:'||p.id) ")
        params=[sid]
        if exclude_turn:
            query+="AND (turn_id IS NULL OR turn_id!=?) "
            params.append(exclude_turn)
        query+="ORDER BY id DESC LIMIT ?"
        params.append(limit)
        with self.connect() as db:
            rows=db.execute(query,params).fetchall()
            return [dict(r) for r in reversed(rows)]
    def messages(self, sid):
        with self.connect() as db:
            rows = db.execute('SELECT id,role,content,created,ref,turn_id,superseded FROM messages WHERE session_id=? ORDER BY id',(sid,)).fetchall()
            return [dict(r) for r in rows]
    def memory(self,sid):
        with self.connect() as db:
            return {r['key']:json.loads(r['value']) for r in db.execute('SELECT * FROM memories WHERE session_id=?',(sid,))}
    def remember(self,sid,key,value):
        with self.connect() as db:
            db.execute('INSERT OR REPLACE INTO memories VALUES(?,?,?,?)',(sid,key,json.dumps(value,ensure_ascii=False),stamp()))
    def clear_memory(self,sid):
        with self.connect() as db:
            db.execute('DELETE FROM memories WHERE session_id=?',(sid,))
            db.execute('DELETE FROM messages WHERE session_id=?',(sid,))
    def create_run(self,sid,request,confirmation=None):
        rid=uuid.uuid4().hex
        with self.connect() as db:
            if confirmation and not self._claim_plan(db,*confirmation):
                return None
            turn_id=None
            if request.get('plan_id'):
                row=db.execute('SELECT turn_id FROM plans WHERE id=?',(request['plan_id'],)).fetchone()
                turn_id=row['turn_id'] if row else None
            if not turn_id and request.get('retry_of'):
                row=db.execute('SELECT turn_id FROM runs WHERE id=?',(request['retry_of'],)).fetchone()
                turn_id=row['turn_id'] if row else None
            if not turn_id and request.get('turn_id'):
                turn_id=request['turn_id']
            db.execute('INSERT INTO runs(id,session_id,status,input,result,error,created,turn_id) VALUES(?,?,?,?,?,?,?,?)',(rid,sid,'running',json.dumps(request,ensure_ascii=False),None,None,stamp(),turn_id))
        return rid
    def event(self,rid,payload):
        with self.connect() as db:
            db.execute('INSERT INTO events(run_id,payload) VALUES(?,?)',(rid,json.dumps(payload,ensure_ascii=False)))
    def finish(self,rid,result=None,error=None,status=None,next_plan=None):
        status=status or ('failed' if error else 'completed')
        with self.connect() as db:
            db.execute('UPDATE runs SET status=?,result=?,error=?,checkpoint=NULL WHERE id=?',(status,json.dumps(result,ensure_ascii=False),error,rid))
            if next_plan:
                self._insert_plan(db,next_plan['request']['session_id'],next_plan['id'],
                                  {key:value for key,value in next_plan.items() if key!='id'})
    def suspend(self,rid,result,error,checkpoint):
        with self.connect() as db:
            return db.execute("UPDATE runs SET status='suspended',result=?,error=?,checkpoint=? WHERE id=? AND status='running'",(json.dumps(result,ensure_ascii=False),error,json.dumps(checkpoint,ensure_ascii=False),rid)).rowcount==1
    def checkpoint(self,rid):
        with self.connect() as db:
            row=db.execute('SELECT checkpoint FROM runs WHERE id=?',(rid,)).fetchone()
            return json.loads(row['checkpoint']) if row and row['checkpoint'] else None
    def claim_resume(self,rid):
        with self.connect() as db:
            return db.execute("UPDATE runs SET status='running',error=NULL WHERE id=? AND status='suspended'",(rid,)).rowcount==1
    def background_complete(self,rid,token,result=None,wait_ms=0):
        with self.connect() as db:
            row=db.execute("SELECT checkpoint,result FROM runs WHERE id=? AND status='suspended'",(rid,)).fetchone()
            if not row or not row['checkpoint']:return None
            checkpoint=json.loads(row['checkpoint'])
            bg=checkpoint.get('background')
            if not isinstance(bg,dict) or bg.get('token')!=token:return None
            finished=stamp()
            bg.update(status='ready',finished_at=finished,wait_ms=int(wait_ms or 0),result=result)
            checkpoint['background']=bg
            partial=json.loads(row['result']) if row['result'] else None
            if isinstance(partial,dict) and isinstance(partial.get('suspended'),dict):
                stage=partial['suspended']
                stage['background']={'status':'ready','started_at':bg.get('started_at'),'finished_at':finished,'wait_ms':bg.get('wait_ms')}
                title=stage.get('title') or stage.get('skill_id') or '步骤'
                round_no=stage.get('round')
                partial['conclusion']=f'第 {round_no} 轮「{title}」已在后台返回结果，正在自动继续剩余步骤。'
                partial['next_steps']=['稍候将自动继续剩余步骤','也可在卡片中跳过此步骤或停止任务']
            if db.execute("UPDATE runs SET checkpoint=?,result=? WHERE id=? AND status='suspended'",
                          (json.dumps(checkpoint,ensure_ascii=False),json.dumps(partial,ensure_ascii=False) if partial is not None else None,rid)).rowcount!=1:
                return None
            return checkpoint
    def fail_background(self,rid,token,message):
        with self.connect() as db:
            row=db.execute("SELECT checkpoint FROM runs WHERE id=? AND status='suspended'",(rid,)).fetchone()
            if not row or not row['checkpoint']:return False
            checkpoint=json.loads(row['checkpoint'])
            bg=checkpoint.get('background')
            if not isinstance(bg,dict) or bg.get('token')!=token:return False
            if db.execute("UPDATE runs SET status='failed',result=NULL,error=?,checkpoint=NULL WHERE id=? AND status='suspended'",(message,rid)).rowcount!=1:
                return False
            stage=checkpoint.get('suspended') or {}
            if stage:
                payload={'type':'stage','status':'failed',**{k:stage.get(k) for k in ('round','skill_id','title','index','total')}}
                db.execute('INSERT INTO events(run_id,payload) VALUES(?,?)',(rid,json.dumps(payload,ensure_ascii=False)))
            db.execute('INSERT INTO events(run_id,payload) VALUES(?,?)',(rid,json.dumps({'type':'error','message':message},ensure_ascii=False)))
            return True
    def session_background(self,sid):
        with self.connect() as db:
            rows=db.execute("SELECT result FROM runs WHERE session_id=? AND status='suspended' ORDER BY created DESC,rowid DESC",(sid,)).fetchall()
        for row in rows:
            if not row['result']:continue
            try:data=json.loads(row['result'])
            except ValueError:continue
            susp=data.get('suspended') if isinstance(data,dict) else None
            bg=susp.get('background') if isinstance(susp,dict) else None
            if isinstance(bg,dict) and bg.get('status'):return bg['status']
        return None
    def cancel_suspended(self,rid):
        with self.connect() as db:
            row=db.execute("SELECT checkpoint,result FROM runs WHERE id=? AND status='suspended'",(rid,)).fetchone()
            if not row:return None
            checkpoint=json.loads(row['checkpoint']) if row['checkpoint'] else None
            result=json.loads(row['result']) if row['result'] else None
            if isinstance(result,dict):
                result['conclusion']='已停止执行；此前完成的步骤结果已保留。'
                result['next_steps']=[]
                result.pop('suspended',None)
            if db.execute("UPDATE runs SET status='cancelled',error=?,result=?,checkpoint=NULL WHERE id=? AND status='suspended'",('已停止执行',json.dumps(result,ensure_ascii=False),rid)).rowcount!=1:
                return None
            stage=(checkpoint or {}).get('suspended')
            if stage:
                payload={'type':'stage','status':'cancelled',**{k:stage.get(k) for k in ('round','skill_id','title','index','total')}}
                db.execute('INSERT INTO events(run_id,payload) VALUES(?,?)',(rid,json.dumps(payload,ensure_ascii=False)))
            return checkpoint
    def run(self,rid):
        with self.connect() as db:
            r=db.execute('SELECT * FROM runs WHERE id=?',(rid,)).fetchone()
            if not r:return None
            data=dict(r)
            data.pop('checkpoint',None)
            for k in ['input','result']:
                data[k]=json.loads(data[k]) if data[k] else None
            data['events']=[{'event_id':e['id'],**json.loads(e['payload'])} for e in db.execute('SELECT id,payload FROM events WHERE run_id=? ORDER BY id',(rid,))]
            return data
    def runs(self,sid):
        with self.connect() as db:
            return [dict(r) for r in db.execute('SELECT id,status,created,error,turn_id FROM runs WHERE session_id=? ORDER BY created DESC,rowid DESC',(sid,))]
    def runs_detailed(self,sid):
        with self.connect() as db:
            rows=db.execute('SELECT id FROM runs WHERE session_id=? ORDER BY created,rowid',(sid,)).fetchall()
        return [self.run(r['id']) for r in rows]

    def save_plan(self,sid,payload,pid=None,turn_id=None,supersedes=None):
        pid,turn_id=self.create_plan(sid,payload,pid=pid,turn_id=turn_id,supersedes=supersedes)
        return pid
    def create_plan(self,sid,payload,pid=None,turn_id=None,supersedes=None):
        pid=pid or uuid.uuid4().hex
        with self.connect() as db:
            turn_id=self._insert_plan(db,sid,pid,payload,turn_id=turn_id,supersedes=supersedes)
        return pid,turn_id
    def _insert_plan(self,db,sid,pid,payload,turn_id=None,supersedes=None):
        turn_id=turn_id or uuid.uuid4().hex
        # 每个会话同一时间只保留一个待确认方案，旧方案原子失效。
        db.execute("UPDATE plans SET status='superseded',superseded=1 WHERE session_id=? AND status='pending' AND id!=?",(sid,pid))
        db.execute('INSERT INTO plans(id,session_id,payload,status,created,chosen,turn_id,supersedes,superseded) VALUES(?,?,?,?,?,?,?,?,0)',(pid,sid,json.dumps(payload,ensure_ascii=False),'pending',stamp(),None,turn_id,supersedes))
        return turn_id
    def supersede_turn(self,sid,turn_id):
        """重新生成或重新规划时整轮替换旧回复/方案；已确认执行的轮次不可替换。"""
        with self.connect() as db:
            row=db.execute("SELECT id FROM plans WHERE session_id=? AND turn_id=? AND status='confirmed' LIMIT 1",(sid,turn_id)).fetchone()
            if row:
                return None
            db.execute("UPDATE messages SET superseded=1 WHERE session_id=? AND turn_id=? AND role='assistant'",(sid,turn_id))
            db.execute("UPDATE plans SET superseded=1,status=CASE WHEN status='pending' THEN 'superseded' ELSE status END WHERE session_id=? AND turn_id=? AND status!='confirmed'",(sid,turn_id))
            return turn_id
    def turn_status(self,turn_id):
        """返回轮次中已确认执行的方案 id（若存在）。"""
        with self.connect() as db:
            row=db.execute("SELECT id FROM plans WHERE turn_id=? AND status='confirmed' LIMIT 1",(turn_id,)).fetchone()
            return row['id'] if row else None
    def commit_plan_turn(self,sid,payload,pid=None,user_message=None,turn_id=None,supersedes=None):
        """原子写入一轮的用户消息/助手回复/方案；放在规划成功后调用。"""
        pid=pid or uuid.uuid4().hex
        payload=dict(payload)
        with self.connect() as db:
            if supersedes:
                db.execute("UPDATE messages SET superseded=1 WHERE session_id=? AND turn_id=? AND role='assistant'",(sid,supersedes))
                db.execute("UPDATE plans SET superseded=1,status=CASE WHEN status='pending' THEN 'superseded' ELSE status END WHERE session_id=? AND turn_id=? AND status!='confirmed'",(sid,supersedes))
            turn_id=turn_id or uuid.uuid4().hex
            if user_message is not None:
                db.execute('INSERT INTO messages(session_id,role,content,created,ref,turn_id) VALUES(?,?,?,?,?,?)',(sid,'user',user_message,stamp(),None,turn_id))
            need_plan=payload.get('kind')=='workflow'
            if need_plan:
                db.execute("UPDATE plans SET status='superseded',superseded=1 WHERE session_id=? AND status='pending'",(sid,))
                db.execute('INSERT INTO plans(id,session_id,payload,status,created,chosen,turn_id,supersedes,superseded) VALUES(?,?,?,?,?,?,?,?,0)',(pid,sid,json.dumps(payload,ensure_ascii=False),'pending',stamp(),None,turn_id,supersedes))
            if payload.get('reply'):
                ref=f'plan:{pid}' if need_plan else None
                db.execute('INSERT INTO messages(session_id,role,content,created,ref,turn_id) VALUES(?,?,?,?,?,?)',(sid,'assistant',payload['reply'],stamp(),ref,turn_id))
        return pid,turn_id
    def plan(self,pid):
        with self.connect() as db:
            row=db.execute('SELECT * FROM plans WHERE id=?',(pid,)).fetchone()
            if not row:return None
            data=dict(row)
            data['payload']=json.loads(data['payload'])
            data['chosen']=json.loads(data['chosen']) if data['chosen'] else None
            return data
    def claim_plan(self,pid,chosen=None):
        with self.connect() as db:
            return self._claim_plan(db,pid,chosen)
    def _claim_plan(self,db,pid,chosen):
        value=json.dumps(chosen,ensure_ascii=False) if chosen is not None else None
        return db.execute("UPDATE plans SET status='confirmed',chosen=? WHERE id=? AND status='pending'",(value,pid)).rowcount==1
    def dismiss_plan(self,pid):
        with self.connect() as db:
            return db.execute("UPDATE plans SET status='dismissed' WHERE id=? AND status='pending'",(pid,)).rowcount==1

    def pending_plans(self,sid):
        with self.connect() as db:
            rows=db.execute("SELECT * FROM plans WHERE session_id=? AND status='pending' AND COALESCE(superseded,0)=0 ORDER BY created,rowid",(sid,)).fetchall()
            return [{'id':r['id'],'turn_id':r['turn_id'],**json.loads(r['payload'])} for r in rows]
    def plans(self,sid):
        with self.connect() as db:
            rows=db.execute("SELECT * FROM plans WHERE session_id=? AND COALESCE(superseded,0)=0 ORDER BY created,rowid",(sid,)).fetchall()
        result=[]
        for r in rows:
            chosen=json.loads(r['chosen']) if r['chosen'] else None
            result.append({'id':r['id'],'status':r['status'],'created':r['created'],'chosen':chosen,'turn_id':r['turn_id'],'supersedes':r['supersedes'],**json.loads(r['payload'])})
        return result
    def timeline(self,sid):
        items=[]
        for m in self.messages(sid):
            if m['ref'] or m['role'] not in ('user','assistant'):continue
            if m.get('superseded'):continue
            items.append({'type':'message','kind':'message','id':f"m{m['id']}",'turn_id':m.get('turn_id'),'created':m['created'] or '','order':m['id'],'role':m['role'],'content':m['content']})
        for index,p in enumerate(self.plans(sid)):
            items.append({**p,'type':'plan','kind':'plan','id':p['id'],'turn_id':p.get('turn_id'),'created':p['created'] or '','order':index})
        for index,run in enumerate(self.runs_detailed(sid)):
            if not run:continue
            items.append({**run,'type':'run','kind':'run','id':run['id'],'turn_id':run.get('turn_id'),'created':run['created'] or '','order':index})
        rank={'message':0,'plan':1,'run':2}
        items.sort(key=lambda i:(i['created'] or '',rank[i['type']],i['order'] or 0))
        # 旧数据没有 turn_id：从最近一条用户消息继承，保证一轮对话渲染在同一个容器里。
        current=None;n=0
        for item in items:
            if item['type']=='message' and item.get('role')=='user':
                if item.get('turn_id'):
                    current=item['turn_id']
                else:
                    n+=1;current=f'legacy-{n}';item['turn_id']=current
            elif not item.get('turn_id'):
                item['turn_id']=current or 'legacy-0'
        for index,item in enumerate(items):
            item['sequence']=index
        return items
