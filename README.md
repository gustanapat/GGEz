# ห้องเรียนความมั่นคงไซเบอร์ (บทที่ 5–8)

เว็บสื่อการสอนแบบ static: สไลด์ + เสียงบรรยายภาษาไทย + แบบทดสอบท้ายบท + ข้อสอบจำลองบทละ 40 ข้อ

- `index.html` — หน้าบทเรียน (`/#c5` `/#c6` `/#c7` `/#c8`)
- `exam/` — ข้อสอบจำลอง เลือกบทได้ (`/exam/#c7`) คลังข้อสอบอยู่ใน `exam/bank-c*.js`
- `img/`, `audio/` — รูปสไลด์และไฟล์เสียง
- `_source/` — สคริปต์และบทบรรยาย (ไม่ถูก deploy ตาม `.vercelignore`)

## Deploy บน Vercel
ไม่มีขั้นตอน build: push ขึ้น GitHub แล้ว Import ใน Vercel โดยตั้ง Framework Preset = **Other**, Build Command ว่าง, Output Directory = `.` (ราก)

## แก้คำบรรยายแล้วสร้างใหม่
แก้ `_source/lesson/c*.json` → รัน `python _source/assemble.py` เพื่อสร้าง `index.html` ใหม่
ถ้าต้องการสร้างเสียงใหม่ ลบไฟล์ mp3 ที่ต้องการใน `audio/` แล้วรัน `python _source/build.py _source .` (ต้องตั้ง `ELEVENLABS_API_KEY`)
