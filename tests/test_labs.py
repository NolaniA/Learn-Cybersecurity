import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'labs'))
import analyze
class Labs(unittest.TestCase):
    def test_auth(self): self.assertEqual(analyze.failures(analyze.rows('auth.csv')),{'alice':2,'bob':1})
    def test_detection(self):
        self.assertEqual(analyze.detect(analyze.rows('auth.csv')),['alice'])
        self.assertEqual(analyze.detect(analyze.rows('auth.csv'),3),[])
        self.assertEqual(analyze.detect(analyze.rows('auth.csv'),2,1),[])
    def test_query(self):
        self.assertEqual(analyze.safequery('Alice'),[('Alice',)])
        self.assertEqual(analyze.safequery('Unknown'),[])
    def test_hash(self): self.assertNotEqual(analyze.digest(b'hello'),analyze.digest(b'Hello'))
if __name__=='__main__':unittest.main()
