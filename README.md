# Cybersecurity Zero to Hero — v6.0 Complete Edition

หลักสูตรภาษาไทยแบบ local self-study รวม milestone v1–v6 ใน repository เดียว: 8 modules, 31 core lessons, 93 sequential steps, 31 lab result checks, 5 career tracks/15 tasks, 4 simulated incidents/12 stages, mock exams และ portfolio rubric 6 หมวด. เส้นทาง expert เป็นจุดเริ่มต้นสำหรับการฝึกขั้นสูง ไม่ใช่ใบรับรองความเชี่ยวชาญ.

## Quick start

ต้องมี Python 3.10+ และ browser รุ่นปัจจุบัน ไม่ต้องติดตั้ง npm, pip dependencies, database หรือ API key สำหรับ core app. Docker เป็น optional สำหรับ Cyber Range. เปิด terminal ในโฟลเดอร์ root แล้วรัน:

Windows: `py -3 start.py` หรือดับเบิลคลิก `start.bat`

Linux/macOS: `python3 start.py` หรือ `bash start.sh`

เปิด http://127.0.0.1:8765 และหยุดด้วย Ctrl+C. ใช้ URL นี้สม่ำเสมอเพื่อรักษา browser localStorage. โปรแกรมไม่เปิดให้เครื่องอื่นเข้าถึง; อย่าเปลี่ยน bind เป็น public. หาก port ถูกใช้งาน ให้ตรวจโปรแกรมที่ใช้อยู่ก่อนปิด.

## Features / version milestones

| Version | Included | Verification type |
|---|---|---|
| v1 | 31 lessons, 93 steps, quiz, sequential unlock, notes and progress | Multiple choice + self-recorded notes |
| v2 | Lab Terminal, 31 deterministic result checks | Real Python computation / fixture read; typed result exact match; four checks are concept checks |
| v3 | Docker training API, access matrix, logs, live local service check | HTTP 5 checks against fixed loopback port; container startup must be verified locally |
| v4 | SOC simulation, 4 tickets × 3 sequential stages | Synthetic logs, multiple choice, evidence notes |
| v5 | AppSec, SOC, DFIR, Cloud/DevSecOps, Architecture/GRC/Purple Team | 15 sequential track exercises; 3 per track |
| v6 | Comprehensive/track mock exam, history, capstone rubric, Markdown portfolio | 30/9 questions sampled from 93-question core bank; ≥80% exam; rubric self-assessment |

## Learning workflow

1. เปิดบทเรียนหลัก ศึกษา Step 1 และ Step 2 ตอบ quiz ให้ถูก.
2. Step 3 ทำ lab ตามคำสั่ง ฝึกกับ fixture และ terminal; พิมพ์ผลลัพธ์ตาม prompt แล้วกด Validate Lab; บันทึกหลักฐานอย่างน้อย 10 ตัวอักษรและตอบ quiz ให้ถูก. จึงปลดล็อกบทถัดไป. บทที่ผ่านแล้วใน v1 คงสถานะเดิมและสามารถกลับมาทำ auto-check เพิ่มได้.
3. Lab Terminal รองรับ `help`, `ls`, `cat <fixture>`, `auth`, `detect`, `hash`, `evidence`, `safequery`, `risk`, `flows`, `timeline`, `clear`. Backend อ่านไฟล์ที่กำหนดและรัน Python functions จริง ไม่ใช่ terminal shell ของ Windows/Linux. ไม่รับ shell command, arbitrary file path, remote targets หรือ network scan. ใช้ terminal ของ OS แยกสำหรับคำสั่ง Linux/PowerShell ที่ระบุในบทเรียน.
4. Docker Range เป็น lab แยกที่ฝึก authorization regression, HTTP, logging และ container hardening. ดูขั้นตอนด้านล่าง.
5. SOC Simulation เลือก ticket จาก 4 เหตุการณ์ (login, API authorization, visibility gap, recovery SLA). ผ่าน triage → investigation → response ทีละขั้น; บันทึกเหตุผลและหลักฐานอย่างน้อย 15 ตัวอักษร.
6. Career Tracks เลือกสายงานใดก็ได้; มี core prerequisites ที่แนะนำ แต่ไม่บังคับ. ทำงานทีละขั้นพร้อมผลที่ตรวจได้และหลักฐานอย่างน้อย 20 ตัวอักษร.
7. Mock Exam เลือก comprehensive 30 ข้อ หรือ track 9 ข้อ. สุ่มข้อและตัวเลือก ส่งเมื่อครบทุกข้อ; เฉลยหลังส่ง. ผ่านที่ 80% (24/30 หรือ 8/9); ประวัติย้อนหลังสูงสุด 100 ครั้ง. ข้อสอบที่ยังไม่ส่งไม่เก็บข้ามหน้า.
8. Capstone: ทำงานตาม rubric 6 หมวด บันทึกผลทีละหมวด. คะแนน 0–3 ต่อหมวด; เกณฑ์ประเมินตนเองรวม ≥14/18 และทุกหมวด ≥2 พร้อมหลักฐาน. Export Portfolio เป็น Markdown รวมโน้ต core, track, SOC, exam และ rubric. ให้ mentor ตรวจเพื่อยืนยันคุณภาพ.

