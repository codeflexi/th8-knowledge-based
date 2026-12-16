---
title: ประเมินเครื่องมือ AI ด้วย 8 ด่าน — demo สวยไม่ใช่หลักฐาน
source: Infographic "How to Evaluate an AI Tool in 2026" + post "A slick demo is not proof." — oolooroo (oolooroo.io · oolooroo.substack.com) (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#ai-adoption, #vendor-evaluation, #ai-governance, #eval]
related: [[2026-12-13-eval-engineering-101]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-12-13-ai-architectural-obsolescence-caer]], [[2026-12-13-eight-key-roles-ai-transformation]]
---

# ประเมินเครื่องมือ AI ด้วย 8 ด่าน — demo สวยไม่ใช่หลักฐาน

**Replica TH8 theme:** [2026-12-13-ai-tool-gates-th8.html](../assets/2026-12-13-ai-tool-gates-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-ai-tool-gates-th8.html)

**Infographic:** [2026-12-13-ai-tool-gates-infographic.html](../assets/2026-12-13-ai-tool-gates-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-ai-tool-gates-infographic.html)

## คำถาม
vendor มา demo เครื่องมือ AI ได้น่าประทับใจ จะรู้ได้อย่างไรว่าควรซื้อ ก่อนเซ็นสัญญา

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทประกันแห่งหนึ่งกำลังเลือกผู้ช่วย AI สำหรับ call center vendor demo ด้วยคำถามที่เตรียมมา ตอบลื่นทุกข้อ ทีมไม่ตัดสินจาก demo แต่ให้เครื่องมือผ่านแปดด่าน: ตั้งเป้าเวลาคุยต่อสาย 12 → 6 นาที · ทดสอบกับคำถามจริงของลูกค้า 200 ข้อ · ให้พนักงาน 25 คนใช้หนึ่งสัปดาห์ · ตรวจ SSO, API, MCP · ลองโจมตีด้วย prompt injection · ดู audit log และระดับความเสี่ยงตามกฎ · เทียบต้นทุนต่องานสำเร็จกับคุณค่าต่องาน · ดู SLA และแผนออก แล้วให้คะแนนบน scorecard เดียว ด้วยกติกาที่เขียนไว้ก่อนดูผล

**แก่น:** การตัดสินว่าโครงการ agentic AI จะรอดหรือถูกยกเลิกเกิดตั้งแต่ตอนประเมินเครื่องมือ Gartner คาดว่ากว่า 40% ของโครงการ agentic AI จะถูกยกเลิกภายในสิ้นปี 2027 เพราะต้นทุนพุ่ง คุณค่าไม่ชัด หรือคุมความเสี่ยงไม่พอ แปดด่านแต่ละด่านตอบหนึ่งในสาเหตุเหล่านี้

### 3 เรื่องที่ต้องจำ
1. **ทดสอบด้วยของเรา ไม่ใช่ของ vendor** — use case ต้องมี workflow, pain และ KPI พร้อม baseline (12 นาที → 6 นาที) · คุณภาพวัดด้วย golden set ของเราเอง (ในภาพ 184/200 ผ่าน = 92%) · ความง่ายวัดจากคนที่ยังใช้ปลายสัปดาห์แรก (21/25)
2. **เชื่อมต่อ ปลอดภัย กำกับได้** — integration: SSO, API, MCP ใครเรียกอะไรด้วยสิทธิ์ใคร · security: red-team ตาม OWASP Top 10 for LLM และ Agentic (injection, tool abuse, PII leak) · governance: audit trail, policy control, ระดับความเสี่ยง EU AI Act, ISO 42001, NIST AI RMF
3. **คุ้ม ใช้ยาว และตัดสินด้วยกติกาที่ตั้งก่อน** — ต้นทุนต่องานที่สำเร็จ ($0.06) เทียบคุณค่าต่องาน ($2.10) รวมงานที่ล้มและลองใหม่ · SLA 99.9%, observability, แผนออก · กติกา GO: ทุกแกน ≥ 3 และ leak = 0 → ขยาย pilot

