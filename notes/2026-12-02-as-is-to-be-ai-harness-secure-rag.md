---
title: จาก AS-IS สู่ TO-BE แล้วสร้างด้วย AI harness และ RAG ที่คุมสิทธิ์ (ตัวอย่างระบบเบิกค่าใช้จ่ายพนักงาน)
source: ภาพ "AS-IS vs TO-BE: A Business Analyst's Approach to Process Improvement" · "AI HARNESS — Reference Architecture Pattern" · "Secure Enterprise RAG" (AI at Scale | Enterprise Architecture Series) พร้อมโพสต์ LinkedIn สามโพสต์ ผู้เขียนไม่ระบุในสิ่งที่ได้รับ
source_date: unknown (ราวปลายปี 2026)
captured: 2026-12-02
type: infographic
tags: [#process-improvement, #business-analysis, #agent-harness, #secure-RAG, #AI-governance]
related: [[2026-11-18-bpmn-2-cheat-sheet-for-ba]], [[2026-12-02-agile-bpm-framework]], [[2026-12-02-agentic-harness-case-study]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]], [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]], [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]], [[2026-12-04-ba-60-questions-by-stage]], [[2026-12-09-nine-concepts-ai-ready-data]]
---

# จาก AS-IS สู่ TO-BE แล้วสร้างด้วย AI harness และ RAG ที่คุมสิทธิ์

**Infographic:** [as-is-to-be-harness-secure-rag-infographic.html](../assets/as-is-to-be-harness-secure-rag-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/as-is-to-be-harness-secure-rag-infographic.html)

