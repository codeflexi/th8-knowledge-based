---
title: Hub — Enterprise Architecture
type: hub
updated: 2026-12-16
tags: [#hub, #enterprise-architecture]
---

# Hub — Enterprise Architecture

**Infographic:** [cj-express-capability-infographic.html](../assets/cj-express-capability-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

**หัวข้อนี้คืออะไร:** EA ในความหมายที่ใช้ได้จริง คือการทำให้ทุกงานในองค์กรต่อยอดจากกันได้ วัดเป็นเงินได้ และทีมอยากใช้ ไม่ใช่การวาดแผนภาพ

**Infographic:** [enterprise-architecture-infographic.html](../assets/enterprise-architecture-infographic.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

**Capability map รายอุตสาหกรรม L1–L4 (ร่างของเรา, ไทย/อังกฤษ):** [การผลิต](../assets/2026-12-04-manufacturing-capability-map.html) · [ธนาคารในเอเชีย + Thought Machine](../assets/asia-bank-capability-map-l1-l4.html) · [ซื้อมาขายไป / นำเข้าเครื่องดื่ม + ERP](../assets/trading-distribution-capability-map-l1-l4.html) ([CSV](../assets/trading-distribution-capability-map-l1-l4.csv)) · [ค้าปลีกแบบ CJ Express + SAP S/4HANA, POS, WMS, TMS, Prediction](../assets/cj-retail-capability-map-l1-l4.html) ([CSV](../assets/cj-retail-capability-map-l1-l4.csv) · [ออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/cj-retail-capability-map-l1-l4.html)) · [ผลิตและจำหน่ายอาหาร/เครื่องดื่มแบบโอวัลติน + SAP, MES, QMS, WMS, TMS, DMS, Prediction](../assets/ovaltine-fnb-capability-map-l1-l4.html) ([CSV](../assets/ovaltine-fnb-capability-map-l1-l4.csv) · [ออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ovaltine-fnb-capability-map-l1-l4.html)) · [Biotech / biopharma + SAP, ELN, LIMS, MES, eQMS, CTMS, RIM, Prediction](../assets/biotech-capability-map-l1-l4.html) ([CSV](../assets/biotech-capability-map-l1-l4.csv) · [ออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/biotech-capability-map-l1-l4.html)) · [รับเหมาก่อสร้าง + SAP, BIM/CDE, P6, Estimating, Field & QHSE, EAM, Prediction](../assets/construction-capability-map-l1-l4.html) ([CSV](../assets/construction-capability-map-l1-l4.csv) · [ออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/construction-capability-map-l1-l4.html)) · [โรงพยาบาลเอกชน + HIS/EMR, LIS, RIS/PACS, Pharmacy, Billing & claims, SAP, CRM, Prediction](../assets/healthcare-capability-map-l1-l4.html) ([CSV](../assets/healthcare-capability-map-l1-l4.csv) · [ออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/healthcare-capability-map-l1-l4.html)) — ป้ายช่องทาง Mobile / Open API / Ops Portal / AI Agent / core

## ภาพรวมจากทุกโน้ตในหัวข้อนี้
EA ที่ได้ผลมี 4 ชิ้นต่อกัน (ความเห็น จากการรวมโน้ตด้านล่าง)
```
หลักคิด (ฐานเดียว ต่างจังหวะ) → ใช้กับธุรกิจจริง (capability → P&L) → สื่อสารขึ้นข้างบน (ภาษาบอร์ด) → ทำงานกับทีมข้างล่าง (อิทธิพล ไม่ใช่บังคับ)
```
**คำช่วยจำของทั้งหัวข้อ:** "ฐานเดียว · เห็นเงิน · พูดภาษาคนฟัง · เป็นปั๊มไม่ใช่ด่าน"

**ซีรีส์ย่อย:** [[hub-aieaf-esms-series]] — 6 ตอนของ AIEAF/ESMS อ่านต่อกันพร้อมจุดที่ขัดกัน

## ลำดับการอ่านที่แนะนำ
- [[2026-12-04-ba-60-questions-by-stage]] — 60 คำถามของ BA ตามช่วงโครงการ ใช้เติมงาน AS-IS → TO-BE และ workshop requirement
1. [[2026-11-11-eea-part20-capability-maturity-coherence]] — หลักคิด: แต่ละ capability โตคนละจังหวะได้ แต่ต้องยืนบนฐานเดียวกัน
2. [[2026-11-11-retail-business-capability-architecture-pl]] — ใช้จริง: ไล่จากปัญหากำไรลงไปถึงระบบ แล้วกลับขึ้นมาเป็นตัวเลข P&L
3. [[2026-11-11-ea-15-second-pitch-boardroom]] — สื่อสารขึ้น: อธิบาย EA ให้บอร์ดเข้าใจใน 15 วินาที
4. [[2026-11-11-ea-stop-enforcing-start-influencing]] — ทำงานกับทีม: เลิกเป็นตำรวจ ให้ governance เป็นบริการ
5. [[2026-11-11-medallion-gold-layer-use-case]] — ชั้นข้อมูล: Gold ต้องนิยามด้วย use case ฐานร่วม + model ตามการใช้งาน
6. [[2026-11-11-onelake-five-architecture-patterns]] — แพลตฟอร์มข้อมูล: ต่อ กลั่น แบ่ง รวม แชร์ เลือก pattern จากผลลัพธ์
7. [[2026-11-11-integration-architecture-design-for-failure]] — เชื่อมระบบ: เลือกทาง ออกแบบทางพัง ตามรอยได้
8. [[2026-11-12-architecture-lifecycle-management]] — governance ตลอดวงจร: ทุกขั้นมีประตู วัดผลไม่วัดประชุม ทุก architecture มีทะเบียน
9. [[2026-11-12-context-ontology-semantic-layer]] — ความหมายของข้อมูล: หมายถึงอะไร · เกี่ยวกันยังไง · นับยังไง
10. [[2026-11-12-modern-data-platform-meaning-layers]] — (โน้ตสรุป) data platform ห้าชั้น: อ่านหลังโน้ต Gold, OneLake และ semantic layer
11. [[2026-11-12-sales-e2e-readiness-example]] — (ตัวอย่างที่รันได้) การขาย end-to-end + ตัวตรวจความพร้อม
12. [[2026-11-12-databricks-medallion-architecture-guide]] — คู่มือ Databricks: แต่ละชั้นทำอะไร ห้ามทำอะไร ใครใช้
13. [[2026-11-13-enterprise-app-modernization-blueprint]] — modernization ทั้งองค์กร: 10 โดเมน คัดแอปด้วย 7R วัดด้วยผลธุรกิจ
14. [[2026-11-13-cio-10-questions-before-transformation]] — ก่อนอนุมัติเงินก้อนใหญ่: 10 คำถาม สกอร์การ์ด และนัดวัดผล 90/180/365 วัน
15. [[2026-11-13-strategy-to-capability-map]] — จากกลยุทธ์สู่ capability map: 8 ขั้น heat map และตัวอย่างทีละขั้น
16. [[2026-11-13-finops-financial-value-realization]] — FinOps & Economics: ต้นทุนมีเจ้าของ วัดต่อหน่วย ผูกกับพอร์ตลงทุน
17. [[2026-11-13-target-enterprise-architecture-layers]] — target architecture 7 ชั้น: ธุรกิจนำ ต่อด้วย API/event ครอบด้วยความปลอดภัยและ FinOps
18. [[2026-11-13-application-portfolio-assessment-7r]] — ประเมินพอร์ตแอปและ 7R: คะแนนหลายมิติ ปลดก่อนย้าย
19. [[2026-11-13-business-capability-value-stream-architecture]] — capability & value stream architecture ในหน้าเดียว: journey, maturity (เทียบ CMMI), KPI 5 กลุ่ม
20. [[2026-11-13-app-modernization-executive-operating-model]] — (อ่านก่อนในซีรีส์ modernization) operating model 4 ส่วน บทบาท 9 ฝ่าย และแผนที่ซีรีส์
21. [[2026-11-13-first-30-days-diagnose-organisation]] — วินิจฉัยองค์กรก่อนวาง architecture: หกช่วงใน 30 วัน 8 มิติ
22. [[2026-11-13-ea-enterprise-operating-system]] — EA เป็นระบบปฏิบัติการ: ห้าชั้นสถาปนิก KPI ต่อชั้น ของกลาง และวงตัดสินใจ
23. [[2026-11-16-transition-to-ea-executive-operating-tools]] — ก้าวจาก solution สู่ EA และ 10 เครื่องมือหน้าเดียวที่ CIO ใช้ทุกสัปดาห์ (ระวังตรรกะของ "No" framework)
24. [[2026-11-16-value-stream-mapping-thai-organizations]] — value stream mapping ที่ให้ผู้บริหารเป็นเจ้าของ ปรับให้วัฒนธรรมไทย ครบห้าอุตสาหกรรม (deep research)
25. [[2026-11-16-evolution-of-enterprise-architecture]] — ที่มาของวิชา: สี่สายที่หลอมรวม 9 โดเมนของ EA สมัยใหม่ และบริบทใหม่ (AI, agentic) · ตรวจปีแล้ว
26. [[2026-11-17-ea-investments-to-ebitda]] — พิสูจน์ EA ด้วย EBITDA: โซ่คุณค่าห้าข้อ ห้าเงื่อนไข และวิธีตรวจว่าตัวเลขใน business case บวกกันได้
- [[2026-11-17-ea-operating-model-transformation]] — EA กับ operating model: ต้องมีอะไร · ทำงานอย่างไร · ทีมถาวรบน platform
- [[2026-11-17-integration-to-autonomous-orchestration]] — จาก integration สู่ enterprise orchestration — บทบาทใหม่ของหัวหน้า EAI
- [[2026-11-17-ea-decision-ready-advice]] — Decision-ready advice — ผู้บริหารไม่ได้เกลียดรายละเอียด แต่เกลียดรายละเอียดที่ไม่มีบริบท
- [[2026-11-18-retail-decision-authority-engineering]] — Retail decision authority — สิทธิ์ตัดสินใจ 5 ระดับ ลงระบบเป็นกฎและขั้นอนุมัติ
- [[2026-11-18-supply-chain-platform-integration]] — Supply chain platform integration — planning, procurement, fulfilment บนข้อมูลกลาง
- [[2026-11-18-finance-systems-modernization]] — Finance systems modernization — R2R, P2P, O2C, FP&A บนข้อมูลการเงินชุดเดียว
- [[2026-11-18-bpmn-2-cheat-sheet-for-ba]] — BPMN 2.0 สำหรับ BA — สัญลักษณ์มาตรฐานและจุดผิดที่พบบ่อย
- [[2026-11-18-ai-governance-architecture-discipline]] — AI governance เป็นงานสถาปัตยกรรม — ออกแบบความไว้ใจเข้าไปในองค์กร
- [[2026-11-19-decision-architecture-strategic-capability]] — Decision architecture — ข้อมูลไม่สร้างมูลค่า จนกว่าจะเปลี่ยนการตัดสินใจ (ซีรีส์ AIEAF Part 05)
- [[2026-11-19-value-stream-in-enterprise-architecture]] — Value stream ใน EA — จากความต้องการของลูกค้าถึงมูลค่า (ตัวอย่างเปิดบัญชีธนาคาร)
- [[2026-11-19-capability-centric-enterprise]] — Capability-centric — เทคโนโลยีช่วยให้ทำได้ดีขึ้น แต่ capability สร้างมูลค่า (ซีรีส์ AIEAF Part 07)
- [[2026-11-19-strategic-information-architecture]] — Strategic information architecture — ข้อมูลที่ระบบบริหารกลยุทธ์ต้องใช้ (ESMS Post 11)
- [[2026-11-19-strategic-governance-architecture]] — Strategic governance architecture — ใครกำกับกลยุทธ์ให้เดินและปรับได้ทั้งปี (ESMS Post 10)
- [[2026-11-20-capability-based-initiative-roadmap]] — Capability-based initiative roadmap — 3 ขั้นจากกลยุทธ์ถึงแผนลงทุน (ต่อยอด strategy-to-capability map)
- [[2026-11-20-ea-enabled-ai-architecture-overview]] — EA ในยุค AI: โครง 5 ชั้น + enabler 6 ตัว และ EA ต้องเร่ง ไม่ใช่แค่คุม
- [[2026-11-20-making-ea-happen-political-architecture]] — สองระบบ: สิ่งที่เราออกแบบ กับคนที่ทำให้เกิด · political map 10 คำถาม · ARB ยืนยัน ไม่ใช่ที่เริ่มคุย
- [[2026-11-23-ea-vs-sa-direction-and-design]] — EA vs SA — EA ให้ทิศ SA ทำให้ทิศนั้นสร้างได้จริง และต้องคุยกันตลอดการส่งมอบ ไม่ใช่แค่ที่ gate
- [[2026-11-23-ea-transition-domain-to-enterprise-leadership]] — EA transition — จากสถาปนิกโดเมนสู่ผู้นำทั้งองค์กร: ต่อทุกชั้นและพูดภาษา กลยุทธ์ · การลงทุน · ความเสี่ยง · มูลค่า
- [[2026-11-23-ea-function-influences-ceo-cio-cfo]] — EA function ที่มีอิทธิพลต่อ CEO, CIO และ CFO — operating model, KPI และ roadmap 24 เดือน
- [[2026-11-23-why-ea-fails-to-influence-decisions]] — ทำไม EA ไม่มีอิทธิพลต่อการตัดสินใจ — 6 จุดที่สายโซ่ขาด และวิธีต่อกลับ
- [[2026-11-23-board-questions-architecture-spectrum]] — - [[2026-11-23-board-questions-architecture-spectrum]] — บททดสอบ EA: ตอบคำถามบอร์ดได้ทันไหม วาง 10 คำถามบนผัง 9 ชั้นของ itarch.info
- [[2026-11-23-gartner-boat-orchestration]] — - [[2026-11-23-gartner-boat-orchestration]] — Gartner BOAT: รวม BPM, RPA, iPaaS, low-code และ AI agent บนแกนเดียว แบ่งงาน BPMN/DMN/agent/คน (MQ ฉบับแรก ต.ค. 2025)
- [[2026-11-24-ai-use-case-to-enterprise-architecture-steel-oee]] — - [[2026-11-24-ai-use-case-to-enterprise-architecture-steel-oee]] — จาก AI use case สู่ EA: Dynamic · Signpost · Decision Gate (โรงเหล็ก OEE)
- [[2026-11-30-ledger-core-erp-thought-machine]] — - [[2026-11-30-ledger-core-erp-thought-machine]] — ERP แกนกลางยุค agent: ledger + business contract + event (แนวคิด Thought Machine)
- [[2026-11-30-ea-team-50-operational-mechanisms]] — กลไกการทำงานของทีม EA ที่เก่ง — 5 โดเมน 50 กลไก (ArchitectEdge)
- [[2026-11-30-layered-ea-meta-objects-90-day-sprint]] — 91 Meta-objects ของ Layered EA และ EA ใน 90 วัน — คำศัพท์ครบ แต่คุณค่ามาจากการใช้กับหนึ่ง flow
- [[2026-12-01-strategy-to-pilots-capabilities-value-streams]] — จากกลยุทธ์สู่ Pilot ด้วย Capability และ Value Stream — 6 ขั้น
- [[2026-12-01-business-model-canvas-to-processes]] — จาก Business Model Canvas สู่ Business Process — มองเห็นกระบวนการตั้งแต่ตอนวางโมเดลธุรกิจ
- [[2026-12-01-minimum-viable-business-architecture]] — Minimum Viable Business Architecture — ภาพร่างแรกของธุรกิจในสี่ชั้น
- [[2026-12-01-process-change-to-business-model-change]] — จากการเปลี่ยนกระบวนการ สู่การเปลี่ยนโมเดลธุรกิจ — BPI · BPRd · BPR · BPT
- [[2026-12-01-bpm-center-of-excellence-framework]] — BPM ไม่ใช่แผนก แต่เป็นความสามารถขององค์กร — กรอบ BPM Center of Excellence 40 องค์ประกอบ
- [[2026-12-01-gears-of-business-value]] — The Gears of Business Value — จากคุณค่าที่สัญญา สู่คุณค่าที่ส่งมอบจริง
- [[2026-12-01-ea-bpm-principles-in-ai-era]] — หลักการ EA และ BPM ยังใช้ได้ในยุค AI ไหม — สังเคราะห์ 14 กรอบที่ถอดบทเรียน
- [[2026-12-01-ea-technology-blueprint-value-engineering]] — Enterprise Architecture & Technology Blueprint — จาก 400 แอป สู่เครื่องมือสร้างมูลค่าที่วัดได้
- [[2026-12-01-five-ways-assess-ea-maturity]] — ประเมิน EA: คำถาม · หลักฐาน · ซ้ำ — แยก maturity ของทีม EA กับของสถาปัตยกรรมองค์กร
- [[2026-12-01-enterprise-agile-delivery-model]] — Enterprise Agile Delivery: แกน · เส้น · เจ้าของ — แกน Scrum เล็ก รอบนอกกว้าง เจ้าของเดียวต่อการตัดสินใจ
- [[2026-12-02-agile-bpm-framework]] — Agile BPM: เลิกทำ BPM ให้แข็ง ทำงานปรับกระบวนการเป็นคิวและรอบ พร้อม governance เบา
- [[2026-12-02-ea-reference-model-smart-manufacturing]] — EA reference model โรงงานอัจฉริยะ: ผลลัพธ์บนหัว · หกชั้นต่อกัน · ฐานรากคือการตัดสินใจ
- [[2026-12-02-ea-reference-model-cj-express]] — EA reference model ฉบับร้านค้าปลีก (ตัวอย่าง CJ Express): ผลลัพธ์ที่ชั้นวาง · สาขาต่อสำนักงานใหญ่ · เปิดเร็วต้องตัดสินใจชัด
- [[2026-12-03-ai-native-enterprise-h2l-ontology]] — AI-Native Enterprise: แปลงความรู้คนเป็นบริบทให้ AI ด้วย enterprise ontology ก่อนปรับระบบเก่า
- [[2026-12-03-ea-value-realization-governance]] — EA value realization framework: ผูกการตัดสินใจสถาปัตยกรรมกับเงินลงทุนและผลที่วัดได้ · 11 KPI · แผนกู้ 90 วัน
- [[2026-12-03-who-defines-value-stakeholders]] — Who Defines Value? — stakeholder และ value proposition ก่อนปรับ value stream (ตัวอย่าง AP)
- [[2026-12-04-capability-based-budgeting]] — Capability-Based Budgeting — เชื่อมกลยุทธ์กับงบด้วย capability
- [[2026-12-04-ai-enabled-ea-practice]] — AI ใน EA practice: workflow ครบวง · agent เฉพาะทาง · digital twin 7 ชั้น
- [[2026-12-04-manufacturing-ea-ai-agents]] — EA โรงงานผลิต + AI agent: Why-What-How · Applications & Fit · ร่าง capability L1–L4
- [[2026-12-08-ea-capability-orbit]] — EA Capability Orbit: EA เป็นวินัยการตัดสินใจระดับองค์กร ไม่ใช่วินัยเทคโนโลยี
- [[2026-12-08-industry4-ai-ea-scales]] — AI ใน Industry 4.0 ขยายได้เพราะชั้น EA: สี่ชั้น วงห้าจังหวะ ห้าคำถามผู้บริหาร
- [[2026-12-08-how-to-explain-it-five-domains]] — อธิบาย IT ให้ผู้บริหาร: ห้าวง ห้าคำถาม และพูดเป็นผลธุรกิจ
- [[2026-12-08-three-levels-of-change]] — Three Levels of Change: วินิจฉัยก่อนว่าต้องเปลี่ยนระดับไหน แต่ละระดับใช้เงิน คน และตัวชี้วัดต่างกัน
- [[2026-12-08-architecting-artefact-to-capability]] — จาก artefact สู่ capability: 16 artefact คู่กับการตัดสินใจ · วัดทีม EA จากผล ไม่ใช่จำนวนเอกสาร
- [[2026-12-13-bizbok-vs-togaf-for-business-analyst]] — **BIZBOK vs TOGAF สำหรับ BA:** สองแผนที่ที่ใช้คู่กัน ตัวอย่าง AI อนุมัติเครดิต
- [[2026-12-13-architecture-governance-folklore-to-living-map]] — **Architecture governance จาก folklore สู่แผนที่ที่ถามได้:** ADM + stage boundary
- [[2026-12-13-togaf-adm-cycle]] — TOGAF ADM — วงจร EA ที่มี requirements อยู่กลาง
- [[2026-12-13-business-service-design-methodologies]] — ออกแบบบริการธุรกิจ 12 วิธี — เลือกหรือผสมตามสถานการณ์
- [[2026-12-13-value-stream-in-enterprise-architecture]] — Value stream ใน EA — จากความต้องการลูกค้าถึงคุณค่า
- [[2026-12-13-five-common-ea-mistakes]] — ห้าความผิดพลาดของ EA — จากเอกสารสู่คุณค่า
- [[2026-12-13-technical-leadership-to-enterprise-influence]] — จาก technical leadership สู่ enterprise influence
- [[2026-12-14-growth-without-architecture]] — EA เป็นผังเมือง: 7 แรงผลัก · 6 บล็อก · ออกแบบเพื่อการเปลี่ยนแปลง
- [[2026-12-15-grc-standards-and-controls]] — GRC standards & controls: หกมาตรฐานตอบหกคำถาม และวิธีร้อยเข้ากับการตัดสินใจประจำวัน
- [[2026-12-15-erp-to-erx]] — From ERP to ERX — จากระบบที่บันทึกสู่ระบบที่ลงมือ (Gartner ERX)
- [[2026-12-16-21-end-to-end-business-processes]] — 21 กระบวนการ end-to-end: แผนที่กระบวนการข้ามฝ่าย + 5 มิติเลือกตัวที่จะเปลี่ยน
- [[2026-12-16-enterprise-plm-8-building-blocks]] — Enterprise PLM 8 building blocks: ข้อมูลสินค้าที่เดียว วงแก้แบบเดียว ตามรอยถึงชิ้นส่วน
- [[2026-12-16-erp-to-erx-five-questions-ladder]] — ERP → ERX ห้าคำถาม: ลงมือเองภายในกติกาที่อนุมัติ
- [[2026-12-16-grc-seven-layer-model]] — GRC เจ็ดชั้น: ข้อตรวจพบต้องถึงคนที่ตัดสินใจได้
- [[2026-12-16-business-technology-integrated-discipline-map]] — แผนที่ศาสตร์ธุรกิจกับเทคโนโลยี: ต้นแบบ AI ยังต้องผ่านศาสตร์ทั้งสองฝั่ง

## ศัพท์หลักของหัวข้อนี้
[[glossary#Business capability]] · [[glossary#Technical maturity]] · [[glossary#Enterprise coherence]] · [[glossary#Shared enterprise foundations]] · [[glossary#Local vs enterprise optimization]] · [[glossary#KPI evidence]] · [[glossary#Business capability architecture]] · [[glossary#Capability heatmap]] · [[glossary#Economics of transformation]] · [[glossary#Enterprise Architect vs Solution Architect]] · [[glossary#Governance as a Service / Shift-left]] · [[glossary#Gold layer]] · [[glossary#Semantic model]] · [[glossary#Data mesh]] · [[glossary#Federated governance]] · [[glossary#Architecture Review Board (ARB)]] · [[glossary#Architecture Decision Record (ADR)]] · [[glossary#Idempotency]] · [[glossary#Saga / Compensating transaction]]

## จุดที่โน้ตขัดกันหรือยังไม่ลงตัว
- **บทบาท Solution Architect:** ภาพ Red Hat จัดไว้ฝั่ง vendor แต่ภาพ All Things Architecture วางเป็นสะพานกลาง นิยามจึงต่างกันไปตามองค์กร
- **หลักฐาน:** ทุกโน้ตในหัวข้อนี้เป็นหลักคิดหรือตัวเลขสมมติ ยังไม่มีกรณีศึกษาจริงที่วัดผล EA เป็นเงินได้

## คำถามที่ยังค้าง
- จะวัด "การ reuse" ให้เป็นตัวเลขได้อย่างไร
- ใครควรจ่ายเงินสร้างฐานกลาง และจะเก็บค่าใช้จ่ายคืนจากฝ่ายที่ใช้อย่างไร

## หัวข้อที่เกี่ยวข้อง
[[hub-data-platform]] · [[hub-ai-adoption]] · [[hub-leadership-mindset]] · [[hub-my-positioning]]
