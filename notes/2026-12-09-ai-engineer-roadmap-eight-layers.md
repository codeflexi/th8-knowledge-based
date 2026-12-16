---
title: AI Engineer Roadmap — แปดชั้นจากพื้นฐานถึง production และชั้นที่คนมักข้าม
source: AI Engineer Roadmap — 8 Core Skill Areas · From Fundamentals to Production — ผู้เขียนไม่ระบุในภาพ — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-09
type: infographic
tags: [#ai-engineering, #learning-path, #evals, #ai-security, #production]
related: [[2026-11-30-agentic-ai-complete-course]], [[2026-12-08-ai-agent-eight-layer-stack]], [[2026-12-08-nine-ways-grade-ai-agent]], [[2026-12-09-nine-concepts-ai-ready-data]], [[2026-12-09-python-ecosystem-ai-engineers]]
---

# AI Engineer Roadmap — แปดชั้นจากพื้นฐานถึง production และชั้นที่คนมักข้าม

**Replica TH8 theme:** [2026-12-09-ai-engineer-roadmap-eight-layers-th8.html](../assets/2026-12-09-ai-engineer-roadmap-eight-layers-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-09-ai-engineer-roadmap-eight-layers-th8.html)

**Infographic:** [2026-12-09-ai-engineer-roadmap-eight-layers-infographic.html](../assets/2026-12-09-ai-engineer-roadmap-eight-layers-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-09-ai-engineer-roadmap-eight-layers-infographic.html)

> **คำถามที่เรื่องนี้ตอบ:** ทีมทำ demo แชตบอตได้ในสองสัปดาห์ แต่ขึ้น production ไม่ได้สักที ต้องเรียนอะไรเพิ่ม และเรียงลำดับยังไง

## เข้าใจใน 2 นาที
ทีมนักพัฒนาของธนาคารแห่งหนึ่งทำ demo ผู้ช่วยตอบคำถามสินเชื่อเสร็จในสองสัปดาห์ ผู้บริหารชอบมาก แต่ผ่านไปหกเดือนยังไม่ได้เปิดให้ลูกค้าใช้ ฝ่ายความเสี่ยงถามว่า "ตอบถูกกี่เปอร์เซ็นต์" ฝ่ายความปลอดภัยถามว่า "ถ้ามีคนหลอกให้มันเปิดข้อมูลลูกค้าคนอื่นล่ะ" ฝ่ายไอทีถามว่า "ถ้ามีคนใช้พร้อมกันหมื่นคน ค่าใช้จ่ายเท่าไร" ไม่มีใครในทีมตอบได้ (ตัวอย่างสมมติ)

แก่นคือ งาน AI engineer มีแปดชั้น ผู้เขียนเห็นว่านักพัฒนาส่วนใหญ่ใช้เวลากับชั้น 1–3 (LLM, RAG, agent) แล้วข้ามชั้น 4–8 (evals, system design, security, deployment, backend) แต่ชั้นที่ถูกข้ามคือสิ่งที่เปลี่ยน demo เป็นผลิตภัณฑ์ที่คนไว้ใจ แต่ละชั้นมีห้าเรื่อง รวมสี่สิบเรื่อง

### 3 เรื่องที่ต้องจำ
1. **ชั้น 1–3 ทำให้ "ตอบได้"** — เข้าใจ LLM (token, transformer, prompt, fine-tuning) ต่อความรู้ด้วย RAG แล้วให้ลงมือด้วย agent · *ในฉากของเรา:* demo สินเชื่ออยู่ตรงนี้ และทำได้ดี
2. **ชั้น 4–6 ทำให้ "ไว้ใจได้"** — วัดคุณภาพด้วยชุดทดสอบและ regression ออกแบบระบบให้เร็ว ถูก ขยายได้ และกันการหลอก prompt การรั่วของข้อมูล และสิทธิ์ · *ในฉากของเรา:* สามคำถามของฝ่ายความเสี่ยง ความปลอดภัย และไอที อยู่ในสามชั้นนี้ทั้งหมด
3. **ชั้น 7–8 ทำให้ "ใช้ได้ทุกวัน"** — container, orchestration, CI/CD, monitoring, rollback และ API ฐานข้อมูล cache คิวข้อความ คลาวด์ · *ในฉากของเรา:* วันที่โมเดลรุ่นใหม่ตอบแย่ลง ต้องถอยกลับได้ในไม่กี่นาที

**คำช่วยจำ:** ตอบได้ · ไว้ใจได้ · ใช้ได้ทุกวัน

### ระวัง
- ลำดับ 1→8 เป็นลำดับเรียนของผู้เขียน แต่ในงานจริงชั้น 4 (evals) ควรเริ่มพร้อมชั้น 2 ไม่ใช่รอจนทำ agent เสร็จ (ความเห็น)

### เล่าต่อใน 1 นาที
> ทีมทำ demo AI เสร็จในสองสัปดาห์ แต่ขึ้นจริงไม่ได้หกเดือนครับ ผู้เขียน roadmap นี้บอกว่าเพราะคนส่วนใหญ่เรียนแค่สามชั้นแรก คือ LLM, RAG และ agent ซึ่งทำให้ระบบตอบได้ แต่ยังมีอีกห้าชั้น วัดผล ออกแบบระบบ ความปลอดภัย การ deploy และ backend ซึ่งทำให้ระบบไว้ใจได้และใช้ได้ทุกวัน ทีมของเราเก่งชั้นไหน และข้ามชั้นไหนอยู่ครับ

### ทำพรุ่งนี้
ให้ทีมให้คะแนนตัวเอง 1–5 ในแปดชั้น แล้วดูว่าคะแนนตกตรงชั้นไหน เอาชั้นนั้นเป็นแผนเรียนไตรมาสหน้า

---

## เจาะลึก
### โครงของต้นฉบับ
แผ่นซ้อนแปดชั้นแบบภาพวาดสีเทียน แต่ละชั้นมีป้ายชื่อและห้ากล่องไอคอน ลูกศรลงระหว่างชั้น ท้ายภาพ Outcome: Build, Deploy and Scale Real-World AI Applications

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Most "learn AI" roadmaps stop at prompts and chatbots | สอดคล้องกับที่ demo ทำง่าย แต่การผ่านฝ่ายความเสี่ยงคือโจทย์จริงในองค์กรไทย (ความเห็น) |
| most developers spend their time on layers 1 to 3 | เป็นความเห็นจากประสบการณ์ของผู้เขียน ไม่มีข้อมูลสำรวจ |
| skipped layers turn a demo into a product people can trust | ชั้น 4 และ 6 คือสิ่งที่ผู้บริหารและผู้ตรวจสอบถามก่อน (อนุมาน) |
| ชั้น 8 Backend อยู่ล่างสุด | ในภาพเป็นลำดับเรียน แต่ในสถาปัตยกรรม backend คือฐานที่ทุกชั้นวางอยู่ (อนุมาน) |

### มุมวิพากษ์
- ไม่มีเรื่องข้อมูล (คุณภาพ ความสด lineage) เป็นชั้นของตัวเอง ทั้งที่เป็นเหตุหลักของคำตอบผิด ดู [[2026-12-09-nine-concepts-ai-ready-data]]
- ไม่มีเรื่องงานธุรกิจ เช่น เลือก use case และวัดผลธุรกิจ เป็น roadmap ฝั่งเทคนิคล้วน

### นำไปใช้
- **หัวหน้าทีม AI** · ตัดสินชั้นที่ต้องเติมคนหรือฝึก · วัดคะแนนตัวเองแปดชั้น (ต้องวัดก่อน)
- **ฝ่ายความเสี่ยง** · ตัดสินเกณฑ์ผ่านของชั้น 4 และ 6 ก่อนเปิดใช้ · วัดคะแนน eval และผล red team
- **นักพัฒนา** · ตัดสินลำดับเรียนของตัวเอง · วัดว่ามีโปรเจกต์จริงในแต่ละชั้นไหม

### คนฟังอาจถาม
- *ต้องเก่งครบแปดชั้นคนเดียวไหม* — ไม่ ทีมต้องครบ คนเดียวควรลึกสองสามชั้น
- *ชั้นไหนข้ามบ่อยที่สุด* — ผู้เขียนถามคนอ่านเอง เราคาดว่าเป็นชั้น 4 evals (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Production evals | วัดคุณภาพคำตอบจากการใช้งานจริงต่อเนื่อง | สอบทุกวันหลังเปิดใช้ | รู้ทันเมื่อคุณภาพตก | สุ่มคำตอบให้คนให้คะแนน | วัดแค่ก่อนเปิด |
| Regression (AI) | ตรวจว่าการเปลี่ยนใหม่ทำให้เรื่องที่เคยถูกกลับผิด | กันของเก่าพัง | ปล่อยรุ่นใหม่ได้มั่นใจ | รันชุดทดสอบทุกครั้งที่เปลี่ยน prompt | ทดสอบแค่เรื่องใหม่ |
| Jailbreak defense | กันการหลอกให้โมเดลทำนอกกติกา | กันคนหลอกบอต | กันความเสียหายและข่าวเสีย | คำสั่งซ่อนในเอกสาร | เชื่อ system prompt อย่างเดียว |
| Scaling & rollback | ขยายรองรับคนใช้ และถอยกลับรุ่นก่อนได้เร็ว | ขยายได้ ถอยได้ | ลดเวลาระบบเสีย | สลับกลับโมเดลเดิมใน 5 นาที | ไม่มีรุ่นก่อนให้ถอย |

**คำที่มีอยู่แล้ว:** [[glossary#RAG (retrieval-augmented generation)]] — ชั้น 2

## ทบทวนความจำ
1. แปดชั้นของ roadmap คืออะไร → LLM · RAG · Agents · Evals · System design · Security · Deployment · Backend
2. ผู้เขียนบอกว่านักพัฒนาข้ามชั้นไหน → 4 ถึง 8
3. ชั้นที่ถูกข้ามสำคัญอย่างไร → เปลี่ยน demo เป็นผลิตภัณฑ์ที่คนไว้ใจ
4. ห้าเรื่องของชั้น Evals → Quality metrics · Test sets · A/B testing · Regression · Production evals
5. ห้าเรื่องของชั้น AI Security → Prompt security · Data privacy · Jailbreak defense · Access control · Risk & compliance

## เชื่อมโยง
- [[2026-11-30-agentic-ai-complete-course]] — ชั้น 1–3 แบบละเอียดในคลิปเดียว
- [[2026-12-08-ai-agent-eight-layer-stack]] — แปดชั้นของระบบ agent (ไม่ใช่แปดทักษะ) ใช้คู่กันได้
- [[2026-12-08-nine-ways-grade-ai-agent]] — ขยายชั้น 4 evals
- [[2026-12-09-nine-concepts-ai-ready-data]] — ชั้นข้อมูลที่ roadmap นี้ไม่มี
- [[2026-12-09-python-ecosystem-ai-engineers]] — เครื่องมือ Python ที่ใช้ในแต่ละชั้น

## ภาคผนวก
### โครงสร้างภาพ
หุ่นยนต์และจรวดสองมุมบน ป้ายหัวม่วงชมพู แผ่นซ้อนแปดชั้นไล่สี ม่วง ชมพู ส้ม เหลือง เขียว ฟ้า ม่วงอ่อน ฟ้าเขียว ลูกศรลงตรงกลาง กล่อง Outcome ท้าย

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| นักพัฒนาส่วนใหญ่ใช้เวลากับชั้น 1–3 | ⚠️ ความเห็นของผู้เขียน ไม่มีข้อมูล | โพสต์ |
| ภาพไม่มีตัวเลข เป็นกรอบการเรียน | ⚠️ ไม่ต้องตรวจ | — |

### แหล่งอ้างอิง
- "AI Engineer Roadmap" (โพสต์ + ภาพ ผู้เขียนไม่ระบุ)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: AI Engineer Roadmap · 8 Core Skill Areas • From Fundamentals to Production
- 1. LLM Fundamentals — LLM Basics · Tokenization · Transformer · Prompting · Fine-tuning
- 2. RAG (Retrieval-Augmented Generation) — Embeddings · Chunking · Vector DB · Retrieval · Grounding
- 3. AI Agents — Agent Design · Tool Calling · Memory · Multi-Agent · Planning
- 4. Evaluation (Evals) — Quality Metrics · Test Sets · A/B Testing · Regression · Production Evals
- 5. AI System Design — Architecture · Performance · Cost Optimization · Scalability · Reliability
- 6. AI Security — Prompt Security · Data Privacy · Jailbreak Defense · Access Control · Risk & Compliance
- 7. Deployment — Containerization · Orchestration · CI/CD · Monitoring · Scaling & Rollback
- 8. Backend & Infrastructure — API Design · Databases · Caching · Message Queues · Cloud Services
- Outcome: Build, Deploy and Scale Real-World AI Applications

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. roadmap เรียน AI ส่วนใหญ่หยุดที่ prompt และแชตบอต งาน AI engineering จริงเริ่มหลังจากนั้น
2. แปดชั้น ชั้นละห้าเรื่อง รวมสี่สิบเรื่อง
3. ชั้นที่ถูกข้ามคือสิ่งที่เปลี่ยน demo เป็นผลิตภัณฑ์ที่คนไว้ใจ

**อ้างตรง:** "Real AI engineering starts after that."
**อ้างอิง:** ผู้เขียนไม่ระบุ · AI Engineer Roadmap · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
