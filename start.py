"""Loopback-only course server, with a read-only allowlisted lab API."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
import webbrowser, argparse, json
from lab_engine import run
ROOT=Path(__file__).resolve().parent
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def end_headers(self):
        self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Cache-Control','no-store'); super().end_headers()
    def list_directory(self,path): self.send_error(403); return None
    def do_GET(self):
        if self.headers.get('Host') not in ('127.0.0.1:8765','localhost:8765'):
            self.send_error(403); return
        url=urlsplit(self.path)
        if url.path=='/api/range':
            from range.check import check
            try: data=check(); status=200
            except OSError: data={'passed':False,'error':'Start Docker range on loopback port 8877 first'}; status=503
            raw=json.dumps(data).encode(); self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw); return
        if url.path=='/api/lab':
            try: data={'ok':True,'output':run(parse_qs(url.query).get('cmd',[''])[0])}; status=200
            except ValueError as e: data={'ok':False,'output':str(e)}; status=400
            raw=json.dumps(data,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw); return
        if url.path=='/': self.path='/index.html'
        # Serve only course assets and bundled fixtures, not work, hidden files or source metadata.
        parts=urlsplit(self.path).path.split('/')
        allowed={'/index.html','/style.css','/model.js','/app.js','/advanced.js','/data/course.json','/data/advanced.json'}
        from lab_engine import FIXTURES
        allowed.update('/labs/'+f for f in FIXTURES); allowed.update(['/labs/sample.pcap','/labs/analyze.py'])
        if urlsplit(self.path).path not in allowed: self.send_error(404); return
        super().do_GET()
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--no-browser',action='store_true');args=parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1',8765),Handler) as server:
        print('Course: http://127.0.0.1:8765 (Ctrl+C to stop)',flush=True)
        if not args.no_browser: webbrowser.open('http://127.0.0.1:8765')
        try: server.serve_forever()
        except KeyboardInterrupt: pass
if __name__=='__main__':main()
