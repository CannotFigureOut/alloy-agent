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
            CREATE TABLE IF NOT EXISTS sessions(id TEXT PRIMARY KEY,title TEXT,created TEXT);
            CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY,session_id TEXT,role TEXT,content TEXT,created TEXT,ref TEXT);
            CREATE TABLE IF NOT EXISTS memories(session_id TEXT,key TEXT,value TEXT,updated TEXT,PRIMARY KEY(session_id,key));
            CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY,session_id TEXT,status TEXT,input TEXT,result TEXT,error TEXT,created TEXT,checkpoint TEXT);

            CREATE TABLE IF NOT EXISTS plans(id TEXT PRIMARY KEY,session_id TEXT,payload TEXT,status TEXT,created TEXT,chosen TEXT);
            CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY,run_id TEXT,payload TEXT);
            """)
            # 旧库升级：补齐后加的列。
            for table, column, decl in [
                ('messages', 'created', 'TEXT'),
                ('messages', 'ref', 'TEXT'),
                ('plans', 'created', 'TEXT'),
                ('plans', 'chosen', 'TEXT'),
                ('runs', 'checkpoint', 'TEXT'),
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
    def rename_session(self, sid, title):
        with self.connect() as db:
            return db.execute('UPDATE sessions SET title=? WHERE id=?',(title,sid)).rowcount == 1
    def delete_session(self, sid):
        with self.connect() as db:
            db.execute('DELETE FROM events WHERE run_id IN (SELECT id FROM runs WHERE session_id=?)',(sid,))
            for table in ('messages','memories','runs','plans'):
                db.execute(f'DELETE FROM {table} WHERE session_id=?',(sid,))
            return db.execute('DELETE FROM sessions WHERE id=?',(sid,)).rowcount == 1
    def message(self,sid,role,content,ref=None):
        with self.connect() as db:
            db.execute('INSERT INTO messages(session_id,role,content,created,ref) VALUES(?,?,?,?,?)',(sid,role,content,stamp(),ref))
    def history(self,sid,limit=8):
        with self.connect() as db:
            rows=db.execute('SELECT role,content FROM messages WHERE session_id=? ORDER BY id DESC LIMIT ?',(sid,limit)).fetchall()
            return [dict(r) for r in reversed(rows)]
    def messages(self, sid):
        with self.connect() as db:
            rows = db.execute('SELECT id,role,content,created,ref FROM messages WHERE session_id=? ORDER BY id',(sid,)).fetchall()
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
    def create_run(self,sid,request):
        rid=uuid.uuid4().hex
        with self.connect() as db:
            db.execute('INSERT INTO runs(id,session_id,status,input,result,error,created) VALUES(?,?,?,?,?,?,?)',(rid,sid,'running',json.dumps(request,ensure_ascii=False),None,None,stamp()))
        return rid
    def event(self,rid,payload):
        with self.connect() as db:
            db.execute('INSERT INTO events(run_id,payload) VALUES(?,?)',(rid,json.dumps(payload,ensure_ascii=False)))
    def finish(self,rid,result=None,error=None,status=None):
        status=status or ('failed' if error else 'completed')
        with self.connect() as db:
            db.execute('UPDATE runs SET status=?,result=?,error=?,checkpoint=NULL WHERE id=?',(status,json.dumps(result,ensure_ascii=False),error,rid))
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
            return [dict(r) for r in db.execute('SELECT id,status,created,error FROM runs WHERE session_id=? ORDER BY created DESC,rowid DESC',(sid,))]
    def runs_detailed(self,sid):
        with self.connect() as db:
            rows=db.execute('SELECT id FROM runs WHERE session_id=? ORDER BY created,rowid',(sid,)).fetchall()
        return [self.run(r['id']) for r in rows]

    def save_plan(self,sid,payload,pid=None):
        pid=pid or uuid.uuid4().hex
        with self.connect() as db:
            db.execute('INSERT INTO plans(id,session_id,payload,status,created,chosen) VALUES(?,?,?,?,?,?)',(pid,sid,json.dumps(payload,ensure_ascii=False),'pending',stamp(),None))
        return pid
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
            value=json.dumps(chosen,ensure_ascii=False) if chosen is not None else None
            return db.execute("UPDATE plans SET status='confirmed',chosen=? WHERE id=? AND status='pending'",(value,pid)).rowcount==1
    def dismiss_plan(self,pid):
        with self.connect() as db:
            return db.execute("UPDATE plans SET status='dismissed' WHERE id=? AND status='pending'",(pid,)).rowcount==1

    def pending_plans(self,sid):
        with self.connect() as db:
            rows=db.execute("SELECT * FROM plans WHERE session_id=? AND status='pending' ORDER BY created,rowid",(sid,)).fetchall()
            return [{'id':r['id'],**json.loads(r['payload'])} for r in rows]
    def plans(self,sid):
        with self.connect() as db:
            rows=db.execute("SELECT * FROM plans WHERE session_id=? ORDER BY created,rowid",(sid,)).fetchall()
        result=[]
        for r in rows:
            chosen=json.loads(r['chosen']) if r['chosen'] else None
            result.append({'id':r['id'],'status':r['status'],'created':r['created'],'chosen':chosen,**json.loads(r['payload'])})
        return result
    def timeline(self,sid):
        items=[]
        for m in self.messages(sid):
            if m['ref'] or m['role'] not in ('user','assistant'):continue
            items.append({'type':'message','created':m['created'] or '','order':m['id'],'role':m['role'],'content':m['content']})
        for index,p in enumerate(self.plans(sid)):
            items.append({'type':'plan','created':p['created'] or '','order':index,**p})
        for index,run in enumerate(self.runs_detailed(sid)):
            items.append({'type':'run','created':run['created'] or '','order':index,**run})
        rank={'message':0,'plan':1,'run':2}
        items.sort(key=lambda i:(i['created'] or '',rank[i['type']],i['order'] or 0))
        return items
