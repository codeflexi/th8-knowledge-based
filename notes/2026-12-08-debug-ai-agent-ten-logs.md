---
title: Debug AI agent — สิบอย่างที่ต้อง log เพื่อรู้ว่า agent พลาดตรงไหน
source: Debug Your AI Agent — 10 things to log when your AI agent does something unexpected — Aditya Santhanam (ภาพมีโลโก้ Thunai) — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#AI-agent, #observability, #debugging, #LLMOps]
related: [[2026-11-24-ai-agents-rag-plus-observability]], [[2026-12-08-agent-devops-eight-stages]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-12-08-ai-security-operating-flow]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-12-08-agenticrag-multi-tenant-support-platform]], [[2026-12-09-agent-durability-eleven-concepts]]
---

# Debug AI agent — สิบอย่างที่ต้อง log เพื่อรู้ว่า agent พลาดตรงไหน

**Replica TH8 theme:** [2026-12-08-debug-ai-agent-ten-logs-th8.html](../assets/2026-12-08-debug-ai-agent-ten-logs-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-debug-ai-agent-ten-logs-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** agent ตอบผิดหรือทำสิ่งแปลก ๆ แล้วเราจะรู้ได้อย่างไรว่าพลาดที่ขั้นไหน

## เข้าใจใน 2 นาที
ฝ่ายจัดซื้อใช้ agent ร่างใบสั่งซื้อ วันหนึ่งมันร่าง PO ราคาเหล็กเส้นแพงกว่าสัญญา ทีมเห็นแค่ผลสุดท้ายว่าผิด แต่ไม่รู้ว่าผิดเพราะคำสั่งตั้งต้น เพราะโมเดลเพิ่งเปลี่ยนรุ่น เพราะค้นได้สัญญาปีที่แล้ว หรือเพราะเครื่องมือดึงราคาตอบช้าจนมันลองใหม่แล้วได้ค่าเก่า สุดท้ายต้องเดา (ตัวอย่างสมมติ)

แก่นคือ debug agent ได้ก็ต่อเมื่อย้อนดูได้ทั้งเส้นทาง ตั้งแต่คำถามที่รับเข้ามา จนถึงทุกขั้นที่มันทำ เหมือนกล้องหน้ารถ ตอนรถชนเราไม่ได้ดูแค่รอยบุบ แต่ย้อนดูว่าก่อนชนเกิดอะไรขึ้นทีละวินาที observability (การมองเห็นการทำงานภายในระบบ) ของ agent ก็คือกล้องหน้ารถนี้

### 3 เรื่องที่ต้องจำ
1. **จดสิ่งที่ป้อนเข้าและบริบท** — คำถามผู้ใช้ คำสั่งระบบ รุ่นและค่าตั้งของโมเดล prompt ที่ส่งจริง และเอกสารที่ค้นได้ · *ในฉากของเรา:* log ของเอกสารที่ค้นได้บอกทันทีว่า agent หยิบสัญญาปีที่แล้วมาใช้
2. **จดสิ่งที่ทำและจุดที่พัง** — เครื่องมือที่เรียก ผลที่เครื่องมือตอบ ลำดับขั้น ข้อผิดพลาดและการลองใหม่ และเวลา token ค่าใช้จ่ายของแต่ละขั้น · *ในฉากของเรา:* เห็นว่าเครื่องมือราคา timeout สองครั้ง แล้ว agent ใช้ค่าจาก cache เก่า
3. **log เองก็ต้องปลอดภัย** — ปิดข้อมูลส่วนบุคคล จำกัดคนเข้าถึง กำหนดอายุการเก็บ และเฝ้าดูความล้มเหลว ก่อนขึ้นระบบจริง · *ในฉากของเรา:* log มีราคาสัญญาและชื่อผู้ขาย ต้องให้เฉพาะทีมที่เกี่ยวข้องเปิดได้

**คำช่วยจำ:** เข้ามาอะไร · ทำอะไร · เก็บอย่างปลอดภัย

### ระวัง
- เป้าหมายคือเก็บพอให้ย้อนรอยได้ ไม่ใช่เก็บทุกอย่าง log ที่มากเกินไปแพง และเพิ่มความเสี่ยงข้อมูลรั่ว

### เล่าต่อใน 1 นาที
> agent ที่ตอบผิดไม่น่ากลัวเท่า agent ที่ตอบผิดแล้วเราไม่รู้ว่าทำไมครับ อย่าง agent จัดซื้อที่ร่าง PO ราคาเกินสัญญา ถ้าเห็นแค่ผลสุดท้าย ก็ต้องเดา เรื่องแรก จดสิ่งที่ป้อนเข้า ทั้งคำถาม คำสั่ง รุ่นโมเดล และเอกสารที่ค้นได้ เรื่องที่สอง จดทุกขั้นที่มันทำ เครื่องมือที่เรียก ผลที่ได้ จุดที่พังและลองใหม่ เรื่องสุดท้าย log มีข้อมูลสำคัญ ต้องปิดข้อมูลส่วนตัวและคุมคนเปิด agent ของเราวันนี้ ย้อนดูได้ไหมว่าพลาดที่ขั้นไหน

### ทำพรุ่งนี้
ทีมที่ดูแล agent เปิด trace ของงานที่ผิดล่าสุดหนึ่งงาน แล้วเช็กว่ามีครบสิบอย่างหรือยัง

---

## เจาะลึก
### โครงของต้นฉบับ
5 กลุ่ม 10 ข้อ: Capture the input (1–3) → Trace the context (4–5) → Track the actions (6–7) → Find the failures (8–9) → Measure performance (10) · แถบ Before you deploy 4 ข้อ (ป้ายตรงตัวดูที่ "ถ้อยคำจากต้นฉบับ")

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Model name, version and settings | เปลี่ยนรุ่นโมเดลคือการเปลี่ยนระบบ ต้องผูก log กับเวอร์ชันเสมอ (อนุมาน) |
| Which documents and sources were retrieved? | ปัญหา agent จำนวนมากมาจากการค้นผิด ไม่ใช่โมเดลคิดผิด (ความเห็น) |
| Errors & Retries | การลองใหม่เงียบ ๆ อาจทำให้ action ซ้ำ เช่น ส่งอีเมลสองครั้ง ต้องดูคู่กับ tool call (อนุมาน) |
| capture enough context | เก็บ "พอ" ต้องนิยามตามความเสี่ยงของงาน งานแตะเงินเก็บละเอียดกว่า (ความเห็น) |

### มุมวิพากษ์
- รายการเป็นมุมวิศวกร ยังขาด "ใครเป็นคนอนุมัติ" กรณี agent ที่มีคนอนุมัติบางขั้น ซึ่งสำคัญต่อการตรวจสอบย้อนหลัง
- ไม่ได้พูดถึงมาตรฐานกลาง เช่น OpenTelemetry GenAI conventions ที่ทำให้ log จากหลายเครื่องมืออ่านร่วมกันได้
- การเก็บ prompt เต็มขัดกับการลดข้อมูลส่วนบุคคล ต้องเลือกระหว่างเก็บเต็มแต่คุมเข้ม หรือเก็บแบบปิดบังแล้วย้อนได้น้อยลง
- ภาพมีโลโก้บริษัทผู้ขาย มุมมองอาจเอียงไปทางการซื้อเครื่องมือ observability

### นำไปใช้
- **เจ้าของ agent** · ตัดสินว่างานไหนต้อง log ละเอียดระดับทุก tool call · วัดเวลาหาสาเหตุของเหตุผิดพลาด (ต้องวัดก่อน)
- **ทีม platform** · ตัดสินรูปแบบ log กลางให้ทุก agent ใช้ · วัดสัดส่วน agent ที่ส่ง trace ครบสิบอย่าง
- **ทีมคุ้มครองข้อมูล** · ตัดสินอายุการเก็บและสิทธิ์เปิด log · วัดจำนวน log ที่มีข้อมูลส่วนบุคคลไม่ถูกปิด

### คนฟังอาจถาม
- *ต่างจาก log ระบบทั่วไปยังไง* — ต้องเก็บสิ่งที่โมเดลเห็นและสิ่งที่ค้นได้ด้วย เพราะผลเปลี่ยนตามบริบท ไม่ใช่ตามโค้ดอย่างเดียว
- *เก็บ prompt ทั้งหมดไม่ผิดกฎข้อมูลส่วนบุคคลเหรอ* — ต้องปิดข้อมูลส่วนตัวและคุมสิทธิ์ ภาพก็ใส่ไว้เป็นเงื่อนไขก่อนขึ้นระบบ
- *เริ่มยังไง* — เลือก agent ที่แตะเงินหรือลูกค้าก่อน ให้ทีม platform วางรูปแบบ log กลาง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Execution trace | บันทึกลำดับขั้นทั้งหมดที่ agent ทำในงานหนึ่ง | กล้องหน้ารถของ agent | ย้อนหาจุดพลาดได้ ไม่ต้องเดา | ค้น → เรียกราคา → timeout → ใช้ cache | มี trace แต่ไม่ผูกกับรุ่นโมเดล |
| Tool call | การที่ agent เรียกใช้ระบบหรือ API ภายนอก | มือของ agent | จุดที่ agent ส่งผลต่อระบบจริง | ดึงราคาจาก ERP | log แค่ว่าเรียก ไม่ log ว่าได้อะไรกลับมา |
| Retrieved data | เอกสารหรือข้อมูลที่ agent ค้นมาใช้ตอบ | วัตถุดิบที่หยิบมา | ต้นเหตุสำคัญของคำตอบผิด | สัญญาปีที่แล้ว | ไม่เก็บว่าเป็นเอกสารเวอร์ชันไหน |
| Retention policy | กติกาว่าจะเก็บ log นานเท่าไร | วันหมดอายุของ log | คุมต้นทุนและความเสี่ยงข้อมูล | เก็บ 90 วัน (ตัวอย่างสมมติ) | สั้นเกินจนสืบเหตุย้อนหลังไม่ได้ |

**คำที่มีอยู่แล้ว:** [[glossary#Observability]] — ภาพนี้คือรายการขั้นต่ำสำหรับ agent

## ทบทวนความจำ
1. ทำไมดูแค่ผลสุดท้ายแล้ว debug agent ไม่ได้ → ความผิดอาจมาจากคำสั่ง รุ่นโมเดล การค้น หรือเครื่องมือ ต้องย้อนดูทั้งเส้นทาง
2. ฝั่ง "สิ่งที่ป้อนเข้า" มีอะไรบ้าง → คำถามผู้ใช้ คำสั่งระบบ ค่าตั้งโมเดล prompt + บริบท เอกสารที่ค้นได้
3. ฝั่ง "สิ่งที่ทำ" มีอะไรบ้าง → tool call ผลที่ตอบ ลำดับขั้น ข้อผิดพลาด/ลองใหม่ เวลา token ค่าใช้จ่าย
4. ก่อนขึ้นระบบต้องทำอะไรกับ log → ปิดข้อมูลส่วนตัว จำกัดสิทธิ์ ตั้งอายุการเก็บ เฝ้าดูความล้มเหลว
5. กับดักของ "log ทุกอย่าง" → แพงและเสี่ยงรั่ว เป้าหมายคือพอให้ย้อนรอยได้

## เชื่อมโยง
- [[2026-11-24-ai-agents-rag-plus-observability]] — observability ของระบบที่ agent ใช้ทำงาน ส่วนโน้ตนี้คือ observability ของตัว agent เอง
- [[2026-12-08-agent-devops-eight-stages]] — ขั้น observability ในวงจร Agent DevOps ใช้รายการสิบอย่างนี้ได้ตรง
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — trace ทั้งเส้นเป็นหนึ่งในสามเสาของ AgentOps
- [[2026-12-08-ai-security-operating-flow]] — log เหล่านี้ไหลเข้า AI Telemetry Hub ให้ AI SOC ใช้
- [[2026-11-17-enterprise-ai-data-leak-points]] — log และ trace เป็นจุดรั่วของข้อมูลที่ต้องคุม
- [[2026-12-08-agenticrag-multi-tenant-support-platform]] — log ที่ต้องเก็บเพื่อแยกว่าพลาดที่ค้นหรือที่ตอบ
- [[2026-12-09-agent-durability-eleven-concepts]] — log ที่ต้องเก็บเพื่อดูว่าฟื้นถูกไหม

## ภาคผนวก
### โครงสร้างภาพ
หัวใหญ่ซ้ายบน รูปคนขวา · สองกล่องบน (1–3, 4–5) · สามกล่องกลาง (6–7, 8–9, 10) · แถบส้มอ่อน Before you deploy 4 ไอคอน · แถบน้ำเงินล่าง follow

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| มีมาตรฐานกลาง OpenTelemetry สำหรับ span ของ agent, tool call และ token usage (ยังอยู่ในสถานะ Development) | ✅ ยืนยัน | มาตรฐานเปิด: [OpenTelemetry GenAI agent spans](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-agent-spans/), [GenAI attributes](https://opentelemetry.io/docs/specs/semconv/attributes-registry/gen-ai/) |
| ตำแหน่งงานของ Aditya Santhanam / ความเกี่ยวข้องกับ Thunai | ⚠️ ยังไม่ได้ตรวจ | ภาพมีโลโก้ ไม่ได้ระบุตำแหน่ง |

### แหล่งอ้างอิง
- Aditya Santhanam, "Debug Your AI Agent" (โพสต์ + ภาพ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: DEBUG YOUR AI AGENT · 10 THINGS TO LOG WHEN YOUR AI AGENT DOES SOMETHING UNEXPECTED · logo: thunai "SAFER AI STRONGER TOMORROW"
- CAPTURE THE INPUT: 1. User Input — What did the user ask? · 2. System Instructions — Which rules guided the agent? · 3. Model Configuration — Model name, version and settings.
- TRACE THE CONTEXT: 4. Prompt & Context — What information reached the model? · 5. Retrieved Data — Which documents and sources were retrieved?
- TRACK THE ACTIONS: 6. Tool Calls — Which tools did the agent use? · 7. Tool Responses — What did each tool return?
- FIND THE FAILURES: 8. Execution Trace — What steps did the agent take? · 9. Errors & Retries — Where did execution fail? How many retries?
- MEASURE PERFORMANCE: 10. Performance Metrics — Track latency, token usage and cost.
- BEFORE YOU DEPLOY: Mask sensitive data · Restrict log access · Set retention policies · Monitor failures
- Footer: FOLLOW ADITYA SANTHANAM FOR MORE AI ENGINEERING INSIGHTS.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `not knowing why it happened` — แปล: ปัญหาใหญ่กว่าคำตอบผิด คือไม่รู้ว่าผิดเพราะอะไร
2. `Without proper observability, debugging becomes guesswork` — แปล: ไม่มี observability การ debug คือการเดา
3. `logs should also protect sensitive information` — แปล: log ต้องปกป้องข้อมูลสำคัญด้วย
4. `capture enough context to understand what happened` — แปล: เก็บบริบทพอให้เข้าใจว่าเกิดอะไร

**อ้างตรง:** "Without proper observability, debugging becomes guesswork."
**อ้างอิง:** Aditya Santhanam · Debug Your AI Agent · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
