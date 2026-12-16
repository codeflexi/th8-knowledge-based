---
title: Enterprise AI ต้องมี platform ก่อนเพิ่ม use case — สร้างครั้งเดียว กำกับแบบเดียว ใช้ซ้ำได้
source: infographic "Why Enterprise AI Needs a Platform Before It Needs More Use Cases" + โพสต์ LinkedIn ของ Chalapathi Reddy DS (ผู้เขียนระบุว่าเป็นความเห็นเชิงการศึกษา ตัวเลขเป็นเป้าตัวอย่าง)
source_date: unknown
captured: 2026-11-18
type: infographic
tags: [#enterprise-AI, #AI-platform, #platform-engineering, #AI-governance, #LLMOps]
related: [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-18-retail-decision-authority-engineering]], [[2026-11-18-supply-chain-platform-integration]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-19-capability-centric-enterprise]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-23-aws-enterprise-multimodal-ai-architecture]], [[2026-12-16-industrial-ai-four-levels-build-from-bottom]]
---

# Enterprise AI ต้องมี platform ก่อนเพิ่ม use case — สร้างครั้งเดียว กำกับแบบเดียว ใช้ซ้ำได้

**Infographic:** [enterprise-ai-platform.html](../assets/enterprise-ai-platform.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [enterprise-ai-platform-replica.html](../assets/enterprise-ai-platform-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** AI ในองค์กรไม่ได้ติดเพราะขาดไอเดีย แต่ติดเพราะทุกทีมสร้างเองหมด ทั้ง data pipeline โมเดล security และ integration ทางออกคือ platform 5 ชั้นที่ทุก use case ใช้ร่วมกัน แล้วคัด use case ด้วยเกณฑ์ 5 ข้อ
**ภาพเปรียบ:** ห้างที่เปิดร้านอาหารในฟู้ดคอร์ต แต่ละร้านไม่ต้องขุดบ่อน้ำ เดินสายไฟ ทำระบบดับเพลิง และเครื่องคิดเงินเอง ห้างทำส่วนกลางครั้งเดียว ร้านใหม่เปิดได้เร็วและผ่านมาตรฐานเดียวกัน แต่ถ้าห้างสร้างส่วนกลางเสร็จโดยยังไม่มีร้านไหนอยากเช่า ก็เสียของ
**จำ 3 ข้อ**
1. **สร้างครั้งเดียว** — data foundation, model services, RAG, agent orchestration, MLOps/LLMOps เป็นของกลาง ไม่ใช่ของแต่ละโครงการ
2. **กำกับแบบเดียว** — identity, privacy, guardrails, audit trail, human-in-the-loop อยู่ใน platform ทุก use case ได้ไปพร้อมกัน
3. **คัดก่อนลงทุน** — วัด use case ด้วย 5 ข้อ: มูลค่า ความพร้อมข้อมูล การใช้ซ้ำ ความเสี่ยง ต้นทุนรวม
**คำช่วยจำ:** "ทำครั้งเดียว · คุมที่เดียว · ใช้ได้ทุกที่"
**ภาพรวมเป็นขั้นตอน:** Data foundation → AI & model services → AI engineering platform → Trust & governance → Consumption & business integration
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรมี AI pilot เป็นสิบตัว แต่ผลต่อธุรกิจแทบไม่เห็น… ปัญหา ต้นทุนบาน คุณภาพไม่เท่ากัน security แต่ละตัวทำไม่เหมือนกัน… สาเหตุ ทุกทีมสร้างเองตั้งแต่ข้อมูลยันหน้าจอ เหมือนฟู้ดคอร์ตที่ทุกร้านเดินสายไฟและขุดบ่อน้ำเอง… ทางแก้ ทำส่วนกลางครั้งเดียว ข้อมูลที่เชื่อได้ บริการโมเดล RAG และระบบกำกับดูแล แล้วให้ use case ใหม่มาเสียบใช้ แต่สร้างไปพร้อมกับ use case จริงสองสามตัว ไม่ใช่สร้างรอ… องค์กรคุณกำลังสะสมความสามารถด้าน AI หรือแค่สะสม pilot
**ทำพรุ่งนี้ได้เลย:** ไล่รายการ AI pilot ที่มีอยู่ แล้วนับว่ากี่ตัวสร้าง RAG, vector DB, การเชื่อมโมเดล และการกรองข้อมูลส่วนบุคคลเองแยกกัน ตัวเลขนี้คือข้อโต้แย้งเรื่อง platform ที่ดีที่สุด
**⚠️ ข้อควรระวัง:** ตัวเลขเป้าในภาพเป็นตัวอย่าง (ผู้เขียนระบุ) และผสมระดับ (95%, 98%) กับการเปลี่ยนแปลง (−20%, +30%) ไว้ในคอลัมน์เดียว · platform ที่สร้างก่อนมี use case จริงเสี่ยงเป็นของที่ไม่มีใครใช้

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ทำไม AI ในองค์กรมี pilot เยอะแต่ผลน้อย และควรลงทุนอะไรก่อน · **ทำไมตอนนี้:** หลายองค์กรผ่านช่วงทดลองมาแล้ว และเริ่มเห็นต้นทุนซ้ำซ้อนกับปัญหากำกับดูแล
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ปัญหาไม่ใช่ขาดไอเดีย แต่ทุกทีมสร้างเองซ้ำกัน | ต้นทุนแอบแฝงของ AI อยู่ที่ของที่สร้างซ้ำ ไม่ใช่ค่าโมเดล |
| หยุดขยาย experiment แยกตัว สร้าง platform ที่ใช้ซ้ำได้ | เปลี่ยนหน่วยการลงทุนจาก "โครงการ" เป็น "ความสามารถ" |
| Platform 5 ชั้น: data → model services → engineering → trust → consumption | ชั้นล่างคือของกลาง ชั้นบนสุดคือที่ธุรกิจเห็นผล |
| เกณฑ์ลงทุน 5 ข้อ รวม "reusability & platform leverage" | use case ที่ช่วยสร้างของกลางควรได้คะแนนเพิ่ม |
| KPI รวม platform adoption, component reuse, cost per workload, eval pass rate, policy compliance | วัดตัว platform เอง ไม่ใช่แค่วัดแต่ละ use case |
| ตัวเลขเป้าเป็นตัวอย่าง ต้องตรวจ baseline ก่อน | ผู้เขียนซื่อตรงเรื่องนี้ |

## หลักการสำคัญ
1. **ของที่ทุก use case ต้องมี ให้ทำครั้งเดียว** — ข้อมูลที่เชื่อได้ การเข้าถึงโมเดล การประเมินคุณภาพ การกำกับดูแล
2. **กำกับดูแลอยู่ใน platform ไม่ใช่ checklist ของแต่ละโครงการ** — ใช้แบบเดียวกันทุกที่ ตรวจได้ที่เดียว
3. **คัด use case ด้วยเกณฑ์เดียวกัน** — มูลค่า ข้อมูลพร้อม ใช้ซ้ำได้ ความเสี่ยง ต้นทุนรวม
4. **วัดการใช้ซ้ำ** — platform ที่ไม่มีใครใช้ซ้ำ คือโครงการแพงอีกตัว
5. **ตั้งเป้าหลังวัด baseline** — ตัวเลขในภาพเป็นตัวอย่าง
6. **สร้าง platform ไปพร้อมกับ use case จริง** (ความเห็น) — ไม่ใช่สร้างให้เสร็จแล้วค่อยหาคนใช้

## เฟรมเวิร์ก
**Platform 5 ชั้น:**
| ชั้น | มีอะไร | ผลที่ได้ (ตามภาพ) |
|---|---|---|
| 1 Data foundation | data ingestion (batch/streaming), data products & marketplace, data quality, metadata & lineage, secure access | ข้อมูลพร้อมใช้ คุณภาพดีขึ้น provision เร็วขึ้น |
| 2 AI & model services | LLMs & foundation models, ML models, model registry & versioning, evaluation & quality, fine-tuning & model routing | คุณภาพสูงขึ้น ใช้โมเดลซ้ำ คุมความเสี่ยงโมเดล |
| 3 AI engineering platform | RAG & knowledge base, agent orchestration, MLOps/LLMOps, reusable AI components, model serving & observability | สร้างถึง deploy เร็วขึ้น ต้นทุนต่อ workload ลดลง |
| 4 Trust & governance | IAM, privacy & data protection, AI guardrails & policy controls, audit trails & model risk, human-in-the-loop | ตรงนโยบาย ลดความเสี่ยง ตรวจย้อนได้ |
| 5 Consumption & business integration | AI apps & co-pilots, intelligent workflows, industry solutions, enterprise apps (ERP/CRM/ITSM), APIs & embedded AI | รายได้ productivity ตัดสินใจดีขึ้น |
**ความสามารถข้ามชั้น:** multi-cloud/hybrid · scalability & HA · cost & FinOps for AI · observability (AIOps) · DevSecOps & compliance · catalog & self-service · enterprise integration (APIs/events)
**เกณฑ์ลงทุน 5 ข้อ:** business value & strategic fit · data readiness & quality · reusability & platform leverage · security, privacy & risk · total cost & scalability
**Operating model 4 ส่วน:** strategy & value → build & enable → adopt & scale → operate & optimize
**Roadmap 4 ขั้น:** Foundation (0–3 เดือน) → Build (3–6) → Scale (6–12) → Optimize (12+)

## วิเคราะห์ 5 มุม
- **Business:** ลดต้นทุนซ้ำซ้อน ทำ use case ใหม่เร็วขึ้น แต่ต้องลงทุนก้อนแรกก่อนเห็นผลจาก use case
- **Process:** ต้องมีช่องทางรับ use case และเกณฑ์คัดกลาง ไม่งั้นทีมจะสร้างเองต่อ
- **People:** ต้องมีทีม platform ที่มองผู้ใช้ภายในเป็นลูกค้า ไม่ใช่ทีมที่คุมและปฏิเสธ
- **Technology:** ชั้น 1 และ 4 ยากที่สุดและสำคัญที่สุด โมเดลเปลี่ยนเร็ว แต่ข้อมูลกับการกำกับดูแลอยู่นาน
- **Life:** ทีมธุรกิจได้ AI ที่ใช้งานได้จริงเร็วขึ้น โดยไม่ต้องรอ IT สร้างทั้งชุดทุกครั้ง
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** use case ที่สามใช้เวลาน้อยกว่าตัวแรกมาก และฝ่าย security ตรวจครั้งเดียวที่ platform แทนการตรวจทุกโครงการ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Enterprise AI platform | ชุดความสามารถกลางที่ทุก AI use case ใช้ร่วมกัน: ข้อมูล โมเดล เครื่องมือสร้าง การกำกับดูแล | ส่วนกลางของฟู้ดคอร์ต (น้ำ ไฟ ดับเพลิง จ่ายเงิน) | ลดต้นทุนซ้ำซ้อน คุมมาตรฐานได้ที่เดียว | RAG, model gateway, guardrail กลางที่ทุกทีมเรียกใช้ | สร้างใหญ่ก่อนมีคนใช้ หรือกลายเป็นด่านที่ทุกทีมต้องรอ |
| Model registry | ทะเบียนโมเดลพร้อมเวอร์ชัน ผลประเมิน เจ้าของ และสถานะการอนุมัติ | ทะเบียนครุภัณฑ์ที่บอกว่าเครื่องไหนอยู่ไหน ใครดูแล ตรวจล่าสุดเมื่อไร | รู้ว่าโมเดลไหนใช้ที่ไหน ย้อนกลับเวอร์ชันได้ ตรวจได้ | ทะเบียนบอกว่า credit scoring v3 ผ่านการประเมิน ใช้ใน 2 ระบบ | ลงทะเบียนแต่ไม่บังคับ ทีมใช้โมเดลนอกทะเบียน |
| LLMOps | การ deploy, ติดตาม, ประเมิน และปรับปรุงระบบที่ใช้ LLM อย่างต่อเนื่อง (ต่อยอดจาก MLOps) | ฝ่ายซ่อมบำรุงและ QC ของสายการผลิตที่ใช้ LLM | คุณภาพไม่ตกโดยไม่รู้ตัว ต้นทุน token ควบคุมได้ | ทุกครั้งที่เปลี่ยน prompt หรือโมเดล รันชุดทดสอบก่อนขึ้นจริง | มีแต่ deploy ไม่มีชุดทดสอบและการติดตาม |
| Evaluation pass rate | สัดส่วนของรุ่นหรือคำตอบที่ผ่านเกณฑ์ประเมินคุณภาพ ความแม่น และความปลอดภัย | สัดส่วนชิ้นงานที่ผ่าน QC ตามเกณฑ์ | ใช้เป็นประตูก่อนขึ้น production | ภาพตั้งเป้า 95% | เกณฑ์ง่ายเกินจนผ่านหมด หรือชุดทดสอบไม่ตรงกับงานจริง |
**คำที่มีอยู่แล้ว:** [[glossary#Platform engineering / IDP]] — ภาพนี้คือ platform engineering สำหรับ AI · [[glossary#Model routing]] — อยู่ในชั้น 2 · [[glossary#Guardrail]] และ [[glossary#Human-in-the-loop / Approval gate]] — อยู่ในชั้น 4 · [[glossary#Data product]] — ชั้น 1 · [[glossary#Reuse / Compose / Extend]] — หลักเดียวกับ "build once, reuse at scale" · [[glossary#Groundedness check]] — โพสต์วัด grounded-response quality

## ต้องใช้ AI ร่วมด้วยไหม
ทั้งหัวข้อคือ AI จึงถามกลับว่า **ต้องมี platform เต็มรูปแบบไหม** (ความเห็น): องค์กรที่มี use case 1–2 ตัวไม่ต้อง ใช้บริการสำเร็จรูปก่อน · มี 3 ตัวขึ้นไปที่ใช้ข้อมูลภายในชุดเดียวกัน หรือมีข้อกำกับ (ธนาคาร ประกัน สุขภาพ) เริ่มทำของกลางบางชั้น โดยเริ่มที่ data foundation และ trust & governance · สัญญาณเตือน: ทีม platform ไม่มี use case จริงเป็นลูกค้าคนแรก

## มุมวิพากษ์
- **Platform ก่อน use case เสี่ยงสร้างของที่ไม่มีใครใช้:** ทางที่ปลอดภัยกว่าคือ "thin platform" สร้างของกลางจาก use case จริง 2–3 ตัวแรก แล้วค่อยขยาย ภาพเองใส่ use case ไว้ในเฟส Build (3–6 เดือน) ซึ่งใกล้เคียง แต่หัวเรื่อง "platform before use cases" อ่านแล้วชวนให้สร้างรอ
- **หลักฐานเรื่องสาเหตุที่ AI ล้มเหลวไม่ได้ชี้ไปที่ platform อย่างเดียว:** Gartner (ก.ค. 2024) คาดว่า 30% ของโครงการ GenAI จะถูกทิ้งหลัง PoC ภายในสิ้นปี 2025 เพราะข้อมูลแย่ คุมความเสี่ยงไม่พอ ต้นทุนสูง และมูลค่าไม่ชัด ซึ่งสนับสนุนชั้น 1 และ 4 · แต่รายงาน MIT NANDA (2025) ชี้ว่าความล้มเหลวมาจาก workflow ที่ไม่เข้ากับงานจริงและระบบที่ไม่เรียนรู้ ซึ่งเป็นปัญหาชั้น 5 ไม่ใช่โครงสร้างพื้นฐาน
- **KPI ผสมหน่วย:** "Model evaluation pass rate ↑95%" และ "Policy compliance ↑98%" เป็นระดับเป้า แต่ "Cost per AI workload ↓20%" เป็นการเปลี่ยนแปลง อยู่คอลัมน์เดียวกันโดยไม่บอก
- **"Human escalation rate ↓15%" ไม่ใช่เป้าที่ดีเสมอ:** การส่งให้คนตรวจน้อยลงอาจแปลว่ากำกับน้อยลง ในงานความเสี่ยงสูงควรวัดว่าส่งถูกเรื่อง ไม่ใช่ส่งน้อย
- **ชั้น Trust วางอยู่ชั้น 4** แต่การกำกับดูแลต้องครอบทุกชั้น (สิทธิ์เข้าถึงข้อมูลเริ่มที่ชั้น 1) ภาพแก้บางส่วนด้วยการใส่ secure access ไว้ในชั้น 1
- ช่วงตัวเลขผลกระทบ (ต้นทุนลด 15–30%, ส่งมอบเร็วขึ้น 20–40%, productivity 20–35%) ไม่มีแหล่ง และผู้เขียนขายบริการที่ปรึกษาด้านนี้ (DM "AI PLATFORM")

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้:** เรามี AI pilot กี่ตัว และกี่ตัวสร้าง RAG กับการต่อโมเดลเอง · ใครเป็นเจ้าของของกลาง · use case ไหนถ้าทำแล้วได้ของกลางมาด้วย · เราวัดต้นทุนต่อ workload ได้หรือยัง
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำ inventory ของ AI pilot และของที่แต่ละตัวสร้างซ้ำ | CIO/CDO + หัวหน้า AI | ทีมไม่ยอมเปิดเผย · ไม่ทำ = ต้นทุนซ้ำซ้อนโตเงียบ | จำนวน component ที่สร้างซ้ำ (ต้องวัด baseline ก่อน) |
| เลือก use case 2–3 ตัวแรกด้วยเกณฑ์ 5 ข้อ และสร้างของกลางจากมัน | AI steering + เจ้าของธุรกิจ | เลือกตัวที่ดูดีแต่ข้อมูลไม่พร้อม | เวลาจากไอเดียถึง production |
| ทำ guardrail, การกรองข้อมูลส่วนบุคคล และ audit log กลาง | CISO + DPO | ช้าจนทีมหนีไปใช้บริการภายนอกเอง | % use case ที่ผ่าน guardrail กลาง |
| วัดต้นทุนต่อ workload และ component reuse รายไตรมาส | ทีม platform + FinOps | วัดแล้วไม่มีใครใช้ข้อมูล | ต้นทุนต่อ transaction, % use case ที่ใช้ component กลาง |
**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทประกันมี GenAI pilot 6 ตัว (ตอบคำถามลูกค้า สรุปเคลม ช่วยตัวแทนขาย ตรวจเอกสาร ฯลฯ) ทุกตัวต่อโมเดลเอง ใช้ vector DB คนละยี่ห้อ และกรองข้อมูลส่วนบุคคลไม่เหมือนกัน ฝ่าย compliance ต้องตรวจ 6 รอบ ทางแก้: ทำ data product ข้อมูลกรมธรรม์กับเอกสารที่มีเจ้าของ, model gateway ตัวเดียว, guardrail กลางสำหรับ PDPA แล้วย้าย 2 ตัวที่ใช้บ่อยที่สุดขึ้นก่อน ตัวที่ 3 เป็นต้นไปเริ่มบน platform เลย

## เล่าต่อ
- **ถาม (เข้าใจ):** Platform กับ use case ต่างกันยังไง → **ตอบ:** use case คือร้านในฟู้ดคอร์ต platform คือน้ำ ไฟ ระบบจ่ายเงินที่ทุกร้านใช้ร่วม ทำส่วนกลางดี ร้านใหม่เปิดเร็วและปลอดภัยเท่ากัน
- **ถาม (ท้าทาย):** สร้าง platform ก่อนจะไม่ช้าเหรอ ผู้บริหารอยากเห็นผล → **ตอบ:** ช้าจริงถ้าสร้างรอ เลยควรสร้างไปพร้อมกับ use case 2–3 ตัวแรก ผู้บริหารเห็นผลจาก use case ส่วนของกลางเกิดเป็นผลพลอยได้
- **ถาม (เริ่มยังไง):** ไม่มีงบทำทั้ง 5 ชั้น เริ่มชั้นไหน → **ตอบ:** ชั้น 1 (ข้อมูลที่เชื่อได้และมีเจ้าของ) กับชั้น 4 (สิทธิ์และ guardrail) เพราะโมเดลเปลี่ยนได้ทุกปี แต่สองชั้นนี้อยู่นาน

## ทบทวนความจำ
1. Platform 5 ชั้นมีอะไร → data foundation · AI & model services · AI engineering platform · trust & governance · consumption & business integration
2. เกณฑ์ลงทุน use case 5 ข้อ → มูลค่าและความสอดคล้อง · ข้อมูลพร้อม · ใช้ซ้ำได้ · ความเสี่ยง · ต้นทุนรวม
3. ทำไม "platform ก่อน" ถึงเสี่ยง → สร้างของที่ไม่มีใครใช้ ควรสร้างไปพร้อม use case จริง 2–3 ตัว
4. KPI ในภาพผิดตรงไหน → ผสมระดับเป้า (95%, 98%) กับการเปลี่ยนแปลง (−20%) และลด human escalation ไม่ได้ดีเสมอ
5. Gartner กับ MIT NANDA บอกสาเหตุที่ GenAI ล้มเหลวต่างกันยังไง → Gartner: ข้อมูล ความเสี่ยง ต้นทุน มูลค่าไม่ชัด · MIT: workflow ไม่เข้ากับงานจริง ระบบไม่เรียนรู้

## เชื่อมโยง
- [[2026-12-01-assess-before-building-ai-agent]] — ประเมิน 5 ความสามารถก่อนสร้าง agent แล้วเลือก reuse · adapt · build · acquire
- [[2026-11-17-enterprise-ai-orchestration-engine]] — ไส้ในของชั้น 2–3: router, context, validation
- [[2026-11-16-ai-agent-reference-architecture]] — ชั้น 4 แบบละเอียด: policy นอกโมเดล ลงมือแบบย้อนได้
- [[2026-11-17-self-service-data-platform-ai-agents]] — ชั้น 1 ในมุม data platform ที่ผู้ใช้ต่อยอดเองได้
- [[2026-11-17-enterprise-context-fabric]] — ชั้น 1–3 ในมุมบริบทกลางขององค์กร
- [[2026-11-17-enterprise-ai-data-leak-points]] — สิ่งที่ชั้น 4 ต้องปิด
- [[2026-11-18-retail-decision-authority-engineering]] — ผู้เขียนคนเดียวกัน แนวเดียวกัน: สร้างความสามารถกลางก่อน แล้ววัดผลเป็นตัวเลข
- [[2026-11-18-supply-chain-platform-integration]] — หลักเดียวกัน: ทำข้อมูลกลางก่อน แล้วค่อยขยาย use case
- [[2026-11-18-six-layers-ai-governance]] — governance ควรอยู่ใน platform ไม่ใช่ checklist รายโครงการ
- [[2026-11-18-ai-agent-operating-foundation]] — เกี่ยวข้องกัน
- [[2026-11-19-capability-centric-enterprise]] — ลงทุน AI เป็นความสามารถกลาง ไม่ใช่รายโครงการ
- [[2026-11-20-enterprise-ai-gateway-architecture]] — gateway เป็นของกลางใน platform
- [[2026-11-23-aws-enterprise-multimodal-ai-architecture]] — แนวคิดสร้างแพลตฟอร์มกลางก่อน use case ภาพนี้คือตัวอย่างแพลตฟอร์มกลางบน AWS
- [[2026-12-16-industrial-ai-four-levels-build-from-bottom]] — แพลตฟอร์มก่อน use case

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน หัวน้ำเงินเข้ม ลงชื่อ ChalapathiReddyDS (Strategy | Architecture | AI | Transformation) มุมขวาล่าง · disclaimer: ความเห็นเชิงการศึกษา ตัวเลขเป็นเป้าตัวอย่าง ไม่ใช่ผลที่ยืนยันหรือรับประกัน (เรียบเรียง)
**หัวเรื่อง:** Why Enterprise AI Needs a Platform Before It Needs More Use Cases · Build Once • Govern Consistently • Reuse at Scale • Deliver Measurable Business Value · มุมขวา: From isolated pilots to a scalable, trusted and value-driven AI platform
**The executive reality:** มี AI use case เยอะ แต่ผลต่อองค์กรน้อย · โมเดล pipeline และ infrastructure ซ้ำซ้อน · governance, security และคุณภาพไม่สม่ำเสมอ · ต้นทุนและความซับซ้อนสูงขึ้น · ขยาย ใช้ซ้ำ และสร้างมูลค่ายาก (เรียบเรียง)
**The strategic shift:** หยุดขยาย AI experiment แยกตัว สร้าง enterprise AI platform ที่ใช้ซ้ำได้และมีการกำกับ เพื่อเร่ง use case หลายตัวด้วยต้นทุนต่ำกว่า ความเชื่อใจสูงกว่า และผลที่วัดได้ (เรียบเรียง)
**AI investment decision model:** 1 Business value & strategic fit (ขับรายได้ productivity ลดความเสี่ยง หรือคุณค่าลูกค้าไหม) · 2 Data readiness & quality (ข้อมูลมี เชื่อได้ ถูกกฎไหม) · 3 Reusability & platform leverage (ข้อมูล โมเดล บริการ ใช้ซ้ำข้ามฝ่ายได้ไหม) · 4 Security, privacy & risk (ความเสี่ยงคืออะไร ต้องมี guardrail อะไร) · 5 Total cost & scalability (ต้นทุนตลอดอายุและการขยาย)
**The 5-layer enterprise AI platform architecture:** (รายละเอียดตามตารางเฟรมเวิร์ก) 5 Consumption & business integration — เปลี่ยนความสามารถ AI เป็นมูลค่าธุรกิจที่วัดได้ · business outcomes: revenue growth, productivity gain, better decisions, improved customer experience · 4 Trust & governance — AI ที่รับผิดชอบ ปลอดภัย ถูกกฎ ในระดับองค์กร · governance outcomes: policy compliance, risk reduction, auditability & explainability, responsible AI adoption · 3 AI engineering platform — สร้าง deploy และ operate ความสามารถ AI ระดับองค์กร · engineering outcomes: faster build-to-deploy, higher reuse, reliable and scalable ops, lower cost per workload · 2 AI & model services — แคตตาล็อกความสามารถ AI และโมเดลที่มีการกำกับ · model outcomes: higher quality and accuracy, model reuse and consistency, faster experimentation, controlled model risk · 1 Data foundation — แกนข้อมูลที่เชื่อได้และพร้อมสำหรับ AI · data outcomes: trusted and AI-ready data, better data quality and coverage, traceability and compliance, faster data provisioning
**Platform capabilities (cross-cutting):** multi-cloud/hybrid · scalability & high availability · cost & FinOps for AI · observability (AIOps) · DevSecOps & compliance · catalog & self-service · enterprise integration (APIs/events)
**Key KPIs and illustrative targets:**
| KPI | วัดอะไร | เป้าตัวอย่าง |
|---|---|---|
| Platform adoption | % use case บน platform กลาง | ↑ 30% |
| AI component reuse | % use case ที่ใช้โมเดล/บริการซ้ำ | ↑ 30% |
| Cost per AI workload | ค่า compute, โมเดล, inference ต่อ transaction | ↓ 20% |
| AI deployment cycle | เวลาจากไอเดียถึง production (สัปดาห์) | ↓ 25% |
| Model evaluation pass rate | ผ่านเกณฑ์คุณภาพ ความแม่น ความปลอดภัย | ↑ 95% |
| Policy compliance | % use case ที่ตรง AI governance | ↑ 98% |
| Human escalation rate | % คำตอบ AI ที่ต้องให้คนตรวจ | ↓ 15% |
| Realized business value | ผลที่วัดได้ (ต้นทุน productivity รายได้) | ↑ 20% |
หมายเหตุในภาพ: เป้าตัวอย่างเท่านั้น ตรวจ baseline ขอบเขต ความซับซ้อน และช่วงวัดก่อนใช้ ไม่ใช่ benchmark (เรียบเรียง)
**Business impact:** lower cost (ต้นทุน AI ลด 15–30%, ใช้ platform ซ้ำมากขึ้น) · faster delivery (ถึง production เร็วขึ้น 20–40%, จาก pilot ถึง scale) · higher productivity (productivity เพิ่ม 20–35%, workflow อัตโนมัติ) · trusted & compliant AI (ความเสี่ยงและการกำกับดีขึ้น พร้อม audit)
**Enterprise AI platform operating model:** Strategy & value (จัดลำดับผลลัพธ์และ use case มูลค่าสูง กำหนดการลงทุน platform) · Build & enable (สร้างบริการ AI กลางและ component ที่ใช้ซ้ำ ตั้ง governance และ guardrails) · Adopt & scale (นำ use case ขึ้นข้ามฝ่าย ขับการใช้ซ้ำ) · Operate & optimize (ติดตามผลงาน ต้นทุน คุณภาพ ความเสี่ยง ปรับปรุงและขยายต่อเนื่อง)
**Illustrative use case examples:** customer service co-pilot · document intelligence · intelligent search & RAG · fraud & risk detection · IT operations (AIOps) · supply chain optimization · personalization & next best action · financial insights & forecasting
**Maturity roadmap:** 1 Foundation (0–3 เดือน: ประเมิน จัดลำดับ ออกแบบ ตั้ง core platform) · 2 Build (3–6: ใช้ governance & MLOps จริง เปิดบริการใช้ซ้ำ) · 3 Scale (6–12: นำ use case สำคัญขึ้น ขยายการใช้ข้ามฝ่าย) · 4 Optimize (12+: วัดมูลค่าและประสิทธิภาพต้นทุน ขยาย ทำเป็นอุตสาหกรรม และนวัตกรรม)
**Key takeaway:** AI ในองค์กรจะเป็นความสามารถที่ยั่งยืนเมื่อสร้างบน platform ที่เชื่อได้ ใช้ซ้ำได้ และมีการกำกับ ไม่ใช่การเพิ่ม use case แยกตัว (เรียบเรียง) · DM "AI PLATFORM"
**โครงสร้างภาพ:** ซ้ายคือเหตุผล (executive reality → strategic shift → investment decision model) · กลางคือ platform 5 ชั้นซ้อนกัน มีลูกศรขึ้นจากชั้น 1 ถึง 5 และแถบ cross-cutting ด้านล่าง ด้านขวาของแต่ละชั้นคือผลลัพธ์ของชั้นนั้น · ขวาคือ KPI และ business impact · แถวล่างคือ operating model, use case ตัวอย่าง และ roadmap
**สิ่งที่ภาพเพิ่มจากข้อความ:** ผลลัพธ์รายชั้น ความสามารถข้ามชั้น operating model 4 ส่วน และ roadmap 4 ขั้น ซึ่งโพสต์ไม่มี

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| AI ในองค์กรมี pilot มากแต่ผลน้อย (บริบทของภาพ) | ✅ สอดคล้อง: MIT NANDA "The GenAI Divide" (2025, สำรวจผู้นำ 153 คน สัมภาษณ์ 52 ครั้ง วิเคราะห์ 300+ implementation) พบว่าราว 95% ขององค์กรในกลุ่มตัวอย่างไม่เห็นผลต่อ P&L · ⚠️ หัวข่าวมักขยายเกินเป็น "95% ของทุกบริษัท" | สื่อ: https://www.theregister.com/2025/08/18/generative_ai_zero_return_95_percent · https://virtualizationreview.com/articles/2025/08/19/mit-report-finds-most-ai-business-investments-fail-reveals-genai-divide |
| สาเหตุคือข้อมูล governance ต้นทุน (สนับสนุนชั้น 1 และ 4) | ✅ Gartner (29 ก.ค. 2024) คาดว่า 30% ของโครงการ GenAI จะถูกทิ้งหลัง PoC ภายในสิ้นปี 2025 เพราะข้อมูลแย่ คุมความเสี่ยงไม่พอ ต้นทุนสูง มูลค่าไม่ชัด | ทางการ: https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025 |
| KPI เป้า 30%, 20%, 25%, 95%, 98%, 15% | ⚠️ ตัวอย่าง ผู้เขียนระบุเองว่าไม่ใช่ benchmark · ผสมระดับกับการเปลี่ยนแปลง | โพสต์ประกอบ |
| ผลกระทบ: ต้นทุนลด 15–30%, เร็วขึ้น 20–40%, productivity 20–35% | ⚠️ ไม่มีแหล่งในภาพ | — |

### แหล่งอ้างอิง
- infographic และโพสต์ LinkedIn ของ Chalapathi Reddy DS
- Gartner press release, 29 Jul 2024
- MIT NANDA, "The GenAI Divide: State of AI in Business 2025" (ผ่านการรายงานของสื่อ)
