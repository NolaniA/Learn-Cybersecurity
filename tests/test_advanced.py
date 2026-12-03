import json, unittest, sys
from pathlib import Path
from http.server import ThreadingHTTPServer
from threading import Thread
from urllib.request import urlopen,Request
from urllib.error import HTTPError
import lab_engine
from range.service import Handler
ROOT=Path(__file__).resolve().parents[1]
class AdvancedTests(unittest.TestCase):
    def test_terminal(self):
        self.assertEqual(json.loads(lab_engine.run('risk'))['R2'],20)
        self.assertEqual(json.loads(lab_engine.run('detect')),['alice'])
        self.assertIn('workstation-01',lab_engine.run('cat auth.csv'))
        for command in ('cat ../README.md','cat /etc/passwd','whoami','auth; ls','cat work/secret'):
            with self.assertRaises(ValueError):lab_engine.run(command)
    def test_data(self):
        d=json.loads((ROOT/'data/advanced.json').read_text()); c=json.loads((ROOT/'data/course.json').read_text())
        self.assertEqual(set(d['checks']),{l['id'] for l in c['lessons']});self.assertEqual(len(d['tracks']),5);self.assertEqual(sum(len(t['tasks']) for t in d['tracks']),15);self.assertEqual(sum(len(s['stages']) for s in d['scenarios']),12)
        self.assertEqual(d['checks']['CS22']['expected'],lab_engine.run('evidence'))
        for s in d['scenarios']:
            for q in s['stages']:self.assertIn(q['answer'],range(len(q['options'])))
        for t in d['tracks']:
            for task in t['tasks']:lab_engine.run(task['command'])
        for q in d['checks'].values():lab_engine.run(q['command'])
    def test_range_service(self):
        with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server:
            t=Thread(target=server.serve_forever,daemon=True);t.start()
            try:
                base='http://127.0.0.1:'+str(server.server_port)
                for role,expected in [('anonymous',401),('owner',200),('other',403),('unexpected',401)]:
                    try:
                        with urlopen(Request(base+'/invoice/1',headers={'X-Lab-Role':role}),timeout=2) as r:actual=r.status
                    except HTTPError as e:actual=e.code
                    self.assertEqual(actual,expected)
            finally:server.shutdown();t.join()
