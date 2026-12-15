---
title: เตรียมข้อมูลให้ Enterprise AI — Lineage, Cleaning, Medallion และช่องว่างก่อนขึ้น Production
source: Artifact “Data Lineage + Cleaning + Medallion” ที่ผู้ใช้ส่งให้วิเคราะห์; ประเมินเสริมด้วย NIST AI RMF และ OWASP GenAI Security Project
captured: 2026-12-08
type: analysis
tags:
  - data-readiness
  - enterprise-ai
  - data-lineage
  - data-quality
  - medallion
  - ai-governance
related:
  - 2026-12-08-how-data-lineage-works-net-revenue
  - 2026-12-08-data-cleaning-eight-steps
  - 2026-12-08-data-governance-14-capabilities-connected
  - 2026-12-08-data-to-ai-governance-five-upgrades
  - 2026-12-08-production-agentic-reference-architecture
---

# เตรียมข้อมูลให้ Enterprise AI — Lineage, Cleaning, Medallion และช่องว่างก่อนขึ้น Production

## สรุปสั้น

Artifact “Data Lineage + Cleaning + Medallion” อธิบายได้ดีว่า KPI เดินทางจากระบบต้นทาง ผ่านการล้างและแปลงข้อมูล ไปถึงชั้นรายงานหรือ AI อย่างไร และชี้ว่าความสะอาดอย่างเดียวไม่พอ: AI ต้องมีความหมายทางธุรกิจ สิทธิ์เข้าถึง ที่มา freshness และชุดคำถามสำหรับตรวจคำตอบด้วย

อย่างไรก็ตาม artifact เป็น **ภาพอธิบายแนวคิดบนตัวอย่างข้อมูลสมมติ** ไม่ใช่หลักฐานว่าองค์กรมี controls หรือ production operations ครบแล้ว จึงเหมาะเป็น teaching aid และ discovery checklist มากกว่าเป็น enterprise readiness sign-off

## 1. Artifact อธิบายอะไร

ตัวอย่างใช้ KPI “รายได้สุทธิ” สำหรับเดือนตุลาคม โดยคำนวณจากยอดขาย 120,000 บาท หัก credit 20,000 บาทและส่วนลด 5,000 บาท เหลือ 95,000 บาท ทั้งหมดเป็นตัวเลขสมมติ

### Medallion: แยกข้อมูลตามความพร้อม

- **Bronze:** เก็บข้อมูลตามที่รับมา เพื่อย้อนตรวจและประมวลผลใหม่ได้
- **Silver:** แก้ชนิดข้อมูล รูปแบบ ค่าว่าง ค่าซ้ำ และค่าผิดปกติ พร้อมตรวจคุณภาพ
- **Gold:** จัดข้อมูลและกฎธุรกิจให้พร้อมตอบโจทย์ เช่น fact table หรือ metric สำหรับรายงาน
- **Serving:** เปิดใช้ผ่าน dashboard, API หรือ agent ตามสิทธิ์และบริบท

ชื่อและขอบเขตแต่ละชั้นเป็นรูปแบบหนึ่งที่นิยมใช้ ไม่ใช่มาตรฐานบังคับ ทุกองค์กรควรนิยามความหมายและเกณฑ์ผ่านของตนเอง

### Cleaning: ทำซ้ำได้และอธิบายได้

ลำดับในภาพคือ สำรวจข้อมูล → แก้ชนิดข้อมูล → ทำรูปแบบให้เป็นมาตรฐาน → จัดการค่าว่าง → ตรวจค่าซ้ำ → พิจารณาค่าผิดปกติ → validate → บันทึกสิ่งที่เปลี่ยน

หลักที่ควรยึดคืออย่าแก้ไฟล์ดิบโดยตรง บันทึกกฎไว้เป็นโค้ดหรือ pipeline ที่ทำซ้ำได้ และเก็บเหตุผลกับจำนวนแถวที่ได้รับผลกระทบ การตัดทิ้งหรือเติมค่าต้องมีเหตุผลจากเจ้าของข้อมูล ไม่ควรเดาความหมายจากสถิติอย่างเดียว

### Lineage: ติดตาม KPI ย้อนและไปข้างหน้า

