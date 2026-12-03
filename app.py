import argparse, datetime, json, os, pathlib, subprocess, sys, threading, secrets, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
ROOT=pathlib.Path(__file__).resolve().parent
COURSE=json.loads((ROOT/'course.json').read_text(encoding='utf-8')); INDEX={l['id']:i for i,l in enumerate(COURSE)}
DATA=ROOT/'progress'; FILE=DATA/'progress.json'; LOCK=threading.RLock(); TOKEN=secrets.token_urlsafe(32)
def fresh(): return {'version':1,'lessons':{l['id']:{'step':0,'attempts':[0,0],'lab_attempts':0,'completed_at':None} for l in COURSE}}
def load():
    if not FILE.exists(): return fresh()
    p=json.loads(FILE.read_text(encoding='utf-8'))
    if p.get('version')!=1: raise ValueError('Unsupported progress version')
    for k,v in fresh()['lessons'].items(): p['lessons'].setdefault(k,v)
    return p
def save(p):
    DATA.mkdir(exist_ok=True); tmp=FILE.with_suffix('.tmp'); tmp.write_text(json.dumps(p,ensure_ascii=False,indent=2),encoding='utf-8'); os.replace(tmp,FILE)
def unlocked(p,id): return all(p['lessons'][l['id']]['step']==4 for l in COURSE[:INDEX[id]])
def public_course(): return [{**l,'questions':[{k:q[k] for k in ('prompt','options')} for q in l['questions']]} for l in COURSE]
def advance(p,id,action,choice=None):
    if id not in INDEX or not unlocked(p,id): raise ValueError('Lesson locked or unknown')
    s=p['lessons'][id]; l=COURSE[INDEX[id]]; step=s['step']
    if action=='read' and step==0:
        s['step']=1; save(p); return {'ok':True}
    if action=='quiz' and step in (1,2):
        q=l['questions'][step-1]
        if type(choice) is not int or not 0<=choice<len(q['options']): raise ValueError('Invalid choice')
        s['attempts'][step-1]+=1; ok=choice==q['answer']
        if ok: s['step']+=1
        save(p); return {'ok':ok,'feedback':q['explanation'] if ok else 'ยังไม่ถูก ลองทบทวนเนื้อหาและตอบใหม่'}
    if action=='lab' and step==3:
        s['lab_attempts']+=1; save(p)
        env=dict(os.environ,PYTHONIOENCODING='utf-8',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
        try:
            res=subprocess.run([sys.executable,str(ROOT/'check.py'),id],cwd=ROOT,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=120)
            ok=res.returncode==0; output=(res.stdout+'\n'+res.stderr)[-12000:]
        except subprocess.TimeoutExpired: ok=False; output='Timeout 120 seconds: ตรวจ infinite loop หรือ runtime ของ lab'
        if ok: s['step']=4; s['completed_at']=datetime.datetime.now(datetime.timezone.utc).isoformat(); save(p)
        return {'ok':ok,'feedback':output}
    raise ValueError('Action not available at current step')
class Handler(BaseHTTPRequestHandler):
    def respond(self,code,body,ctype='application/json; charset=utf-8'):
        if isinstance(body,dict): body=json.dumps(body,ensure_ascii=False).encode()
        elif isinstance(body,str): body=body.encode()
        self.send_response(code); self.send_header('Content-Type',ctype); self.send_header('Content-Length',str(len(body))); self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'"); self.end_headers(); self.wfile.write(body)
    def valid_host(self): return self.headers.get('Host') in {f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'}
    def do_GET(self):
        if not self.valid_host(): return self.respond(403,{'error':'Local host only'})
        route=urlsplit(self.path).path
        try:
            if route=='/api/state':
                with LOCK: return self.respond(200,{'course':public_course(),'progress':load(),'token':TOKEN})
            if route.startswith('/api/solution/'):
                id=route.rsplit('/',1)[-1]
                with LOCK:
                    if id not in INDEX or load()['lessons'][id]['step']!=4: return self.respond(403,{'error':'Complete the lab first'})
                return self.respond(200,{'code':(ROOT/'labs'/id/'solution.py').read_text(encoding='utf-8')})
            assets={'/':('index.html','text/html'),'/style.css':('style.css','text/css'),'/app.js':('app.js','application/javascript')}
            if route in assets:
                name,typ=assets[route]; return self.respond(200,(ROOT/'web'/name).read_bytes(),typ+'; charset=utf-8')
            return self.respond(404,{'error':'Not found'})
        except Exception as e: return self.respond(500,{'error':str(e)})
    def do_POST(self):
        if not self.valid_host() or self.headers.get('X-Course-Token')!=TOKEN: return self.respond(403,{'error':'Forbidden'})
        if self.path!='/api/action': return self.respond(404,{'error':'Not found'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=4096: raise ValueError('Invalid request size')
            obj=json.loads(self.rfile.read(size))
            with LOCK:
                p=load(); result=advance(p,obj['id'],obj['action'],obj.get('choice')); result['progress']=p
            return self.respond(200,result)
        except (KeyError,ValueError,TypeError) as e: return self.respond(400,{'error':str(e)})
        except Exception as e: return self.respond(500,{'error':str(e)})
def main():
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8765); p.add_argument('--no-browser',action='store_true'); a=p.parse_args()
    with LOCK: save(load())
    with ThreadingHTTPServer(('127.0.0.1',a.port),Handler) as server:
        url=f'http://127.0.0.1:{server.server_port}'; print('ML Zero to Hero:',url,flush=True)
        if not a.no_browser: webbrowser.open(url)
        try: server.serve_forever()
        except KeyboardInterrupt: print('\nProgress saved.')
if __name__=='__main__': main()
