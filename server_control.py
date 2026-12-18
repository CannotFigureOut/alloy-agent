import subprocess,sys,time,urllib.request
from pathlib import Path

R=Path(__file__).resolve().parent
D=R/'logs'
L=D/'server.log'
P=D/'server.pid'
H='127.0.0.1'
PORT=8000
URL=f'http://{H}:{PORT}/'

def ready():
	try:
		with urllib.request.urlopen(URL,timeout=1) as r:return r.status==200
	except Exception:return False

def tail():
	if not L.exists():return
	try:lines=L.read_text(encoding='utf-8',errors='replace').splitlines()
	except OSError:return
	if lines:print('--- server.log tail ---\n'+'\n'.join(lines[-20:]))

def start():
	if ready():
		print(f'Server is already running at {URL}');return 0
	python=R/'.venv'/'Scripts'/'python.exe'
	if not python.exists():
		print(f'Python environment not found: {python}',file=sys.stderr);return 1
	D.mkdir(parents=True,exist_ok=True)
	log=L.open('a',encoding='utf-8')
	flags=subprocess.DETACHED_PROCESS+subprocess.CREATE_NEW_PROCESS_GROUP+subprocess.CREATE_NO_WINDOW
	p=subprocess.Popen([str(python),'-m','uvicorn','app.main:app','--host',H,'--port',str(PORT)],cwd=str(R),stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,creationflags=flags,close_fds=True)
	P.write_text(str(p.pid),encoding='ascii');log.close()
	for _ in range(40):
		if ready():print(f'Server started: {URL} (PID {p.pid})');return 0
		if p.poll() is not None:break
		time.sleep(.25)
	print('Server failed to start. Check logs/server.log.',file=sys.stderr);tail();return 1

def stop():
	if not P.exists():
		if ready():print('Port 8000 is active, but logs/server.pid is missing.',file=sys.stderr);return 1
		print('Server is not running.');return 0
	try:pid=int(P.read_text(encoding='ascii').strip())
	except (OSError,ValueError):print('Invalid logs/server.pid.',file=sys.stderr);return 1
	r=subprocess.run(['taskkill','/PID',str(pid),'/T','/F'],capture_output=True,text=True,encoding='utf-8',errors='replace')
	P.unlink(missing_ok=True);time.sleep(.5)
	if ready():print(f'Could not stop the server on {URL}.',file=sys.stderr);return 1
	if r.returncode not in (0,128):print(r.stdout.strip() or r.stderr.strip(),file=sys.stderr)
	print(f'Server stopped (PID {pid}).');return 0

def main():
	cmd=sys.argv[1].lower() if sys.argv[1:] else 'start'
	if cmd=='start':return start()
	if cmd=='stop':return stop()
	if cmd=='restart':
		code=stop();return start() if code==0 else code
	print('Usage: server_control.py [start/stop/restart]',file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
