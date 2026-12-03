"""Optional browser smoke test: pip install playwright; playwright install chromium.
Uses native training HTTP service in place of Docker, not a container integration test.
Run from project root: python -m tests.browser_smoke (or PYTHONPATH=. python tests/browser_smoke.py).
"""
from playwright.sync_api import sync_playwright
from threading import Thread
from http.server import ThreadingHTTPServer
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from start import Handler
from range.service import Handler as RH
import json,os

def main():
 with ThreadingHTTPServer(('127.0.0.1',8765),Handler) as server,ThreadingHTTPServer(('127.0.0.1',8877),RH) as rs:
  for s in (server,rs):Thread(target=s.serve_forever,daemon=True).start()
  with sync_playwright() as pw:
   kw={'headless':True};
   if os.environ.get('CHROMIUM_PATH'):kw['executable_path']=os.environ['CHROMIUM_PATH']
   browser=pw.chromium.launch(**kw);page=browser.new_page(accept_downloads=True);page.set_default_timeout(7000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   def click(name):page.get_by_role('button',name=name,exact=True).click()
   page.goto('http://127.0.0.1:8765');page.get_by_role('button',name='Lab Terminal',exact=True).wait_for();print('loaded',flush=True)
   click('Lab Terminal');click('Run');page.get_by_text('cat <fixture>',exact=False).wait_for();print('terminal pass',flush=True)
   click('Docker Range');click('ตรวจ service จริงบนเครื่อง');page.get_by_text('"passed": true',exact=False).wait_for();print('range API pass',flush=True)
   click('Career Tracks');page.get_by_role('button',name='เปิด Track').first.click();page.get_by_placeholder('ผลการทดลอง').fill('A3');page.get_by_placeholder('บันทึกหลักฐาน วิธีคิด และข้อเสนอ (อย่างน้อย 20 ตัวอักษร)').fill('synthetic evidence with detailed authorization analysis');click('ตรวจและบันทึก');page.get_by_text('2. Data exposure',exact=True).wait_for();print('track pass',flush=True)
   click('SOC Simulation');page.get_by_role('button',name='เปิด Incident Ticket').first.click();click('alice');page.get_by_placeholder('เหตุผลและหลักฐาน (อย่างน้อย 15 ตัวอักษร)').fill('synthetic evidence from authentication log');click('ตรวจ Stage');page.get_by_text('2. Investigation',exact=True).wait_for();print('soc pass',flush=True)
   click('บทเรียนหลัก')
   for name in ['C. Integrity','B. ขอบเขตและการอนุญาต']:
    click(name);click('ตรวจคำตอบ');click('Step ถัดไป →')
   click('C. ไม่อยู่');page.locator('#lab-note').fill('synthetic evidence for authorized scope');click('ตรวจคำตอบ');page.get_by_text('ต้องผ่าน Automatic Lab Check ก่อน').wait_for();page.get_by_placeholder('พิมพ์ผลลัพธ์ที่ได้').fill('127.0.0.1:8765');click('Validate Lab');click('ตรวจคำตอบ');click('Step ถัดไป →');print('core lab gate pass',flush=True)
   click('Mock Exam');click('Application Security / Ethical Assessment · 9 ข้อ')
   for i in range(9):
    page.locator('#advanced .option').first.click()
    if i<8:click('ถัดไป')
   click('ส่งข้อสอบ');page.get_by_role('heading',name='คะแนน',exact=False).wait_for();print('exam pass',flush=True)
   click('Capstone / Portfolio');page.get_by_placeholder('หลักฐาน/สรุปผลจากข้อมูลจำลองอย่างน้อย 30 ตัวอักษร').first.fill('synthetic capstone evidence for scope risk register');page.locator('#advanced select').first.select_option('3');page.get_by_role('button',name='บันทึก rubric').first.click();page.get_by_text('Self-assessment 3/18',exact=False).wait_for()
   with page.expect_download() as d:click('Export Portfolio (.md)')
   assert d.value.suggested_filename=='cybersecurity-portfolio.md';print('portfolio pass',flush=True)
   with page.expect_download() as d:click('Export progress')
   export=json.load(open(d.value.path(),encoding='utf-8'));assert export['version']==6 and export['advanced']['checks']['CS01']=='127.0.0.1:8765';assert export['advanced']['range']['passed'];page.reload();page.get_by_text('Auto-check 1/31',exact=False).wait_for();print('persist pass',flush=True)
   page.on('dialog',lambda d:d.accept());page.locator('#file').set_input_files({'name':'progress.json','mimeType':'application/json','buffer':json.dumps(export).encode()});page.get_by_text('Import progress สำเร็จ').wait_for();assert not errors,errors;print('import pass',flush=True);browser.close()
  for s in (server,rs):s.shutdown()
if __name__=='__main__':main()
