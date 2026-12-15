---
title: Agentic Harness — จากเรียก LLM ครั้งเดียว สู่วงทำงานที่ตรวจและแก้ตัวเองได้
source: ภาพ "Agentic Harness – Case Study" และโพสต์ "Understanding Agentic Harness Engineering: Beyond a Simple LLM Call" — ผู้เขียนไม่ระบุ (LinkedIn)
source_date: unknown
captured: 2026-12-02
type: infographic
tags: [#agent-harness, #agentic-AI, #validation, #self-correction, #reliability]
related: [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-01-what-is-agentic-ai-loop]], [[2026-12-01-controlling-hallucinations-agentic-ai]], [[2026-12-01-ai-guardrails-working-layers]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-12-02-data-analyst-portfolio-retail-data-science]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-12-02-as-is-to-be-ai-harness-secure-rag]], [[2026-12-03-systematic-ai-backend-solo-work]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-13-ai-architectural-obsolescence-caer]]
---

# Agentic Harness — จากเรียก LLM ครั้งเดียว สู่วงทำงานที่ตรวจและแก้ตัวเองได้

**Infographic:** [agentic-harness-infographic.html](../assets/agentic-harness-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/7TyG8bZaCgt4op3qBoQzVE) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [agentic-harness-replica.html](../assets/agentic-harness-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/EMvJgkgEtP5cdyrgYU5rB7) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

> **คำถามที่เรื่องนี้ตอบ:** ทำไม AI ที่ตอบเก่งตอนลองเล่น พอเอาไปใช้กับงานจริงกลับตอบไม่ครบ ตอบผิด หรือหลุดขั้นตอน แล้วต้องเพิ่มอะไรรอบตัวมัน

## เข้าใจใน 2 นาที
ลองนึกถึงฝ่ายบัญชีเจ้าหนี้ที่ให้ AI อ่านใบแจ้งหนี้ PDF แล้วกรอกเป็นตารางก่อนบันทึกเข้า SAP ถ้าส่งไปถามโมเดลครั้งเดียวแล้วเอาคำตอบไปใช้เลย บางใบจะได้ยอดรวมไม่ตรงกับรายการ บางใบลืมบรรทัด VAT และบางใบเลขผู้เสียภาษีหายไปหนึ่งหลัก ไม่มีใครรู้จนกระทั่งปิดงบ (ตัวอย่างสมมติ)

แก่นของเรื่องคือ อย่าเรียก LLM ครั้งเดียวแล้วจบ ให้มีชั้นควบคุมเรียกว่า agentic harness (ชั้นที่คุมวิธีเรียกโมเดล ตรวจผล และสั่งให้ลองใหม่) คั่นระหว่างแอปกับโมเดล ชั้นนี้เตรียมคำสั่งและบริบท เรียกโมเดล ตรวจคำตอบ ถ้าไม่ผ่านก็แก้คำสั่งแล้วเรียกใหม่ ผ่านเมื่อไรจึงส่งให้ผู้ใช้ เหมือนพนักงานใหม่ที่มีหัวหน้าตรวจงานก่อนส่งลูกค้า โมเดลคือคนเขียนคำตอบ ส่วน harness คือระบบที่ทำให้คำตอบเชื่อถือได้

### 3 เรื่องที่ต้องจำ
1. **มีคนคุมงาน (executor) ไม่ใช่แค่ส่งคำถาม** — executor (ตัวคุมการทำงาน) ตั้งคำสั่ง กำหนดรูปแบบคำตอบเป็นตาราง ใส่ประวัติที่ต้องใช้ และตั้งเวลาหมดกับเพดานจำนวนรอบ · *ในฉากของเรา:* สั่งให้ตอบเป็นตารางคอลัมน์ตายตัว: เลขผู้เสียภาษี รายการ ยอดก่อน VAT ยอด VAT ยอดรวม
2. **ตรวจทุกคำตอบก่อนปล่อย** — ถามสามข้อ: ถูกไหม ครบไหม ตรงข้อกำหนดไหม ข้อไหนตรวจด้วยกติกาได้ ให้ตรวจด้วยกติกา ไม่ให้โมเดลตรวจตัวเอง · *ในฉากของเรา:* ยอดแต่ละรายการรวมกันเท่ายอดรวมไหม เลขผู้เสียภาษีครบ 13 หลักไหม มีบรรทัด VAT ไหม
3. **ไม่ผ่านก็ลองใหม่ด้วยคำสั่งที่ดีขึ้น และรู้ว่าเมื่อไรต้องหยุด** — รอบสอง (Pass 2) บอกโมเดลว่าผิดตรงไหน แล้วเรียกใหม่พร้อมบริบทที่อัปเดต ครบเพดานรอบแล้วยังไม่ผ่านให้ส่งคนตรวจ · *ในฉากของเรา:* "ยอดรวมไม่ตรง 1,070 บาท ตรวจบรรทัดค่าขนส่งอีกครั้ง" ลองได้สามรอบ ไม่ผ่านส่งเจ้าหน้าที่บัญชี

