---
title: Enterprise AI Architecture ไม่ได้เริ่มที่เทคโนโลยี — AWS Enterprise Multimodal AI Reference Architecture
source: "Enterprise AI Architecture: It's Not Just About Technology" — โพสต์ LinkedIn ของ Solution Architect (ไม่ระบุชื่อในข้อความที่ได้รับ) พร้อมภาพ "AWS Enterprise Multimodal AI Reference Architecture" ของผู้เขียน — ไม่มีลิงก์
source_date: unknown (ภาพใช้ชื่อ "Amazon SageMaker AI" ซึ่งเปลี่ยนชื่อ ธ.ค. 2024 และยังมี Lookout for Vision ที่ปิดบริการ 31 ต.ค. 2025)
captured: 2026-11-23
type: infographic
tags: [#ai-architecture, #aws, #multimodal, #reference-architecture, #people-process-technology]
related: [[2026-11-18-enterprise-ai-platform-before-use-cases]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-23-board-questions-architecture-spectrum]], [[2026-11-23-ea-vs-sa-direction-and-design]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-11-23-adding-ai-vs-redesigning-workflow]], [[2026-11-23-kafka-llm-event-driven-backbone]]
---

# Enterprise AI Architecture ไม่ได้เริ่มที่เทคโนโลยี — AWS Multimodal AI Reference Architecture

