---
title: Hub — ทำงานกับ AI agent ให้ไว้ใจได้
type: hub
updated: 2026-12-04
tags: [#hub, #agentic-AI, #AI-coding, #AI-governance, #observability]
---

# Hub — ทำงานกับ AI agent ให้ไว้ใจได้

**Infographic:** [ai-agent-engineering-infographic.html](../assets/ai-agent-engineering-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**หัวข้อนี้คืออะไร:** รวมคลิปชุดเดียวกันของ IBM Technology 4 ตอน (พ.ย. 2026) มาเป็นเรื่องเดียว คือจะให้ AI agent ทำงานแทนเราได้อย่างไร โดยยังตรวจได้และยังไว้ใจได้ ตั้งแต่สั่งงาน ลงมือทำ ปล่อยให้ทำเอง จนถึงตอนระบบมีปัญหาจริง

**ประโยคปิดของทั้งหัวข้อ:** ยิ่งให้ AI ทำเองมากขึ้น เกณฑ์ บริบท และหลักฐานยิ่งต้องชัดขึ้น และคนต้องยังอยู่ที่จุดเริ่มกับจุดตัดสินเสมอ

**คำช่วยจำ:** "สั่งอะไร · ทำแบบไหน · ปล่อยแค่ไหน · รู้อะไร"

**ตัวอย่างที่ใช้ตลอดเรื่อง (สมมติ):** ทีม IT ของธนาคารทำ feature "ขอ statement ย้อนหลังผ่านแอป" ตั้งแต่เขียน spec จนถึงวันที่ระบบช้าใน production

---

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** การใช้ AI agent ให้ได้ผลจริงไม่ได้ขึ้นกับว่าโมเดลเก่งแค่ไหน แต่ขึ้นกับคำตอบของ 4 คำถาม:
1. สั่งงานชัดไหม (spec)
2. ทำงานแบบมีโครงไหม (agentic ไม่ใช่ vibe สำหรับงานจริง)
3. ปล่อยให้ทำเองแค่ไหน (loop 4 ระดับ)
4. agent รู้อะไรบ้าง (RAG และ observability)

ทั้ง 4 คำถามมีคำตอบร่วมกันข้อเดียว คือคนอยู่ที่ต้นทางและปลายทาง

**ภาพเปรียบ:** เหมือนจ้างผู้รับเหมาสร้างบ้าน
- **spec:** แบบบ้านที่แก้ได้ระหว่างทาง
- **agentic:** การสร้างตามแบบ มีการตรวจรับทีละงวด ไม่ใช่วาดเล่นบนกระดาษทิชชู
- **loop:** ระดับที่เราไว้ใจผู้รับเหมา มีตั้งแต่ยืนคุมทุกวัน จนถึงให้หัวหน้าช่างตรวจแทนและเราดูแค่เรื่องผิดปกติ
- **RAG + observability:** พิมพ์เขียวบ้าน คู่กับกล้องและมิเตอร์ที่บอกว่าตอนนี้ไฟฟ้าและน้ำเป็นอย่างไร

**จำ 4 ข้อ**
| # | คำถาม | คำตอบสั้น | โน้ต |
|---|---|---|---|
| 1 | **สั่งอะไร** | spec สั้น วนรอบเร็ว อยู่ใน repo ข้างโค้ด ถ้าแช่แข็งไว้ก็คือ waterfall | [[2026-11-24-spec-driven-development-vs-waterfall]] |
| 2 | **ทำแบบไหน** | vibe (prompt → generate → iterate) ใช้กับงานร่าง ส่วน agentic (understand → plan → execute → test → validate) ใช้กับงานจริง | [[2026-11-24-vibe-coding-vs-agentic-coding]] |
| 3 | **ปล่อยแค่ไหน** | interactive → delegated → scheduled → event-driven ขยับได้เมื่อมีเงื่อนไขหยุด ตัวตรวจที่แยกจากคนทำ และทางส่งเรื่องให้คน | [[2026-11-24-four-agentic-loops]] |
| 4 | **รู้อะไร** | RAG บอก "ควรเป็นอย่างไร" observability บอก "เป็นอย่างไรตอนนี้" คำตอบจัดเป็น หลักฐาน · ผลกระทบ · ขั้นต่อไป | [[2026-11-24-ai-agents-rag-plus-observability]] |

**ภาพรวมเป็นขั้นตอน:** เขียน spec → agent ทำงานแบบ agentic → ใช้ spec เป็นเงื่อนไขหยุด แล้วค่อยปล่อยให้ทำเองมากขึ้น → ใน production ให้ agent ดูทั้งเอกสารและสัญญาณสด → คนตัดสินตลอดทาง

**Think on Your Feet (90 วินาที)**
> ทุกคนอยากให้ AI agent ทำงานแทนได้มากขึ้น ผมคิดว่าคำถามที่ควรถามไม่ใช่ว่าโมเดลไหนเก่ง แต่คือเราตอบคำถามสี่ข้อนี้ได้หรือยัง **ข้อแรก สั่งอะไร:** ถ้าไม่เขียน spec agent จะเดา และทุกจุดที่กำกวมกลายเป็นรอบ prompt ที่ต้องจ่าย แต่ spec ต้องสั้นและแก้ได้ ไม่ใช่เอกสาร waterfall **ข้อสอง ทำแบบไหน:** งานร่างใช้ vibe coding ได้ แต่งานที่จะขึ้นระบบจริงต้องให้ agent อ่านของเดิม วางแผน รันเทสต์ และให้คนยืนยันผล **ข้อสาม ปล่อยแค่ไหน:** มีสี่ระดับ ตั้งแต่คนสั่งและตรวจทุกรอบ จนถึงเหตุการณ์สั่งเริ่มและให้ reviewer agent ตรวจ ขยับขึ้นได้เมื่อเขียนได้ว่า "เสร็จ" คืออะไร **ข้อสี่ รู้อะไร:** ถ้าระบบมีปัญหา agent ต้องรู้ทั้งคู่มือและสัญญาณสด ไม่อย่างนั้นก็ได้แค่คำตอบกว้าง ๆ ทั้งสี่ข้อมีจุดร่วมเดียว คือคนอยู่ที่ต้นทางกับปลายทาง ยิ่งให้ AI ทำเองมาก เกณฑ์และหลักฐานยิ่งต้องชัด

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เลือกงาน AI ที่ทีมใช้อยู่หนึ่งงาน แล้วตอบ 4 คำถามลงตารางเดียว คือ spec อยู่ที่ไหน ใช้ vibe หรือ agentic อยู่ loop ระดับไหน และ agent เห็นข้อมูลอะไรบ้าง ช่องที่ตอบไม่ได้คือสิ่งที่ต้องทำก่อน

**⚠️ ข้อควรระวัง**
- ทั้ง 4 คลิปเป็นกรอบแนวคิดของ IBM ไม่มีตัวเลขวัดผล ทีมต้องวัด baseline เอง เช่นจำนวนรอบ prompt ต่อ feature หรือเวลาจากเกิดเหตุถึงรู้จุดเริ่มสอบสวน
- 3 ใน 4 คลิปยกตัวอย่างงานเขียนโค้ด ถ้าจะใช้กับงานธุรกิจ เช่นบัญชีหรือบริการลูกค้า ต้องแปลงเกณฑ์เอง และงานที่ย้อนไม่ได้ (เงิน ข้อมูลลูกค้า) ต้องให้คนอนุมัติเสมอ **(ความเห็น)**

---

## ศึกษาให้เข้าใจ

### 4 เรื่องต่อกันอย่างไร
```
   [1 สั่งอะไร]          [2 ทำแบบไหน]                 [3 ปล่อยแค่ไหน]                 [4 รู้อะไร]
   spec สั้น ──────▶  understand → plan → execute ──▶  spec = เงื่อนไขหยุด ─────▶  RAG (ควรเป็น)
   อยู่ข้างโค้ด         → test → validate                  → delegated / scheduled      + observability (เป็นอยู่)
        ▲                       │                          / event-driven                       │
        └──── เจอ edge case ────┴──── reviewer หรือคนเจอสิ่งผิด ◀──── หลักฐาน · ผลกระทบ · ขั้นต่อไป ◀┘
```
- **spec → validate:** spec คือเกณฑ์ที่ใช้ตรวจในขั้น validate ของ agentic coding
- **spec → เงื่อนไขหยุด:** ประโยคใน spec ที่ตรวจได้ด้วยเครื่อง คือสิ่งที่ทำให้ขยับจาก interactive เป็น delegated ได้
- **observe ใน loop = observability:** ทุก agent loop มีขั้น observe ใน production การ observe ที่ดีต้องใช้ทั้งสัญญาณสดและเอกสาร
- **ปิดวง:** สิ่งที่เจอจาก trace หรือจาก reviewer กลับไปแก้ spec ไม่ใช่แก้แค่ใน prompt

### หลักร่วม 5 ข้อ (สกัดจากทั้ง 4 คลิป)
| หลัก | เห็นในคลิปไหน |
|---|---|
| 1. **คนอยู่ที่ต้นและปลาย** | vibe/agentic: คนอยู่ที่ understand กับ validate · loops: คนตั้งเป้าและเห็นข้อยกเว้น · RAG+obs: คนตรวจหลักฐานและตัดสิน · spec: คนเป็นเจ้าของ spec |
| 2. **นิยามคำว่าเสร็จให้ชัด** | spec: "รู้ได้อย่างไรว่าใช้ได้" · loops: เงื่อนไขหยุด · agentic: test และ validate |
| 3. **บริบทกระชับ ไม่ใช่บริบทเยอะ** | agentic: ความสนใจของโมเดลมีจำกัด และ subagent ช่วยสรุป · spec: ให้บริบทที่ agent จะต้องเดา · RAG+obs: เลือกสัญญาณที่เกี่ยว ไม่เทข้อมูล |
| 4. **คนทำกับคนตรวจแยกกัน** | loops: reviewer agent ใช้บริบทใหม่หรือโมเดลอื่น · agentic: subagent มีสิทธิ์เฉพาะงาน |
| 5. **อำนาจมาก การคุมต้องมาก** | agentic: testing · governance · observability · rollback · guardrails · loops: event-driven ต้องมีทางส่งเรื่องให้คน |

### บันไดความพร้อม (สังเคราะห์ **(ความเห็น)**)
| ขั้น | ลักษณะ | ต้องมีก่อนขึ้นขั้นถัดไป |
|---|---|---|
| 0 ทดลอง | vibe coding, prompt เล่น, prototype | ตัดสินใจว่างานไหนจะเอาไปใช้จริง |
| 1 ทำงานจริงแบบมีโครง | agentic coding แบบ interactive มี spec สั้นใน repo | spec มีบรรทัดที่เครื่องตรวจได้ และเทสต์รองรับ |
| 2 มอบงาน | delegated loop ที่ใช้ spec เป็นเงื่อนไขหยุด คนดูผลตอนจบ | subagent แยกสิทธิ์, log, rollback |
| 3 อัตโนมัติตามเวลาหรือเหตุการณ์ | scheduled หรือ event-driven มี reviewer agent | ทะเบียน loop และเจ้าของ, ทางส่งเรื่องให้คน, observability ข้ามระบบ |
| 4 ช่วยงานปฏิบัติการ | agent ใช้ RAG + observability ตอบเป็นหลักฐาน ผลกระทบ และขั้นต่อไป | Recommend-Only สำหรับการกระทำที่ย้อนไม่ได้, ปิดบังข้อมูลส่วนบุคคลใน log |

### ตามตัวอย่างเดียวผ่านทั้ง 4 เรื่อง (สมมติ)
ทีม IT ธนาคาร ทำ feature "ขอ statement ย้อนหลังผ่านแอป"
1. **สั่งอะไร:** เขียน `specs/statement.md` 4 บรรทัด
   - ย้อนหลังได้ไม่เกิน 12 เดือน
   - ส่ง PDF ทางอีเมลที่ลงทะเบียน
   - ใส่รหัสผ่าน PDF
   - ไม่มีเลขบัญชีเต็มใน log
   - ระหว่างทางพบว่าลูกค้าที่เพิ่งเปลี่ยนอีเมลยังขอได้ จึงเติมบรรทัดว่าระงับการส่ง 24 ชั่วโมงหลังเปลี่ยนอีเมล
2. **ทำแบบไหน:**
   - demo หน้าจอให้ผู้บริหารดูทำแบบ vibe ได้
   - ตัวจริงทำแบบ agentic: agent อ่านโค้ดเดิม วางแผนให้ tech lead อนุมัติ เขียนโค้ดพร้อมเทสต์ตาม spec แล้วเปิด PR ให้คนรีวิว
   - มี subagent สำรวจ schema ที่อ่านได้อย่างเดียว
3. **ปล่อยแค่ไหน:**
   - ตอนพัฒนาใช้ interactive
   - พออัปเกรด library ประจำ ใช้ delegated ที่หยุดเมื่อ build และเทสต์ของ spec ผ่าน
   - ทุก PR ใหม่ใช้ event-driven: reviewer agent ตรวจกับ spec และส่ง PR ที่ไม่แน่ใจให้ tech lead
4. **รู้อะไร:**
   - วันสิ้นเดือนการขอ statement ช้า agent ฝ่าย ops ใช้ RAG รู้เส้นทาง (แอป → API → คิว → ระบบสร้าง PDF → core banking) และ runbook
   - ใช้ observability เห็นว่าคิวสร้าง PDF โต และมีการแก้จำนวน worker เมื่อวาน
   - ตอบเป็นหลักฐาน ผลกระทบ (บริการอื่นที่ใช้คิวเดียวกัน) และขั้นต่อไป
   - หัวหน้าเวรตัดสินว่าจะย้อน config หรือไม่
5. **ปิดวง:** ทีมเติม spec ว่าต้องรองรับปริมาณคำขอช่วงสิ้นเดือนได้ตาม SLA ที่ตกลง

### ข้อผิดพลาดที่พบบ่อย
| ข้อผิดพลาด | อาการ | แก้ด้วย |
|---|---|---|
| ใช้ vibe กับงาน production | repo มีฟังก์ชันซ้ำ และไม่มีใครอธิบายโค้ดได้ | agentic + กติกา "คนเปิด PR ต้องอธิบายโค้ดได้" |
| spec ยาวและแช่แข็ง | spec ค้างเก่า และ agent ทำตามของที่ผิดไปแล้ว | spec สั้น แก้ใน PR เดียวกับโค้ด |
| ขยับเป็น delegated โดยไม่มีเงื่อนไขหยุดที่ตรวจได้ | AI บอกว่าเสร็จเร็วเกิน | เขียนเงื่อนไขเป็นประโยคที่เครื่องตรวจได้ |
| reviewer agent ใช้โมเดลและบริบทเดียวกับคนทำ | ตรวจผ่านทุกอย่าง | แยกบริบท ใช้โมเดลอื่น และสุ่มตรวจโดยคน |
| scheduled loop ที่ไม่มีเจ้าของ | ต้นทุนวิ่งอยู่เงียบ ๆ | ทะเบียน loop และกำหนดเจ้าของ |
| agent ด้าน ops มีแค่ RAG | ได้คำตอบกว้าง ๆ ว่า "อาจเป็น network หรือ DB" | เพิ่ม trace, metrics, logs, topology และ change |
| สรุปว่าสัญญาณที่เกิดพร้อมกันคือสาเหตุ | ย้อน config ผิดตัว | แยกสิ่งที่รู้จากสิ่งที่เป็นไปได้ และให้คนตัดสิน |

### เช็กลิสต์ 8 ข้อก่อนให้ agent ทำงานจริง
1. งานนี้มี spec สั้นใน repo ไหม และทุกบรรทัดทดสอบได้ไหม
2. ใช้ vibe หรือ agentic อยู่ และเหมาะกับความเสี่ยงของงานไหม
3. ขั้นเข้าใจและขั้นยืนยันผลมีคนอยู่ไหม
4. loop อยู่ระดับไหน และมีเงื่อนไขหยุดที่เครื่องตรวจได้ไหม
5. ตัวตรวจแยกจากคนทำไหม (บริบทหรือโมเดล)
6. งานที่ย้อนไม่ได้ต้องให้คนอนุมัติไหม
7. agent เห็นทั้งเอกสารและสัญญาณสดไหม (สำหรับงาน ops)
8. ย้อนดูได้ไหมว่า agent ทำอะไรไปแล้ว และย้อนกลับได้ไหม

### ลำดับการอ่าน
1. [[2026-11-24-vibe-coding-vs-agentic-coding]] — เริ่มจากความต่างพื้นฐาน และ 5 การควบคุม
2. [[2026-11-24-spec-driven-development-vs-waterfall]] — สิ่งที่ต้องมีก่อนให้ agent ทำ
3. [[2026-11-24-four-agentic-loops]] — ปล่อยให้ทำเองได้แค่ไหน
4. [[2026-11-24-ai-agents-rag-plus-observability]] — ตอนระบบรันจริงและมีปัญหา

อ่านต่อ (ภาพใหญ่ระดับองค์กร)
- [[2026-11-24-fifteen-ai-layers-what-breaks]] — 15 ชั้นของระบบ AI ที่รองรับทั้งหมดนี้
- [[2026-11-24-ai-build-order-pilot-production-scale]] — สร้างชั้นไหนก่อน
- [[2026-11-23-zero-trust-ai-agents-reference]] — สิทธิ์และการอนุมัติของ agent
- [[2026-11-16-claude-code-data-engineer]] — ตัวอย่างใช้ coding agent ในทีม data

---

## เล่าต่อ

### เล่าให้ใครฟัง เริ่มตรงไหน
| คนฟัง | ประเด็นเปิด | เล่าอะไร | ข้าม | เวลา |
|---|---|---|---|---|
| ผู้บริหาร | "AI ทำเองได้แค่ไหน ขึ้นกับว่าเรานิยามคำว่าเสร็จได้ไหม" | 4 คำถาม + บันไดความพร้อม + งานที่ย้อนไม่ได้ต้องให้คนอนุมัติ | รายละเอียด loop และ OpenTelemetry | 5 นาที |
| ทีม dev | "spec คือเทสต์ระดับ feature" | spec → agentic → delegated + ข้อผิดพลาดที่พบบ่อย | observability | 15 นาที |
| ทีม ops / SRE | "อ่าน runbook ครบก็ยังไม่รู้ว่าระบบเป็นอะไรตอนนี้" | RAG + observability + event-driven loop + หลักฐาน ผลกระทบ ขั้นต่อไป | vibe vs agentic | 15 นาที |
| ฝ่ายความเสี่ยง / audit | "ใครตรวจงานของ AI" | หลักร่วมข้อ 1, 4, 5 + เช็กลิสต์ 8 ข้อ | ตัวอย่างโค้ด | 10 นาที |
| คนในบ้าน | "จ้างช่างสร้างบ้าน" | ภาพเปรียบแบบบ้าน การตรวจรับ หัวหน้าช่าง และมิเตอร์ | ศัพท์ทั้งหมด | 2 นาที |

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **"สรุปแล้วต้องเริ่มจากเรื่องไหน?"** เริ่มจาก spec เพราะ spec ใช้เป็นทั้งคำสั่ง เทสต์ และเงื่อนไขหยุด ถ้าไม่มี spec อีกสามเรื่องจะไม่มีเกณฑ์
2. **"ใช้กับงานธุรกิจที่ไม่ใช่โค้ดได้ไหม?"** ได้ แต่คลิปไม่ได้ยกตัวอย่าง ต้องแปลงเอง เช่น spec ของงานจับคู่ใบแจ้งหนี้ กับเงื่อนไขหยุด "ทุกใบจับคู่ได้หรือถูกทำเครื่องหมาย" **(ความเห็น)**
3. **"AI จะมาแทนคนตรวจไหม?"** ทั้ง 4 คลิปให้คนอยู่ที่ต้นทางและปลายทาง ระดับที่อิสระที่สุด (event-driven) คนยังเห็นข้อยกเว้น และงาน ops คนยังเป็นผู้ตัดสิน
4. **"มีตัวเลขยืนยันไหมว่าได้ผล?"** คลิปไม่มี ให้วัดเอง เช่นรอบ prompt ต่อ feature, % PR ที่ AI เขียนแล้วผ่านรอบแรก, เวลาจากเกิดเหตุถึงรู้จุดเริ่มสอบสวน

## ทบทวนความจำ
1. 4 คำถามของการทำงานกับ AI agent → สั่งอะไร · ทำแบบไหน · ปล่อยแค่ไหน · รู้อะไร
2. spec เชื่อมกับ agent loop อย่างไร → บรรทัดใน spec ที่เครื่องตรวจได้คือเงื่อนไขหยุด ทำให้ขยับเป็น delegated ได้
3. หลักร่วมข้อแรกของทั้ง 4 คลิป → คนอยู่ที่ต้นทาง (ตั้งเป้า เข้าใจ) และปลายทาง (ยืนยันผล ตัดสิน)
4. agent ด้าน ops ต้องรู้อะไร → ทั้ง "ควรเป็น" (RAG) และ "เป็นอยู่" (observability)
5. ก่อนขยับไป event-driven ต้องมีอะไร → เงื่อนไขหยุด ตัวตรวจที่แยกจากคนทำ ทางส่งเรื่องให้คน และทะเบียน loop

## ศัพท์หลักของหัวข้อนี้
[[glossary#Spec-driven development]] · [[glossary#Living spec]] · [[glossary#Waterfall]] · [[glossary#Vibe coding]] · [[glossary#Agentic coding]] · [[glossary#Focused context]] · [[glossary#Subagent]] · [[glossary#Agent loop]] · [[glossary#Stopping condition]] · [[glossary#Delegated loop]] · [[glossary#Event-driven agent loop]] · [[glossary#Reviewer agent]] · [[glossary#RAG (retrieval-augmented generation)]] · [[glossary#Observability]] · [[glossary#Live operational context]] · [[glossary#Service topology]] · [[glossary#Evidence · Impact · Next steps]] · [[glossary#Guardrail]] · [[glossary#Human-in-the-loop / Approval gate]]

## คำถามที่ยังค้าง
- ใช้กรอบนี้กับงานธุรกิจที่ไม่ใช่โค้ด (บัญชี, บริการลูกค้า) อย่างไร เกณฑ์ "เสร็จ" ของงานแบบนี้หน้าตาเป็นอย่างไร
- reviewer agent ควรส่งเรื่องให้คนในอัตราเท่าไรจึงจะไว้ใจได้ ต้องวัดจากงานจริง

## หัวข้อที่เกี่ยวข้อง
- [[2026-12-04-agent-wrong-answers-three-context-gaps]] — agent ตอบผิดเพราะขาด context สามชั้น: ความหมาย ความเชื่อถือ ขั้นตอน
- [[2026-12-04-workflow-vs-agent-refund]] — เลือก workflow หรือ agent: ใครเลือกขั้นถัดไป และขั้นที่ขยับเงินต้องเป็นโค้ดกับคน
[[hub-ai-adoption]] · [[hub-system-design]] · [[hub-data-platform]] · [[hub-banking]]

## แหล่ง
IBM Technology (YouTube, พ.ย. 2026)
- [Vibe Coding vs. Agentic Coding](https://www.youtube.com/watch?v=h4tHDFCPmQE)
- [4 Types of AI Agent Loops](https://www.youtube.com/watch?v=4LINhsEZEDI)
- [Spec-Driven Development vs. Waterfall](https://www.youtube.com/watch?v=GpZ5T51jE4U)
- [Why AI Agents Need RAG + Observability](https://www.youtube.com/watch?v=hvnPWgfmvyI)

การตรวจข้อเท็จจริงของแต่ละเรื่องอยู่ในโน้ตของเรื่องนั้น

- [[2026-11-30-agentic-ai-complete-course]] — - [[2026-11-30-agentic-ai-complete-course]] — พื้นฐานครบชุด: วงจร agent, RAG, vector DB, MCP, สถาปัตยกรรม, multi-agent, guardrails
- [[2026-11-30-project-planning-6-steps-ai-era]] — 6 ขั้นวางแผนโครงการ — ยังใช้ได้ในยุค AI แต่เปลี่ยนจังหวะ
- [[2026-11-30-fde-decision-making-framework]] — กรอบตัดสินใจของ Forward Deployed Engineer — จากโจทย์ยุ่ง ๆ สู่ระบบ AI ที่ใช้งานจริง
- [[2026-12-01-supply-chain-agentic-architecture]] — Supply-chain-centric agentic architecture — ทำ AI S&OP ให้ถึง production ด้วยสูตรล็อก ข้อมูลหลัก และด่านกระทบยอด
- [[2026-12-01-assess-before-building-ai-agent]] — ก่อนสร้าง AI agent ประเมินก่อนว่าองค์กรแก้อะไรไปแล้ว — 5 ความสามารถ และ Reuse · Adapt · Build · Acquire
- [[2026-12-01-ai-guardrails-working-layers]] — AI Guardrails ทำงานอย่างไร — 6 ด่านจาก prompt เสี่ยงถึงคำตอบที่ปลอดภัย และเทคนิค 4 แบบ
- [[2026-12-01-agentic-sandbox-pattern]] — Sandbox pattern: แยก · แคบ · ทิ้ง · ดู — จำกัดความเสียหายเมื่อ agent รันโค้ดและเรียกเครื่องมือ
- [[2026-12-01-what-is-agentic-ai-loop]] — เป้า · หา · แผน · วน · ออก: วง agent 7 ขั้นพร้อม memory, guardrails, human review
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — หา · คิด · ตรวจ · กั้น · ดู · เรียน: 6 ชั้นคุม hallucination ใน agent
- [[2026-12-02-agentic-memory-short-long-term]] — Agentic Memory: ความจำระยะสั้น (context window) กับระยะยาว 4 แบบ ภายใน harness พร้อมตัวเลขต้นทุนทบต้น
- [[2026-12-02-agentic-harness-case-study]] — Agentic Harness: วงสั่ง เรียก ตรวจ ลองใหม่ รอบ LLM และกับดักของการให้โมเดลตรวจตัวเอง
- [[2026-12-02-agent-evolution-mcp-api-identity]] — จาก chatbot สู่ agent: harness, MCP บน API, ตัวตนของ agent (3 ภาพ)
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — สามชั้นของ AI ที่ใช้ได้จริง: ทักษะ · บริบทหกช่องสี่ท่า · สถาปัตยกรรมข้อมูลเจ็ดแบบ (ตัวอย่างผู้ช่วยเลื่อนนัด รพ.)
- [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — จาก AS-IS สู่ TO-BE แล้วสร้างด้วย harness กลางและ RAG ที่กรองสิทธิ์ในขั้นค้น (ตัวอย่างระบบเบิกค่าใช้จ่าย)
- [[2026-12-03-systematic-ai-backend-solo-work]] — ระบบหลังบ้าน AI ของคนทำงานคนเดียว — รับงานจุดเดียว ความจำอยู่ในโฟลเดอร์ รสนิยมเป็น agent ตรวจ
- [[2026-12-03-second-brain-para-code-ai-era]] — Second Brain ยุค AI — PARA และ CODE ต้องปรับอะไร เมื่อ AI อ่านโน้ตแทนเรา
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — Ontology เป็น connective tissue: ความหมายร่วมที่ทำให้ RAG, knowledge graph, MCP, skills เข้าใจองค์กรเดียวกัน
- [[2026-12-03-enterprise-ready-ai-agent]] — Enterprise-ready AI agent (Vaibhav Aggarwal): ห้าวงรอบ orchestrator และ controlled autonomy
- [[2026-12-03-agent-delegation-architecture]] — Agent Delegation Architecture: ส่งงาน ไม่ส่งกุญแจทั้งพวง
- [[2026-12-03-agent-policy-decision-point]] — Agent Policy Decision Point: agent เสนอ PDP ตัดสิน PEP บังคับ
- [[2026-12-03-ai-agent-security-control-map]] — AI Agent Security Control Map — ตรวจสามประตูและแปดด้านก่อนให้สิทธิ์ agent เพิ่ม
- [[2026-12-03-shared-enterprise-ontology-agents]] — Shared enterprise ontology สำหรับ agent (Josephine Joyce & Prashanth Bhat): protocol เชื่อม ontology จัดความหมาย · เส้นทางคำขอเจ็ดขั้น
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — Answer path: ontology KG สำหรับความสัมพันธ์ KB สำหรับเอกสาร router เลือกทาง
- [[2026-12-04-six-agent-design-patterns]] — 6 agent design patterns — เลือกแบบที่ง่ายที่สุดที่งานยังผ่าน
- [[2026-12-04-sdlc-to-adlc-artifact-chain]] — From SDLC to ADLC — artifact chain เป็นหลักฐานตรวจสอบ
- [[2026-12-04-context-engineering-one-page]] — Context engineering หน้าเดียว — หกช่องในหน้าต่าง และสี่วิธีคุม