**คำช่วยจำ:** คุม · ตรวจ · ลองใหม่ (แล้วรู้จักหยุด)

### ระวัง
- การให้โมเดลตรวจคำตอบตัวเองอย่างเดียวช่วยได้น้อย งานวิจัยพบว่าโมเดลแก้เหตุผลของตัวเองได้ไม่ดีถ้าไม่มีข้อมูลป้อนกลับจากภายนอก ตัวตรวจที่ดีคือกติกา เครื่องคิดเลข หรือระบบต้นทาง
- ทุกรอบที่ลองใหม่มีต้นทุนและเวลา ต้องมีเพดานรอบและทางออกไปหาคน

### เล่าต่อใน 1 นาที
> AI ที่ตอบเก่งตอนลองเล่น ไม่ได้แปลว่าพร้อมใช้งานจริง ลองนึกถึง AI ที่อ่านใบแจ้งหนี้ให้ฝ่ายบัญชี ถ้าเรียกครั้งเดียวแล้วใช้เลย บางใบยอดไม่ตรง บางใบ VAT หาย ทางแก้คือใส่ชั้นที่เรียกว่า harness ไว้รอบโมเดล เรื่องแรก มันคุมว่าจะสั่งอะไร ตอบรูปแบบไหน และให้ลองได้กี่รอบ เรื่องที่สอง มันตรวจทุกคำตอบด้วยกติกาที่ตรวจได้จริง เช่น ยอดรวมต้องเท่ากับผลบวก เรื่องสุดท้าย ไม่ผ่านก็บอกว่าผิดตรงไหนแล้วให้ลองใหม่ ถ้ายังไม่ผ่านก็ส่งคน AI ในองค์กรคุณ มีใครตรวจคำตอบก่อนเอาไปใช้หรือยัง

### ทำพรุ่งนี้
เจ้าของงานที่ใช้ AI อยู่ เขียนเกณฑ์ "คำตอบที่ใช้ได้" สามข้อที่ตรวจด้วยกติกาได้ แล้วนับว่าคำตอบสัปดาห์ที่ผ่านมาผ่านกี่เปอร์เซ็นต์

---

## เจาะลึก

### โครงของต้นฉบับ
Client → API Server (Backend) → **[Agentic Harness:** Executor → LLM Call → Evaluate Response → Yes: Final Response · No: retry with new instructions → Executor**]** → Response to Client

| ส่วน | หน้าที่ |
|---|---|
| Executor + Execution Strategy | ตั้งคำสั่ง · retry logic (Pass 1 → Pass 2) · timeout และการตรวจ · เก็บความจำ · รักษาประวัติบริบท |
| Evaluate Response | ถูกไหม · ครบไหม · ตรงข้อกำหนดไหม |
| Key Capabilities | คำสั่งแบบปรับได้ · ตรวจหลายชั้น · timeout และ guardrails · เก็บความจำ · บริบทแบบมีโครงสร้าง (ตาราง รูปแบบ) |

ป้ายตรงตัวอยู่ใน "ถ้อยคำจากต้นฉบับ"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| เรียก LLM API อย่างเดียวไม่พอสำหรับ agent ที่เชื่อถือได้ | ความเสี่ยงไม่ได้อยู่ที่โมเดลอย่างเดียว แต่อยู่ที่ไม่มีใครตรวจ |
| harness เป็นชั้น orchestration ระหว่างแอปกับ LLM | วางเป็นของกลาง ใช้ซ้ำได้หลาย use case |
| ไม่ผ่านให้ปรับคำสั่งและบริบทแล้วเรียกใหม่ | คำสั่งรอบสองต้องบอกว่าผิดตรงไหน ไม่ใช่แค่ "ลองอีกที" |
| สร้าง agent ไม่ใช่แค่เลือกโมเดลหรือเขียน prompt ให้ดีขึ้น | งบควรมีส่วนของการตรวจและการคุมการทำงาน |