## Progress / migration

Core progress ใช้ key เดิมของ v1; advanced progress ใช้ key ใหม่. บันทึกใน browser/profile/origin ไม่ sync GitHub และไม่ใช่ tamper-resistant. Export progress จะรวมทั้งสองส่วนใน JSON version 6. Import รองรับ v6 (แทนที่ core + advanced) และ v1 (แทนที่เฉพาะ core, เก็บ advanced เดิม). หากย้ายเครื่องหรือเปลี่ยน browser ให้ Export/Import. ห้าม commit progress หรือ portfolio ที่มีข้อมูลจริง. การผ่าน check ไม่รับรองว่ารันคำสั่ง OS จริงหรือว่าโน้ตมีคุณภาพ; rubric เป็น self-assessment. คำเฉลยอยู่ใน source เพื่อ self-study.

## Docker Cyber Range (optional)

ติดตั้ง Docker Desktop หรือ Docker Engine + Compose ก่อน: https://docs.docker.com/get-docker/ . ต้องใช้อินเทอร์เน็ตครั้งแรกเพื่อ pull base image. เปิด terminal ที่ project root:

```bash
docker compose -f range/compose.yaml up --build -d
docker compose -f range/compose.yaml ps
python range/check.py
```

เปิดหน้า Docker Range ใน web app และกดตรวจ service จริง. Expected: health 200, anonymous 401, owner 200, other 403, missing 404. ใช้ `curl` (Windows PowerShell ใช้ `curl.exe`) หรือ Postman ทดสอบเฉพาะ URL loopback ที่กำหนด; `X-Lab-Role` เป็นการจำลองบทบาท ไม่ใช่ authentication จริง. อ่าน `docker compose -f range/compose.yaml logs training-api` แล้วเปรียบเทียบ status/role; ข้อมูลทั้งหมดเป็นสมมติ. Container ใช้ non-root, read-only root filesystem, drop capabilities, internal network, loopback-only published port. ไม่ mount host และไม่ใช้ Docker socket. Docker ไม่ใช่ sandbox สมบูรณ์; สำหรับ lab ภายนอกแนะนำ VM แยก.

```bash
docker compose -f range/compose.yaml down
```

หาก port 8877 ถูกใช้หรือ Docker ไม่ทำงาน ให้ตรวจ compose logs และ service status. ไม่เปิด service สู่ LAN/Internet. Range นี้เป็น secure reference behavior; ไม่ใช่ exploit playground หรือ SIEM เต็มรูปแบบ.

## Roadmap

