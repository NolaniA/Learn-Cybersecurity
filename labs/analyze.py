"""Read-only exercises against synthetic data. No network access."""
import csv, hashlib, sqlite3, sys
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime, timedelta
ROOT=Path(__file__).resolve().parent

def rows(name):
    with (ROOT/name).open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f))

def failures(events): return dict(Counter(e['user'] for e in events if e['event_id']=='4625'))

def detect(events, threshold=2, minutes=5):
    windows=defaultdict(list); alerted=set()
    for e in sorted(events,key=lambda e:e['time']):
        if e['event_id']!='4625': continue
        t=datetime.fromisoformat(e['time'].replace('Z','+00:00')); u=e['user']
        windows[u]=[x for x in windows[u] if t-x<=timedelta(minutes=minutes)]+[t]
        if len(windows[u])>=threshold: alerted.add(u)
    return sorted(alerted)

def safequery(name):
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE people(name TEXT)')
        db.executemany('INSERT INTO people VALUES (?)',[('Alice',),('Bob',)])
        return db.execute('SELECT name FROM people WHERE name = ?', (name,)).fetchall()

def digest(data): return hashlib.sha256(data).hexdigest()

if __name__=='__main__':
    commands={'auth':lambda:failures(rows('auth.csv')), 'detect':lambda:detect(rows('auth.csv')), 'hash':lambda:{s:digest(s.encode()) for s in ['hello','Hello']}, 'safequery':lambda:safequery('Alice'), 'evidence':lambda:digest((ROOT/'incident.csv').read_bytes())}
    if len(sys.argv)!=2 or sys.argv[1] not in commands: raise SystemExit('Usage: python labs/analyze.py '+ '|'.join(commands))
    print(commands[sys.argv[1]]())