**Replica:** [as-is-to-be-harness-secure-rag-replica.html](../assets/as-is-to-be-harness-secure-rag-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/as-is-to-be-harness-secure-rag-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** จะปรับกระบวนการให้ดีขึ้นโดยไม่กระโดดไปหาเครื่องมือ และถ้าทางแก้มี AI agent จะสร้างอย่างไรให้ไม่กลายเป็นบอทกระจัดกระจายที่ทำข้อมูลรั่ว

## เข้าใจใน 2 นาที
ลองนึกถึงบริษัทจัดจำหน่ายไทยขนาดกลางแห่งหนึ่ง พนักงานขายเบิกค่าน้ำมันและค่ารับรองลูกค้าด้วยไฟล์ Excel แนบอีเมล หัวหน้าอนุมัติในกล่องจดหมาย ฝ่ายบัญชีไล่ตรวจใบเสร็จทีละใบ และพนักงานไม่รู้ว่าเรื่องค้างอยู่ที่ใคร ผู้บริหารอยากได้ "แชตบอท AI" มาช่วย ฝ่ายไอทีถามกลับว่าบอทจะเห็นเอกสารเงินเดือนของฝ่ายบุคคลไหม (ตัวอย่างสมมติ)

แก่นของเรื่องคือ **เข้าใจปัญหาก่อนเลือกทางแก้ และถ้าทางแก้มี AI ให้สร้างบนฐานกลางที่คุมสิทธิ์ทุกขั้น** ภาพเปรียบคือโรงพยาบาล: หมอวินิจฉัยก่อนสั่งยา (งานของ BA หรือนักวิเคราะห์ธุรกิจ) · ตึกเดียวมีเวชระเบียน รปภ. และห้องยาใช้ร่วม แต่มีหลายคลินิก (AI harness = ชั้นกลางที่ครอบโมเดล กับ sub-harness = การตั้งค่าของ agent แต่ละสาขา) · ห้องเวชระเบียนให้หมอเปิดได้เฉพาะแฟ้มคนไข้ของตัวเอง และบอกญาติได้ไม่ทุกเรื่อง (secure RAG)

### 3 เรื่องที่ต้องจำ
1. **วินิจฉัยก่อนสั่งยา** — ภาพแรกเดินหกขั้น: เข้าใจโจทย์ → วาด AS-IS (กระบวนการวันนี้) → หาสาเหตุราก (ถาม "ทำไม" ซ้ำห้าครั้ง หรือผังก้างปลา) และช่องว่าง → ออกแบบ TO-BE (กระบวนการที่อยากได้) → เขียนความต้องการและจัดลำดับ → ทดสอบกับผู้ใช้และวัด KPI · *ในฉากของเรา:* ถามทำไมห้าครั้งแล้วพบว่าใบเบิกไม่ครบเพราะพนักงานไม่รู้กติกา ไม่ใช่เพราะขาดระบบ ทางแก้จึงต้องมีทั้งพอร์ทัลที่ตรวจความครบและใบซ้ำ กับผู้ช่วยตอบคำถามนโยบาย
2. **ตึกเดียว หลายคลินิก** — แทนที่จะสร้างบอทแยกสำหรับบัญชี ไอที และฝ่ายขาย ให้สร้าง harness ครั้งเดียว: ประตูตัวตนและสิทธิ์ · router เลือกโมเดล · ตัวกรองข้อมูลส่วนบุคคล · วงทำงาน Plan → Select Tool → Execute → Verify → Iterate · นโยบายเป็นโค้ด (OPA) และคนอนุมัติ · ทะเบียนเครื่องมือ · log ทุกก้าว แล้วให้ agent แต่ละงานเสียบเข้ามาด้วยการตั้งค่าสี่อย่าง: prompt · เครื่องมือ · ขอบเขตความจำ · เกณฑ์ประเมิน · *ในฉากของเรา:* "agent ตรวจใบเบิก" กับ "agent ตอบนโยบาย" ใช้ gateway และ log เดียวกัน ต่างกันแค่เครื่องมือและเอกสารที่เปิดได้
3. **เจอ ≠ เปิดได้ ≠ บอกได้** — vector database หาสิ่งที่เกี่ยว ชั้นสิทธิ์ตัดสินว่าใครเปิดได้ LLM เขียนคำตอบ และชั้น governance ตัดสินว่าบอกอะไรได้ จึงต้องกรองสิทธิ์ในขั้นค้น ไม่ใช่กรองหลังได้ผล ตรวจสิทธิ์กับระบบต้นทางอีกรอบก่อนใส่บริบท ถือว่าข้อความในเอกสารเป็นข้อมูลที่อาจมีคำสั่งแฝง และผูก cache กับสิทธิ์ของผู้ถาม · *ในฉากของเรา:* พนักงานขายถาม "เบิกค่ารับรองได้เท่าไร" ได้คำตอบจากระเบียบที่ตัวเองเปิดได้ ไม่ใช่จากใบเบิกของผู้จัดการ

**คำช่วยจำ:** วินิจฉัยก่อนสั่งยา · ตึกเดียวหลายคลินิก · เจอ ≠ เปิด ≠ บอก

### ระวัง
- ตัวเลข "5–7 วัน" และ "≤ 2 วัน" ในภาพแรกเป็นตัวอย่างของต้นฉบับ ต้องวัด baseline ของจริงก่อนตั้งเป้า
- กรองสิทธิ์ในขั้นค้นช่วยไม่ให้ผลขาดหรือเผยว่ามีเอกสารลับ แต่ไม่ได้กันคำสั่งแฝงในเอกสาร OWASP เองบอกว่ายังไม่มีวิธีกัน prompt injection ได้ทั้งหมด

### เล่าต่อใน 1 นาที
> พนักงานบริษัทหนึ่งรอเงินเบิกเป็นสัปดาห์ ผู้บริหารอยากได้แชตบอท แต่ BA ที่ดีจะไม่เริ่มจากบอท เริ่มจากวาดกระบวนการวันนี้ ถามทำไมจนเจอสาเหตุ ซึ่งอาจเป็นแค่กติกาที่ไม่มีใครรู้ พอทางแก้มี AI จริง อย่าสร้างบอทแยกทีละฝ่าย ให้มีฐานกลางเดียวที่คุมตัวตน สิทธิ์ นโยบาย และ log แล้วให้แต่ละงานเสียบเข้ามาด้วยการตั้งค่า และเมื่อบอทค้นเอกสาร จำไว้ว่าเจอไม่ได้แปลว่าเปิดได้ เปิดได้ก็ไม่ได้แปลว่าบอกได้ ลองถามทีมคุณว่า agent ตัวต่อไปจะสร้างใหม่ทั้งหมด หรือเสียบเข้าฐานเดิม

### ทำพรุ่งนี้
เลือกกระบวนการหนึ่งที่มีคนขอ AI แล้วถาม "ทำไม" ห้าครั้งก่อนคุยเรื่องเครื่องมือ จดสาเหตุที่เจอ และเช็กว่าทางแก้ต้องใช้ AI จริงไหม

## เจาะลึก

### โครงของต้นฉบับ
**ภาพ 1 — หกขั้นของ BA:** Understand → Analyze AS-IS → Root Cause & Gaps → Design TO-BE → Define Requirements (MoSCoW) → Validate & Measure (UAT, KPI) · ตัวอย่าง AS-IS สี่ขั้นแบบมือ เทียบ TO-BE สี่ขั้นแบบดิจิทัล · แถบล่างหกหลักการจาก BABOK Guide

**ภาพ 2 — AI Harness (บนลงล่าง):**
| ชั้น | สิ่งที่อยู่ในชั้น |
|---|---|
| Client Interfaces & Gateways | ผู้ใช้เว็บ · Slack/Teams · CRM/ERP/ITSM · webhook · CLI/SDK |
| Platform Gateway & Security | ตัวตนและ session · RBAC · LLM router · guardrail · telemetry |
| Core Orchestration Engine | ความจำ (working, semantic, episodic, procedural, แยก namespace) · วง Plan-Execute-Verify · Policy & Evaluation (OPA, eval, คนอนุมัติ) · Error & Recovery · ทะเบียนเครื่องมือ |
| Sub-harnesses | Code · DevOps · Knowledge & Document · Analytics & Data · Custom |
| Infrastructure | cloud · K8s · data/vector store · secrets & KMS · OpenTelemetry |

**ภาพ 3 — Secure RAG สองทิศ:** ขาค้น: ผู้ใช้ → ตัวตนและ entitlement → ค้นแบบรู้สิทธิ์ → ควบคุมบริบทก่อนเข้าโมเดลและคำตอบหลังออกจากโมเดล (มี PDP ตัดสินกลาง) · ขาเข้า: แหล่งข้อมูล → จัดชั้นความลับและ DLP → สแกนคำสั่งแฝง → tokenize → ตัด chunk พร้อม ACL → embed → sync สิทธิ์ · เสาข้างควบคุมร่วมแปดเรื่อง

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| BA ไม่ควรกระโดดไปหาทางแก้ | TO-BE ในภาพยังเป็นพอร์ทัลกับ workflow ไม่ใช่ AI ซึ่งถูกแล้ว AI เป็นทางเลือกหนึ่ง (ความเห็น) |
| บอทแยกทีละฝ่ายสร้างไซโลใหม่ | harness คือ "แพลตฟอร์ม" ที่ทีมกลางดูแล ทีมโดเมนแค่ตั้งค่า (อนุมาน) |
| ความปลอดภัยไม่ใช่เปลือกหุ้ม RAG | สิทธิ์ต้องตามข้อมูลตั้งแต่ขาเข้า ถ้าแปะตอนท้ายจะสายเกินไป |

### มุมวิพากษ์
- ภาพแรกเรียงหกขั้นเหมือนน้ำตก ในงานจริงวนกลับ (วัดแล้วกลับไปหาสาเหตุ) และ BABOK เองบอกว่า knowledge area ไม่ได้เรียงตามลำดับ
- harness กลางเป็นจุดเดียวที่ล่มแล้วกระทบทุก agent และถ้าทีมกลางช้า ทีมโดเมนจะแอบสร้างบอทเอง (ความเห็น)
- ภาพสามครบมากจนองค์กรเล็กทำไม่ไหว เริ่มจากกรองสิทธิ์ในขั้นค้นและ cache ตามสิทธิ์ก่อนได้ (ความเห็น)

### นำไปใช้
- **เจ้าของกระบวนการเบิกจ่าย (ผู้จัดการบัญชี)** ตัดสินว่าจะแก้ที่กติกา พอร์ทัล หรือ AI · วัดเวลาตั้งแต่ยื่นถึงได้เงิน และสัดส่วนใบเบิกที่ต้องตีกลับ (ต้องวัด baseline ก่อน)
- **หัวหน้าสถาปัตยกรรม** ตัดสินว่า agent ใหม่ทุกตัวต้องเสียบเข้า harness เดียว · วัดจำนวน agent ที่เรียกโมเดลนอก gateway (ต้องเป็นศูนย์)
- **หัวหน้าความปลอดภัยข้อมูล** ตัดสินว่าเอกสารชั้นไหนห้ามเข้า pipeline · วัดอัตราการค้นเจอเอกสารที่ไม่มีสิทธิ์ในชุดทดสอบ

### คนฟังอาจถาม
- **"ต้องมี harness ก่อนทำ agent ตัวแรกไหม"** — ไม่ต้องครบ แต่ agent ตัวแรกควรผ่าน gateway และ log ที่ตัวต่อไปใช้ซ้ำได้
- **"กรองผลหลังค้นก็ได้ ง่ายกว่า"** — ผลอาจเหลือน้อยกว่าที่ขอ และจำนวนที่หายไปบอกได้ว่ามีเอกสารลับอยู่
- **"สิทธิ์เปลี่ยนแล้ว index เก่ายังอยู่"** — ภาพให้ตรวจสิทธิ์กับระบบต้นทางอีกรอบก่อนใส่บริบท และล้าง cache เมื่อสิทธิ์เปลี่ยน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Root cause analysis (5 Whys · Fishbone) | หาสาเหตุรากด้วยการถาม "ทำไม" ซ้ำ หรือวางสาเหตุเป็นก้างปลาตามหมวด (คน วิธี ระบบ ข้อมูล) | ไข้ขึ้นแล้วหาว่าติดเชื้ออะไร ไม่ใช่ให้ยาลดไข้อย่างเดียว | แก้ครั้งเดียวไม่กลับมาซ้ำ | ใบเบิกไม่ครบ → ไม่รู้กติกา → ระเบียบอยู่ในไฟล์ที่ไม่มีใครเปิด | หยุดที่ "คนทำผิด" ซึ่งไม่ใช่สาเหตุราก |
| MoSCoW | จัดลำดับความต้องการเป็น Must · Should · Could · Won't have this time ภายในกรอบเวลาหนึ่ง มาจากวิธี DSDM | จัดกระเป๋าเดินทาง: ของต้องมี ของควรมี ของเผื่อ ของไม่เอารอบนี้ | ตกลงขอบเขตได้เมื่อเวลาและงบตายตัว | Must: ตรวจใบซ้ำ · Could: อ่านใบเสร็จอัตโนมัติ | ทุกข้อกลายเป็น Must |
| BABOK Guide | คู่มือองค์ความรู้การวิเคราะห์ธุรกิจของ IIBA ฉบับ v3 แบ่งหกหมวด เช่น Strategy Analysis และ Requirements Analysis and Design Definition | ตำราแพทย์ที่บอกว่าต้องตรวจอะไรบ้าง ไม่ได้บอกลำดับ | ภาษากลางของ BA ทั่วโลก | ใช้หมวด Solution Evaluation วัดผลหลังขึ้นระบบ | อ่านเป็นขั้นตอนตายตัว |
| Sub-harness | การตั้งค่าของ agent แต่ละงาน (prompt · เครื่องมือ · ขอบเขตความจำ · เกณฑ์ประเมิน) ที่เสียบเข้า harness กลาง | คลินิกเฉพาะทางในโรงพยาบาลเดียวกัน | เพิ่ม agent ได้เร็วโดยไม่สร้างความปลอดภัยใหม่ | agent ตอบนโยบายเบิกจ่าย | ปล่อยให้ตั้งค่าข้ามกติกากลาง |
| Authorization-aware retrieval | ค้นโดยใส่ตัวกรองสิทธิ์ (entitlement) เข้าไปในการค้น แล้วตรวจสิทธิ์กับระบบต้นทางอีกรอบก่อนส่งให้โมเดล | บรรณารักษ์หยิบเฉพาะชั้นที่บัตรคุณเข้าได้ | กันข้อมูลข้ามฝ่ายหรือข้ามลูกค้ารั่ว | พนักงานขายค้นไม่เจอใบเบิกของผู้จัดการ | กรองหลังได้ top-K ทำให้ผลขาด |

**คำที่มีอยู่แล้ว:** [[glossary#Harness (agent harness / model setup)]] · [[glossary#Shift left / Policy as code]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#Prompt injection]] · [[glossary#DLP (data loss prevention)]] · [[glossary#RAG (retrieval-augmented generation)]] · [[glossary#SSO และ RBAC]] · [[glossary#Tokenization (PCI DSS)]] · [[glossary#Permission-aware cache]] · [[glossary#Faithfulness]] · [[glossary#Observability]] · [[glossary#BPMN 2.0]]

## ทบทวนความจำ
1. หกขั้นของ BA ในภาพแรก → เข้าใจโจทย์ · AS-IS · สาเหตุรากและช่องว่าง · TO-BE · ความต้องการ (MoSCoW) · ทดสอบและวัด
2. harness สร้างครั้งเดียว ส่วน sub-harness นำอะไรมาเอง → prompt · เครื่องมือ · ขอบเขตความจำ · เกณฑ์ประเมิน
3. วงทำงานของ agent ใน harness → Plan → Select Tool → Execute → Verify → Iterate
4. ทำไมไม่ควรกรองสิทธิ์หลังได้ top-K → ผลอาจขาด และเผยว่ามีเอกสารที่ไม่มีสิทธิ์อยู่
5. สี่ชั้นของ secure RAG ในประโยคเดียว → vector DB หาสิ่งที่เกี่ยว · ชั้นสิทธิ์ตัดสินว่าเปิดได้ · LLM เขียน · governance ตัดสินว่าบอกได้

## เชื่อมโยง
- [[2026-11-18-bpmn-2-cheat-sheet-for-ba]] · [[2026-12-02-agile-bpm-framework]] — วาด AS-IS/TO-BE และวงปรับปรุงที่ไม่เป็นน้ำตก
- [[2026-12-02-agentic-harness-case-study]] · [[2026-11-16-ai-agent-reference-architecture]] — harness และสถาปัตยกรรม agent องค์กร
- [[2026-11-17-enterprise-ai-data-leak-points]] · [[2026-11-17-visualizing-rag-pipeline]] — จุดรั่วของข้อมูลและ RAG pipeline
- [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]] — gateway และเสา governance ในธนาคาร
- [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]] — harness กลางที่ใส่ด่านนโยบายและ log ได้ในที่เดียว
- [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]] — จุดที่ข้อมูลรั่วเมื่อ AI อ่านเอกสาร
- [[2026-12-04-ba-60-questions-by-stage]] — หกขั้น AS-IS → TO-BE ของ BA คำถามชุดนี้ใช้เติมแต่ละขั้น โดยเฉพาะการหาสาเหตุราก
- [[2026-12-09-nine-concepts-ai-ready-data]] — secure RAG: เจอ ≠ เปิดได้ ≠ บอกได้ ขยายข้อ 9