### มุมวิพากษ์
- ภาพไม่บอกว่าใครหรืออะไรเป็นคนตรวจ ถ้าใช้ LLM ตรวจตัวเองอย่างเดียว ผลมักไม่ดีขึ้น (Huang et al., 2023) ควรใช้ตัวตรวจภายนอก
- วงในภาพไม่มีทางออกเมื่อลองซ้ำไม่ผ่าน ไม่มีเพดานรอบ และไม่ส่งต่อให้คน แม้ข้อความจะพูดถึง timeout ก็ตาม (ความเห็น)
- ชื่อ "Case Study" แต่ไม่มีเคสจริงหรือตัวเลขผล เป็นแบบอธิบายแนวคิด
- งานที่ขั้นตอนตายตัว ใช้ workflow กับการตรวจ schema ธรรมดาก็พอ ไม่ต้องมีวงแบบ agent

### นำไปใช้
- **เจ้าของงานธุรกิจ** เขียนเกณฑ์ "ผ่าน" ที่ตรวจได้ · วัด % คำตอบผ่านรอบแรก และ % ผ่านหลังลองใหม่ (ต้องวัด baseline ก่อน)
- **ทีม AI platform** ทำ harness เป็นของกลาง มีเพดานรอบ timeout และ log ทุกรอบ · วัดจำนวนรอบเฉลี่ยและต้นทุนต่องานที่สำเร็จ
- **หัวหน้าหน่วยงาน** กำหนดคนรับงานที่ไม่ผ่าน และเวลาที่ต้องตอบ · วัดจำนวนงานที่ส่งให้คนและเวลาปิดงาน