### เล่าต่อใน 1 นาที
"demo สวยไม่ได้พิสูจน์อะไร ก่อนซื้อเครื่องมือ AI ให้ผ่านแปดด่าน: โจทย์จริงมี KPI ไหม ผ่าน eval ของเราไหม คนใช้จริงไหมในสัปดาห์แรก ต่อกับระบบเราได้ไหม ปลอดภัยไหม กำกับและตรวจสอบได้ไหม คุ้มต่องานไหม และ vendor อยู่ยาวพร้อมแผนออกไหม แล้วเขียนกติกาก่อนดูผล เช่นทุกแกนได้ 3 ขึ้นไปและข้อมูลไม่รั่วเลย จึงไปต่อ Gartner คาดว่ากว่า 40% ของโครงการ agentic AI จะถูกยกเลิกภายในปี 2027 ส่วนใหญ่ตัดสินกันตั้งแต่ตอนประเมินนี่เอง"

### ทำพรุ่งนี้
ก่อนนัด demo ครั้งถัดไป เขียนเกณฑ์ GO/NO-GO ของทีมไว้หนึ่งบรรทัด และเตรียมคำถามจริง 20 ข้อเป็น golden set เริ่มต้น

## เจาะลึก

### แปดด่านในภาพ
| # | ด่าน | คำถาม | สิ่งที่ตรวจ | ตัวอย่างในภาพ (จำลอง) |
|---|---|---|---|---|
| 1 | Use-case fit | โจทย์จริงไหม | KPI + baseline | now 12m → goal 6m · workflow · pain · KPI |
| 2 | Output quality | ผ่าน eval ของเราไหม | golden set ไม่ใช่ demo | 184/200 pass · 92% |
| 3 | Ease of use | ใช้จริงในสัปดาห์แรกไหม | onboarding, prompts | weekly users 21/25 |
| 4 | Integration | เข้ากับ stack ไหม | SSO · APIs · MCP | SSO · Okta · REST API · MCP server |
| 5 | Security | เชื่อมต่อได้ปลอดภัยไหม | OWASP LLM + Agentic | inject · tool abuse · PII leak → blocked |
| 6 | Governance | อนุมัติได้ไหม | audit · EU AI Act | audit.log · EU AI Act · ISO 42001 · NIST RMF |
| 7 | Cost & ROI | คุณค่า > ต้นทุนไหม | $ ต่องานที่สำเร็จ | cost $0.06 · value $2.10 |
| 8 | Ops & vendor | ใช้ยาวได้ไหม | SLA · obs · exit plan | SLA 99.9% · OTel · exit plan ready |

Scorecard จำลอง: avg 3.8/5 · min 3.0 ≥ 3 · eval-run.log verdict: GO → scale pilot

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| write the rule before you look at the results | กันการเลื่อนเกณฑ์ให้เข้ากับเครื่องมือที่ชอบอยู่แล้ว (อนุมาน) |
| EU AI Act (high-risk duties now apply from Dec 2027) | องค์กรไทยที่ไม่ได้ขายในยุโรปใช้ระดับความเสี่ยงเป็นกรอบคิดได้ แต่ต้องดูกฎหมายไทยและเกณฑ์ผู้กำกับของตัวเอง (ความเห็น) |

### มุมวิพากษ์
- ตัวเลข scorecard และ log ในภาพเป็นข้อมูลจำลอง (SIMULATED) ไม่ใช่ผลจริงของเครื่องมือใด
- แปดด่านใช้เวลาและคน เครื่องมือเสี่ยงต่ำอาจใช้ชุดย่อย (ความเห็น)
- ผู้เขียนเป็นเจ้าของ oolooroo.io ภาพมีลิงก์เว็บไซต์ของตัวเอง