**Infographic:** [aws-enterprise-multimodal-ai-architecture.html](../assets/aws-enterprise-multimodal-ai-architecture.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [aws-enterprise-multimodal-ai-architecture-replica.html](../assets/aws-enterprise-multimodal-ai-architecture-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** สถาปัตยกรรม AI ที่ดีคือแบบที่องค์กรทำได้จริง ดูแลไหว และขยายได้ในงบที่มี เริ่มจากคนและกระบวนการก่อน แล้วค่อยเลือกแพลตฟอร์ม

**ภาพเปรียบ:** เหมือนเปิดครัวกลางของเครือร้านอาหาร ก่อนซื้อเตาราคาแพง ต้องมีพ่อครัวที่ใช้เป็น และสูตรกับขั้นตอนที่ทุกสาขาทำเหมือนกัน ถ้าซื้อเตาก่อน เตาจะดีแค่ไหนก็ช่วยครัวที่ทำงานคนละแบบไม่ได้

**จำ 3 ข้อ**
1. **คน → กระบวนการ → เทคโนโลยี** — ถามเรื่องทักษะและความพร้อมของกระบวนการก่อนเลือกแพลตฟอร์ม ใส่ AI ลงกระบวนการที่รก จะได้ความรกที่เร็วขึ้น
2. **รูปแบบเดียว หลาย use case** — งานเอกสาร เสียง ภาพ และการแพทย์ วิ่งผ่าน 5 ชั้นเดียวกัน (รับข้อมูล → จัดเส้นทาง → AI เฉพาะทาง → AI กลางและการตัดสินใจ → ข้อมูลและผลลัพธ์) ขนาบด้วยเสาความปลอดภัยและเสาปฏิบัติการ/ต้นทุน
3. **พอดีดีกว่าล้ำ** — เลือกจากความต้องการธุรกิจ ต้นทุน คนที่มี และกรอบเวลา ไม่ใช่จากรายชื่อบริการที่ยาวที่สุด

**คำช่วยจำ:** "คนก่อน · รูปแบบเดียว · พอดีกว่าล้ำ"

**ภาพรวมเป็นขั้นตอน:** use case → รับข้อมูลหลายรูปแบบ → จัดเส้นทาง → AI เฉพาะทาง → AI กลาง + กฎธุรกิจ + คนตรวจ → ข้อมูลกลางและระบบธุรกิจ

**Think on Your Feet (60–90 วินาที)** — โครง: PREP
> ประเด็นของผมคือ สถาปัตยกรรม AI ที่ดีไม่ใช่แบบที่ล้ำที่สุด แต่เป็นแบบที่เราทำได้จริงในงบที่มี เหตุผลคือทุกคลาวด์มีบริการ AI ครบหมดแล้ว ตัวที่ทำให้โครงการสำเร็จหรือล้มจึงเป็นคนกับกระบวนการ ตัวอย่างเช่น ภาพอ้างอิงของ AWS ที่ให้งานเอกสาร เสียง ภาพ และการแพทย์ ใช้เส้นทางเดียวกันห้าชั้น ทุกงานผ่านชั้น AI กลางที่มีกฎธุรกิจและคนตรวจ ถ้าองค์กรไม่มีคนดูแลชั้นกลางนี้ หรือกระบวนการตรวจเอกสารแต่ละสาขายังไม่เหมือนกัน ต่อให้ใช้บริการครบทุกตัวก็ไม่ได้ผล สรุปคือ ถามเรื่องคนกับกระบวนการก่อน แล้วค่อยเลือกเทคโนโลยีที่พอดี ที่ทำงานคุณ ข้อไหนที่ยังไม่พร้อม

**ทำพรุ่งนี้ได้เลย:** เอา use case AI ที่กำลังจะทำมาหนึ่งเรื่อง แล้วตอบ 3 คำถามของโพสต์ (คน · กระบวนการ · เทคโนโลยี) ก่อนคุยเรื่องแพลตฟอร์ม

**⚠️ ข้อควรระวัง:** ภาพมีบริการที่ปิดไปแล้ว (Amazon Lookout for Vision ปิด 31 ต.ค. 2025) · บริการเฉพาะทางหลายตัวไม่รองรับภาษาไทย (Comprehend ไม่มีภาษาไทย) องค์กรไทยต้องตรวจเรื่องภาษาก่อนลอกสถาปัตยกรรม

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** จะออกแบบและเลือกแพลตฟอร์ม AI ระดับองค์กรอย่างไร · **ทำไมตอนนี้:** AWS, Azure, Google Cloud, Databricks, Snowflake ต่างมีบริการ AI ครบ การเลือกจึงขึ้นกับความพอดี ไม่ใช่ความสามารถ

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| สถาปัตยกรรมที่ดีเริ่มจาก People, Process, Technology ไม่ใช่ tech stack | ชั้นบนสุดของภาพ (People/Process/Technology) คือเงื่อนไขก่อนเริ่ม ไม่ใช่ป้ายตกแต่ง |
| กระบวนการต้อง lean และเป็นมาตรฐานก่อนใส่ AI | AI ขยายกระบวนการที่มีอยู่ ถ้ากระบวนการไม่นิ่ง ผลจาก AI ก็ไม่นิ่ง (อนุมาน) |
| เลือกแพลตฟอร์มจากความต้องการ ต้นทุน คน และเวลา | เกณฑ์ 4 ข้อนี้ใช้กับทุกคลาวด์ ภาพ AWS เป็นแค่ตัวอย่างหนึ่ง |
| ภาพแสดงหลายความสามารถ AI ผนวกบนแพลตฟอร์มเดียว | คุณค่าอยู่ที่ชั้น 4 ที่ใช้ร่วมกัน (FM, RAG, agent, กฎธุรกิจ, คนตรวจ) มากกว่าบริการเฉพาะทาง (อนุมาน) |
| "It's not about the best tech. It's about the best fit." | สถาปัตยกรรมที่ดูแลไม่ไหว คือสถาปัตยกรรมที่ล้ม แม้จะออกแบบถูก |

## หลักการสำคัญ
1. **พร้อมคนก่อนพร้อมระบบ** — ไม่มีคนดูแล model lifecycle และ human review ชั้น 4 ก็ไม่มีเจ้าของ
2. **กระบวนการนิ่งก่อนใส่ AI** — กระบวนการที่แต่ละสาขาทำไม่เหมือนกัน ทำให้วัดผล AI ไม่ได้
3. **ชั้นกลางที่ใช้ร่วมกัน** — use case ใหม่ควรเพิ่มแค่ส่วนรับข้อมูลและ AI เฉพาะทาง ส่วนที่เหลือใช้ของเดิม
4. **ความปลอดภัยและต้นทุนเป็นเสา ไม่ใช่ชั้นสุดท้าย** — ภาพวางทั้งสองเสาข้างทุกชั้น

## เฟรมเวิร์ก
```
ชั้นบน:  People (ผู้ใช้ธุรกิจ · นักพัฒนา · data scientist · operations)
         Process (รับ use case · เตรียมข้อมูล · model lifecycle · human review)
         Technology (AWS AI/ML · data & integration · security & governance)
use case: A เอกสาร (ธนาคาร ประกัน รัฐ) · B ลูกค้าและเสียง (โทรคมนาคม ค้าปลีก โรงแรม)
          C ตรวจด้วยภาพ (โรงงาน พลังงาน ค้าปลีก) · D การแพทย์ (สุขภาพ ชีววิทยาศาสตร์)
   ↓
1 รับข้อมูลหลายรูปแบบ: เอกสาร · ข้อความ · ภาพ/วิดีโอ · เสียง · ข้อมูลโครงสร้าง
2 เข้าถึง จัดเส้นทาง และ orchestrate: API Gateway → S3 → EventBridge → Step Functions (มี human-in-loop)
3 AI เฉพาะทาง: ข้อความ · เอกสาร · ภาพ/วิดีโอ · เสียง
4 AI กลางและการตัดสินใจ: Bedrock · Knowledge Bases (RAG) · Agents · SageMaker AI · กฎธุรกิจ/คนตรวจ
5 ข้อมูลกลาง (S3, Glue, Lake Formation, OpenSearch, Redshift) → ระบบธุรกิจ (ERP, CRM, EHR, Analytics)
เสาซ้าย: Security & Governance (IAM, Cognito, KMS, Secrets Manager, Macie, Audit Manager, Bedrock Guardrails)
เสาขวา: Operations, Monitoring & Cost (CloudWatch, CloudTrail, Config, SageMaker AI monitoring, Cost Explorer, Budgets, Well-Architected Tool)
```
**รายชื่อบริการเต็มอยู่ในภาคผนวก**

**เทียบกับคลาวด์อื่น (ความเห็น — ชื่อบริการอื่นยังไม่ได้ตรวจสถานะในรอบนี้):** รูปแบบ 5 ชั้น + 2 เสา ใช้ได้กับทุกคลาวด์ สิ่งที่ต่างคือชื่อบริการและราคา จึงควรออกแบบตามรูปแบบก่อน แล้วค่อยใส่ชื่อบริการ

## วิเคราะห์ 5 มุม
- **ธุรกิจ:** ชั้น 5 ผูกกับ ERP/CRM ทำให้ผลของ AI ไปถึงระบบที่ทำเงินจริง · use case ต้องเลือกจากมูลค่า ไม่ใช่จากบริการที่มี
- **กระบวนการ:** human review อยู่ในทั้งชั้น 2 (Step Functions) และชั้น 4 (business rules) จุดส่งต่อคนต้องวาดไว้ตั้งแต่ต้น
- **เทคโนโลยี:** บริการเฉพาะทางกับ foundation model ทำงานซ้อนกันมากขึ้น (เช่น FM อ่านเอกสารและจำแนกได้เอง) ต้องเลือกตามความแม่นยำและต้นทุนต่อเคส
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** use case ที่สองใช้เวลาน้อยกว่าครั้งแรกมาก เพราะใช้ชั้น 2, 4, 5 และสองเสาซ้ำ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| People, Process, Technology (PPT) | กรอบดูความพร้อมสามด้าน: คนและทักษะ กระบวนการ และเครื่องมือ | ก่อนเปิดร้านต้องมีพ่อครัว สูตร และเตา ครบทั้งสามอย่าง | ลดโอกาสซื้อแพลตฟอร์มแล้วไม่มีคนใช้ | ตรวจทักษะทีมก่อนเลือกคลาวด์ | ทำแค่ช่อง Technology ให้ละเอียด อีกสองช่องเขียนลอย ๆ |
| Multimodal AI | AI ที่รับข้อมูลหลายรูปแบบ: ข้อความ เอกสาร ภาพ เสียง | พนักงานที่อ่านอีเมล ดูรูป และฟังเสียงลูกค้าได้ในเคสเดียว | งานจริงมักมาหลายรูปแบบพร้อมกัน เช่น เคลมมีทั้งฟอร์ม รูป และสายโทร | เคลมรถ: ใบเคลม + รูปรถ + เสียงโทรแจ้ง | แยกระบบต่อรูปแบบจนข้อมูลเคสเดียวกันไม่เชื่อมกัน |
| Intelligent Document Processing (IDP) | อ่าน แยก และดึงข้อมูลจากเอกสารอัตโนมัติ แล้วตรวจกฎ | พนักงานคีย์ข้อมูลที่อ่านเร็วและไม่เหนื่อย แต่ยังต้องมีคนตรวจกรณีไม่ชัด | ลดเวลารับเอกสารในงานสินเชื่อ ประกัน และงานรัฐ | ดึงยอดและวันที่จากใบแจ้งหนี้ | ภาษาไทยและลายมือ ต้องทดสอบความแม่นยำก่อนใช้จริง |
| Specialised AI service vs Foundation model | บริการที่ทำงานเดียวเก่ง (OCR, แปลเสียง) เทียบกับโมเดลใหญ่ที่ทำได้หลายงาน | ช่างเฉพาะทาง กับช่างอเนกประสงค์ | เลือกตามความแม่นยำ ต้นทุนต่อเคส และภาษาที่รองรับ | OCR ด้วย Textract หรือให้ FM อ่านภาพ | ใช้ทั้งสองแบบซ้อนกันจนจ่ายสองต่อ |

**คำที่มีอยู่แล้ว:** [[glossary#Reference architecture]] — ภาพนี้เป็นตัวอย่างแบบ vendor-specific · [[glossary#Human-in-the-loop / Approval gate]] — อยู่ทั้งในชั้น orchestration และชั้นตัดสินใจ · [[glossary#RAG (retrieval-augmented generation)]] — Bedrock Knowledge Bases · [[glossary#Guardrail]] — Bedrock Guardrails อยู่ในเสาความปลอดภัย · [[glossary#Model drift]] — SageMaker AI monitoring ในเสาปฏิบัติการ

## มุมวิพากษ์
- ภาพมีบริการที่ปิดไปแล้ว (Lookout for Vision) และไม่มี Amazon Bedrock AgentCore ที่ GA ต.ค. 2025 จึงเป็นภาพ ณ เวลาหนึ่ง ไม่ใช่สถานะปัจจุบัน
- โพสต์บอกว่า "best fit" แต่ภาพแสดงบริการเกือบ 40 ตัว องค์กรขนาดกลางอาจต้องการแค่ไม่กี่ตัว ภาพจึงอาจชวนให้คิดว่าต้องใช้ครบ (ความเห็น)
- บริการเฉพาะทางหลายตัวไม่รองรับภาษาไทย ถ้าลอกไปใช้ในไทยโดยไม่ตรวจ ชั้น 3 อาจใช้ไม่ได้
- ไม่มีตัวเลขต้นทุนหรือผลลัพธ์ เป็นภาพอ้างอิงของผู้เขียนคนเดียว ไม่ใช่ภาพทางการของ AWS (อนุมานจากข้อความโพสต์)
- ไม่มีชั้นวัดคุณภาพของ AI (eval) แยกชัดเจน มีแค่ monitoring และ drift

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตอบ 3 คำถาม PPT ก่อนเลือกแพลตฟอร์ม | Head of AI + เจ้าของกระบวนการ | ไม่ทำ: ได้แพลตฟอร์มที่ไม่มีคนใช้ | % use case ที่ผ่านเช็กลิสต์ PPT ก่อนอนุมัติงบ |
| ทดสอบภาษาไทยของบริการชั้น 3 กับเอกสารจริง | Solution Architect | ความแม่นยำต่ำจนต้องคีย์ซ้ำ | ความแม่นยำต่อฟิลด์ (ต้องวัด baseline ก่อน) |
| กำหนดว่าอะไรเป็นของกลาง (ชั้น 2, 4, 5, สองเสา) | Enterprise Architect | ทุกทีมสร้างของตัวเองซ้ำ | เวลาเปิด use case ที่สองเทียบกับครั้งแรก |
| วาดจุดคนตรวจในทุก use case | เจ้าของกระบวนการ | AI ตัดสินใจเองในเคสที่ไม่ควร | % เคสที่ส่งให้คนตรวจ และอัตราแก้ไข |

**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทประกันไทยอยากทำ IDP สำหรับเคลม ก่อนเลือกแพลตฟอร์ม ทีมพบว่าใบเคลมเป็นภาษาไทยปนลายมือ และแต่ละสาขาตรวจเอกสารไม่เหมือนกัน จึงเริ่มจากทำขั้นตอนตรวจให้เป็นมาตรฐานหนึ่งเดือน แล้วทดสอบ OCR หลายตัว (บริการเฉพาะทาง และ FM ที่อ่านภาพได้) กับใบเคลมจริง 500 ใบ เลือกตัวที่แม่นที่สุดต่อต้นทุน แล้ววางบนรูปแบบ 5 ชั้นเดิม

## เล่าต่อ
- **ถาม (เข้าใจ):** ภาพนี้ต่างจากรายชื่อบริการ AWS ธรรมดาอย่างไร → **ตอบ:** มันจัดบริการเป็นเส้นทางเดียว 5 ชั้น มีของกลางที่ทุก use case ใช้ร่วม และมีเสาความปลอดภัยกับต้นทุนขนาบ
- **ถาม (ท้าทาย):** ถ้าเลือก AWS ไปแล้ว คำแนะนำเรื่อง "best fit" ยังมีประโยชน์ไหม → **ตอบ:** มี เพราะใน AWS เองก็ต้องเลือกระหว่างบริการเฉพาะทางกับ foundation model และต้องเลือกว่าจะใช้กี่ตัว
- **ถาม (เริ่มยังไง):** เริ่มจากชั้นไหน → **ตอบ:** เลือก use case เดียว ทำชั้น 1–5 แบบบางที่สุดให้ครบ พร้อมสองเสา ดีกว่าทำชั้นเดียวให้สมบูรณ์

## ทบทวนความจำ
1. สามคำถามที่โพสต์ให้ถามก่อนเลือกเทคโนโลยีคืออะไร → คนมีทักษะพอไหม กระบวนการ lean และเป็นมาตรฐานไหม แพลตฟอร์มไหนเหมาะกับธุรกิจ
2. ห้าชั้นของภาพเรียงอย่างไร → รับข้อมูล → เข้าถึงและจัดเส้นทาง → AI เฉพาะทาง → AI กลางและการตัดสินใจ → ข้อมูลและผลลัพธ์
3. สองเสาข้างภาพคืออะไร → Security & Governance และ Operations, Monitoring & Cost Management
4. บริการในภาพตัวไหนปิดไปแล้ว → Amazon Lookout for Vision (31 ต.ค. 2025) AWS แนะนำ SageMaker AI หรือ Bedrock แทน
5. เกณฑ์เลือกแพลตฟอร์มสี่ข้อของผู้เขียนคืออะไร → ความต้องการธุรกิจ ต้นทุน คนที่มี กรอบเวลา

## เชื่อมโยง
- [[2026-11-18-enterprise-ai-platform-before-use-cases]] — แนวคิดสร้างแพลตฟอร์มกลางก่อน use case ภาพนี้คือตัวอย่างแพลตฟอร์มกลางบน AWS
- [[2026-11-20-enterprise-ai-gateway-architecture]] — ชั้น 2 ของภาพยังไม่มี AI gateway แยก โน้ตนั้นอธิบายว่าทำไมควรมี
- [[2026-11-16-ai-agent-reference-architecture]] — reference architecture ฝั่ง agent เทียบกับชั้น 4 ของภาพนี้
- [[2026-11-23-board-questions-architecture-spectrum]] — วางภาพนี้บนผัง 9 ชั้นได้: ชั้น 3–4 อยู่ใน software/application, เสาซ้ายคือ Security
- [[2026-11-23-ea-vs-sa-direction-and-design]] — ผู้เขียนเป็น Solution Architect ภาพนี้คืองานออกแบบระดับ SA ใต้ทิศทางของ EA
- [[2026-11-17-enterprise-ai-data-leak-points]] — จุดรั่วของข้อมูลที่เสาความปลอดภัย (Macie, KMS, Guardrails) ต้องปิด
- [[2026-11-23-nine-ai-concepts-before-buying]] — ชั้น 4 (Bedrock Agents, Knowledge Bases) คือตัวอย่าง harness และ agent loop บน AWS
- [[2026-11-23-adding-ai-vs-redesigning-workflow]] — คน กระบวนการ ก่อนเทคโนโลยี มุมเดียวกัน
- [[2026-11-23-kafka-llm-event-driven-backbone]] — ชั้น 2 ของ AWS (EventBridge, Step Functions) ทำหน้าที่คล้าย Kafka ในภาพนี้

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** แนบในโพสต์ผู้เขียน ไม่มีโลโก้หรือลายน้ำของ AWS ในภาพ (มีแค่ไอคอน)
**แถบบน:** People — Business Users • Developers • Data Scientists • Operations · Process — Use Case Intake • Data Preparation • Model Lifecycle • Human Review · Technology — AWS AI/ML Services • Data & Integration • Security & Governance
**Example Use Cases (Across Industries):** A. Intelligent Document Processing (Banking, Insurance, Government) · B. Customer & Voice Intelligence (Telecom, Retail, Hospitality) · C. Visual Inspection (Manufacturing, Energy, Retail) · D. Clinical Intelligence (Healthcare, Life Sciences)
**1 Enterprise Input & Ingestion (Multi-Modal Data):** Documents (PDF, Forms, Invoices) · Text (Email, Chat, Notes) · Images / Video (Photos, CCTV, Scans) · Voice / Audio (Calls, Meetings, Dictation) · Structured Data (ERP, CRM, EHR, etc.)
**2 Access, Routing & Orchestration (Secure, Scalable, Event-Driven):** Amazon API Gateway (Secure API access) → Amazon S3 (Data ingestion & storage) → Amazon EventBridge (Event routing & integration) → AWS Step Functions (Workflow orchestration; Conditional, parallel, human-in-loop)
**3 Specialized AWS AI Processing (Multi-Modal Capabilities):**
- A. Text & Language Intelligence: Amazon Comprehend (Sentiment, entities, PII) · Amazon Comprehend Medical (Clinical entities (Rx, Dx, PHI)) · Amazon Translate (Multi-language translation)
- B. Document Intelligence: Amazon Textract (OCR, forms, tables, receipts) · Amazon Comprehend (Classification & key insights) · AWS Lambda (Field validation & enrichment)
- C. Image & Video Intelligence: Amazon Rekognition (Image & video analysis) · Amazon SageMaker AI (Custom vision models) · Amazon Lookout for Vision (Managed visual inspection)
- D. Voice & Speech Intelligence: Amazon Transcribe (Speech-to-text) · Amazon Lex (Conversational AI) · Amazon Polly (Text-to-speech) · AWS HealthScribe (Clinical conversation → draft notes)
**4 Shared AI Intelligence & Decision Services (Generative AI, RAG, ML):** Amazon Bedrock (Foundation models, Generative AI, RAG) · Amazon Bedrock Knowledge Bases (Enterprise knowledge & retrieval (RAG)) · Agents for Amazon Bedrock (Task automation, tool use, multi-step actions) · Amazon SageMaker AI (Build, train, tune, deploy & monitor custom ML models) · Business Rules / Human Review (Automated decisions with human-in-loop)
**5 Enterprise Data, Integration & Outcomes (Business Value):** Enterprise Data Foundation — Amazon S3 (Data lake) · AWS Glue (Data integration & catalog) · AWS Lake Formation (Data governance & access control) · Amazon OpenSearch Service (Search & analytics) · Amazon Redshift (Enterprise analytics & BI) → Enterprise Systems & Business Outcomes — ERP (SAP, Oracle, etc.) · CRM (ServiceNow, Salesforce) · EHR (Healthcare systems) · Analytics & Reporting (QuickSight, BI)
**เสาซ้าย Security & Governance:** AWS IAM (Access control) · Amazon Cognito (User identity (B2B/B2C)) · AWS KMS (Encryption (data & models)) · AWS Secrets Manager (Credentials & API keys) · Amazon Macie (Sensitive data discovery (PII/PHI)) · AWS Audit Manager (Compliance & audit) · Amazon Bedrock Guardrails (Responsible AI & content safety)
**เสาขวา Operations, Monitoring & Cost Management:** Amazon CloudWatch (Monitoring, logs & alerts) · AWS CloudTrail (API & activity auditing) · AWS Config (Configuration & compliance) · Amazon SageMaker AI (Model monitoring & drift detection) · AWS Cost Explorer (Cost visibility & optimization) · AWS Budgets (Cost guardrails & alerts) · AWS Well-Architected Tool (Architecture review & best practices)

**โครงสร้างภาพ:** แถบ PPT บนสุด → แถว use case ในกรอบเส้นประ → 5 ชั้นเรียงบนลงล่างพร้อมลูกศร → สองเสาแนวตั้งขนาบซ้ายขวา · สีกรมท่าคือหัวข้อและกล่องชั้น พื้นฟ้าอ่อนคือกล่องบริการ · ข้อความหลัก "แพลตฟอร์มเดียวหลาย use case" อยู่ที่ชั้น 4
**สิ่งที่ภาพเพิ่มจากข้อความ:** ข้อความพูดเรื่องหลักคิด PPT ส่วนภาพให้รูปแบบ 5 ชั้น + 2 เสาที่นำไปใช้กับคลาวด์อื่นได้

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Amazon Lookout for Vision เป็นบริการที่ใช้ได้ | ❌ ปิดบริการ 31 ต.ค. 2025 AWS แนะนำ SageMaker AI หรือ Bedrock แทน (หน้า API reference ตอนนี้ 404) | AWS [FAQ](https://aws.amazon.com/lookout-for-vision/faqs) · [AWS ML blog: alternatives](https://aws.amazon.com/blogs/machine-learning/exploring-alternatives-and-seamlessly-migrating-data-from-amazon-lookout-for-vision/) |
| ชื่อ "Amazon SageMaker AI" | ✅ AWS เปลี่ยนชื่อจาก SageMaker เป็น SageMaker AI ธ.ค. 2024 | AWS [document history](https://docs.aws.amazon.com/sagemaker/latest/dg/doc-history.html) |
| "Agents for Amazon Bedrock" เป็นทางเดียวสำหรับ agent | ⚠️ ยังใช้ได้ แต่ AWS มี Amazon Bedrock AgentCore (GA 13 ต.ค. 2025) สำหรับ deploy และดูแล agent เพิ่ม ภาพไม่มี | AWS [What's New](https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available) |
| Comprehend ใช้กับข้อความทั่วไป | ⚠️ ฟีเจอร์ในภาพ (sentiment, entities, PII, classification) ยังอยู่ แต่บางฟีเจอร์อื่นปิดรับลูกค้าใหม่ปี 2026 และ **ไม่รองรับภาษาไทย** | AWS [feature availability change](https://docs.aws.amazon.com/comprehend/latest/dg/comprehend-availability-change.html) · [supported languages](https://docs.aws.amazon.com/comprehend/latest/dg/supported-languages.html) |
| บริการเสียงรองรับภาษาไทย | ✅ Transcribe และ Lex V2 มี th-TH · ⚠️ Polly ไม่พบภาษาไทยในหน้ารายการภาษา · ⚠️ Textract ระบุ 40+ ภาษาแต่ไม่ได้ระบุภาษาไทย | AWS [Transcribe](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) · [Lex V2](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) · [Polly](https://docs.aws.amazon.com/polly/latest/dg/supported-languages.html) · [Textract FAQ](https://aws.amazon.com/textract/faqs/) |
| AWS HealthScribe ยังให้บริการ | ✅ หน้าผลิตภัณฑ์ยังเปิดอยู่ | AWS [HealthScribe](https://aws.amazon.com/healthscribe/) |

### แหล่งอ้างอิง
- AWS Lookout for Vision FAQ — https://aws.amazon.com/lookout-for-vision/faqs
- AWS ML Blog, alternatives to Lookout for Vision — https://aws.amazon.com/blogs/machine-learning/exploring-alternatives-and-seamlessly-migrating-data-from-amazon-lookout-for-vision/
- SageMaker AI document history — https://docs.aws.amazon.com/sagemaker/latest/dg/doc-history.html
- Amazon Bedrock AgentCore GA — https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
- Amazon Comprehend feature availability change — https://docs.aws.amazon.com/comprehend/latest/dg/comprehend-availability-change.html
- AWS Services in Sunset — https://docs.aws.amazon.com/general/latest/gr/sunset_services.html
