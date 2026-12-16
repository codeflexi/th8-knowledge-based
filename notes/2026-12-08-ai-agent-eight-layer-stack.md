---
title: AI agent ระดับ production แปดชั้น — ชั้นแรกได้ demo อีกเจ็ดชั้นพาไป production
source: Production-ready AI agent as an 8-layer stack — ผู้เขียนไม่ระบุในภาพ (มีเครื่องหมายคล้ายภาพสร้างด้วย AI) — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#agent-stack, #RAG, #MCP, #guardrails, #observability]
related: [[2026-12-08-production-agentic-reference-architecture]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-12-08-anatomy-of-an-ai-agent]], [[2026-12-09-ai-engineer-roadmap-eight-layers]], [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]], [[2026-12-14-eight-caching-strategies]]
---

# AI agent ระดับ production แปดชั้น — ชั้นแรกได้ demo อีกเจ็ดชั้นพาไป production

**Replica TH8 theme:** [2026-12-08-ai-agent-eight-layer-stack-th8.html](../assets/2026-12-08-ai-agent-eight-layer-stack-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ai-agent-eight-layer-stack-th8.html)

**Replica รวม 4 ภาพ:** [2026-12-08-ai-agent-demo-to-production-th8.html](../assets/2026-12-08-ai-agent-demo-to-production-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ai-agent-demo-to-production-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทีมทำ agent ที่ต่อ LLM ได้แล้ว ยังขาดอะไรอีกก่อนเปิดให้คนในองค์กรใช้จริง

## เข้าใจใน 2 นาที
ทีม IT ของโรงพยาบาลเอกชนทำ agent ช่วยตอบคำถามพนักงานเรื่องสวัสดิการ เรียก API ของโมเดลได้ภายในวันเดียว demo ผ่าน แต่พอจะเปิดใช้จริง คำถามตามมาเป็นชุด: agent รู้ไหมว่าห้ามตอบเรื่องอะไร ตอบจากคู่มือฉบับล่าสุดไหม เปิดใบลาในระบบ HR ได้ไหม พนักงานคนหนึ่งจะเห็นข้อมูลเงินเดือนคนอื่นไหม ถ้ามีคนพิมพ์คำสั่งแฝงจะทำอย่างไร ค่าใช้จ่ายเดือนละเท่าไร และถ้าตอบผิดจะรู้ได้ยังไง (ตัวอย่างสมมติ)

แก่นคือ **agent ระดับ production เป็นกองแปดชั้น** ชั้น 01 API Call ให้แค่ demo ชั้น 02–08 พาไป production: 02 System Prompt (บทบาท กติกา ขอบเขต) · 03 RAG (ตอบจากความรู้ภายในที่เป็นปัจจุบัน) · 04 MCP Tools (ต่อแอปภายนอกแบบมาตรฐานเพื่อลงมือทำ) · 05 RBAC + OAuth (เห็นเฉพาะที่ผู้ใช้มีสิทธิ์) · 06 Guardrails (ตรวจขาเข้าขาออก กันคำสั่งแฝงและข้อมูลส่วนบุคคล) · 07 Cache + Router (ลดเวลาและค่า token) · 08 Observability (trace, latency, cost, eval)

### 3 เรื่องที่ต้องจำ
1. **ชั้นล่างทำให้ agent ฉลาดและลงมือได้** — 02 กำหนดบทบาท 03 ให้ความรู้ที่ถูก 04 ให้มือ · *ในฉากของเรา:* agent ตอบจากคู่มือสวัสดิการฉบับล่าสุด และเปิดใบลาผ่าน MCP tool ได้
2. **ชั้นกลางทำให้ปลอดภัย** — 05 ตรวจสิทธิ์ตามผู้ใช้ 06 ตรวจขาเข้าขาออก · *ในฉากของเรา:* พนักงานเห็นเฉพาะข้อมูลของตัวเอง และคำถามที่มีเลขบัตรประชาชนถูกปิดก่อนส่งเข้าโมเดล
3. **ชั้นบนทำให้รันได้ในราคาที่รับได้ และรู้ว่าพังตรงไหน** — 07 cache และเลือกโมเดลตามคำถาม 08 วัดทุกการทำงาน · *ในฉากของเรา:* คำถามซ้ำ ๆ เรื่องวันลาตอบจาก cache และทีมเห็นค่าใช้จ่ายรายวัน

**คำช่วยจำ:** ฉลาด · ปลอดภัย · คุ้มและตรวจได้

### ระวัง
- ภาพเรียงเป็นกอง แต่ในระบบจริงหลายชั้นทำงานพร้อมกันในทุกคำขอ เช่น guardrails และ RBAC ต้องครอบทั้ง RAG และ tools
- ภาพไม่มีชั้นส่งให้คนอนุมัติ และไม่มีการจัดการความจำ ซึ่งมักจำเป็นเมื่อ agent ลงมือทำจริง (ความเห็น)

### เล่าต่อใน 1 นาที
> ต่อ LLM ได้ได้แค่ demo ครับ agent ที่ใช้จริงมีแปดชั้น เรียก API · system prompt บอกบทบาทและข้อห้าม · RAG ให้ตอบจากความรู้ภายใน · MCP tools ให้ลงมือทำกับระบบอื่น · RBAC กับ OAuth ให้เห็นเฉพาะที่มีสิทธิ์ · guardrails ตรวจขาเข้าขาออก · cache กับ router ลดค่าใช้จ่าย · observability ให้รู้ว่าพังตรงไหน ชั้นแรกทำได้ในวันเดียว อีกเจ็ดชั้นคืองานจริง

### ทำพรุ่งนี้
ทีมที่มี agent ใน pilot ไล่ติ๊กแปดชั้นว่ามีแล้วหรือยัง ชั้นที่ขาดและเกี่ยวกับข้อมูลส่วนบุคคล (05, 06) ทำก่อนเปิดให้คนใช้

---

## เจาะลึก
### โครงของต้นฉบับ
กองแผ่นแบบ isometric พื้นมืด แปดแผ่นเรียงจากล่างขึ้นบน แต่ละแผ่นมีชื่อตัวอักษร monospace ที่ขอบ เลขชั้นสีต่างกัน และเส้นชี้ไปคำอธิบายด้านขวา: 01 API CALL — Core LLM inference & reasoning · 02 SYSTEM PROMPT — Agent role, rules & behavior boundaries · 03 RAG — Live private knowledge retrieval · 04 MCP TOOLS — Standardized external app & API actions · 05 RBAC + OAUTH — User auth & role-based permissions · 06 GUARDRAILS — Input/output safety & PII filtering · 07 CACHE + ROUTER — Semantic caching & smart model routing · 08 OBSERVABILITY — Traces, evals, latency & cost monitoring · บนสุดมีสัญลักษณ์สีทอง · มุมขวาล่างมีเครื่องหมายดาวสี่แฉก

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Layer 01 gets you a demo. Layers 02–08 get you to production. | เวลาและงบส่วนใหญ่ของโครงการอยู่ที่ชั้น 02–08 ควรวางงบตามนั้น (ความเห็น) |
| Guardrails … block prompt injections, PII leaks, and off-policy responses | สำหรับองค์กรไทย ต้องรวมข้อกำหนดด้านข้อมูลส่วนบุคคลที่เกี่ยวข้อง (ความเห็น) |
| Cache + Router … routing queries to the optimal model | คำถามง่ายใช้โมเดลเล็ก คำถามยากใช้โมเดลใหญ่ (เรียบเรียง) |

### มุมวิพากษ์
- ลำดับชั้นเป็นการจัดเพื่อสื่อสาร ไม่ใช่ลำดับการสร้าง หลายทีมควรทำ 05–06 ก่อน 04
- มุมขวาล่างมีเครื่องหมายคล้ายของเครื่องมือสร้างภาพด้วย AI ผู้เขียนไม่ระบุ จึงใช้เป็นกรอบคิด ไม่ใช่งานอ้างอิง (อนุมาน)
- ไม่มีตัวเลขหรือกรณีจริงประกอบ

### นำไปใช้
- **หัวหน้าโครงการ AI** · ตัดสินชั้นที่ต้องมีก่อนเปิดใช้ · วัดจำนวนชั้นที่ผ่านเกณฑ์ (8 ชั้น)
- **ทีมความปลอดภัย** · ตัดสินกติกาชั้น 05–06 · วัดจำนวนคำขอที่ถูกกัน และเหตุที่หลุด
- **ฝ่ายการเงิน IT** · ตัดสินงบ token ต่อเดือน · วัดค่าใช้จ่ายต่อคำถาม และสัดส่วน cache hit

### คนฟังอาจถาม
- *MCP คืออะไร* — มาตรฐานเปิดให้ agent ต่อเครื่องมือและระบบภายนอกได้แบบเดียวกัน
- *semantic cache ต่างจาก cache ปกติยังไง* — จับคำถามที่ความหมายเหมือนกัน แม้พิมพ์ไม่เหมือนกัน
- *ต้องทำครบแปดชั้นก่อนเริ่มไหม* — ใน pilot ทำแบบเบาได้ แต่ชั้นสิทธิ์และ guardrails ต้องมีก่อนให้คนจริงใช้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Semantic cache | เก็บคำตอบของคำถามที่ความหมายคล้ายกันไว้ใช้ซ้ำ | จำคำตอบคำถามที่คล้ายกัน | ลดเวลาและค่า token | "ลาพักร้อนได้กี่วัน" กับ "พักร้อนมีกี่วัน" | ตอบจาก cache เก่าหลังนโยบายเปลี่ยน |
| Model router | ส่งคำถามไปยังโมเดลที่เหมาะกับความยากและราคา | คัดคำถามไปโมเดลที่เหมาะ | ลดต้นทุนโดยคุณภาพไม่ตก | คำถามง่ายใช้โมเดลเล็ก | router เลือกผิดโดยไม่มีใครวัด |
| RBAC | กำหนดสิทธิ์ตามบทบาทของผู้ใช้ | ใครเห็นอะไรตามตำแหน่ง | กันข้อมูลรั่วข้ามคน | พนักงานเห็นเฉพาะสลิปตัวเอง | ให้ agent ใช้สิทธิ์ admin แทนผู้ใช้ |

**คำที่มีอยู่แล้ว:** [[glossary#MCP (Model Context Protocol)]]

## ทบทวนความจำ
1. แปดชั้นจากล่างขึ้นบนคืออะไร → API Call · System Prompt · RAG · MCP Tools · RBAC + OAuth · Guardrails · Cache + Router · Observability
2. ชั้นไหนให้แค่ demo → 01 API Call
3. ชั้นไหนกันข้อมูลส่วนบุคคลรั่ว → 06 Guardrails (และ 05 ควบคุมสิทธิ์)
4. ชั้น 07 ช่วยอะไร → ลด latency และค่า token ด้วย semantic cache และ model routing
5. ชั้น 08 เก็บอะไร → traces, evals, latency, cost

## เชื่อมโยง
- [[2026-12-08-production-agentic-reference-architecture]] — สถาปัตยกรรม agent ระดับ production แบบไล่คำขอ
- [[2026-12-08-ai-security-eight-checkpoints]] — ขยายชั้น 05–06 เป็นแปดจุดตรวจ
- [[2026-11-23-nine-ai-concepts-before-buying]] — คำที่ต้องเข้าใจก่อนซื้อ รวม MCP และ guardrails
- [[2026-12-08-anatomy-of-an-ai-agent]] — มุมภายใน agent: วงคิด ความจำ เครื่องมือ ด่าน
- [[2026-12-09-ai-engineer-roadmap-eight-layers]] — แปดชั้นของระบบ agent (ไม่ใช่แปดทักษะ) ใช้คู่กันได้
- [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]] — stack แปดชั้น
- [[2026-12-14-eight-caching-strategies]] — cache/router ใน agent stack

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| เป็นกรอบแนวคิด ไม่มีตัวเลขที่ต้องตรวจ | ⚠️ ความเห็นของผู้เขียน | — |
| ผู้เขียนภาพ | ⚠️ ไม่ระบุ | — |

### แหล่งอ้างอิง
- Production-ready AI agent as an 8-layer stack (โพสต์ LinkedIn + ภาพ ผู้เขียนไม่ระบุ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:** ดูโครงของต้นฉบับด้านบน

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Most people think building an AI agent is just wrapping an LLM in a prompt.`
2. `a production-ready AI agent is an 8-layer stack`
3. `so the agent only accesses what the user is allowed to see`
4. `Layer 01 gets you a demo. Layers 02–08 get you to production.`

**อ้างตรง:** "Layer 01 gets you a demo. Layers 02–08 get you to production."
**อ้างอิง:** ผู้เขียนไม่ระบุ · 8-layer AI agent stack · LinkedIn · ไม่ระบุวันที่