## ภาคผนวก
### โครงสร้างภาพ
- ภาพ 1: แถบหัวน้ำเงิน หกการ์ดเลขลำดับเรียงซ้ายไปขวาด้วยลูกศร กลางภาพ AS-IS (เทา) + Key Issues (แดง) → ลูกศรใหญ่ → TO-BE (เขียว) + Business Benefits แถบล่างหกหลักการ BABOK และแถบ The Result
- ภาพ 2: ห้าแถบชั้นบนลงล่าง มีป้ายชั้นทางซ้าย กล่อง Core Orchestration มีความจำซ้าย วง agent กลาง ทะเบียนเครื่องมือขวา แถบนโยบายเขียวและแถบ error แดง sub-harness ห้าการ์ดหัวสี เสา Design Principles ด้านขวา
- ภาพ 3: แนวตั้งเจ็ดชั้น ลูกศรลงสำหรับขาค้น ชั้นกลางแยก Context Governance (ก่อนโมเดล) กับ Response Governance (หลังโมเดล) มี PDP และ LLM อยู่ตรงกลาง เสาขวา Cross-Cutting Controls และ Key Outcomes แถบปิดน้ำเงินเข้ม
- สิ่งที่ภาพเพิ่มจากโพสต์: ภาพ 3 ใส่ "Entitlement Fingerprint" และ PDP ซึ่งโพสต์ไม่ได้พูด

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| หลักการหกข้อในภาพแรกมาจาก BABOK Guide | ✅ ตรงกับหก knowledge area ของ BABOK v3 (ภาพย่อชื่อ) · BABOK ระบุว่าไม่ได้เรียงตามลำดับ | [IIBA](https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/) |
| MoSCoW = Must/Should/Could/Won't | ✅ เทคนิคของ DSDM (Agile Business Consortium) · ที่มาแรกเริ่มแหล่งต่างกัน | [Agile Business Consortium](https://www.agilebusiness.org/?p=1907) · [Wikipedia](https://en.wikipedia.org/wiki/MoSCoW_method) |
| OPA ใช้ทำ policy as code | ✅ OPA เป็นโครงการ graduated ของ CNCF ตั้งแต่ ก.พ. 2021 | [CNCF](https://cncf.io/announcements/2021/02/04/cloud-native-computing-foundation-announces-open-policy-agent-graduation/) |
| กรองหลัง top-K ทำให้ผลขาด | ✅ Elastic และ Redis อธิบายกลไกเดียวกัน | [Elastic](https://www.elastic.co/search-labs/blog/vector-search-filtering) · [Redis](https://redis.io/blog/metadata-filtering-vector-search-precision) |
| เอกสารที่ค้นมาอาจมีคำสั่งแฝง | ✅ OWASP LLM01:2025 ยกตัวอย่าง RAG และบอกว่ายังไม่มีวิธีกันได้ทั้งหมด | [OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) |
| 5–7 วัน → ≤ 2 วัน | ℹ️ ตัวอย่างในภาพ ไม่มีแหล่งข้อมูล | ภาพ 1 |

## ถ้อยคำจากต้นฉบับ
**ภาพ 1 (ผู้เขียนไม่ระบุ):** AS-IS vs TO-BE: A Business Analyst's Approach to Process Improvement · Understand → Analyze → Improve → Deliver Value · 1 Understand the Business Problem · 2 Analyze the AS-IS Process · 3 Find the Root Cause & Gaps · 4 Design the TO-BE Process · 5 Define Requirements · 6 Validate & Measure · AS-IS: Submit claim via Excel/Email → Manager approval → Finance verification → Receive status via email · Key Issues: 5–7 days approval time · Incomplete claims · No real-time tracking · Manual verification · TO-BE: Submit claim via portal → Automated validation & duplicate check → Approval workflow → Payment & notification · Benefits: Faster processing (≤ 2 days) · Higher accuracy · Full transparency · Reduced manual effort · BABOK: Plan & Monitor · Elicit & Collaborate · Analyze Strategy · Define Requirements · Manage Lifecycle · Evaluate Solution

**ภาพ 2 (ผู้เขียนไม่ระบุ · Community Reference):** AI HARNESS · Reference Architecture Pattern • Modular Open Framework · Client Interfaces & Gateways · Platform Gateway & Security Layer · Core Orchestration Engine · Agent Execution Loop (Plan-Execute-Verify) · Policy & Evaluation Engine · Error & Recovery Handler · Domain-Specific Agent Configurations ("Sub-Harnesses") · Infrastructure Abstraction Layer

**ภาพ 3 (AI at Scale | Enterprise Architecture Series):** Secure Enterprise RAG · From relevant retrieval to authorized, governed disclosure · Identity & Entitlement Resolution · Authorization-Aware Retrieval · Context & Response Governance · Secure Vector Store · Secure Ingestion Pipeline · Two flows, one store

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `should not jump directly to solutions` — แปล: BA ไม่ควรกระโดดไปหาทางแก้
2. `one governed AI Harness and many lightweight sub harnesses` — แปล: harness กลางหนึ่งตัว กับ sub-harness เบา ๆ หลายตัว
3. `Same harness. Different experts.` — แปล: ฐานเดียว ผู้เชี่ยวชาญต่างกัน
4. `Filter inside the search, not after it.` — แปล: กรองในขั้นค้น ไม่ใช่หลังค้น
5. `Security should not be a wrapper around RAG.` — แปล: ความปลอดภัยไม่ควรเป็นแค่เปลือกหุ้ม RAG
- ประโยคปิดภาพ 3: "Relevance is not authorization."
