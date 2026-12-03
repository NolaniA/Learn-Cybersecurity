"""Allowlisted, read-only local lab commands. Never executes user-supplied shell commands."""
import csv, json, hashlib, sys
from pathlib import Path
from labs.analyze import rows, failures, detect, safequery, digest
ROOT=Path(__file__).resolve().parent
LAB=ROOT/'labs'
FIXTURES=tuple(sorted(p.name for p in LAB.iterdir() if p.is_file() and p.suffix in {'.csv','.txt','.json','.yaml','.md'}))
def commands():
    return {
        'help':lambda:'help | ls | cat <fixture> | auth | detect | hash | evidence | safequery | risk | flows | timeline | clear (UI only)',
        'ls':lambda:'\n'.join(FIXTURES),
        'auth':lambda:failures(rows('auth.csv')),
        'detect':lambda:detect(rows('auth.csv')),
        'hash':lambda:{s:digest(s.encode()) for s in ('hello','Hello')},
        'evidence':lambda:digest((LAB/'incident.csv').read_bytes()),
        'safequery':lambda:safequery('Alice'),
        'risk':lambda:{r['id']:int(r['likelihood'])*int(r['impact']) for r in rows('risk.csv')},
        'flows':lambda:sorted(rows('network.csv'),key=lambda r:int(r['bytes']),reverse=True),
        'timeline':lambda:sorted(rows('incident.csv'),key=lambda r:r['time']),
    }
def run(command):
    if not isinstance(command,str) or len(command)>160: raise ValueError('Invalid command')
    command=command.strip()
    if command.startswith('cat '):
        name=command[4:]
        if name not in FIXTURES: raise ValueError('Fixture not allowlisted; use ls')
        return (LAB/name).read_text(encoding='utf-8')
    table=commands()
    if command not in table: raise ValueError('Unknown command; use help. No host shell access.')
    result=table[command]()
    return result if isinstance(result,str) else json.dumps(result,ensure_ascii=False,indent=2)
if __name__=='__main__':
    try: print(run(' '.join(sys.argv[1:]) or 'help'))
    except ValueError as e: raise SystemExit(str(e))
