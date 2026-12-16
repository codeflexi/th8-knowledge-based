---
title: The Persistent Agent Loop บน LangChain — เป้าหมายเดียวที่ตื่น ทำ เรียนรู้ และปรับตัวต่อไปเรื่อย ๆ
source: Infographic "The Persistent Agent Loop, Built on LangChain" โดย Rakesh Gohel (ดัดแปลงจาก LangChain persistent agents guide) + post
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#agent, #langchain, #durable-execution, #agent-memory]
related: [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-08-where-agent-memory-lives]], [[2026-12-14-mosaic-multi-agent-clinical-trial]]
---

# The Persistent Agent Loop บน LangChain — เป้าหมายเดียวที่ตื่น ทำ เรียนรู้ และปรับตัวต่อไปเรื่อย ๆ

**Replica TH8 theme:** [2026-12-14-persistent-agent-loop-th8.html](../assets/2026-12-14-persistent-agent-loop-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-persistent-agent-loop-th8.html)

**Infographic:** [2026-12-14-persistent-agent-loop-infographic.html](../assets/2026-12-14-persistent-agent-loop-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-persistent-agent-loop-infographic.html)

## คำถาม
agent ที่ "ทำงานต่อเนื่อง" ต่างจาก agent ที่รับคำสั่งแล้วจบอย่างไร และต้องมีอะไรรองรับบ้างจึงไว้ใจให้ทำงานข้ามวันได้

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ทีมขายของบริษัทซอฟต์แวร์แห่งหนึ่งตอบลูกค้าใหม่ช้าเฉลี่ย 6 ชั่วโมง ทีมตั้ง agent ที่มีเป้าหมายเดียว "ตอบ lead ใหม่ให้เร็วขึ้น" วัดด้วยเวลาตอบ agent ตื่นทุกครั้งที่มี lead ใหม่ใน CRM ค้นข้อมูลบริษัทลูกค้า ร่างอีเมล แล้วรอให้พนักงานขายอนุมัติก่อนส่ง

**แก่น:** ผู้เขียนแยก "งานครั้งเดียว" (prompt เดียว รันครั้งเดียว จบ) ออกจาก "persistent agent" (เป้าหมายเดียว รันหลายครั้ง เรียนรู้ต่อ) และวาดวงหกขั้น: **Aim** ตั้งเป้าและตัวชี้วัด → **Wake** ตื่นจาก event, schedule ที่ตั้งไว้ หรือ schedule ที่ agent ตั้งเอง ต่อ thread เดิมได้ และงานที่มีคนรอได้คิวก่อน → **Run** ตรวจ ค้น ร่าง บันทึกความคืบหน้าระหว่างทาง ถ้า worker ล่ม อีกตัวทำต่อจากขั้นที่บันทึกล่าสุด → **Approve** ขั้นอ่อนไหวรอคน แม้หลายวัน โดยพักไว้ไม่กิน compute → **Learn** เก็บการแก้ร่าง คำตอบ และสิ่งที่พบลงไฟล์ memory และมีรอบทำความสะอาด memory → **Check** ตัวชี้วัดขยับไหม ถ้าหลุดก็ปรับแผน ตรงกลางคือ agent ในหนึ่งรอบ (Plan · Act · Save) บน Deep Agents harness และ Agent Server runtime: วงในจบ วงนอกเดินต่อ รอบนอกสุดคือ "สิทธิ์อยู่นอก prompt": ตัวตนที่จำกัดขอบเขต การอนุมัติเครื่องมือ วงเงิน และ audit trail

### 3 เรื่องที่ต้องจำ
1. **ทดสอบง่าย: มีเป้าหมายที่มีตัวชี้วัดไหม** — ถ้ารันครั้งเดียวแล้วจบ มันยังเป็นงาน ไม่ใช่ persistent agent — ในฉาก: "เวลาตอบ lead" คือตัวชี้วัดที่ทำให้ agent ต้องกลับมาดูซ้ำ
2. **ความทนทานคือหัวใจ** — run บันทึกความคืบหน้าทุกขั้น worker ล่มก็ทำต่อได้ การอนุมัติรอได้หลายวันโดยไม่กิน compute ผู้เขียนให้ถามผู้ขายว่า "การอนุมัติที่ค้างอยู่ รอดการ restart ไหม" — ในฉาก: พนักงานขายลาสามวัน ร่างอีเมลยังรออยู่ ไม่หาย
3. **memory ต้องถูกทำความสะอาด และสิทธิ์อยู่นอก prompt** — memory ที่โตอย่างเดียวคือสัญญาณอันตราย ต้องมีรอบลบสิ่งที่ล้าสมัย (เช่น สถานะลูกค้าเก่า) · ใครอยู่ในแชตกำหนดเครื่องมือ: อีเมลเปิดใน DM ปิดในช่องที่แชร์