- **Upstream lineage:** KPI มาจากระบบ ตาราง คอลัมน์ และการแปลงใด ใช้สืบหาสาเหตุเมื่อตัวเลขผิด
- **Downstream lineage:** ข้อมูลหรือสูตรนี้ถูกใช้โดยรายงาน โมเดล หรือ workflow ใด ใช้ประเมินผลกระทบก่อนเปลี่ยน
- ในตัวอย่าง credit ซ้ำทำให้หักยอดซ้ำจนได้ 75,000 บาทแทน 95,000 บาท lineage ช่วยไล่กลับไปเจอแหล่งปัญหา

แผนภาพ lineage แบบคงที่ช่วยสื่อสารได้ แต่ production ควรสร้างหลักฐานจากการรันจริง โดยผูกกับเวอร์ชันโค้ด เวลา run, input snapshot, quality results และ downstream dependencies

### Semantic layer และ ontology: ทำให้ AI รู้ว่าข้อมูลหมายถึงอะไร

- **Glossary:** อธิบายคำให้คนเข้าใจ
- **Semantic layer:** นิยาม metric และมิติให้รายงานหรือแอปเรียกใช้สูตรเดียวกัน
- **Ontology:** ระบุชนิดของสิ่งในธุรกิจ ความสัมพันธ์ กฎ และข้อห้ามที่เครื่องตรวจได้
- **Lineage:** ระบุว่าค่าหนึ่งมาจากไหนและผ่านอะไรบ้าง

แนวทางเริ่มเล็กใน artifact คือเลือก KPI/use case เดียว ตั้งคำถามจริง 6–10 ข้อ สร้างชนิดข้อมูล 3–5 ชนิด และกฎสำคัญ 2–3 ข้อ แล้วให้ผู้รู้ธุรกิจอนุมัติและเปลี่ยนเป็น test ได้

## 2. รายการความพร้อมด้านข้อมูลสำหรับ AI ที่ artifact เสนอ

Artifact เสนอสิ่งที่ agent ต้องมีเพิ่มจากข้อมูลสะอาด 11 รายการ:

1. นิยามธุรกิจของ metric และข้อมูล
2. Metadata ที่บอกความหมาย grain และโครงสร้าง
3. Master/reference IDs เพื่อเชื่อมตัวตนข้ามระบบ
4. Freshness และ SLA
5. สิทธิ์เข้าถึงและการคุ้มครองข้อมูลส่วนบุคคล
6. ช่องทางเรียกใช้ที่ควบคุมได้ เช่น API หรือ MCP
7. Quality flags ที่ผู้ใช้และ agent มองเห็น
8. Lineage ของข้อมูลและคำตอบ
9. เอกสารอ้างอิงสำหรับ RAG
10. Decision traces ที่อธิบายเหตุผลของข้อยกเว้น
11. Golden questions สำหรับทดสอบคำตอบ

รายการนี้เป็นฐานที่มีประโยชน์ แต่การมีชื่อหัวข้อในเอกสารยังไม่เท่ากับการมีระบบควบคุมที่ใช้งานและผ่านการทดสอบแล้ว

## 3. ช่องว่างที่ต้องเติมก่อนเรียกว่า Enterprise-ready

### A. Business ownership และ data contract

- ตั้ง data owner, steward, technical custodian และผู้อนุมัตินิยาม metric
- ทำ data contract ระหว่างระบบต้นทางกับผู้ใช้ข้อมูล: schema, semantics, key, freshness, quality, backward compatibility และการแจ้งเปลี่ยนแปลง
- ตกลง system of record, วิธีตัดสินเมื่อแหล่งข้อมูลขัดกัน และกระบวนการแก้ dispute
- ระบุ grain, time zone, สกุลเงิน, VAT, refund/credit, effective date, accounting period และการ restate ข้อมูลย้อนหลัง

### B. Security, privacy และ access governance

- จัดชั้นข้อมูลและระบุข้อมูลส่วนบุคคล/ข้อมูลอ่อนไหวตามนโยบายที่ใช้กับองค์กร
- บังคับใช้ least privilege ทั้งกับผู้ใช้ agent service identity, API, warehouse, vector store และ log
- ออกแบบ row/column/tenant filtering ที่ต้นทางหรือชั้นบริการ ไม่ฝากการกรองไว้กับ prompt
- กำหนด retention, deletion, masking, encryption, secrets management, audit และการอนุมัติการใช้ข้อมูล
- ทดสอบว่าผู้ใช้หรือ agent หนึ่งรายไม่สามารถอ่านข้อมูลของอีกทีม/ลูกค้า และไม่มีข้อมูลลับหลุดใน log หรือคำตอบ

