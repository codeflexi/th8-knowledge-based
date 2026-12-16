---
title: Agentic AI governance ในหน้าเดียว — กฎหมายบอกว่าอะไร มาตรฐานบอกว่าอย่างไร control ทำให้เกิดจริง
source: Infographic "Agentic AI Governance Quick Guide" (v2, Dec 2026) + โพสต์ "Update, Dec 2026 Agentic AI governance" — Srinivas Pradeep (AI Pulse Daily) — แนบโดยผู้ใช้
source_date: 2026-12
captured: 2026-12-16
type: infographic
tags: [#ai-governance, #agentic-ai, #ai-security, #compliance, #agent-control]
related: [[2026-12-13-ai-governance-four-layers]], [[2026-12-13-agent-control-plane-seven-capabilities]], [[2026-12-13-defense-in-depth-autonomous-agents]], [[2026-12-13-governed-autonomy-agent-orchestration-manager]], [[2026-12-14-probabilistic-ai-deterministic-world]], [[2026-12-16-shadow-agents-to-governed-agents]], [[2026-12-16-erp-to-erx-five-questions-ladder]], [[2026-12-16-grc-seven-layer-model]], [[2026-12-16-ai-adoption-strategy-framework-six-columns]], [[2026-12-16-seven-layers-of-agentic-ai]]
---

# Agentic AI governance ในหน้าเดียว — กฎหมายบอกว่าอะไร มาตรฐานบอกว่าอย่างไร control ทำให้เกิดจริง

**Infographic:** [2026-12-16-agentic-ai-governance-infographic.html](../assets/2026-12-16-agentic-ai-governance-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-agentic-ai-governance-infographic.html)

**Replica TH8 theme:** [2026-12-16-agentic-ai-governance-th8.html](../assets/2026-12-16-agentic-ai-governance-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-agentic-ai-governance-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** จะปล่อยให้ agent ทำงานที่แตะเงินลูกค้า ต้องดูอะไรบ้าง และเริ่มจากตรงไหน

## เข้าใจใน 2 นาที
ธนาคารแห่งหนึ่งอยากให้ agent คืนค่าธรรมเนียมให้ลูกค้าที่ร้องเรียน ครั้งละไม่เกิน 500 บาท ทีมความเสี่ยงถามว่า "ต้องทำตามอะไรบ้าง" ทีมไอทีเปิดเอกสารมาเป็นสิบฉบับ มีทั้งกฎหมายต่างประเทศ มาตรฐาน ISO รายการภัยคุกคามจาก OWASP และแนวทางของธนาคารกลางประเทศอื่น ทุกคนเห็นตรงกันว่าสำคัญ แต่ไม่มีใครบอกได้ว่าอันไหนบังคับ อันไหนเป็นแนวทาง และต้องสร้างอะไรก่อน (ตัวอย่างสมมติ)

แก่นคือ **แยกให้ออกว่าแต่ละเอกสารทำหน้าที่อะไร แล้วลงมือที่ control** Srinivas Pradeep จัดไว้ 7 แถบในหน้าเดียว: กฎหมาย (ต้องทำอะไร) · มาตรฐานและแนวทาง (ทำอย่างไร) · อ้างอิงด้านความปลอดภัย (อะไรพังได้) · control (สิ่งที่ต้องสร้าง) · ประเภทเครื่องมือ · บทบาท (ใครเป็นเจ้าของ) · จุดเริ่ม ประโยคปิดของเขาคือ กฎหมายบอกว่าอะไร มาตรฐานบอกว่าอย่างไร control ทำให้เกิดจริง

### 3 เรื่องที่ต้องจำ
1. **ติดป้ายทุกแหล่งก่อนใช้** — แยกเป็นกฎหมาย มาตรฐาน แนวทาง อ้างอิงด้านความปลอดภัย หรือร่าง เพราะน้ำหนักต่างกันมาก ภาพใช้สีบอก · *ในฉากของเรา:* ISO/IEC 42001 เป็นมาตรฐานที่ขอรับรองได้ ISO/IEC 42007 ยังเป็นร่าง OWASP เป็นรายการภัย ไม่ใช่ข้อบังคับ
2. **control คือของที่ต้องสร้างจริง** — ทะเบียน AI และ agent · ตัวตนและอำนาจของ agent · สิทธิ์แคบและอายุสั้น · อนุมัติผูกกับการกระทำนั้นพอดี · ตรวจซ้ำตอนจะลงมือ · ลดและปิดบังข้อมูล · หลักฐานระดับการกระทำที่แยกจาก agent · เฝ้าดูและปุ่มหยุด · ตรวจ third-party และ plug-in · *ในฉากของเรา:* agent คืนเงินได้เฉพาะบัญชีที่ร้องเรียน ไม่เกิน 500 บาท ระบบตรวจเงื่อนไขซ้ำก่อนโอน และเก็บหลักฐานทุกครั้ง
3. **เริ่มที่ทะเบียน baseline และการกระทำที่ย้อนไม่ได้** — ลงทะเบียนทุก AI และ agent พร้อมเจ้าของและสิ่งที่มันทำได้ · เลือกกรอบเดียวเป็น baseline · ด่านแรกคือการกระทำที่ย้อนกลับไม่ได้ เก็บหลักฐานที่ให้ผู้ตรวจสอบดูได้ · *ในฉากของเรา:* การโอนเงินคืนคือการกระทำที่ย้อนไม่ได้ จึงเป็นด่านแรก

**คำช่วยจำ:** ติดป้าย · สร้าง control · กั้นสิ่งที่ย้อนไม่ได้ก่อน

### ระวัง
- รายการในภาพเน้นสหรัฐ ยุโรป และเอเชียบางประเทศ ไม่มีกฎของไทย องค์กรไทยต้องให้ที่ปรึกษากฎหมายตรวจกฎและแนวทางในประเทศเพิ่ม (ประเด็นให้ตรวจกับที่ปรึกษา ไม่ใช่ข้อวินิจฉัย)
- ผู้เขียนระบุเองว่าบางรายการยังไม่ได้ตรวจอิสระ และไม่ใช่คำแนะนำทางกฎหมาย

### เล่าต่อใน 1 นาที
> ธนาคารอยากให้ agent คืนค่าธรรมเนียมลูกค้าครั้งละไม่เกิน 500 บาท ทีมเปิดเอกสารมาเป็นสิบฉบับแต่ไม่รู้ว่าอันไหนบังคับ Srinivas Pradeep จัดทั้งหมดไว้ในหน้าเดียว 7 แถบ เรื่องแรกคือติดป้ายให้ทุกแหล่งว่าเป็นกฎหมาย มาตรฐาน แนวทาง หรือร่าง เรื่องที่สองคือ control เป็นของที่ต้องสร้างจริง เช่น สิทธิ์แคบอายุสั้น การอนุมัติที่ผูกกับการกระทำนั้นพอดี การตรวจซ้ำตอนจะลงมือ และปุ่มหยุด เรื่องที่สามคือเริ่มจากทำทะเบียนทุก agent เลือกกรอบเดียวเป็น baseline แล้วกั้นการกระทำที่ย้อนไม่ได้ก่อน อย่างการโอนเงิน ประโยคปิดของเขาคือ กฎหมายบอกว่าอะไร มาตรฐานบอกว่าอย่างไร control ทำให้เกิดจริง

### ทำพรุ่งนี้
ผู้นำ AI governance ขอรายชื่อ agent ทุกตัวที่ใช้อยู่ พร้อมเจ้าของ และการกระทำที่ย้อนไม่ได้ที่แต่ละตัวทำได้ ในตารางเดียว

---

## เจาะลึก
### 7 แถบในภาพ
| # | แถบ | ตอบคำถาม | ตัวอย่างในภาพ |
|---|---|---|---|
| 1 | Laws | ต้องทำอะไร | EU AI Act · GDPR · DORA/NIS2 · South Korea AI Basic Act · California SB 53 · Texas TRAIGA · กฎ AI ของจีน · Japan AI Promotion Act (soft law) |
| 2 | Standards & guidance | ทำอย่างไร | ISO/IEC 42001 · 23894 · 27090 · 42007 (ร่าง) · NIST AI RMF · NIST AI Agent Standards Initiative · Singapore MGF agentic · SR 26-2 · OCC Bulletin 2026-54 · MAS AI risk guidelines |
| 3 | Security references | อะไรพังได้ | OWASP LLM Top 10 · OWASP Agentic Top 10 · MITRE ATLAS · CSA MAESTRO · OWASP Agent Control Standard (early) · CSA AI Controls Matrix |
| 4 | Controls | ต้องสร้างอะไร | 9 control (ดู 3 เรื่องที่ต้องจำ ข้อ 2) |
| 5 | Tool types | อะไรช่วย | AI gateway/proxy · identity & secrets · policy engine · tracing · discovery · red-team harness · output/DLP filters |
| 6 | Roles | ใครเป็นเจ้าของ | sponsor/board · AI governance lead · system owner · security architect · privacy/DPO · model risk · product owner · internal audit |
| 7 | Start here | เริ่มตรงไหน | ทะเบียน · baseline เดียว · กั้นการกระทำที่ย้อนไม่ได้และเก็บหลักฐาน |

### control 9 ข้อ ใช้กับฉากคืนค่าธรรมเนียม
| Control | ในฉากของเรา |
|---|---|
| ทะเบียน AI และ agent | agent คืนค่าธรรมเนียม มีเจ้าของคือหัวหน้าฝ่ายบริการลูกค้า |
| ตัวตนและบันทึกอำนาจของ agent | agent มีบัญชีของตัวเอง ไม่ยืมสิทธิ์พนักงาน |
| สิทธิ์แคบ อายุสั้น | โอนได้เฉพาะบัญชีที่ร้องเรียน ใช้ได้ในเคสนั้น |
| อนุมัติผูกกับการกระทำนั้นพอดี | อนุมัติ "คืน 350 บาท บัญชี X" ไม่ใช่ "คืนเงินได้" |
| ตรวจซ้ำตอนจะลงมือ | ก่อนโอน ตรวจยอดและสถานะบัญชีอีกครั้ง |
| ลดและปิดบังข้อมูล | agent เห็นเลขบัญชีแบบปิดบางส่วน |
| หลักฐานระดับการกระทำ แยกจาก agent | log การโอนเก็บนอกระบบของ agent |
| เฝ้าดูและปุ่มหยุด | ยอดคืนต่อวันเกินเกณฑ์ หยุด agent ทันที |
| ตรวจ third-party และ plug-in | เครื่องมือเสริมที่ agent ใช้ผ่านการรีวิวก่อน |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| ติดป้ายแต่ละแหล่งว่ากฎหมาย มาตรฐาน แนวทาง หรือร่าง | ป้องกันทีมทำตามร่างเหมือนเป็นข้อบังคับ หรือมองข้ามกฎหมายเพราะคิดว่าเป็นแนวทาง |
| เลือกกรอบเดียวเป็น baseline | แล้ว map กรอบอื่นเข้าหา ดีกว่าทำ checklist ซ้อนกันหลายชุด (ความเห็น) |
| กั้นการกระทำที่ย้อนไม่ได้ก่อน | ตรงกับหลัก "ให้ LLM เสนอ ให้กติกาตัดสิน" ใน [[2026-12-14-probabilistic-ai-deterministic-world]] |
| control ทำให้เกิดจริง | ผู้ตรวจสอบดูหลักฐานจาก control ไม่ใช่จากนโยบาย (อนุมาน) |

### มุมวิพากษ์
- เป็นรายการอ้างอิง ไม่ได้บอกว่าแต่ละกฎหมายใช้กับองค์กรไหน ต้องประเมินขอบเขตเอง
- ไม่มีกฎหรือแนวทางของไทย อาเซียนมีแค่สิงคโปร์
- กฎหมายและมาตรฐานเปลี่ยนเร็ว ผู้เขียนออก v2 ภายในไม่กี่เดือน ต้องตรวจวันที่ทุกครั้งก่อนอ้าง
- tool types ไม่ใช่การรับรองผลิตภัณฑ์ ผู้เขียนระบุไว้เอง

### นำไปใช้
- **ผู้นำ AI governance** · ตัดสินว่ากรอบไหนเป็น baseline · วัดสัดส่วน agent ที่อยู่ในทะเบียนพร้อมเจ้าของ (ต้องวัดก่อน)
- **เจ้าของระบบ (system owner)** · ตัดสินว่าการกระทำไหนย้อนไม่ได้และต้องมีด่าน · วัดจำนวนการกระทำที่ย้อนไม่ได้ที่ยังไม่มีด่าน (ต้องวัดก่อน)
- **ฝ่ายตรวจสอบภายใน** · ตัดสินว่าหลักฐานแบบไหนพอ · วัดเวลาที่ใช้ดึงหลักฐานของการกระทำหนึ่งครั้ง (ต้องวัดก่อน)

### คนฟังอาจถาม
- **EU AI Act เกี่ยวกับธนาคารไทยไหม** → ขึ้นกับว่าให้บริการหรือใช้ผลในสหภาพยุโรปหรือไม่ ต้องให้ที่ปรึกษากฎหมายประเมิน
- **ISO/IEC 42001 กับ 27090 ต่างกันอย่างไร** → 42001 คือระบบบริหาร AI ที่ขอรับรองได้ 27090 เป็นแนวทางด้านความปลอดภัยเฉพาะของ AI
- **ทำไมต้องตรวจซ้ำตอนลงมือ** → เงื่อนไขอาจเปลี่ยนระหว่างที่อนุมัติกับที่ agent ทำจริง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Action-bound approval | การอนุมัติที่ผูกกับการกระทำหนึ่งครั้งพร้อมค่าที่แน่นอน | อนุมัติเฉพาะเรื่องนี้ จำนวนนี้ | กันการใช้อนุมัติเกินขอบเขต | อนุมัติคืน 350 บาท บัญชี X | อนุมัติกว้าง ๆ ว่า "คืนเงินได้" |
| Revalidate at execution | ตรวจเงื่อนไขอีกครั้งตอนจะลงมือ | เช็กอีกทีก่อนกดโอน | กันข้อมูลเปลี่ยนระหว่างทาง | ตรวจยอดและสถานะบัญชีก่อนโอน | เชื่อผลตรวจตอนวางแผน |
| Kill switch | กลไกหยุด agent ทันที | ปุ่มหยุดฉุกเฉิน | จำกัดความเสียหายเมื่อผิดปกติ | ยอดคืนต่อวันเกินเกณฑ์ หยุดอัตโนมัติ | มีปุ่มแต่ไม่เคยซ้อม |
| AI and agent inventory | ทะเบียน AI และ agent พร้อมเจ้าของและความสามารถ | รายชื่อ agent ทุกตัว | รู้ว่าองค์กรเสี่ยงตรงไหน | agent คืนค่าธรรมเนียม · เจ้าของ · การกระทำ | มีแต่ชื่อ ไม่มีสิ่งที่ทำได้ |
| Soft law | แนวทางที่ไม่มีบทลงโทษตามกฎหมาย | คำแนะนำจากรัฐ | ทิศทางที่ผู้กำกับคาดหวัง | Japan AI Promotion Act | ถือเป็นข้อบังคับ หรือมองข้ามทั้งหมด |

**คำที่มีอยู่แล้ว:** [[glossary#ISO/IEC 42001]] · [[glossary#NIST AI RMF]] · [[glossary#EU AI Act]]

## ทบทวนความจำ
1. 7 แถบในภาพคืออะไร → laws · standards & guidance · security references · controls · tool types · roles · start here
2. ประโยคปิดของภาพ → กฎหมายบอกว่าอะไร มาตรฐานบอกว่าอย่างไร control ทำให้เกิดจริง
3. อะไรมาแทน SR 11-7 → SR 26-2 (เมษายน 2026)
4. สามขั้นเริ่มต้น → ทะเบียนทุก AI/agent พร้อมเจ้าของ · baseline เดียวและติดป้ายแหล่ง · กั้นการกระทำที่ย้อนไม่ได้และเก็บหลักฐาน
5. อนุมัติแบบ action-bound ต่างจากอนุมัติทั่วไปอย่างไร → ผูกกับการกระทำครั้งเดียวและค่าที่แน่นอน

## เชื่อมโยง
- [[2026-12-13-ai-governance-four-layers]] — กฎ มาตรฐาน control แบบสี่ชั้น
- [[2026-12-13-agent-control-plane-seven-capabilities]] — control plane ที่รวม control หลายข้อนี้ไว้
- [[2026-12-13-defense-in-depth-autonomous-agents]] — ชั้นป้องกันหลายชั้นของ agent
- [[2026-12-13-governed-autonomy-agent-orchestration-manager]] — ระดับความอิสระของ agent
- [[2026-12-14-probabilistic-ai-deterministic-world]] — ให้ LLM เสนอ ให้กติกาตัดสิน
- [[2026-12-16-shadow-agents-to-governed-agents]] — control ชุดเดียวกัน ในมุมกฎหมาย มาตรฐาน และบทบาท
- [[2026-12-16-erp-to-erx-five-questions-ladder]] — control ก่อนให้ agent ลงมือ
- [[2026-12-16-grc-seven-layer-model]] — control สำหรับ agent
- [[2026-12-16-ai-adoption-strategy-framework-six-columns]] — กำกับ agent
- [[2026-12-16-seven-layers-of-agentic-ai]] — กำกับ agent

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| SR 26-2 แทน SR 11-7 (17 เม.ย. 2026) | ✅ ยืนยัน (ใช้กับธนาคารสินทรัพย์เกิน 30 พันล้านดอลลาร์เป็นหลัก) | ธนาคารกลางสหรัฐ: [federalreserve.gov](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) · บทวิเคราะห์: [CRA](https://www.crai.com/insights-events/publications/model-risk-management-guidance-sr-26-2-in-the-era-of-ai/) |
| ISO/IEC 27090 ตีพิมพ์ ต.ค. 2026 เป็นแนวทาง | ✅ ยืนยัน (หน้า ISO บางหน้ายังแสดงสถานะเก่า) | ISO: [iso.org](https://iso.org/home/insights-news/resources/ISO-27090-explained.html) · AFNOR: [boutique.afnor.org](https://www.boutique.afnor.org/en-gb/standard/iso-iec-270902026/cybersecurity-artificial-intelligence-ai-addressing-security-threats-and-co/xs147261/606717) |
| MAS ออก AI risk management guidelines (ต.ค. 2026) | ✅ ยืนยัน (7 ต.ค. 2026) | MAS: [mas.gov.sg](https://www.mas.gov.sg/news/media-releases/2026/mas-sets-out-supervisory-expectations-on-responsible-ai-adoption-by-financial-institutions) |
| EU AI Act high-risk เลื่อนเป็น 2 ธ.ค. 2027 (Annex III) และ 2 ส.ค. 2028 (Annex I) | ✅ ยืนยัน (Digital Omnibus on AI) | รัฐสภายุโรป: [europarl.europa.eu](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai) · สำนักงานกฎหมาย: [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement) |
| OCC Bulletin 2026-54 กรอบผู้ตรวจสำหรับ agentic AI | ⚠️ ยังไม่ได้ตรวจ | — |
| ISO/IEC 42007 ยังเป็นร่าง | ⚠️ ยังไม่ได้ตรวจ | — |

### แหล่งอ้างอิง
- Srinivas Pradeep (AI Pulse Daily) — "Agentic AI Governance Quick Guide" v2 (ธ.ค. 2026) และโพสต์อัปเดต

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- แถบบน: + AI Pulse Daily · Quick guide · Agentic AI · Dec 2026 (v2)
- หัว: Agentic AI Governance Quick Guide · The laws, standards, controls, tools and roles on one page. Updated Dec 2026. Save this.
- ป้ายสี: Law (แดง) · Standard (กรมท่า) · Guidance (ฟ้าอมเขียว) · Security reference (เขียว) · Early / draft (ทอง) · Control / tool / role (ม่วง)
- 1 Laws — what you must do: EU AI Act (high-risk: Dec 2027 / Aug 2028) · GDPR · DORA / NIS2 · South Korea AI Basic Act · California SB 53 · Texas TRAIGA · China AI rules · Japan AI Promotion Act (soft law)
- 2 Standards and guidance — how to run it: ISO/IEC 42001 · ISO/IEC 23894 (risk) · ISO/IEC 27090 (AI security, published Oct 2026) · ISO/IEC 42007 (draft) · NIST AI RMF · NIST AI Agent Standards Initiative (in progress) · Singapore MGF agentic v1.5 · US bank model risk: SR 26-2 (replaced SR 11-7) · OCC Bulletin 2026-54 (examiners, Nov 2026) · MAS AI risk guidelines (Oct 2026, phased)
- 3 Security references — what can go wrong: OWASP LLM Top 10 (2026) · OWASP Agentic Top 10 · MITRE ATLAS · CSA MAESTRO · OWASP Agent Control Standard (early) · CSA AI Controls Matrix
- 4 Controls — what you build: AI and agent inventory · Agent identity and authority record · Scoped, short-lived permissions · Approval bound to the exact action · Revalidate at execution · Data minimisation and masking · Independent, action-level evidence · Monitoring and kill switch · Third-party and plug-in review
- 5 Tool types — what supports it: AI gateway / proxy · Identity and secrets management · Policy engine · Tracing and observability · Discovery (network, SaaS) · Red-team harness · Output and data-loss filters
- 6 Roles — who owns it: Executive sponsor / board · AI governance lead · System owner · Security architect · Privacy / DPO · Model risk · Product owner · Internal audit (assurance)
- 7 Start here: (1) Inventory every AI system and agent, with an owner and what it can do. (2) Pick one framework as your baseline, and label each source as law, standard, guidance or draft. (3) Gate irreversible actions first. Keep evidence you could show an auditor.
- What changed since v1: SR 11-7 was replaced by SR 26-2 (Apr 2026). Chip corrected. · Added: MAS AI risk guidelines and the OCC examiner framework for agentic AI. · ISO/IEC 27090 is now published (Oct 2026, guidance). ISO/IEC 42007 is still a draft.
- ท้าย: Laws say what. Standards say how. Controls make it real. · Based on public sources reviewed Oct-Dec 2026; some items not independently verified. Verify before relying. Tool types are not endorsements. Not legal advice. · Srinivas Pradeep | AI Pulse Daily · #AIGovernance #AISecurity #AgenticAI #AICompliance

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Gate irreversible actions first` — แปล: กั้นการกระทำที่ย้อนไม่ได้ก่อน
2. `Approval bound to the exact action` — แปล: การอนุมัติผูกกับการกระทำนั้นพอดี
3. `label each source as law, standard, guidance or draft` — แปล: ติดป้ายทุกแหล่งว่าเป็นกฎหมาย มาตรฐาน แนวทาง หรือร่าง
4. `Which band is weakest in your organisation?` — แปล: แถบไหนอ่อนที่สุดในองค์กรของคุณ

**อ้างตรง:** "Laws say what. Standards say how. Controls make it real."

**อ้างอิง:** Srinivas Pradeep · AI Pulse Daily · Agentic AI Governance Quick Guide (v2) · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ธ.ค. 2026
