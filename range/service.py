"""Synthetic read-only API for authorization, logging and container labs."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json, datetime
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        role=self.headers.get('X-Lab-Role','anonymous')
        if self.path=='/health': status,body=200,{'status':'ok'}
        elif self.path=='/invoice/1':
            if role=='owner': status,body=200,{'id':1,'amount':120,'currency':'LAB'}
            elif role=='other': status,body=403,{'error':'forbidden'}
            else: status,body=401,{'error':'authentication required'}
        elif self.path=='/events': status,body=200,{'events':[{'user':'alice','event':'failure','host':'training-01'},{'user':'alice','event':'success','host':'training-01'}]}
        else: status,body=404,{'error':'not found'}
        raw=json.dumps(body).encode(); self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
        print(json.dumps({'time':datetime.datetime.now(datetime.timezone.utc).isoformat(),'path':self.path[:120],'status':status,'role':role[:40]}),flush=True)
    def log_message(self,*args): pass
if __name__=='__main__': ThreadingHTTPServer(('0.0.0.0',8080),Handler).serve_forever()
