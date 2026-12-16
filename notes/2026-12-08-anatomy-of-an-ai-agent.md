---
title: กายวิภาคของ AI agent — วงคิด ความจำ เครื่องมือ และด่านตรวจทุกการกระทำ
source: The Anatomy of an AI Agent — ผู้เขียนไม่ระบุในภาพ — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#agent-loop, #agent-memory, #guardrails, #tool-use]
related: [[2026-11-24-four-agentic-loops]], [[2026-12-08-where-agent-memory-lives]], [[2026-12-08-agent-harness-model-brain-body]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-08-ai-agent-eight-layer-stack]], [[2026-12-09-one-architecture-every-ai-agent]], [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]]
---

# กายวิภาคของ AI agent — วงคิด ความจำ เครื่องมือ และด่านตรวจทุกการกระทำ

**Replica TH8 theme:** [2026-12-08-anatomy-of-an-ai-agent-th8.html](../assets/2026-12-08-anatomy-of-an-ai-agent-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-anatomy-of-an-ai-agent-th8.html)

**Replica รวม 4 ภาพ:** [2026-12-08-ai-agent-demo-to-production-th8.html](../assets/2026-12-08-ai-agent-demo-to-production-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ai-agent-demo-to-production-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** agent ที่ปล่อยให้ทำงานเองได้ ต่างจาก demo ที่โมเดลตอบคำถามอย่างไร

## เข้าใจใน 2 นาที
ทีมจัดซื้อให้ agent ช่วยหาราคาผู้ขายสามรายแล้วสรุปเทียบ ใน demo มันตอบได้สวย แต่พอปล่อยรันจริง มันค้นวนซ้ำ 40 รอบเพราะไม่มีเงื่อนไขหยุด ลืมราคาที่หาได้ตอนต้นเพราะ context เต็ม และเกือบส่งอีเมลขอใบเสนอราคาไปยังผู้ขายที่ไม่อยู่ในรายชื่อ (ตัวอย่างสมมติ)

แก่นคือ agent คือ **วงคิดที่ห่อด้วยความจำ เครื่องมือ และด่านตรวจ** LLM เป็นแค่สมอง วงคิดหมุน รับรู้ → คิด → ลงมือ → สังเกต แล้ววนใหม่ หยุดเมื่อได้คำตอบสุดท้าย (ไม่เรียกเครื่องมือแล้ว) หรือชนเงื่อนไขหยุดสามข้อ: เสร็จ · ครบจำนวนรอบ · หมดงบ ความจำมีสั้น (context ที่เต็มแล้วต้องย่อ) กับยาว (vector/KB/ไฟล์ ดึง top-k) เครื่องมือรับคำสั่งเป็นชื่อกับค่า ส่งผ่านตัวกระจายงานไปทำ แล้วผลกลับมาเป็นสิ่งที่สังเกต และทุกการกระทำต้องผ่านด่าน ตรวจรูปแบบ · ขอบเขต · งบ ไม่ผ่านข้อไหนถูกปฏิเสธก่อนทำ

### 3 เรื่องที่ต้องจำ
1. **วงคิดต้องมีเงื่อนไขหยุด** — เสร็จ ครบรอบ หรือหมดงบ · *ในฉากของเรา:* ตั้งสูงสุด 8 รอบ และงบ token ต่องาน agent จะไม่ค้นวน 40 รอบ
2. **ความจำสองชั้น และเก็บสิ่งที่สังเกตกลับเข้าไป** — context ย่อเมื่อเต็ม ส่วนความจำยาวดึง top-k มาใช้ · *ในฉากของเรา:* ราคาที่หาได้ถูกเก็บลงความจำยาว รอบถัดไปไม่ต้องหาใหม่
3. **ทุกการกระทำผ่านด่านตรวจ** — validate · scope · budget · *ในฉากของเรา:* อีเมลถึงผู้ขายนอกรายชื่อชนด่าน scope และถูกปฏิเสธก่อนส่ง

**คำช่วยจำ:** วงต้องหยุดได้ · จำแล้วเก็บกลับ · ทุกการกระทำผ่านด่าน

### ระวัง
- ภาพแสดงด่านตรวจหลังการกระทำของ agent แต่ไม่ได้แสดงการตรวจขาเข้า (prompt injection จากผลของเครื่องมือ) ซึ่งต้องมีเช่นกัน (ความเห็น)
- ด่านในภาพไม่มีขั้นส่งให้คนอนุมัติ งานที่มีผลจริงสูงควรมี

### เล่าต่อใน 1 นาที
> agent ไม่ใช่โมเดลกับ prompt ครับ มันคือวงคิดที่หมุน รับรู้ คิด ลงมือ สังเกต แล้ววนใหม่ ต้องมีความจำสองชั้น ระยะสั้นคือ context ที่ต้องย่อเมื่อเต็ม ระยะยาวคือคลังที่ดึงเรื่องที่เกี่ยวมาใช้ มีเครื่องมือให้ลงมือได้จริง และทุกการกระทำต้องผ่านด่านตรวจสามข้อ รูปแบบถูกไหม อยู่ในขอบเขตไหม งบพอไหม ที่สำคัญคือวงต้องหยุดได้ เมื่อเสร็จ ครบรอบ หรือหมดงบ ขาดอย่างใดอย่างหนึ่ง ก็ปล่อยรันเองไม่ได้

### ทำพรุ่งนี้
เปิด agent ที่ทีมใช้อยู่ แล้วเขียนสามบรรทัด: เงื่อนไขหยุดคืออะไร · ด่านตรวจก่อนลงมือมีอะไร · ความจำยาวเก็บอะไรกลับ ช่องไหนว่างคือจุดที่ต้องทำก่อน

---

## เจาะลึก
### โครงของต้นฉบับ
สี่กล่อง: **Memory** (ซ้ายบน: context + long-term store · ctx (short-term) 5/6 → compact → long-term (vector / KB / files) → top-k) · **Tools** (ขวาบน: function call → exec → observation · search · code · files · {name,args} → dispatch → exec → result) · **the agent loop** (กลาง วงกลม: Perceive → LLM reasons + plans (plan · reflect) → Act → Observe · final answer (no tool call) · stop: done · max iters · budget · ป้าย Brain) · **Guardrails** (ล่าง: every action passes through a policy gate · action → validate → scope → budget → ; ทุกเพชรมีทาง X reject) · เส้นประ: context (Memory → Perceive), invoke (Act → Tools), result → Observe, store (Observe → long-term), gate (Act → Guardrails)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| It ends with a final answer (no tool call), or when it hits … done, max iterations, or budget | ตั้งเงื่อนไขหยุดเป็นค่าตั้งต้นของทุก agent ไม่ใช่ทางเลือก (ความเห็น) |
| Each observation can be stored back | ต้องเลือกว่าเก็บอะไร ไม่งั้นความจำยาวเต็มไปด้วยข้อมูลไม่มีค่า (อนุมาน) |
| Fail any check and the action is rejected before it runs | ด่านเป็นโค้ด ไม่ใช่คำสั่งใน prompt (อนุมาน ตรงกับแนว LLM เสนอ engine ตัดสิน) |

### มุมวิพากษ์
- เป็นภาพแนวคิดทั่วไป คล้ายกรอบ ReAct และ agent harness ที่มีอยู่แล้ว ไม่มีข้อมูลใหม่เชิงตัวเลข
- ไม่ได้พูดถึง observability และ eval ซึ่งจำเป็นเมื่อปล่อยรันเอง

### นำไปใช้
- **AI engineer** · ตัดสินค่าเงื่อนไขหยุดและงบต่องาน · วัดจำนวนรอบเฉลี่ยและอัตราชนงบ
- **เจ้าของงาน** · ตัดสินขอบเขต (scope) ของการกระทำที่ agent ทำได้ · วัดจำนวนการกระทำที่ถูกปฏิเสธ
- **ทีมความปลอดภัย** · ตัดสินด่าน validate · วัดเหตุที่หลุดด่าน (ต้องเป็น 0)

### คนฟังอาจถาม
- *compact คืออะไร* — ย่อเนื้อหาเก่าใน context ให้สั้นลง เพื่อมีที่ว่างให้ข้อมูลใหม่
- *dispatch คืออะไร* — ตัวรับคำสั่งเรียกเครื่องมือจากโมเดล แล้วส่งไปยังเครื่องมือที่ถูกต้อง
- *ด่านสามข้อพอไหม* — เป็นขั้นต่ำ งานที่มีผลต่อเงินหรือลูกค้าควรเพิ่มการส่งคนอนุมัติ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Stop condition | เงื่อนไขที่ทำให้วงคิดของ agent หยุด | เบรกของ agent | คุมต้นทุนและเวลา | สูงสุด 8 รอบ หรือหมดงบ token | ไม่มีเลย agent วนไม่จบ |
| Policy gate | ด่านตรวจก่อนทุกการกระทำ | ประตูตรวจก่อนลงมือ | กันความเสียหายก่อนเกิด | validate · scope · budget | เขียนไว้ใน prompt แทนโค้ด |
| Context compaction | ย่อเนื้อหาใน context เมื่อใกล้เต็ม | สรุปความจำระยะสั้น | ทำงานยาวได้ไม่ลืมเรื่องสำคัญ | ย่อผลค้นเก่าเหลือบทสรุป | ย่อจนตัวเลขสำคัญหาย |

**คำที่มีอยู่แล้ว:** —

## ทบทวนความจำ
1. วงคิดของ agent มีสี่ขั้นอะไร → Perceive → Reason (LLM) → Act → Observe
2. เงื่อนไขหยุดสามข้อคืออะไร → done · max iterations · budget
3. ความจำสองชั้นคืออะไร → short-term (context) · long-term (vector / KB / files ดึง top-k)
4. ด่านตรวจทุกการกระทำมีอะไร → validate · scope · budget
5. ขาดความจำ เครื่องมือ ด่าน จะเป็นอย่างไร → ลืม · พูดได้อย่างเดียว · การกระทำออกไปถึงโลกจริงโดยไม่มีใครตรวจ

## เชื่อมโยง
- [[2026-11-24-four-agentic-loops]] — วง agent สี่แบบตามระดับที่คนคุม
- [[2026-12-08-where-agent-memory-lives]] — ความจำ agent หกที่เก็บ ขยายส่วน Memory
- [[2026-12-08-agent-harness-model-brain-body]] — โมเดลคือสมอง harness คือร่างกาย
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — สถาปัตยกรรมวง agent เก้าส่วน
- [[2026-12-08-ai-agent-eight-layer-stack]] — มุมภายใน agent: วงคิด ความจำ เครื่องมือ ด่าน
- [[2026-12-09-one-architecture-every-ai-agent]] — กายวิภาค agent อีกฉบับ เน้นด่านตรวจทุกการกระทำ
- [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]] — กายวิภาค agent อีกภาพ (วงคิด ความจำ เครื่องมือ ด่านตรวจ)

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| เป็นกรอบแนวคิด ไม่มีตัวเลขหรือข้ออ้างที่ต้องตรวจ | ⚠️ ความเห็นของผู้เขียน | — |

### แหล่งอ้างอิง
- The Anatomy of an AI Agent (โพสต์ LinkedIn + ภาพ ผู้เขียนไม่ระบุในภาพ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:** ดูโครงของต้นฉบับด้านบน

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `It's a loop wrapped in memory, tools, and guardrails, and the LLM is only the brain.`
2. `The loop is where the agent thinks. The gate is where it's kept safe.`
3. `Skip memory and the agent forgets. Skip tools and it can only talk.`
4. `add stop conditions to the loop`

**อ้างตรง:** "The loop is where the agent thinks. The gate is where it's kept safe."
**อ้างอิง:** ผู้เขียนไม่ระบุในภาพ · The Anatomy of an AI Agent · LinkedIn · ไม่ระบุวันที่