| Module | Lessons | Topics |
|---|---|---|
| 1 Foundations | CS01–03 | CIA, risk, OS, VM |
| 2 Networking & System | CS04–08 | TCP/IP, DNS/TLS, Linux, Windows, firewall |
| 3 Programming | CS09–12 | Python, Bash/PowerShell, crypto, IAM |
| 4 AppSec | CS13–16 | Assessment, access control, input handling, API |
| 5 Blue Team | CS17–20 | SOC, SIEM, detection, telemetry, threat intel |
| 6 DFIR | CS21–24 | IR, evidence, hunting, vulnerability priority |
| 7 Cloud/DevSecOps | CS25–27 | IAM, container, software supply chain |
| 8 Advanced | CS28–31 | Architecture, purple team, GRC, capstone |

## Tools & further practice

Core: Python, browser, text editor. Optional: Git, Linux VM/WSL, PowerShell, Wireshark, Docker. Career tools (ต้องติดตั้งและฝึกเพิ่ม, ไม่ได้ bundle): Burp Suite, Postman, Wazuh, Sigma, Zeek, Suricata, Kubernetes. แหล่งฝึกภายนอก: [PortSwigger Web Security Academy](https://portswigger.net/web-security), [OWASP Juice Shop](https://owasp.org/projects/juice-shop/), [NIST NICE](https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center), [MITRE ATT&CK](https://attack.mitre.org/), [Wireshark](https://www.wireshark.org/), [Wazuh](https://documentation.wazuh.com/), [Sigma](https://sigmahq.io/), [Kubernetes](https://kubernetes.io/docs/home/). ใช้เฉพาะ training labs หรือระบบที่ได้รับอนุญาตและแยกจาก production. แหล่งภายนอกอาจต้องใช้อินเทอร์เน็ตหรือ account และ progress ไม่ถูก sync เข้า app.

## Tests

```bash
python -m unittest discover -s tests
node tests/model.test.js
node --check advanced.js
node --check app.js
```

Optional browser test (ใช้ native HTTP range service แทน Docker เพื่อทดสอบ app flow, ต้องติดตั้ง Playwright):

```bash
python -m pip install playwright
python -m playwright install chromium
python tests/browser_smoke.py
```

Browser test ต้องรันจาก root; script เพิ่ม root ลง sys.path. ปิด server/range ที่ใช้ port 8765/8877 ก่อน. GitHub Actions รัน unit tests และตรวจ course data. Docker integration: รัน compose และ check.py ตามขั้นตอนด้านบน. ในสภาพแวดล้อมที่สร้าง ZIP: 7 Python unit tests และ Node model tests ผ่าน; Chromium localhost ถูก policy ของระบบบล็อกจึงยังยืนยัน browser E2E ไม่ได้; Docker CLI ไม่พร้อมใช้งาน จึงยังไม่ได้ build/start container จริง.

## GitHub

สร้าง empty repository ชื่อ `cybersecurity-zero-to-hero` บนบัญชี GitHub แล้วเปิด terminal ใน project root:

```bash
git init -b main
git add .
git commit -m "Cybersecurity Zero to Hero v6.0"
git remote add origin https://github.com/YOUR_USERNAME/cybersecurity-zero-to-hero.git
git push -u origin main
```

หรือหากมี repo v1 อยู่แล้ว ให้นำไฟล์ v6 มาแทนใน working tree เดิม ตรวจ git diff และ commit/push; ไม่ต้อง git init ใหม่. ZIP นี้ยังไม่ได้สร้าง remote repository ให้โดยอัตโนมัติ.

เครื่องอื่น:

```bash
git clone https://github.com/YOUR_USERNAME/cybersecurity-zero-to-hero.git
cd cybersecurity-zero-to-hero
python start.py
```

## Layout

```text
index.html, style.css, app.js, model.js, advanced.js
start.py, start.bat, start.sh, lab_engine.py
data/course.json, data/build.py, data/advanced.json
labs/  # synthetic datasets, PCAP, Python exercises, CAPSTONE.md
range/ # Dockerfile, compose.yaml, service.py, check.py
tests/ # core, advanced and browser smoke checks
.github/workflows/test.yml
```

ทั้งหมดเป็น local education platform, ไม่ใช่ security product หรือ platform พร้อม production. ไม่รัน arbitrary code และไม่รับ target ภายนอก. ตรวจสอบข้อมูลจำลองและไม่ใส่ credentials จริงใน notes.
