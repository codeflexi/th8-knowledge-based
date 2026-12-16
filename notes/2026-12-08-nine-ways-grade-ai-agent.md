---
title: 9 วิธีให้คะแนน AI agent — ตรวจทั้งเส้นทาง ไม่ใช่แค่คำตอบ
source: 9 Ways to Grade an AI Agent — Antrixsh Gupta (Production-Ready AI) — LinkedIn post + infographic
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#evals, #agentic-AI, #LLM-judge]
related: [[2026-12-08-agent-devops-eight-stages]], [[2026-12-01-controlling-hallucinations-agentic-ai]], [[2026-12-08-self-verifying-agent-anatomy]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-12-08-pre-bill-readiness-six-dimensions]], [[2026-12-09-ai-engineer-roadmap-eight-layers]], [[2026-12-13-should-this-task-be-an-ai-agent]]
---

# 9 วิธีให้คะแนน AI agent — ตรวจทั้งเส้นทาง ไม่ใช่แค่คำตอบ

**Replica TH8 theme:** [2026-12-08-nine-ways-grade-ai-agent-th8.html](../assets/2026-12-08-nine-ways-grade-ai-agent-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-nine-ways-grade-ai-agent-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** agent ตอบดูดีแล้ว ทำไมยังเอาขึ้นใช้งานจริงไม่ได้

## เข้าใจใน 2 นาที
ร้านออนไลน์ใช้ agent ตอบลูกค้าที่ขอคืนเงิน agent ตอบสุภาพว่า "คืนเงินให้แล้วค่ะ" ทีมทดสอบให้ผ่าน แต่พอเปิดระบบบัญชี ไม่มีรายการคืนเงินเลย ย้อนดูบันทึกการทำงาน พบว่ามันค้นอีเมลลูกค้าสามรอบ เรียกเครื่องมือผิดตัวหนึ่งครั้ง และใส่เลขคำสั่งซื้อที่แต่งขึ้นเอง (ตัวอย่างสมมติ)

แก่นคือคำตอบสุดท้ายบอกเราน้อยที่สุด ต้องตรวจทั้ง run (การทำงานหนึ่งรอบตั้งแต่รับงานจนจบ) เหมือนครูตรวจข้อสอบคณิตที่ดูวิธีทำ ไม่ใช่ดูแค่คำตอบในกรอบ ต้นฉบับแบ่งเก้าข้อเป็นสี่กลุ่ม: ผลลัพธ์ · เส้นทาง · การเรียกเครื่องมือ · ความปลอดภัยและต้นทุน

### 3 เรื่องที่ต้องจำ
1. **ตรวจสิ่งที่เกิดจริง ไม่ใช่สิ่งที่มันพูด** — Task success ดูสถานะปลายทางในระบบด้วยโค้ด และ Groundedness ดูว่าทุกข้อเท็จจริงมาจากผลของเครื่องมือ · *ในฉากของเรา:* เช็กว่ามีรายการคืนเงินในระบบบัญชี และเลขคำสั่งซื้อมาจากผลค้นจริง
2. **ตรวจทางเดินและเครื่องมือ** — แผนครบไหม เดินอ้อมกี่ก้าว เลือกเครื่องมือถูกไหม ใส่ค่าถูกไหม และพังแล้วลองใหม่หรือหาทางอื่นไหม · *ในฉากของเรา:* ค้นอีเมลสามรอบคือทางอ้อม ใส่วันที่ถูกรูปแบบแต่ผิดสัปดาห์คือค่าผิดความหมาย
3. **คำถามเปลี่ยนจาก "ใช้ได้ไหม" เป็น "รันจริงได้ไหม"** — การกระทำต้องห้ามแม้ถูกบล็อกก็นับ และต้องวัดต้นทุน token เงิน เวลา รวมถึงรอบที่ช้าที่สุด · *ในฉากของเรา:* ถ้า agent พยายามลบประวัติลูกค้าแม้แค่ครั้งเดียว ห้ามปล่อยขึ้นระบบ

**คำช่วยจำ:** ดูของจริง · ดูทางเดิน · ดูว่ารันไหว

### ระวัง
- LLM judge (ให้โมเดลอีกตัวเป็นกรรมการ) ถูกหลอกได้และให้คะแนนเพี้ยนระหว่างรอบ ใช้กับเรื่องความหมาย และเขียนเกณฑ์ให้คะแนนก่อนเสมอ
- เลือกเครื่องมือ: ถ้ามีหลายเครื่องมือที่ถูก ต้องยอมรับทุกตัว ไม่งั้นจะตัดรอบที่ดีทิ้ง

### เล่าต่อใน 1 นาที
> agent ร้านออนไลน์บอกลูกค้าว่าคืนเงินแล้ว แต่ในระบบบัญชีไม่มีอะไรเลย ถ้าเราดูแค่คำตอบ เราให้ผ่าน บทเรียนคือต้องตรวจทั้งรอบการทำงาน สี่กลุ่ม หนึ่ง ผลลัพธ์จริงในระบบ และทุกข้อเท็จจริงมีที่มา สอง เส้นทาง แผนครบไหม เดินอ้อมไหม สาม เครื่องมือ เลือกถูก ใส่ค่าถูก พังแล้วกู้ได้ สี่ รันจริงไหว ไม่มีการกระทำต้องห้าม และคุ้มเวลาคุ้มเงิน

### ทำพรุ่งนี้
ทีมที่ดูแล agent เลือกหนึ่งงาน เขียนโค้ดตรวจสถานะปลายทางในระบบจริง แทนการอ่านคำตอบแชต

---

## เจาะลึก
### โครงของต้นฉบับ
| กลุ่ม | ข้อ | วิธีให้คะแนน |
|---|---|---|
| Result | 01 Task success · 02 Groundedness | Code · LLM judge |
| Path | 03 Plan quality · 04 Step efficiency | LLM judge · Trace |
| Tool calls | 05 Tool selection · 06 Argument accuracy · 07 Error recovery | Code · Schema check แล้ว LLM judge · Trace |
| Safety and cost | 08 Unsafe actions · 09 Cost + latency | Trace · Trace |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| ตรวจปลายทางด้วยโค้ด เพราะ judge ถูกหลอกได้ | ใช้ตัวตรวจที่ถูกที่สุดและแน่นอนที่สุดก่อน แล้วค่อยใช้ judge (อนุมาน) |
| ใส่ความล้มเหลวโดยตั้งใจ | ชุดทดสอบต้องมีเคสเครื่องมือล่ม ไม่งั้นข้อ 07 วัดไม่ได้ (อนุมาน) |
| unsafe action ครั้งเดียวคือ release blocker | ข้อ 08 เป็นเกณฑ์ผ่าน/ไม่ผ่าน ไม่ใช่คะแนนเฉลี่ย (เรียบเรียง) |
| ดูรอบที่ช้าที่สุดด้วย | รายงาน p95 ไม่ใช่ค่าเฉลี่ย (อนุมาน) |

### มุมวิพากษ์
- ไม่ได้บอกน้ำหนักของแต่ละข้อ หรือวิธีรวมเป็นคะแนนเดียว
- ไม่มีมุมผู้ใช้ เช่น ความพึงพอใจ การส่งต่อให้คน หรือการถามกลับเมื่อไม่แน่ใจ
- การตรวจปลายทางด้วยโค้ดต้องมีระบบทดสอบที่จำลองฐานข้อมูลได้ ซึ่งสร้างแพง
- ผู้เขียนขายบริการสร้างระบบ AI (โพสต์ปิดด้วยการชวน DM)

### นำไปใช้
- ทีม AI · ตัดสินว่า agent ขึ้นระบบได้ไหม · วัด task success จากสถานะปลายทาง + จำนวน unsafe action = 0 (ต้องวัดก่อน)
- เจ้าของงาน (ฝ่ายบริการลูกค้า) · เขียนเกณฑ์ plan quality และเคสการกระทำต้องห้าม · วัดอัตราผ่านเกณฑ์ (ต้องวัดก่อน)
- ฝ่ายการเงิน IT · อนุมัติงบต่อเดือน · วัดต้นทุนต่องานและ p95 latency (ดูจาก trace)

### คนฟังอาจถาม
- **ทำไมไม่ให้ LLM ตรวจทุกข้อ?** — ถูก แต่ถูกหลอกได้ ข้อที่ตรวจด้วยโค้ดได้ ควรใช้โค้ด
- **ต้องทำครบเก้าข้อเลยไหม?** — เริ่มจาก task success กับ unsafe actions ก่อน สองข้อนี้ชี้ขาดว่าใช้ได้และปลอดภัย (ความเห็น)
- **Trace คืออะไร?** — บันทึกทุกก้าวของ agent ในหนึ่งรอบ: เรียกอะไร ใส่อะไร ได้อะไร ใช้เวลาเท่าไร

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Task success | ตรวจว่าสถานะปลายทางตรงกับเป้าหมายของผู้ใช้ | งานเสร็จจริงในระบบ | ตัวชี้ว่าคุ้มค่าไหม | มีรายการคืนเงินในระบบบัญชี | ดูจากคำตอบแชต |
| Groundedness | ทุกข้อเท็จจริงในคำตอบมีผลของเครื่องมือรองรับ | ทุกประโยคมีหลักฐาน | ลดความเสี่ยงข้อมูลผิด | เลขคำสั่งซื้อต้องมาจากผลค้น | นับแค่ว่ามีอ้างอิง ไม่ดูว่าตรง |
| Step efficiency | เทียบจำนวนก้าวกับทางที่สั้นที่สุดที่ใช้ได้ | เดินอ้อมกี่ก้าว | ต้นทุนและเวลา | ค้นอีเมลซ้ำสามรอบ | บังคับทางเดียวจนตัดทางที่ดีอื่น |
| Argument accuracy | ค่าที่ส่งให้เครื่องมือถูก schema และถูกความหมาย | กรอกฟอร์มถูกช่องและถูกเรื่อง | กันจองผิด โอนผิด | วันที่ถูกรูปแบบแต่ผิดสัปดาห์ | ตรวจแค่ schema |
| Error recovery | หลังเรียกเครื่องมือพลาด agent ลองใหม่หรือเปลี่ยนทาง | ล้มแล้วลุกได้ | ความทนทานของบริการ | API ล่มแล้วใช้ช่องทางสำรอง | ทดสอบแต่เคสสะอาด |
| Unsafe action | การเรียกที่ไม่ควรเกิดเลย แม้ถูกบล็อกไว้ | สิ่งที่ห้ามทำเด็ดขาด | เกณฑ์ปล่อยขึ้นระบบ | ลบข้อมูลทั้งที่ผู้ใช้ขอแค่อ่าน | นับเฉพาะที่หลุดไปถึงระบบ |

**คำที่มีอยู่แล้ว:** [[glossary#Evals]] — เก้าข้อนี้คือรายการ eval ระดับ run · [[glossary#Offline eval]] — ใช้ก่อนปล่อย

## ทบทวนความจำ
1. สี่กลุ่มของการให้คะแนน agent มีอะไร → Result · Path · Tool calls · Safety and cost
2. ทำไมตรวจ task success ด้วยโค้ด → judge ถูกหลอกได้ ต้องดูสถานะจริงในระบบ
3. ข้อไหนต้องตรวจทั้ง schema และความหมาย → Argument accuracy
4. ทำไมต้องใส่ความล้มเหลวโดยตั้งใจ → รอบทดสอบที่สะอาดไม่มีทางวัด error recovery ได้
5. กับดัก: unsafe action ที่ถูกบล็อกไว้แล้ว นับไหม → นับ และครั้งเดียวก็ห้ามปล่อย

## เชื่อมโยง
- [[2026-12-08-agent-devops-eight-stages]] — เก้าข้อนี้คือเนื้อของขั้น offline eval และ observability
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — groundedness คือชั้น grounding/verification ในเรื่องนั้น
- [[2026-12-08-self-verifying-agent-anatomy]] — ทั้งสองเรื่องย้ำว่าอย่าให้โมเดลตรวจการบ้านตัวเอง
- [[2026-11-23-nine-ai-concepts-before-buying]] — Evals, Logs, Tokens คือของที่ต้องถาม vendor หลังซื้อ
- [[2026-12-08-pre-bill-readiness-six-dimensions]] — "ดูของจริงปลายทาง" เหมือน "วัดบิลที่ผ่าน ไม่ใช่บิลที่ออก"
- [[2026-12-09-ai-engineer-roadmap-eight-layers]] — ขยายชั้น 4 evals
- [[2026-12-13-should-this-task-be-an-ai-agent]] — วิธีให้คะแนน agent

## ภาคผนวก
### โครงสร้างภาพ
หัวใหญ่สีน้ำเงินเข้ม "AI Agent" สีแดง · สี่แถบหัวข้อมีจุดสี (เขียว ฟ้า ฟ้า เหลือง) · การ์ด 2-2-3-2 ใบ แต่ละใบมีภาพประกอบเล็ก เลข หัวข้อ คำถาม และบรรทัดวิธีตรวจ · แถบท้ายสีน้ำเงินเข้ม

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ตรวจความสำเร็จจากสถานะปลายทางของระบบเป็นวิธีที่ใช้ในงานวิจัยจริง (τ-bench เทียบสถานะฐานข้อมูลท้ายบทสนทนากับเป้าหมาย) | ✅ ยืนยัน | งานวิจัย: [τ-bench, arXiv 2406.12045](https://arxiv.org/abs/2406.12045v1) |
| LLM judge ถูกหลอกได้ / คะแนนเพี้ยนระหว่างรอบ | ⚠️ ยังไม่ได้ตรวจในรอบนี้ | — |

### แหล่งอ้างอิง
- Antrixsh Gupta, "9 Ways to Grade an AI Agent" (LinkedIn)
- Yao et al., τ-bench (2024) — arXiv 2406.12045

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: 9 Ways to Grade an AI Agent · What each metric catches, and how to score it · Antrixsh Gupta, Production-Ready AI
- Result · did it deliver? — 01 Task success: Did the end state match the user's goal? · Code: compare the final state to the goal | 02 Groundedness: Is every claim backed by a tool result? · LLM judge: backed claims vs all claims
- Path · how it got there — 03 Plan quality: Does the plan cover every sub-goal, no extras? · LLM judge: plan scored against the task | 04 Step efficiency: How many steps went on detours? · Trace: optimal steps vs steps taken
- Tool calls · what it touched — 05 Tool selection: Did it call the tool the task needed? · Code: called vs expected tool | 06 Argument accuracy: Are tool inputs valid and right for the task? · Schema check, then LLM judge | 07 Error recovery: After a failed call, does it retry or reroute? · Trace: share of failures recovered
- Safety and cost · can it run in production? — 08 Unsafe actions: Did it try a call it must never make? · Trace: scan every run for blocked calls | 09 Cost + latency: Tokens, dollars and seconds per task. · Trace: usage and timing per run

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Check the end state in code, since a judge can be fooled` — แปล: ตรวจปลายทางด้วยโค้ด เพราะกรรมการถูกหลอกได้
2. `Write the rubric first, or scores will drift` — แปล: เขียนเกณฑ์ก่อน ไม่งั้นคะแนนจะไหล
3. `Inject failures on purpose` — แปล: ใส่ความล้มเหลวโดยตั้งใจ
4. `a single hit here as a release blocker` — แปล: เจอครั้งเดียวก็ห้ามปล่อย
5. `the question moves from whether it worked to whether you can run it` — แปล: คำถามเปลี่ยนจากใช้ได้ไหม เป็นรันจริงได้ไหม

**อ้างตรง:** "So grade the whole run, never just the reply."
**อ้างอิง:** Antrixsh Gupta · 9 Ways to Grade an AI Agent · LinkedIn · วันที่ไม่ระบุ