### นำไปใช้
- **ฝ่ายจัดซื้อ / IT** · ตัดสินเกณฑ์ GO/NO-GO ก่อนเรียก vendor · วัดจำนวนการประเมินที่มีเกณฑ์เขียนก่อน
- **เจ้าของกระบวนการ** · ตัดสิน KPI และ baseline · วัดเวลาคุยต่อสายจริงก่อน pilot (ต้องวัดก่อน)
- **ทีม security** · ตัดสินผล red-team · วัดจำนวน leak ในชุดทดสอบ (เป้า 0)

### คนฟังอาจถาม
1. golden set ต้องใหญ่แค่ไหน → ภาพใช้ 200 ข้อ เริ่มน้อยกว่านี้ได้ แต่ต้องมาจากงานจริง
2. ต้นทุนต่องานต่างจากราคา license อย่างไร → นับงานที่ล้มและลองใหม่ด้วย จึงสะท้อนต้นทุนจริง
3. ถ้าไม่ผ่านด่านเดียว → ตามกติกาในภาพคือ NO-GO หรือแก้แล้วทดสอบใหม่

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Golden set | ชุดอินพุตจริงพร้อมคำตอบที่คาด ใช้วัดคุณภาพ | ข้อสอบของเราเอง | ตัดสินจากผลกับงานเรา ไม่ใช่ demo | 200 คำถามลูกค้าจริง | ใช้คำถามง่ายเกินจริง |
| Cost per successful task | ต้นทุนรวมหารด้วยจำนวนงานที่สำเร็จ | จ่ายเท่าไรต่องานที่ได้ผล | เทียบกับคุณค่าต่องานได้ตรง | $0.06 เทียบ $2.10 | ลืมนับงานที่ล้ม |
| OWASP Top 10 for LLM / Agentic Applications | รายการความเสี่ยงหลักของแอป LLM และ agent | เช็กลิสต์จุดโจมตี | ใช้เป็นแผน red-team | prompt injection, tool misuse | ทดสอบครั้งเดียวแล้วจบ |
| Exit plan | แผนย้ายออกจาก vendor: ส่งออกข้อมูล เปลี่ยนโมเดล | ทางออกฉุกเฉิน | ลดการผูกขาด | export ข้อมูลและ prompt | เขียนไว้แต่ไม่เคยลอง |

