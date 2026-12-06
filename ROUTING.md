# ROUTING — แผนที่คลังสำหรับคนและ AI

> อ่านไฟล์นี้ก่อนทำงานกับคลัง แล้วอ่าน [DECISIONS.md](DECISIONS.md) ก่อนเขียนอะไรใหม่
> อัปเดตล่าสุด 2026-12-03 · ไฟล์นี้อยู่นอกเว็บ (build ไม่คัดลอกไฟล์ราก ยกเว้น index, glossary, review)

## อ่านอะไรก่อน
1. `index.md` — รายชื่อ hub ด้านบน แล้วโน้ตทั้งหมด ใหม่สุดก่อน
2. `hubs/hub-<topic>.md` — เส้นเรื่องของแต่ละหัวข้อ (9 hub)
3. `notes/YYYY-MM-DD-<slug>.md` — โน้ตเรื่องเดียว เปิดเฉพาะที่ hub หรือ `library.py context` ชี้

อย่าอ่าน index.md ทั้งไฟล์เพื่อหาเรื่อง ให้ใช้
`python3 ~/.claude/skills/knowledge-distill/scripts/library.py context <คำ 2–4 คำ>`

## โฟลเดอร์
| ที่ | มีอะไร | แก้ได้ไหม |
|---|---|---|
| `notes/` | โน้ตหลัก ชื่อ `YYYY-MM-DD-slug.md` | เขียนใหม่ได้ · โน้ตเก่าแก้เมื่อเจ้าของสั่ง |
| `hubs/` | หน้าเชื่อมตามหัวข้อ | เพิ่มรายการผ่าน `library.py register` |
| `assets/` | infographic, replica, ภาพโพสต์ (`*-infographic.html`, `*-replica.html`, `*-post.png`) | เพิ่มได้ ผ่าน `wrap_standalone.py` หรือคัดลอก PNG |
| `examples/` | ข้อมูลตัวอย่าง โค้ด deliverable | เพิ่มได้ |
| `portal/` | หน้าเว็บสำหรับลูกค้า ทีม ผู้เรียน | แก้เมื่อสั่งเท่านั้น (เผยแพร่สาธารณะ) |
| `glossary.md` · `review.md` · `index.md` | ศัพท์ · ตารางทบทวน · ดัชนี | **ห้ามแก้มือ** ใช้ `library.py` |
| `content/` | output ตอน build | **ห้ามแก้** ถูกลบทุกครั้งที่ build |
| `private/` | ของอ้างอิงที่มีลิขสิทธิ์ผู้อื่น ไม่ขึ้นเว็บ | เพิ่มได้ ห้ามย้ายเข้า assets/ |
| `scripts/` | build เว็บ, ตรวจเนื้อหาสาธารณะ | แก้เมื่อสั่ง |

สิ่งที่ขึ้นเว็บ: `notes/ hubs/ assets/ examples/ portal/` + glossary + review + index (เป็น vault-index)
ดังนั้นอะไรที่อยู่ในโฟลเดอร์เหล่านี้ถือว่า **สาธารณะ** — ไม่ใส่ชื่อลูกค้าจริงหรือข้อมูลภายใน

## งานแบบไหน ใช้อะไร
| คำขอ | skill / เครื่องมือ | ผลลัพธ์ลงที่ |
|---|---|---|
| ถอดบทเรียน สรุป เล่าต่อ เชื่อมโน้ต | knowledge-distill | `notes/` + register |
| ทำ infographic / ทำเหมือนภาพต้นฉบับ | thai-infographic | artifact + `assets/` + ลิงก์ใต้หัวโน้ต |
| ภาพโพสต์ LinkedIn / Facebook | th8-post-image | `assets/*-post.png` |
| เครื่องมือนี้ยังใช้ได้ไหม | freshness-check | ตอบในแชต หรือส่วนตรวจในโน้ต |
| วิเคราะห์ธุรกิจ → capability → pilot → case | business-scan → capability-to-pilots → ai-pilot-case → agent-control-design | โฟลเดอร์งานลูกค้า (นอกคลังนี้) |
| value stream / BPMN | value-stream-analysis · bpmn-process-analysis | โฟลเดอร์งานลูกค้า |
| ตัวอย่าง capability L1/L2/L3 ตามอุตสาหกรรม | capability-to-pilots + ดัชนี [private/industry-capability-models-replica.html](private/industry-capability-models-replica.html) ([ออนไลน์](https://claude.ai/artifact/U86dmXTGkejq9FWREnyvsn)) | ร่างใหม่ ติดป้าย (ตัวอย่าง) · ไม่คัดลอกโมเดลที่ขาย |

## หลังงานเสร็จทุกครั้ง (จดกลับ)
1. `library.py register NOTE --index-line "[[slug]] — …" --hub hub-x --hub-text "…"`
   (`--hub-text` ไม่มี `[[slug]] — ` นำหน้า)
2. `library.py check-links` ต้อง 0 broken
3. ถ้ามีการตัดสินใจใหม่เรื่องวิธีทำงาน เพิ่มหนึ่งบรรทัดใน [DECISIONS.md](DECISIONS.md)

## ป้ายที่ใช้ทั้งคลัง
- **ตัวอย่างสมมติ / (ตัวอย่าง)** — ฉากหรือตัวเลขที่แต่งเพื่ออธิบาย
- **(อนุมาน)** — ตีความจากต้นฉบับ ไม่ได้เขียนไว้ตรง ๆ
- **(ความเห็น)** — มุมมองของเจ้าของคลัง
- ✅ ยืนยัน · ⚠️ ยังไม่ได้ตรวจ · ❌ ขัดกับแหล่ง — ใช้ในส่วนตรวจข้อเท็จจริง พร้อมลิงก์