### เล่าต่อใน 1 นาที
agent แบบเดิมรับคำสั่งแล้วจบ persistent agent มีเป้าหมายที่วัดได้และกลับมาทำซ้ำเรื่อย ๆ มันตื่นเมื่อมีเหตุการณ์หรือตามตาราง ทำงานโดยบันทึกความคืบหน้า รอคนอนุมัติเรื่องสำคัญได้หลายวัน เก็บสิ่งที่เรียนรู้ลง memory แล้วดูว่าตัวชี้วัดดีขึ้นไหม ถ้าไม่ดีก็ปรับแผน ทั้งหมดอยู่ใต้กรอบสิทธิ์ที่อยู่นอก prompt เช่น วงเงินและ audit trail

### ทำพรุ่งนี้
เขียน agent ที่อยากทำหนึ่งตัวเป็นสามบรรทัด: เป้าหมายและตัวชี้วัด · อะไรปลุกมัน · ขั้นไหนต้องรอคนอนุมัติ ถ้าเขียนบรรทัดแรกไม่ได้ ให้ทำเป็นงานครั้งเดียวก่อน

## เจาะลึก
### ภาพในหนึ่งตาราง
| ขั้น | ในภาพ | กล่องเสริม |
|---|---|---|
| 1 Aim | Reply to new leads faster · Metric: response time | — |
| 2 Wake | Can resume the same thread · Interactive work goes first | What wakes it: Slack/Salesforce events · schedules you define · schedules it sets itself |
| 3 Run | Checks, researches, drafts · Progress saved as it goes | If a worker crashes: Worker A fails → Worker B resumes from last saved step |
| 4 Approve | Sensitive step waits for a human, even days | Parked, no active compute |
| 5 Learn | Draft edits, replies, findings · Saved to memory files | Scheduled clean-up: keep openers short ✓ · old account status ✗ · likes long intros ✗ |
| 6 Check | Is the metric moving? Off track? Correct the plan | Response time, run by run — slips, adjusts |
| ศูนย์กลาง | AI Agent inside one run (Plan · Act · Save) · Deep Agents harness · Agent Server runtime | "The inner loop finishes. The outer loop keeps going." |
| กรอบ | Permissions sit outside the prompt | Scoped identity · Tool approvals · Spend limits · Audit trail · email on in DMs, off in shared channels |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** การ์ดล่างสี่ใบ: Quick test (เป้าหมายมีตัวชี้วัด) · Build tip (ให้ agent ตั้งเวลาตื่นเอง และให้งานที่มีคนรอแทรกคิว) · Ask the vendor (การอนุมัติค้างรอด restart ไหม) · Red flag (memory ที่โตอย่างเดียว)
- **(ความเห็น):** การ "เรียนรู้" ในภาพคือเขียนลงไฟล์ memory ไม่ใช่การ train โมเดลใหม่ จึงตรวจและลบได้ ซึ่งสำคัญต่อ PDPA ถ้า memory มีข้อมูลลูกค้า (ประเด็นกฎหมายตรวจกับที่ปรึกษา)

### มุมวิพากษ์
- ภาพเป็นตัวอย่างประกอบจาก guide ของผู้ขาย (LangChain) จึงเน้นความสามารถของแพลตฟอร์มตัวเอง
- agent ที่ตั้งตารางตื่นเองได้ ต้องมีเพดานจำนวนรอบและวงเงิน ไม่อย่างนั้นต้นทุนบานได้

### นำไปใช้
- **เจ้าของกระบวนการ** · ตัดสินเป้าหมายและตัวชี้วัด · วัด baseline เวลาตอบก่อนเปิด agent (ต้องวัดก่อน)
- **ทีม platform** · ตัดสินว่า run และการอนุมัติเก็บสถานะที่ไหน · วัดจำนวน run ที่กู้คืนสำเร็จหลัง worker ล่ม
- **ทีม security** · ตัดสินสิทธิ์และวงเงินต่อ agent · วัดจำนวนการกระทำที่มี audit trail ครบ

