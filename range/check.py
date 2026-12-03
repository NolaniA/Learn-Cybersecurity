"""Check only the supplied loopback training service; no target arguments."""
from urllib.request import Request,urlopen,ProxyHandler,build_opener
from urllib.error import HTTPError
import json
opener=build_opener(ProxyHandler({}))
def status(path,role=None):
    req=Request('http://127.0.0.1:8877'+path,headers={'X-Lab-Role':role} if role else {})
    try:
        with opener.open(req,timeout=3) as r:return r.status
    except HTTPError as e:return e.code
def check():
    results={'health':status('/health'),'anonymous':status('/invoice/1'),'owner':status('/invoice/1','owner'),'other':status('/invoice/1','other'),'missing':status('/missing')}
    return {'results':results,'passed':results=={'health':200,'anonymous':401,'owner':200,'other':403,'missing':404}}
if __name__=='__main__':
    try:
        r=check(); print(json.dumps(r,indent=2));raise SystemExit(0 if r['passed'] else 1)
    except OSError as e: raise SystemExit('Range unavailable: '+str(e))