### C. Pipeline reliability และ data operations

- รองรับ schema evolution, late-arriving events, duplicate/replay, idempotency, incremental load, backfill และการย้อนคืน
- กำหนด freshness/availability SLO, alert owner, retry policy, dead-letter/quarantine, recovery point/time และ runbook
- เชื่อม quality gate กับ deployment: ถ้า critical checks ไม่ผ่าน ต้องหยุดเผยแพร่หรือแสดงสถานะข้อมูลผิดปกติอย่างชัดเจน
- เก็บข้อมูล lineage ระดับ run และ transformation version พร้อมผลตรวจ
- วัดต้นทุนและ capacity ของ compute, storage, retrieval และการเรียก model

### D. RAG และเอกสาร

- ระบุ source of truth, เจ้าของ, เวอร์ชัน, วันมีผล, วันหมดอายุ และสิทธิ์ของแต่ละเอกสาร
- สืบทอด document ACL ไปถึง retrieval; ผู้ใช้ที่ไม่มีสิทธิ์ต้องค้นไม่พบ แม้จะรู้คำถาม
- กำหนดการ ingest/update/delete, deduplication, chunking, index version และ stale-document handling
- ทดสอบการตอบพร้อม citation และการ abstain เมื่อไม่มีเอกสารที่รองรับ
- ถือเอกสารที่ดึงมาเป็นข้อมูลที่ไม่น่าเชื่อถือเสมอ เพราะเนื้อหาอาจมี prompt injection ได้

### E. Agent controls และ human oversight

- เริ่มด้วย read-only tools และ allowlist ของ action ที่อนุญาต
- จำกัดเครื่องมือ, ขอบเขตข้อมูล, จำนวนครั้ง, runtime และวงเงินต้นทุน
- ทุกการตัดสินใจเรื่อง access ต้องตรวจที่ระบบปลายทาง ไม่ใช้คำตอบของ LLM เป็น authorization
- ต้องมี human approval สำหรับการแก้ข้อมูล ส่งข้อมูลออก ทำธุรกรรม หรือการกระทำที่กระทบลูกค้า/พนักงาน
- รองรับ kill switch, rollback, idempotent actions, audit trail และระบุผู้รับผิดชอบเมื่อ agent ทำผิด

OWASP ระบุความเสี่ยงสำคัญของ GenAI/agentic systems เช่น prompt injection, sensitive information disclosure, excessive agency, supply chain, data/model poisoning และ unbounded consumption การใช้ RAG หรือเพิ่มคำสั่งใน prompt ไม่ใช่ตัวแทนของการคุมสิทธิ์และออกแบบขอบเขตเครื่องมือ ([OWASP GenAI Top 10, 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/), [OWASP: Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), [OWASP: Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/))

### F. Evaluation และ model lifecycle

- สร้าง golden dataset จากงานจริง พร้อมคำตอบอ้างอิง แหล่งข้อมูล สิทธิ์ที่คาดหวัง และเวอร์ชัน
- วัด correctness, groundedness/citations, abstention, freshness, policy compliance และ error severity
- ทดสอบ prompt injection, poisoned documents, access boundary, ambiguous/contradictory data, tool errors และ load/cost
- ประเมินทุกครั้งที่เปลี่ยน model, prompt, retrieval, ontology, metric logic หรือ source data
- บันทึก model/provider/version, prompt/config version, tool calls, retrieved evidence และผู้อนุมัติเท่าที่นโยบายอนุญาต

### G. Operating model และการบริหารความเสี่ยง AI

- จัดระดับความเสี่ยงตามผลกระทบของ use case และกำหนด reviewer/approver ให้ตรงกับความเสี่ยง
- ระบุ incident owner, escalation path, communication, rollback และ post-incident review
- กำหนดผู้รับผิดชอบระบบหลัง go-live: business owner, data owner, product/engineering, security, privacy และ support
- วัดผลทางธุรกิจและความเสี่ยงต่อเนื่อง ไม่ดูเฉพาะความแม่นของโมเดล