### คนฟังอาจถาม
1. ต่างจาก cron job อย่างไร → cron รันตามเวลา persistent agent มีเป้าหมาย ตรวจตัวชี้วัด และปรับแผนเอง
2. ใครลบ memory → มีรอบ clean-up ตามตาราง และควรมีคนตรวจกติกาว่าอะไรต้องลบ

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Persistent agent | agent ที่มีเป้าหมายเดียวต่อเนื่อง รันหลายรอบ ตื่นเองได้ และปรับตัวตามตัวชี้วัด |
| Durable run | การรันที่บันทึกสถานะทุกขั้น ล่มแล้วทำต่อจากขั้นล่าสุดได้ |
| Agent Server | runtime ของ LangChain ที่จัดการ assistant, thread, run, memory และงานตามตาราง |
| Deep Agents | harness ของ LangChain สำหรับ agent ที่วางแผนและทำงานหลายขั้น |

## ทบทวนความจำ
1. หกขั้นของวงนอก → Aim · Wake · Run · Approve · Learn · Check
2. อะไรปลุก agent ได้บ้าง → event (Slack/Salesforce) · schedule ที่เราตั้ง · schedule ที่ agent ตั้งเอง
3. worker ล่มแล้วเกิดอะไร → อีก worker ทำต่อจากขั้นที่บันทึกล่าสุด
4. คำถามที่ควรถามผู้ขาย → การอนุมัติที่ค้างอยู่ รอดการ restart ไหม
5. red flag ของ memory → memory ที่โตอย่างเดียวไม่เคยถูกล้าง

## เชื่อมโยง
- [[2026-12-09-agent-durability-eleven-concepts]] — สิบเอ็ดแนวคิดความทนทานของ agent
- [[2026-12-08-where-agent-memory-lives]] — memory ของ agent อยู่ที่ไหน
- [[2026-12-14-mosaic-multi-agent-clinical-trial]] — LangGraph + memory ในระบบหลาย agent

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| LangChain มี guide เรื่อง persistent agents | ✅ ยืนยัน | [LangChain blog](https://www.langchain.com/blog/building-persistent-agents) |
| Agent Server มี assistants, threads, runs, memory, scheduled jobs · checkpoint ทำให้ run กู้คืนได้ | ✅ ยืนยัน | [LangChain docs: Agent Server](https://docs.langchain.com/langsmith/agent-server) |
| Managed Deep Agents มี memory ระดับ agent และระดับผู้ใช้ | ✅ ยืนยัน | [LangChain blog: Managed Deep Agents](https://www.langchain.com/blog/langsmith-managed-deep-agents-whats-new) |
| การอนุมัติค้างรอได้หลายวันโดยไม่กิน compute | ⚠️ ตามภาพ ไม่ได้ตรวจรายละเอียด | — |

## ถ้อยคำจากต้นฉบับ
- ชื่อ: "The Persistent Agent Loop, Built on LangChain" · ซับ: "One goal that keeps running, waking, learning and improving"
- The shift: One-off task "One prompt, one run, ends" → Persistent agent "One goal, many runs, keeps learning"
- 1 Aim: Reply to new leads faster · Metric: response time
- 2 Wake: Can resume the same thread · Interactive work goes first · What wakes it: Slack/Salesforce events · Schedules you define · Schedules it sets itself
- 3 Run: Checks, researches, drafts · Progress saved as it goes · If a worker crashes: Worker A fails · Worker B resumes from last saved step
- 4 Approve: Sensitive step waits for a human, even days · Parked, no active compute
- 5 Learn: Draft edits, replies, findings · Saved to memory files · Scheduled clean-up: Keep openers short ✓ · Old account status ✗ · Likes long intros ✗
- 6 Check: Is the metric moving? · Off track? Correct the plan · "Response time, run by run — slips, adjusts"
- Centre: AI Agent inside one run: Plan · Act · Save · Deep Agents harness · Agent Server runtime · "The inner loop finishes. The outer loop keeps going."
- Frame: "Permissions sit outside the prompt" · Scoped identity · Tool approvals · Spend limits · Audit trail · "Who's in the chat sets the tools: email on in DMs, off in shared channels"
- Cards: Quick test — Goal with a metric — "Done after one run? It's still a task" · Build tip — Self-set wake-ups — Let interactive work jump ahead · Ask the vendor — Durable runs and approvals — "Do pending approvals survive a restart?" · Red flag — "Memory that only ever grows"
- Footer: "Illustrative example. Adapted from LangChain's persistent agents guide."