[[glossary#Evals]]

## ทบทวนความจำ
1. แปดด่านคืออะไร → Use-case fit · Output quality · Ease of use · Integration · Security · Governance · Cost & ROI · Ops & vendor
2. กติกา GO ในภาพ → ทุกแกน ≥ 3 และ leak = 0 → ขยาย pilot
3. Gartner คาดอะไร → กว่า 40% ของโครงการ agentic AI ถูกยกเลิกภายในสิ้นปี 2027
4. สาเหตุสามข้อผูกกับด่านไหน → ต้นทุน (ด่าน 7) · คุณค่าไม่ชัด (ด่าน 1) · คุมความเสี่ยงไม่พอ (ด่าน 5, 6)
5. golden set ต่างจาก demo อย่างไร → ใช้อินพุตจริงของเราและคำตอบที่คาด

## เชื่อมโยง
- [[2026-12-13-eval-engineering-101]] — eval คือเทสต์ของคำสั่ง
- [[2026-11-23-nine-ai-concepts-before-buying]] — 9 คำก่อนซื้อ AI
- [[2026-12-13-ai-architectural-obsolescence-caer]] — หลังซื้อแล้ว ทบทวนความคุ้มเป็นรอบ
- [[2026-12-13-eight-key-roles-ai-transformation]] — แปดด่านก่อนซื้อเครื่องมือ

## ภาคผนวก
### โครงสร้างภาพ
พื้นครีม ฟอนต์ monospace ผสม sans หัว "AI ADOPTION · BUYER'S CHECKLIST" · "8 GATES · 1 SCORECARD" · หัวเรื่องกรมท่า "How to Evaluate an AI Tool" ไฮไลต์เหลือง "in 2026" · ซ้าย: แปดกล่องเส้นประ ไล่สี ชมพู→แดง→ส้ม→เหลือง→เขียวอ่อน→เขียว→ฟ้า→น้ำเงิน แต่ละกล่องมีหมายเลขวงกลม ชื่อด่าน คำถาม รายละเอียด ภาพย่อ และเครื่องหมายถูก · ขวา: radar chart Scorecard simulated (pass 3) · หน้าต่าง terminal eval-run.log · กล่อง GO/NO-GO rule · ล่าง: แถบชมพู 40%+ พร้อมแถบสิบช่อง · footer oolooroo.io / oolooroo.substack.com

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| Gartner: >40% ของโครงการ agentic AI ถูกยกเลิกภายในสิ้นปี 2027 (มิ.ย. 2025) เพราะต้นทุน คุณค่าไม่ชัด คุมความเสี่ยงไม่พอ | ✅ | [Gartner press release 25 มิ.ย. 2025](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) (บริษัทวิจัย; อิงโพลผู้ร่วม webinar 3,412 คน) |
| EU AI Act หน้าที่ของระบบ high-risk ใช้ตั้งแต่ ธ.ค. 2027 | ✅ สำหรับระบบ high-risk แบบแยกเดี่ยว (2 ธ.ค. 2027) · ระบบที่ฝังในผลิตภัณฑ์ 2 ส.ค. 2028 | [European Parliament Legislative Train: Digital Omnibus on AI](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai) · [Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement) (หน่วยงาน EU / สำนักกฎหมาย) |
| ตัวเลข scorecard, log | ⚠️ ข้อมูลจำลองตามที่ภาพระบุ | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "AI ADOPTION · BUYER'S CHECKLIST" · "8 GATES · 1 SCORECARD" · "How to Evaluate an AI Tool in 2026" · "A slick demo is not proof. Run every tool through 8 gates."
- 1 USE-CASE FIT · Real problem? · KPI + baseline set · now 12m → goal 6m · workflow · pain · KPI
- 2 OUTPUT QUALITY · Passes YOUR evals? · golden set, not demo · 184/200 pass · 92%
- 3 EASE OF USE · Used in week one? · onboarding, prompts · weekly users 21/25
- 4 INTEGRATION · Fits your stack? · SSO · APIs · MCP · tool → SSO · Okta / REST API / MCP server
- 5 SECURITY · Safe to connect? · OWASP LLM + Agentic · inject · tool abuse · PII leak → blocked
- 6 GOVERNANCE · Can it be approved? · audit · EU AI Act · audit.log · EU AI Act · ISO 42001 · NIST RMF
- 7 COST & ROI · Value > cost? · $ per successful task · cost $0.06 · value $2.10 · per successful task
- 8 OPS & VENDOR · Runs long term? · SLA · obs · exit plan · SLA 99.9% · OTel · exit plan ready
- SCORECARD · SIMULATED · --- pass 3 · FIT · QUALITY · EASE · INTEGR. · SECURITY · GOVERN. · COST · OPS · avg 3.8 / 5 · min 3.0 ≥ 3
- eval-run.log: 01 fit.kpi 12m → 6m target · 02 golden_set 184/200 pass · 03 adoption 21/25 weekly · 04 connect sso ✓ api ✓ mcp ✓ · 05 redteam 0 leaks / 40 · 06 audit logs ✓ tier: limited · 07 cost/task $0.06 vs $2.10 · 08 ops 99.9% · exit ✓ · ▶ verdict GO → scale pilot
- GO / NO-GO RULE: "Every axis ≥ 3 and zero leaks" → scale the pilot
- 40%+ "of agentic AI projects get cancelled by end-2027" · why: cost (gate 7) · unclear value (gate 1) · weak risk controls (gates 5, 6) — Gartner, Jun 2025
- คำพูดเด่น: "A slick demo is not proof."