### คนฟังอาจถาม
- **ถาม (เข้าใจ):** ต่างจาก guardrails ยังไง → **ตอบ:** guardrails กันสิ่งที่ห้ามทำ ส่วน harness คุมทั้งวง: สั่ง เรียก ตรวจ ลองใหม่ และส่งต่อ guardrails เป็นชิ้นหนึ่งใน harness
- **ถาม (ท้าทาย):** โมเดลเก่งขึ้นเรื่อย ๆ ยังต้องมีไหม → **ตอบ:** ต้อง เพราะงานจริงมีกติกาขององค์กรที่โมเดลไม่รู้ และต้องมีหลักฐานว่าผ่านการตรวจ
- **ถาม (เริ่มยังไง):** เริ่มตรงไหน → **ตอบ:** งานเดียวที่ตรวจด้วยกติกาได้ชัด เช่น ยอดรวมต้องตรง เขียนตัวตรวจก่อน แล้วค่อยเพิ่มการลองใหม่ (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Executor (agent harness) | ส่วนของ harness ที่เตรียมคำสั่ง บริบท รูปแบบคำตอบ และกลยุทธ์การลองใหม่ ก่อนเรียกโมเดลแต่ละรอบ | หัวหน้าที่สั่งงานพร้อมแบบฟอร์มและกำหนดส่ง | คุมคุณภาพและต้นทุนของการเรียกโมเดลจากจุดเดียว | กำหนดตารางคอลัมน์ตายตัวและเพดานสามรอบ | ใส่ทุกอย่างในคำสั่งจน context ล้น |
| Response validation | การตรวจคำตอบก่อนปล่อย: ถูก ครบ ตรงข้อกำหนด | หัวหน้าตรวจงานก่อนส่งลูกค้า | ลดงานผิดที่หลุดไปถึงลูกค้าหรือระบบบัญชี | ยอดรายการรวมกันต้องเท่ายอดรวม | ให้โมเดลตรวจตัวเองอย่างเดียว |
| Retry with updated instructions (Pass 1 → Pass 2) | เมื่อไม่ผ่าน เรียกโมเดลใหม่พร้อมบอกว่าผิดตรงไหนและบริบทที่อัปเดต | ครูตรวจการบ้านแล้ววงจุดผิดให้แก้ | เพิ่มอัตราผ่านโดยไม่ต้องให้คนแก้เอง | "ยอดไม่ตรง ตรวจบรรทัดค่าขนส่ง" | ลองซ้ำด้วยคำสั่งเดิม หรือไม่มีเพดานรอบ |
| Intrinsic vs external self-correction | แก้ตัวเองจากการคิดซ้ำของโมเดลเอง เทียบกับแก้จากข้อมูลป้อนกลับภายนอก (ผลรันโค้ด เครื่องคิดเลข ระบบต้นทาง) | ตรวจข้อสอบตัวเองในหัว กับเทียบเฉลย | ตัวตรวจภายนอกเชื่อถือได้กว่า | ใช้ผลบวกจริงแทนถามโมเดลว่า "แน่ใจไหม" | เชื่อว่าโมเดลจะเห็นข้อผิดของตัวเองได้เสมอ |

**คำที่มีอยู่แล้ว:** [[glossary#Harness (agent harness / model setup)]] — harness แบบวงตรวจและลองใหม่ · [[glossary#Reflection (agent)]] · [[glossary#Fallback model]] · [[glossary#Guardrail]] · [[glossary#Agent loop]] · [[glossary#Exit condition (agent loop)]]

## ทบทวนความจำ
1. ทำไมเรียก LLM ครั้งเดียวไม่พอสำหรับงานจริง → คำตอบอาจไม่ครบ ผิด หรือหลุดขั้นตอน และไม่มีใครตรวจก่อนใช้
2. executor ทำอะไร → ตั้งคำสั่ง บริบท รูปแบบคำตอบ timeout และกลยุทธ์ลองใหม่ก่อนเรียกโมเดล
3. ขั้นตรวจถามอะไรสามข้อ → ถูกไหม ครบไหม ตรงข้อกำหนดไหม
4. Pass 2 ต่างจากเรียกซ้ำธรรมดาอย่างไร → บอกโมเดลว่าผิดตรงไหนและอัปเดตบริบท
5. กับดักของวงตรวจแล้วลองใหม่คืออะไร → ให้โมเดลตรวจตัวเองอย่างเดียว และไม่มีเพดานรอบหรือทางส่งต่อให้คน

## เชื่อมโยง
- [[2026-12-02-agentic-memory-short-long-term]] — harness ตัวเดียวกันนี้คุมความจำ ภาพนี้เน้นวงตรวจและลองใหม่
- [[2026-12-01-what-is-agentic-ai-loop]] — ขั้น Evaluate และ Update plan ในวง agent คือวงตรวจและลองใหม่ของภาพนี้
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — ชั้น verification ลด hallucination ภาพนี้แสดงจุดที่มันวางอยู่
- [[2026-12-01-ai-guardrails-working-layers]] — guardrails เป็นชิ้นหนึ่งใน harness
- [[2026-11-23-nine-ai-concepts-before-buying]] — harness เป็นหนึ่งในคำที่ต้องเข้าใจก่อนซื้อ
- [[2026-11-17-enterprise-ai-orchestration-engine]] — orchestration engine ระดับองค์กร ใหญ่กว่า harness ของ agent ตัวเดียว
- [[2026-12-02-data-analyst-portfolio-retail-data-science]] — หลักเดียวกัน: LLM เสนอ แต่ตัวเลขและข้อจำกัดให้โมเดลหรือ solver ตัดสิน
- [[2026-12-02-agent-evolution-mcp-api-identity]] — harness ด้านวงตรวจและลองใหม่ ภาพ 2 ขยายเป็นงบ sandbox สิทธิ์ ตัวตน และ audit
- [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — harness และสถาปัตยกรรม agent องค์กร
- [[2026-12-03-systematic-ai-backend-solo-work]] — กติกา ความจำ และจุดตรวจอยู่นอกโมเดล คือ harness ระดับคนเดียว
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — ตัวตรวจภายนอกเชื่อได้กว่าให้โมเดลตรวจตัวเอง ตรงกับ Goal achieved? ในภาพนี้
- [[2026-12-13-ai-architectural-obsolescence-caer]] — ชั้นคุมระหว่างแอปกับ LLM

## ภาคผนวก
### โครงสร้างภาพ
- แถวบนสี่กล่อง: ปัญหา (แดง) → แนวคิด → นิยาม → ความสามารถ (เขียว) · แถวกลาง: flow จากซ้ายไปขวาโดยกรอบประ "Agentic Harness" ล้อมวง executor–LLM–evaluate และมีกล่องขั้นตอน 5 ข้อทางขวา · แถวล่าง: ทำไม · use case · ข้อสรุป
- ข้อความหลักอยู่ที่ Key Takeaway: จากเรียกครั้งเดียวเป็นวงที่ทนทาน · ภาพเพิ่มกล่อง Evaluate กับ Execution Strategy ซึ่งโพสต์อธิบายเป็นข้อความ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| "Harness engineering" เป็นแนวคิดที่ผู้พัฒนาโมเดลรายใหญ่ใช้จริง | ✅ Anthropic มีบทความวิศวกรรมเรื่อง harness สำหรับ agent ที่ทำงานยาว · O'Reilly มีบทความเรื่อง agent harness engineering | [Anthropic Engineering](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) (ต้นทาง) · [O'Reilly Radar](https://www.oreilly.com/radar/agent-harness-engineering/) (สื่อ) |
| วงตรวจแล้วแก้ตัวเองทำให้น่าเชื่อถือขึ้น | ⚠️ ขึ้นกับตัวตรวจ: งานวิจัยพบว่าการแก้เหตุผลด้วยตัวโมเดลเองอย่างเดียวมักไม่ดีขึ้น แต่ข้อมูลป้อนกลับภายนอกที่ถูกต้องช่วยได้ | [Huang et al., arXiv 2310.01798](https://arxiv.org/abs/2310.01798) (งานวิจัย, ICLR 2024) |
| ภาพเป็น "case study" | ℹ️ ไม่มีบริษัท ข้อมูล หรือผลวัด เป็นแบบอธิบายแนวคิด | — |

### แหล่งอ้างอิง
- ภาพ "Agentic Harness – Case Study" และโพสต์ LinkedIn ที่ผู้ใช้วางมา ผู้เขียนไม่ระบุ
- ลิงก์ในตารางตรวจข้อเท็จจริง

## ถ้อยคำจากต้นฉบับ
**หัวเรื่องภาพ:** Agentic Harness – Case Study · A dynamic safety layer for reliable, correct and actionable AI agents. · ป้ายมุมขวา: From a single LLM call to a smart, resilient agent loop.
**หัวเรื่องโพสต์:** Understanding Agentic Harness Engineering: Beyond a Simple LLM Call

**ป้ายในภาพ (ตรงตัว ตามลำดับการอ่าน):**
- **The Problem:** A direct LLM call isn't enough. In real-world tasks, the model can: Give incomplete or wrong answers · Hallucinate or miss steps · Fail due to complex instructions
- **The Idea:** Use an Agentic Harness – a dynamic executor that runs the model in a loop, with checks, retries and context control.
- **What is an Agentic Harness?** A dynamic layer that orchestrates the LLM with instructions, validation and fallback strategies to get reliable output.
- **Key Capabilities:** Dynamic Instructions (e.g. Retry / Fix) · Multi-Checks & Validation · Timeout & Guardrails · Memory Preservation · Structured Context (Tables / Format)
- **End-to-End Flow:** Client (User / App) → API Server (Backend) → Agentic Harness [Executor (Dynamic Harness) → LLM Call (with updated context) → Evaluate Response: Is it correct? · Is it complete? · Meets constraints? → No (Retry with new instructions) → Executor · Yes → Final Response (Reliable Output)] → Response to Client
- **Execution Strategy:** Set instructions · Retry logic (Pass 1 → Pass 2) · Timeouts & Checks · Preserve Memory · Maintain Context History
- **Step-by-Step Flow:** 1 Client sends a request to the backend · 2 Backend invokes the Agentic Harness · 3 Executor runs the LLM with proper instructions · 4 Response is validated; if not perfect, the loop repeats (with updated context) · 5 Once successful, the final output is returned to the client
- **Why an Agentic Harness?** Reliability & Accuracy · Self-Correction (Retry Logic) · Controlled Execution · Better Context Management
- **Real-World Use Cases:** Enterprise AI Assistants (Docs, Reports, Analytics) · Complex Workflows (Research, Multi-step Tasks) · Production Systems (Safety, Monitoring, Fallbacks)
- **Key Takeaway:** An Agentic Harness turns a single LLM call into a robust, iterative agent loop

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `calling an LLM API is not enough to build a reliable AI agent` — แปล: เรียก LLM API อย่างเดียวไม่พอจะได้ agent ที่เชื่อถือได้
2. `an execution layer that manages how an agent thinks, acts, validates and recovers from failures` — แปล: ชั้นที่คุมการคิด ลงมือ ตรวจ และฟื้นจากความล้มเหลว
3. `an orchestration layer between the application and the LLM` — แปล: ชั้นคุมการทำงานที่อยู่ระหว่างแอปกับ LLM
4. `Retry Loop: update instructions and context, then execute again` — แปล: ไม่ผ่านให้ปรับคำสั่งและบริบทแล้วรันใหม่
5. `Failure recovery and self-correction loops` — แปล: วงฟื้นจากความล้มเหลวและแก้ตัวเอง
6. `not just about choosing a better model or writing a better prompt … designing a better execution architecture` — แปล: ไม่ใช่แค่เลือกโมเดลหรือเขียน prompt ให้ดีขึ้น แต่คือออกแบบสถาปัตยกรรมการทำงาน

**อ้างตรง:** "An LLM generates responses, but the harness manages the execution process"

**อ้างอิง:** ผู้เขียนไม่ระบุ · "Understanding Agentic Harness Engineering: Beyond a Simple LLM Call" (โพสต์ LinkedIn) และภาพ "Agentic Harness – Case Study" · ไม่มีลิงก์ (ผู้ใช้วางมา) · บันทึก 2 ธ.ค. 2026