NIST AI RMF เสนอกรอบบริหารความเสี่ยงผ่าน Govern, Map, Measure และ Manage และมี Generative AI Profile สำหรับความเสี่ยงของ GenAI โดยกรอบนี้เป็นแนวทางสมัครใจ ไม่ใช่ใบรับรองหรือการยืนยันว่าระบบปลอดภัยแล้ว ([NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), [NIST AI RMF resources](https://www.nist.gov/itl/ai-risk-management-framework/ai-risk-management-framework-resources))

## 4. วิธีประเมินสถานะจาก artifact นี้

ใช้สถานะเหล่านี้แยกแนวคิดออกจากความพร้อมจริง:

- **กล่าวถึง:** มีหัวข้อหรือภาพอธิบาย
- **กำหนดแล้ว:** มี owner, policy, SLA, threshold และ process ที่อนุมัติ
- **สร้างแล้ว:** control/pipeline/test ทำงานใน environment ที่ระบุ
- **พิสูจน์แล้ว:** มีผลทดสอบและ evidence ที่ตรวจย้อนหลังได้
- **ปฏิบัติการแล้ว:** มีคนรับผิดชอบ monitoring, incidents, change และ recovery

จาก artifact ที่ส่งมา ส่วนใหญ่ยังอยู่ระดับ **กล่าวถึง/อธิบายแนวคิด** ตัวอย่างเช่นมีรายการ freshness, access control และ golden questions แต่ยังไม่มี SLA, permission policy, test results หรือ operational evidence ให้ยืนยันระดับ production

## 5. เส้นทางทำ pilot แบบปลอดภัยและตรวจสอบได้

1. **กำหนดขอบเขต:** หนึ่ง workflow หรือ KPI, ผู้ใช้, คำถาม, decision, data owner และผลกระทบหากผิด
2. **ทำ baseline:** บันทึกคุณภาพ/ความสด/เวลาทำงาน/ข้อผิดพลาดในปัจจุบัน และระบุข้อมูลที่ห้ามใช้
3. **สร้าง data path:** Bronze ที่ย้อนกลับได้ → Silver ที่มี quality gates → Gold/semantic metric ที่เจ้าของธุรกิจอนุมัติ
4. **ทดสอบ read-only:** ให้ agent อ่านข้อมูลผ่าน API/semantic layer ที่กำหนด พร้อม user-scoped permissions
5. **สร้าง evaluation pack:** คำถามจริง, expected answer, evidence, no-answer cases, access tests และ prompt-injection cases
6. **ทดสอบการปฏิบัติการ:** log, alerts, cost/latency, incident owner, rollback และ recovery
7. **ตัดสิน Go/No-go:** ลูกค้า/เจ้าของงานกำหนด target เอง; หยุดหากมีการรั่วไหลข้ามสิทธิ์, แหล่งข้อมูลตรวจไม่ได้, critical control ไม่ผ่าน หรือไม่มีผู้รับผิดชอบหลังเปิดใช้

เกณฑ์ผ่านควรกำหนดก่อนเริ่ม pilot และสอดคล้องกับผลกระทบของ use case ไม่มีค่า accuracy หรือ SLA ตัวเลขเดียวที่ใช้ได้กับทุกองค์กร

## ข้อสรุปสำหรับ TH8

ใช้ artifact นี้อธิบายความสัมพันธ์ระหว่าง cleaning, medallion, lineage, ontology และ AI readiness ได้ดี แต่ควรติดป้ายว่า **ตัวอย่างสมมติ/สื่ออธิบายแนวคิด** เมื่อใช้สื่อสารกับลูกค้า จากนั้นใช้รายการช่องว่างในบทนี้เป็น discovery checklist เพื่อระบุสิ่งที่ลูกค้ามีจริง ผู้รับผิดชอบ หลักฐาน และสิ่งที่ต้องสร้างก่อนทดลองใช้

อย่าเรียกว่าข้อมูล “AI-ready” เพียงเพราะล้างแล้วหรือมี semantic layer; ควรมีหลักฐานว่า agent เข้าถึงข้อมูลได้ตามสิทธิ์ ตอบคำถามตามเกณฑ์ที่ตกลง แสดงที่มาได้ และมีทีมดูแลเมื่อข้อมูลหรือระบบผิดพลาด
