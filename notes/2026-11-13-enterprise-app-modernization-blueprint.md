---
title: Enterprise Application Modernization Transformation Blueprint — ปรับระบบให้ทันสมัยโดยผูกกับมูลค่าธุรกิจ
source: Enterprise Application Modernization Transformation Blueprint (infographic + LinkedIn post) — ผู้เขียนไม่ระบุในภาพ — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-13
type: infographic
tags: [#enterprise-architecture, #modernization, #AI-adoption, #governance, #FinOps]
related: [[2026-11-12-architecture-lifecycle-management]], [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]], [[2026-11-11-ea-15-second-pitch-boardroom]], [[2026-11-11-retail-business-capability-architecture-pl]], [[2026-11-13-cio-10-questions-before-transformation]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-13-application-portfolio-assessment-7r]], [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-13-app-modernization-executive-operating-model]], [[2026-11-18-field-cto-operating-model]], [[2026-11-18-retail-decision-authority-engineering]], [[2026-12-03-ai-native-enterprise-h2l-ontology]]
---

# Enterprise Application Modernization Transformation Blueprint — ปรับระบบให้ทันสมัยโดยผูกกับมูลค่าธุรกิจ

**Infographic:** [app-modernization-blueprint-infographic.html](../assets/app-modernization-blueprint-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [app-modernization-blueprint-replica.html](../assets/app-modernization-blueprint-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** การ modernize ไม่ใช่การย้ายระบบขึ้น cloud แต่เป็นการตัดสินใจทีละแอปว่าจะเก็บ ปรับ แทน หรือปลด โดยวัดจากมูลค่าธุรกิจ และให้ผู้บริหารทุกคนถือ KPI ของตัวเองในโมเดลเดียวกัน

**ภาพเปรียบ:** เหมือนรีโนเวตห้างเก่าทั้งห้างในขณะที่ยังเปิดขาย: ต้องสำรวจทุกร้านก่อนว่าร้านไหนขายดีให้อยู่ ร้านไหนย้ายชั้น ร้านไหนปิด วางระบบไฟและแอร์กลางใหม่ (platform) และมีห้องควบคุมกลางดูยอดขายกับค่าใช้จ่ายทุกวัน ไม่ใช่ทุบทุกชั้นพร้อมกัน (อนุมาน)

**จำ 3 ข้อ**
1. **ตัดสินทีละแอป** — ประเมิน portfolio ด้วย 7R: เก็บ ย้าย ปรับ เขียนใหม่ ซื้อแทน หรือปลด
2. **ทำฐานกลางร่วม** — platform, data & AI, security, FinOps เป็นของทั้งองค์กร ไม่ใช่ของแต่ละโครงการ
3. **วัดด้วยผลธุรกิจ** — KPI แยกตามบทบาท CEO ถึง CAIO และ control tower ที่ดูเงิน ความเสี่ยง และ AI พร้อมกัน

**คำช่วยจำ:** "คัดแอป · ฐานกลาง · วัดเงิน"

**ภาพรวมเป็นขั้นตอน:** กลยุทธ์ธุรกิจ → capability map → ประเมิน portfolio (7R) → target architecture → platform + data/AI + security + FinOps → control tower → roadmap ระดับ 1–6 → คนและ operating model

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรลงเงินกับ cloud และ AI ไปมาก แต่ยังไม่เห็นผล มีสามเรื่อง… **ปัญหา:** ระบบกระจาย หนี้เทคนิคสะสม ต้นทุนขึ้น และบอก ROI ไม่ได้ **สาเหตุ:** แต่ละโครงการเดินแยกกัน ไม่มีใครตัดสินว่าแอปไหนควรอยู่ควรไป และวัดความสำเร็จจากการขึ้นระบบเสร็จ ไม่ใช่ผลธุรกิจ **ทางแก้:** blueprint นี้วางสิบโดเมนไว้ในโมเดลเดียว เริ่มจาก capability map แล้วคัดแอปด้วย 7R สร้างฐานกลางร่วม และให้ผู้บริหารแต่ละคนถือ KPI ของตัวเอง ยกตัวอย่างระบบ ERP เก่าที่ถูกดัดแปลงจนอัปเกรดไม่ได้: ถ้ารู้ว่าค่าดูแลต่อปีเท่าไร และ capability ไหนพึ่งมัน ก็ตัดสินได้ว่าจะ refactor หรือ repurchase — คำถามคือ องค์กรคุณรู้ไหมว่ามีกี่แอปที่ไม่มีใครกล้าปิด?

**ทำพรุ่งนี้ได้เลย:** เลือก 10 แอปที่แพงที่สุด ใส่ owner, ค่าใช้จ่ายต่อปี, capability ที่รองรับ และคำตัดสิน 7R เบื้องต้น

**⚠️ ข้อควรระวัง:** ตัวเลขเป้าหมายในภาพ (เช่น ลดต้นทุน 20–40%, ROI 3.9x) **ไม่มีแหล่งอ้างอิง** และตัวอย่าง value realization ในภาพ **คำนวณไม่ลงกัน** (ผลรวม 90 จากเงินลงทุน 100 แต่ระบุ ROI 3.9x) · 10 โดเมนทำพร้อมกันไม่ได้ ต้องเลือกจุดเริ่ม

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- จะ modernize แอปทั้งองค์กรอย่างไรให้ผูกกับมูลค่าธุรกิจ ไม่ใช่โครงการเทคโนโลยีแยกกัน
- แอปไหนควรปรับ ปลด แทน หรือเขียนใหม่ · องค์กรพร้อม AI จริงไหม · หนี้เทคนิคถ่วงตรงไหน · วัดความสำเร็จด้วยอะไร

**ทำไมตอนนี้:** ERP รุ่นเก่ากำลังหมดอายุ (SAP ECC ปลายปี 2027 — ดู [[2026-11-12-architecture-lifecycle-management]]) งบ IT ถูกตั้งคำถาม และ AI ต้องการฐานข้อมูลและ platform ที่ระบบเก่าให้ไม่ได้ (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Modernization คือการเปลี่ยนวิธีสร้างมูลค่า ไม่ใช่การย้ายแอป (เรียบเรียง) | ถ้าเป้าหมายคือ "ขึ้น cloud ครบ" จะได้ระบบเดิมบนค่าใช้จ่ายใหม่ ต้องตั้งเป้าเป็นผลธุรกิจ |
| ความท้าทายใหญ่สุดคือ enterprise alignment ไม่ใช่เทคโนโลยี (เรียบเรียง) | ปัญหาคือการตัดสินใจและเจ้าของ ตรงกับข้อสรุปของ [[2026-11-11-ai-enterprise-pilot-to-value-gap]] |
| 10 โดเมนในโมเดลเดียว ตั้งแต่ capability ถึงคนและ operating model | เป็นแผนที่ให้เห็นครบ ไม่ใช่แผนงานที่ต้องทำพร้อมกัน (ความเห็น) |
| KPI แยกตามบทบาท CEO, CFO, CIO, CTO, COO, CISO, CDO, CAIO | ทำให้ทุกคนมีส่วนในผล แต่ต้องมี A คนเดียวต่อเรื่อง ([[2026-11-12-ai-governance-raci-who-owns-ai]]) |
| Maturity 6 ระดับ จาก Ad-hoc ถึง Autonomous ใน 60+ เดือน | เส้นเวลาหลายปี ต้องมีจุดตัดสินใจระหว่างทาง ไม่ใช่สัญญาโครงการเดียว |
| ไม่ใช่ one-size-fits-all ปรับตามอุตสาหกรรมได้ | ตัวเลข KPI ในภาพเป็นตัวอย่าง ต้องตั้ง baseline ขององค์กรเอง |

## หลักการสำคัญ
1. **เริ่มจาก capability ไม่ใช่แอป** — แอปมีค่าเท่าที่รองรับ capability ที่ธุรกิจต้องการ
2. **ตัดสินทีละแอปด้วยเกณฑ์เดียว (7R)** — ทุกแอปได้คำตอบ ไม่มีแอปที่ "ยังไม่รู้"
3. **ฐานกลางร่วม** — platform engineering, data & AI, security, FinOps ใช้ซ้ำได้ ลดต้นทุนต่อโครงการ
4. **ต้นทุนมีเจ้าของ** — FinOps, unit economics และ showback/chargeback ทำให้ฝ่ายธุรกิจเห็นค่าใช้จ่ายของตัวเอง
5. **วัดผลเป็นเงินและความเสี่ยง** — KPI ธุรกิจ เทคโนโลยี การเงิน ความเสี่ยง และ AI อยู่บนจอเดียว
6. **ค่อยเป็นค่อยไปเป็นระดับ** — maturity ทีละขั้น แต่ละขั้นต้องได้ผลที่วัดได้ก่อนไปต่อ

## เฟรมเวิร์ก

### 10 โดเมน (จากภาพ)
| # | โดเมน | ผลงานหลัก |
|---|---|---|
| 1 | Business capabilities & value streams | capability map, value stream map, OKR, business case |
| 2 | Application portfolio assessment & 7R strategy | portfolio assessment, 7R recommendation, roadmap, TCO |
| 3 | Target enterprise architecture | reference architecture, principles, integration, solution patterns |
| 4 | Platform engineering & technology foundation | platform blueprint, IDP, CI/CD & DevOps, API platform, observability |
| 5 | Data & AI readiness & enablement | data strategy/platform, governance, AI/ML strategy, AI use cases |
| 6 | Security, risk & governance | security architecture, Zero Trust, compliance, privacy, governance model |
| 7 | FinOps & technology economics | FinOps model, cloud cost optimization, unit economics, chargeback/showback, ROI |
| 8 | Executive control tower & observability | executive dashboards, KPI scorecards, alerts, predictive insights |
| 9 | Roadmap, maturity & transformation journey | roadmap, maturity assessment, value realization plan, change management |
| 10 | People, process & operating model | operating model, RACI, skills plan, ways of working, culture |

### 7R (ตามแนว AWS)
Retire (ปลด) · Retain (เก็บไว้ก่อน ทบทวนเป็นรอบ) · Rehost (ยกไปตามเดิม) · Relocate (ย้ายระดับ hypervisor) · Replatform (ปรับบางส่วนเป็น managed service) · Repurchase (เปลี่ยนเป็น SaaS) · Refactor (ออกแบบใหม่)
→ ใน portfolio เดียวใช้หลาย R: แอปเชิงกลยุทธ์ refactor, แอปทั่วไป rehost/replatform, แอปที่หมดประโยชน์ retire

### เส้นทาง maturity 6 ระดับ (จากภาพ)
Current state (L1 Ad-hoc/Siloed) → Foundation 0–6 เดือน (L2 Initiated) → Modernization 6–18 เดือน (L3 Defined) → Optimization 18–36 เดือน (L4 Managed) → AI-native enterprise 36–60 เดือน (L5 Optimized) → Autonomous enterprise 60+ เดือน (L6 Autonomous)

## วิเคราะห์ 5 มุม
### Business
- ทุกการลงทุนเทคโนโลยีต้องตอบว่าเพิ่มรายได้ ลดต้นทุน หรือลดความเสี่ยงอะไร
- Business case รายแอปทำให้ตัดสินใจปลดระบบได้ (ปกติไม่มีใครกล้าปิด)
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: งบ IT ถูกพูดถึงเป็นมูลค่าต่อ capability แทนค่าใช้จ่ายรวม

### Process
- ประเมิน portfolio เป็นรอบ (ไม่ใช่ครั้งเดียว) ผ่าน ARB และ ADR
- Change management อยู่ในโดเมน 9 คู่กับ roadmap
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: มีทะเบียนแอปที่บอก owner, ต้นทุน และสถานะ 7R ได้ทุกเมื่อ

### People
- บทบาทใหม่: CAIO, platform team, FinOps
- KPI แยกตามบทบาท ทำให้ CFO และ CISO มีส่วนในการ modernize
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ฝ่ายธุรกิจเป็นเจ้าของผล ไม่โยนให้ IT

### Technology
- IDP และ CI/CD ทำให้ทีมส่งของเร็วขึ้นโดยไม่ต้องสร้างโครงสร้างเองทุกครั้ง
- Observability + control tower ทำให้เห็นทั้งระบบและต้นทุน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: DORA metrics ดีขึ้นและวัดได้จริง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| 7R | ชุดทางเลือกสำหรับแต่ละแอปตอน modernize/ย้าย cloud: retire, retain, rehost, relocate, replatform, repurchase, refactor | เหมือนจัดบ้านก่อนย้าย: ทิ้ง เก็บไว้ที่เดิม ยกไปทั้งชิ้น ซ่อมก่อนยก หรือซื้อใหม่ | ทุกแอปได้คำตอบและต้นทุนที่ต่างกัน | ระบบ HR เก่า → repurchase เป็น SaaS | rehost ทุกอย่างเพราะเร็ว แล้วได้ค่าใช้จ่ายเดิมบน cloud |
| DORA metrics | ตัวชี้วัดการส่งมอบซอฟต์แวร์ 5 ตัว: deployment frequency, change lead time, failed deployment recovery time (ชื่อเดิม MTTR), change fail rate, deployment rework rate | เหมือนวัดครัวว่าออกอาหารบ่อยแค่ไหน เร็วแค่ไหน เสิร์ฟผิดกี่จาน และแก้จานผิดเร็วแค่ไหน | ดูว่าทีม IT ส่งมอบเร็วและมั่นคงขึ้นจริงหรือไม่ | lead time จาก 2 สัปดาห์เหลือ 2 วัน | ใช้เทียบทีมกันหรือเป็นเป้าลงโทษ ทำให้คนปั่นตัวเลข |
| Platform engineering / IDP | ทีมสร้าง internal developer platform ให้ทีมอื่นใช้เครื่องมือ CI/CD, environment, security แบบบริการตัวเอง | เหมือนครัวกลางที่มีเตา มีด วัตถุดิบมาตรฐานพร้อม ทุกสาขาไม่ต้องตั้งครัวเอง | ลดเวลาเริ่มโครงการ ลดความเสี่ยงจากการตั้งค่าเอง | ทีมใหม่ได้ pipeline + monitoring ภายในวันเดียว | สร้าง platform ใหญ่ก่อนมีทีมใช้ |
| Value realization | การติดตามว่าผลประโยชน์ที่สัญญาไว้ใน business case เกิดขึ้นจริงแค่ไหน หลังลงระบบ | เหมือนเช็กว่าแอร์ inverter ที่ซื้อมาลดค่าไฟได้ตามโฆษณาไหม | ปิดช่องว่างระหว่างการลงทุนกับผลจริง | วัดค่าดูแลรายปีหลังปลดระบบเก่า | วัดแค่ "ขึ้นระบบตรงเวลา" แล้วถือว่าสำเร็จ |

ศัพท์ที่มีแล้ว: [[glossary#Technical debt]] · [[glossary#SLO / FinOps]] (ภาพเพิ่ม unit economics และ chargeback/showback) · [[glossary#RACI]] · [[glossary#Architecture Review Board (ARB)]] · [[glossary#Target Operating Model (TOM) / Value case]] · [[glossary#Clean core]] · [[glossary#Technical maturity]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** มีประโยชน์ในงานประเมินและติดตาม แต่การตัดสินใจ 7R และ business case ต้องเป็นของคน (ความเห็น)
| งาน | AI ช่วยได้ | คนต้องตัดสิน |
|---|---|---|
| สำรวจ portfolio / อ่านโค้ดเก่าหา dependency | ✓ สรุปและจัดกลุ่ม | ยืนยัน owner และความสำคัญ |
| แนะนำ 7R ตามข้อมูล | ✓ ร่างคำแนะนำ | ตัดสินและรับผิดชอบ |
| Refactor/แปลงโค้ด | ✓ ช่วยเขียนและทดสอบ | review และ release |
| Control tower / predictive insights | ✓ ตรวจหาความผิดปกติ | ตัดสินใจลงทุนต่อหรือหยุด |

**สัญญาณว่าใช้ผิดทาง:** ให้ AI สร้าง business case ที่ไม่มี baseline · เชื่อตัวเลขเป้าหมายในเทมเพลตเป็นของตัวเอง · เริ่มจาก "AI-native" ทั้งที่ยังอยู่ระดับ 1

## มุมวิพากษ์
- **ครบเกินไป:** 10 โดเมน, 60+ KPI, 16 deliverable — องค์กรไทยขนาดกลางทำพร้อมกันไม่ไหว ต้องเลือก 2–3 โดเมนก่อน (ความเห็น)
- **ตัวเลขไม่มีที่มา:** ช่วงเป้าหมาย (รายได้ +10–20%, ลดต้นทุน 20–40%) ไม่ระบุแหล่ง และตัวอย่าง value realization คำนวณไม่ลงกัน
- **Maturity เป็นเส้นตรง:** ของจริงแต่ละโดเมนอยู่คนละระดับ และระดับ 6 "Autonomous" ยังไม่มีนิยามที่วัดได้
- **ผลประโยชน์ทับซ้อน:** เป็นเฟรมเวิร์กที่ปิดท้ายด้วยการเชิญคุยเรื่อง consulting — เนื้อหาเป็นแผนที่ที่ดี แต่ขอบเขตงานกว้างตามธรรมชาติของการขายบริการ
- **ระดับ maturity ไม่ตรง CMMI:** ภาพวาง "Managed" ไว้หลัง "Defined" ตรวจแล้ว: CMMI = Initial → Managed → Defined → Quantitatively Managed → Optimizing ([[2026-11-13-business-capability-value-stream-architecture]]) อย่าอ้างว่าเป็นมาตรฐาน

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำทะเบียนแอป + คำตัดสิน 7R | CIO + EA | ข้อมูลไม่ครบ owner ไม่ยืนยัน · ไม่ทำ = จ่ายค่าดูแลแอปที่ไม่มีใครใช้ | % แอปที่มี owner และ 7R (ต้องวัด baseline ก่อน) |
| เลือก 2–3 โดเมนแรก (มักเป็น 1, 2, 7) | CEO + CFO | เลือกแต่เรื่องเทคนิค · ไม่ทำ = ทำทุกอย่างแล้วไม่จบสักอย่าง | จำนวนโดเมนที่มีผลวัดได้ใน 6 เดือน |
| ตั้ง FinOps + showback | CFO + CIO | ฝ่ายธุรกิจต่อต้าน · ไม่ทำ = ค่า cloud โตโดยไม่มีเจ้าของ | ค่า cloud ต่อธุรกรรม (ต้องวัด baseline ก่อน) |
| วัด DORA ของทีมหลัก | CTO | ใช้เป็นเป้าลงโทษ · ไม่ทำ = บอกไม่ได้ว่า platform ช่วยจริง | lead time, change fail rate ปัจจุบัน |
| ตั้ง value realization review ทุกไตรมาส | CFO | กลายเป็นพิธีกรรม · ไม่ทำ = ไม่รู้ว่าเงินลงทุนได้ผล | ผลจริง vs business case |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ผู้ผลิตไทยรายได้ 5 พันล้าน มี 120 แอป SAP ECC ดัดแปลงหนัก ระบบ WMS เก่า และ Excel อีกหลายสิบไฟล์ เริ่มจากโดเมน 1–2: capability map + ทะเบียนแอป พบว่า 30% ไม่มีคนใช้ → retire; ECC → ตัดสินระหว่าง refactor สู่ clean core กับ repurchase; ฝั่ง data ใช้แนวใน [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] (ตัวเลข 120 และ 30% เป็นตัวอย่าง)

**คำถามสำหรับที่ประชุม**
1. เรามีแอปทั้งหมดกี่ตัว และกี่ตัวที่มี owner กับค่าใช้จ่ายรายปีชัดเจน
2. แอปไหนที่ไม่มีใครกล้าปิด เพราะอะไร
3. ความสำเร็จของ modernization ที่ผ่านมาเราวัดจากอะไร — ขึ้นระบบเสร็จ หรือผลธุรกิจ
4. ใครเป็น A ของ portfolio ทั้งหมด

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: เหมือนจัดบ้านก่อนรีโนเวต ต้องรู้ก่อนว่าของไหนเก็บ ของไหนทิ้ง ไม่ใช่ซื้อเฟอร์นิเจอร์ใหม่ทั้งหมด
- ทีม: เริ่มที่ทะเบียนแอปกับคำตัดสิน 7R แล้วค่อยคุยเรื่อง platform
- ผู้บริหาร: เอา 10 แอปที่แพงที่สุดมาตัดสินใน 30 วัน และวัดผลเป็นเงินทุกไตรมาส

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): 7R ต่างจาก "ย้ายขึ้น cloud" ยังไง → ตอบ: ย้ายขึ้น cloud เป็นแค่ rehost หรือ replatform ส่วน 7R รวมการปลด การเก็บไว้ และการซื้อแทนด้วย
- ถาม (ท้าทาย): 10 โดเมนเยอะไป ทำจริงได้เหรอ → ตอบ: ทำพร้อมกันไม่ได้ ใช้เป็นแผนที่ แล้วเลือก 2–3 โดเมนที่ผูกกับเงินก่อน
- ถาม (ท้าทาย): ตัวเลขลดต้นทุน 20–40% เชื่อได้ไหม → ตอบ: ภาพไม่ได้ระบุแหล่ง ใช้เป็นสมมติฐานได้ แต่ต้องวัด baseline ของเราเอง
- ถาม (เริ่มยังไง): ไม่มีทีม EA → ตอบ: เริ่มจากทะเบียนแอปใน spreadsheet กับ owner และค่าใช้จ่าย แล้วตั้ง ARB เล็ก ๆ ตัดสินทีละ 10 แอป

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: modernization ตามภาพนี้ต่างจาก migration อย่างไร → ตอบ: วัดจากมูลค่าธุรกิจและตัดสินทีละแอป ไม่ใช่แค่ย้ายระบบ
2. ถาม: 7R มีอะไรบ้าง → ตอบ: retire, retain, rehost, relocate, replatform, repurchase, refactor
3. ถาม: ฐานกลางร่วมในภาพมีโดเมนอะไร → ตอบ: platform engineering, data & AI, security & governance, FinOps
4. ถาม: DORA ตอนนี้มีกี่ตัว → ตอบ: 5 ตัว: deployment frequency, lead time, recovery time, change fail rate, rework rate
5. ถาม: ข้อควรระวังเรื่องตัวเลขในภาพ → ตอบ: เป้าหมายไม่มีแหล่ง และตัวอย่าง value realization คำนวณไม่ลงกัน

## เชื่อมโยง
- [[2026-12-01-ea-technology-blueprint-value-engineering]] — blueprint คล้ายกันที่เพิ่ม ADR, EA maturity และ value engineering 3 ปี
- [[2026-11-12-architecture-lifecycle-management]] — 7R คือคำตัดสินในวงจรชีวิตของแอป และทะเบียน 8 ฟิลด์คือที่เก็บคำตัดสิน
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — ทั้งสองเริ่มจาก capability และ maturity และย้ำฐานกลางร่วม
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — KPI ตามบทบาทในภาพต้องมี A คนเดียวต่อเรื่อง
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — ปัญหาเดียวกัน: ลงทุนแล้วบอกผลไม่ได้ ภาพนี้ตอบด้วย value realization
- [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] — ฉบับย่อสำหรับองค์กรไทยขนาดกลาง: 2–3 ระบบหลัก และ process เดียวก่อน
- [[2026-11-11-ea-15-second-pitch-boardroom]] — การพูดเรื่องนี้กับบอร์ดต้องพูดเป็นเงิน ไม่ใช่ 10 โดเมน
- [[2026-11-11-retail-business-capability-architecture-pl]] — capability map ตัวอย่างในค้าปลีก
- **[[2026-11-13-cio-10-questions-before-transformation]]:** คู่กัน: blueprint บอกว่าทำอะไร 10 คำถามบอกว่าจะอนุมัติหรือไม่
- **[[2026-11-13-strategy-to-capability-map]]:** ขยายโดเมน 1 (capabilities & value streams) เป็น 8 ขั้นพร้อมตัวอย่าง
- **[[2026-11-13-finops-financial-value-realization]]:** ขยายโดเมน 7 (FinOps & economics) เป็นกรอบเต็ม: unit economics, chargeback, พอร์ต และ value realization
- **[[2026-11-13-target-enterprise-architecture-layers]]:** ขยายโดเมน 3 (target enterprise architecture) เป็น 7 ชั้นพร้อม cross-cutting
- **[[2026-11-13-application-portfolio-assessment-7r]]:** ขยายโดเมน 2 (portfolio & 7R): คะแนน 7 มิติ decision matrix และชุด 7R ที่ต่างกันตามผู้ขาย
- **[[2026-11-13-business-capability-value-stream-architecture]]:** ขยายโดเมน 1 (capabilities & value streams) และยืนยันว่า maturity ในซีรีส์ไม่ใช่ CMMI
- **[[2026-11-13-app-modernization-executive-operating-model]]:** ภาพ #1 ของซีรีส์: operating model 4 ส่วน บทบาท 9 ฝ่าย และแผนที่ลำดับการอ่านทั้งซีรีส์
- [[2026-11-18-field-cto-operating-model]] — ภาพในซีรีส์แนวเดียวกัน ตัวอย่างตัวเลขก็คำนวณไม่ลงกันเหมือนกัน
- [[2026-11-18-retail-decision-authority-engineering]] — ภาพแนวเดียวกัน ชั้นเทคโนโลยีคล้ายกัน
- [[2026-12-03-ai-native-enterprise-h2l-ontology]] — ทางเลือกปรับระบบเก่า โน้ตนี้เติมว่า "เชื่อมความรู้ก่อน"

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน พื้นสีครีม ไม่มีชื่อผู้เขียนหรือโลโก้ที่อ่านได้ (อ่านจากภาพที่ผู้ใช้ส่ง ความละเอียดต่ำ ตัวเล็กบางส่วนอ่านไม่ชัด)

**หัวเรื่อง:** ENTERPRISE APPLICATION MODERNIZATION TRANSFORMATION BLUEPRINT
**หัวรอง:** THE EXECUTIVE OPERATING MODEL FOR AI-NATIVE ENTERPRISES
**แถบ:** DRIVE BUSINESS VALUE • ACCELERATE INNOVATION • OPTIMIZE COSTS • MANAGE RISK • BUILD RESILIENCE

#### Purpose (ซ้ายบน)
- กรอบงานครบวงจรเดียวสำหรับปรับแอป ข้อมูล platform และการดำเนินงาน เพื่อสร้างองค์กรที่ AI-native ยืดหยุ่น และพร้อมอนาคต (เรียบเรียง)

#### Executive scorecard
| Role | Focus | Key KPI examples |
|---|---|---|
| CEO | Growth & Value | Revenue Growth, EBITDA, Market Share, NPS |
| CFO | Financial Performance | ROI, TCO, Cost per Transaction, Cash Flow |
| CIO | Technology Value | Tech Spend % of Revenue, Portfolio Health, Value Realized |
| CTO | Architecture & Delivery | DORA, Deployment Frequency, Lead Time, Change Failure Rate |
| COO | Operations Excellence | Process Efficiency, Capacity Utilization, OTIF, Quality |
| CISO | Risk & Security | Security Score, Risk Index, Compliance, Incident MTTD/MTTR |
| CDO | Data & Analytics | Data Quality, Usage, Value Realized, Analytics Adoption |
| CAIO | AI & Automation | AI Adoption, Model Accuracy, Automation Rate, AI ROI |

#### Business & operational KPIs
Revenue Growth 10–20% · Digital Revenue % 20–40% · Customer Experience (NPS) 2–4x · Customer Acquisition Cost -15% to -30% · Customer Retention Rate +10% to +25% · Employee Productivity 40–60% · Time-to-Market 30–50% Faster · Process Efficiency 20–40% · Quality / Defect Reduction 25–40% · Business Agility 2–3x

#### Key inputs
Business Strategy & Objectives · Market & Customer Insights · Regulatory & Compliance · Technology Landscape · Current State Architecture · Application Portfolio · Data & Analytics Landscape · People, Skills & Culture · Financial Information · Risk & Security Posture

#### The end-to-end transformation framework (10 strategic domains)
1. Business capabilities & value streams — define capabilities, map value streams, identify business priorities · Capability Map, Value Stream Map, Business Prioritization, OKRs & KPIs, Business Case
2. Application portfolio assessment & 7R strategy — assess and rationalize applications using 7R to optimize cost and capability · Portfolio Assessment, 7R Recommendation, Application Roadmap, TCO Analysis
3. Target enterprise architecture — future-state architecture aligned to business, data, integration, security and technology · Reference Architecture, Architecture Principles, Technology Blueprint, Integration Architecture, Data Architecture, Solution Patterns
4. Platform engineering & technology foundation — scalable, secure, resilient platforms · Platform Blueprint, Dev Platform (IDP), Cloud Foundation, CI/CD & DevOps, API & Integration Platform, Observability Platform
5. Data & AI readiness & enablement — trusted data foundation, embed AI/ML · Data Strategy, Data Platform, Data Governance, AI/ML Strategy, Analytics & BI, AI Use Cases
6. Security, risk & governance — Zero Trust security, compliance, governance · Security Architecture, Zero Trust, Risk Management, Compliance Framework, Data Privacy, Governance Model
7. FinOps & technology economics — optimize technology investments, manage cost, maximize value · FinOps Model, Cloud Cost Optimization, Unit Economics, Chargeback/Showback, Budgeting & Forecasting, ROI & Value Realization
8. Executive control tower & observability — real-time visibility across business, technology, financials, operations · Executive Dashboards, KPI Scorecards, Alerts & Anomaly Mgmt, Performance Monitoring, Predictive Insights, Business Impact Analysis
9. Roadmap, maturity & transformation journey — phased roadmap with maturity model, milestones, measurable progress · Transformation Roadmap, Maturity Assessment, Milestones & Dependencies, Value Realization Plan, Progress Metrics, Change Management
10. People, process & operating model — evolve operating model, upskill talent, culture of innovation · Operating Model, RACI & Governance, Skills & Capability Plan, Ways of Working, Change & Communication, Culture Transformation

#### Business value (ขวาของกรอบ)
Grow Revenue · Improve CX · Lower Costs · Increase Agility · Reduce Risk · Improve Quality · Drive Innovation · Optimize Assets · Sustainable Growth → **Enterprise Value Creation** (ไอคอนเพชร)

#### Business outcomes (ขวาบน)
Revenue Growth 10–20% · Cost Reduction 20–40% · Time-to-Market 30–50% Faster · Productivity 40–60% · Customer Experience 2–4x · Innovation Velocity High · Business Agility 2–3x · EBITDA Improvement 15–30% (บางค่าอ่านไม่ชัด (อนุมาน))

#### Technology KPIs
Application Portfolio Health 70–90% Target · Technical Debt Ratio < 15% Target · Cloud Utilization 60–80% · DORA – Deployment Frequency High · DORA – Lead Time for Change Low · Change Failure Rate < 10% · MTTR < 30 Minutes · Platform Adoption > 70% · API Reuse Ratio > 60% · Availability / Uptime 99.99% · Architecture Compliance > 90% · Dev Productivity (Output/Engineer) 1.5–2x

#### Financial KPIs (FinOps)
Technology Spend / Revenue < 5% · Total Cost of Ownership -20% to -40% · Cloud Cost Optimization 20–35% · Cost per Transaction -20% to -40% · Cost per User -15% to -30% · Cost per AI Inference -30% to -50% · Budget Variance < 5% · ROI on Strategic Initiatives 3–5x · Payback Period 12–24 Months · Value Realization > 80%

#### Risk & security KPIs
Security Posture Score > 80% · Vulnerability Closure Rate > 90% · Compliance Score > 95% · Audit Readiness 100% · Zero Trust Maturity High · Third Party Risk Score < Medium · Data Privacy Compliance 100% · Incident MTTD < 15 Minutes · Incident MTTR < 30 Minutes · Business Continuity (RTO) < 4 Hours · Disaster Recovery (RPO) < 1 Hour

#### AI & data KPIs
AI Initiative Success Rate > 70% · Model Accuracy > 90% · AI Adoption (Org-wide) 50–80% · RAG Success Rate > 85% · Data Quality Score > 95% · Data Accessibility > 80% · Data Governance Coverage > 90% · Analytics User Adoption > 70% · AI Cost Optimization 20–40% · GPU Utilization 70–90% · Prompt Success Rate > 80%

#### Transformation roadmap & maturity journey
Current State (Assess) → Foundation (0–6 Months) → Modernization (6–18 Months) → Optimization (18–36 Months) → AI-Native Enterprise (36–60 Months) → Autonomous Enterprise (60+ Months)
| ระยะ | ตัวอย่างงาน | Maturity |
|---|---|---|
| Current state | Legacy & silos, high technical debt, manual processes, limited visibility, reactive operations | Level 1 Ad-hoc / Siloed |
| Foundation | Baseline & governance, quick wins, cloud foundation, security baseline, data foundation | Level 2 Initiated |
| Modernization | App rationalization, platform implementation, process automation, data & integration, DevOps adoption | Level 3 Defined |
| Optimization | Scale platforms, advanced automation, data & AI adoption, cost optimization, resilient operations | Level 4 Managed |
| AI-native enterprise | AI-driven decisions, autonomous processes, intelligent operations, ecosystem integration, business reinvention | Level 5 Optimized |
| Autonomous enterprise | Self-optimizing, self-healing, self-learning, continuous innovation, exponential value | Level 6 Autonomous |
แถบล่าง: CONTINUOUS IMPROVEMENT & VALUE REALIZATION

#### Consulting deliverables
Executive Assessment Report · Business Capability Map · Application Portfolio Assessment · 7R Rationalization Roadmap · Target Architecture Blueprint · Platform Engineering Roadmap · Data & AI Readiness Assessment · Security & Governance Assessment · Executive Control Tower Dashboard · Transformation Roadmap · Business Case & Financial Model · Risk & Compliance Assessment · Operating Model & RACI · Change Management Plan · Value Realization Framework · Training & Capability Plan

#### Key enablers
Leadership Commitment · Cross-functional Collaboration · Strong Governance · Outcome Focused · Data Driven Decisions · Agile Mindset · Customer Centricity · Continuous Innovation

#### Risk heatmap (example)
แถว: Technology Obsolescence · Security Breach · Data Quality Issues · Cloud Cost Overrun · Change Resistance · Vendor Lock-in · Compliance Violation — มีคอลัมน์ Impact / Likelihood / Risk Level / Mitigation Strategy (ค่าในช่องส่วนใหญ่ [อ่านไม่ออก]; เห็น High/Medium และ mitigation เช่น modernization roadmap, Zero Trust, data governance framework, FinOps, change management, open standards/multi-cloud, compliance framework (อนุมาน))

#### Value realization (example) — USD millions
แท่ง Investment 100 → (25) Cost Savings → (20) Efficiency Gains → (30) Revenue Growth → (15) Risk Reduction → Total Value 90
ใต้กราฟ: ROI 3.9x | Payback 18 Months | NPV Positive

#### Governance & operating model
Steering Committee (Strategy & Oversight) → Transformation Office (Program Management) → Architecture Board (Standards & Governance) → Domain Owners (Accountability) → Delivery Teams (Execution)
แถบ: RACI • Policies • Standards • Guardrails • Compliance

#### Success factors
Clear Vision & Strategy · Executive Sponsorship · Business-IT Alignment · Prioritized Roadmap · Strong Governance · Skilled Talent · Effective Change Mgmt · Continuous Communication · Measure & Improve

#### Measure what matters
Business Outcomes · Customer Outcomes · Operational Outcomes · Financial Outcomes · Technology Outcomes · People Outcomes

#### Principles
Business Value First · Data is an Asset · Cloud Smart · Fail Fast, Learn Faster · Move Fast, Govern Well · Think Big, Start Small · Security by Design

#### Maturity levels (legend)
Level 1 Ad-hoc / Siloed · Level 2 Initiated · Level 3 Defined · Level 4 Managed · Level 5 Optimized · Level 6 Autonomous

**การจัดกลุ่มในภาพ**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| ซ้าย | Purpose, scorecard ตามบทบาท, KPI ธุรกิจ, key inputs | ข้อมูลเข้า และใครถือผล |
| กลาง | 10 โดเมน (ลูกศรเข้าจากซ้าย ออกไปขวา) | งานแปลงสภาพ |
| ขวา | Business value, outcomes, KPI 4 หมวด | ผลลัพธ์และการวัด |
| ล่าง | Roadmap 6 ระยะ, deliverables, enablers, heatmap, value, governance, principles | วิธีเดิน วิธีกำกับ และสิ่งที่ส่งมอบ |

### โครงสร้างภาพ
- **ประเภทโครง:** input → process → output (ซ้าย → กลาง → ขวา) + เส้นเวลาด้านล่าง + แผงประกอบหลายช่อง
- **ความสัมพันธ์:** key inputs เข้า 10 โดเมน → สร้าง business value → วัดด้วย KPI; roadmap บอกลำดับเวลา; governance และ principles ครอบทั้งหมด
- **ลำดับการอ่าน:** หัวเรื่อง → purpose → 10 โดเมนตรงกลาง → business value/KPI ขวา → roadmap ล่าง → แผงประกอบ
- **ข้อความสำคัญ:** อยู่ที่กรอบกลางและคำว่า Enterprise Value Creation

**สิ่งที่ภาพเพิ่มจากข้อความ:** โพสต์พูดหลักการ ภาพให้รายการโดเมน KPI เป้าหมาย ระยะเวลา maturity โครงสร้าง governance และรายการ deliverable — แต่ตัวเลขเป้าหมายทั้งหมดไม่มีแหล่ง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| 7R = retire, retain, rehost, relocate, replatform, repurchase, refactor | ✅ ยืนยัน (บางแหล่งเก่าใช้ 6R ไม่มี relocate; แนวคิด R มาจาก Gartner 5R ปี 2010) | ปฐมภูมิ: [AWS Prescriptive Guidance — migration strategies](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html) · [AWS — iterating 7 Rs](https://docs.aws.amazon.com/prescriptive-guidance/latest/application-portfolio-assessment-guide/iterating-7-rs-migration-strategy-selection.html) |
| DORA metrics ในภาพ (deployment frequency, lead time, change failure rate, MTTR) | ⚠️ ล้าสมัยบางส่วน — DORA ปัจจุบันมี 5 ตัว เพิ่ม deployment rework rate และเปลี่ยน MTTR เป็น failed deployment recovery time; ไม่มีเป้า "< 30 นาที" ที่เป็นมาตรฐาน | ปฐมภูมิ: [dora.dev — history](https://dora.dev/guides/dora-metrics/history/) · [CD Foundation](https://cd.foundation/blog/2025/10/16/dora-5-metrics/) |
| FinOps (unit economics, chargeback/showback, cost optimization) | ✅ สอดคล้องกับ FinOps Framework (Inform → Optimize → Operate) | [Microsoft Learn — FinOps framework](https://learn.microsoft.com/cloud-computing/finops/framework/finops-framework) · [FinOps Foundation](https://www.finops.org/?p=163) |
| Value realization: ลงทุน 100 → total value 90, ROI 3.9x, payback 18 เดือน | ❌ คำนวณไม่ลงกัน — 25+20+30+15 = 90 เท่ากับ total value แต่ 90/100 = 0.9x ไม่ใช่ 3.9x; ถ้าวงเล็บหมายถึงค่าติดลบ 100−90 = 10 ก็ไม่ใช่ 90 | ตรวจเลขในภาพเอง |
| ช่วง KPI เป้าหมาย (รายได้ +10–20%, ลดต้นทุน 20–40%, EBITDA +15–30% ฯลฯ) | ⚠️ ไม่มีแหล่ง | ภาพไม่ระบุที่มา ใช้เป็นสมมติฐานเท่านั้น |
| Maturity 6 ระดับ | ❌ ไม่ใช่ CMMI (CMMI: Initial → Managed → Defined → Quantitatively Managed → Optimizing) — เป็นสเกลของผู้เขียน | [CMMI Institute](https://cmmiinstitute.com/learning/Appraisals/levels) (ตรวจ 13 พ.ย. 2026) |

### แหล่งอ้างอิง
- Infographic + โพสต์ LinkedIn ที่ผู้ใช้ส่ง (ไม่ทราบผู้เขียน)
- AWS Prescriptive Guidance — 7 Rs
- DORA — metrics history; CD Foundation — DORA 5 metrics
- FinOps Foundation / Microsoft Learn — FinOps Framework
