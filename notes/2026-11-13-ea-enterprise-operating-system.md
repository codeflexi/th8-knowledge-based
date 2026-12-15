---
title: Enterprise Architecture คือระบบปฏิบัติการขององค์กร — ห้าชั้นของสถาปนิก กับวงตัดสินใจต่อเนื่อง
source: Enterprise Architecture: The Enterprise Operating System (infographic + LinkedIn post) — ผู้เขียนไม่ระบุในภาพ — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-13
type: infographic
tags: [#enterprise-architecture, #operating-model, #governance, #AI-governance, #platform-engineering]
related: [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-11-ea-15-second-pitch-boardroom]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-13-app-modernization-executive-operating-model]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-16-newsroom-multi-agent-architecture]], [[2026-11-16-transition-to-ea-executive-operating-tools]], [[2026-11-17-ea-operating-model-transformation]], [[2026-11-23-ea-function-influences-ceo-cio-cfo]], [[2026-12-08-three-levels-of-change]], [[2026-12-14-growth-without-architecture]]
---

# Enterprise Architecture คือระบบปฏิบัติการขององค์กร — ห้าชั้นของสถาปนิก กับวงตัดสินใจต่อเนื่อง

**Infographic:** [ea-operating-system-infographic.html](../assets/ea-operating-system-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** EA ไม่ใช่หน่วยตรวจหรือกล่องในผังองค์กร แต่เป็น "ระบบปฏิบัติการ" ที่เชื่อมกลยุทธ์ → capability ของแต่ละ domain → แพลตฟอร์มกลาง → การออกแบบ solution → ทีมวิศวกรรม → ผลธุรกิจ ด้วยการตัดสินใจและ feedback ต่อเนื่อง

**ภาพเปรียบ:** เหมือนระบบปฏิบัติการในมือถือ: ผู้ใช้ไม่เห็นมัน แต่มันทำให้แอปทุกตัวใช้กล้อง แบตเตอรี่ และเน็ตร่วมกันได้อย่างปลอดภัย และคอยดูว่าแอปไหนกินแบตผิดปกติ — ถ้าไม่มี แต่ละแอปต้องเขียนไดรเวอร์กล้องเอง (อนุมาน)

**จำ 3 ข้อ**
1. **ห้าชั้นจากบอร์ดถึงโค้ด** — enterprise architect (ทั้งองค์กร) → domain architect (เจ้าของ domain) → platform/transversal architect (ของกลาง) → solution architect (แปลงความต้องการเป็นแบบ) → engineering (สร้าง ทดสอบ ส่งมอบ) → business outcomes
2. **ทุกชั้นมี KPI ของตัวเอง** — ไม่ได้วัดด้วยจำนวน framework หรือไดอะแกรม แต่วัดด้วย portfolio ROI, API reuse, platform adoption, delivery predictability, change failure rate
3. **ของกลางครอบทุกชั้น + วงตัดสินใจ** — AI governance · data products · knowledge graph · integration fabric · security · observability · FinOps · agentic AI → telemetry → insight → AI-powered insight → architecture governance → investment → delivery แล้ววนกลับ

**คำช่วยจำ:** "ห้าชั้น · ทุกชั้นมี KPI · ของกลางกับวงตัดสินใจ"

**ภาพรวมเป็นขั้นตอน:** บอร์ด/CEO/CFO/CIO → กลยุทธ์ → การตัดสินใจลงทุน → EA → domain → platform → solution → engineering → ผลธุรกิจ → telemetry → insight → governance → ลงทุนรอบใหม่

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> องค์กรไม่ได้ติดเพราะขาดเทคโนโลยี มีสามเรื่อง… **ปัญหา:** ทุกโครงการเพิ่มแอป API cloud โมเดล AI และ integration ใหม่ ความซับซ้อนโตเร็วกว่ามูลค่า **สาเหตุ:** กลยุทธ์ capability แพลตฟอร์ม วิศวกรรม และข้อมูล พัฒนาแยกกัน ของที่ลงทุนจึงกลายเป็นทรัพย์สินโดดเดี่ยว ไม่ใช่ capability ขององค์กร **ทางแก้:** มอง EA เป็นระบบปฏิบัติการ มีห้าชั้นของสถาปนิกที่ส่งต่อการตัดสินใจลงไปถึงทีมวิศวกรรม มีของกลางครอบทุกชั้น และมีวง feedback ที่เอาข้อมูลจริงกลับมาปรับการลงทุน ยกตัวอย่างฝ่ายต่าง ๆ ที่ทำ AI เอง ถ้ามี AI governance กับ integration fabric กลาง ทุกทีมสร้างเร็วขึ้นโดยไม่เพิ่มความเสี่ยง — EA ของคุณกำลังคุมเทคโนโลยี หรือกำลังช่วยธุรกิจโต?

**ทำพรุ่งนี้ได้เลย:** เขียน KPI 1 ตัวต่อชั้นสถาปนิกในองค์กรคุณ (EA, domain, platform, solution, engineering) — ชั้นไหนเขียนไม่ได้ คือชั้นที่ยังไม่มีเจ้าของจริง

**⚠️ ข้อควรระวัง:** "transversal architect" และการแบ่งห้าชั้นเป็นแบบของผู้เขียน — TOGAF แบ่งเป็น strategic / segment / capability architecture และบทบาท enterprise / segment / solution architect · องค์กรขนาดกลางไม่ต้องมีคนห้าชั้น หนึ่งคนถือได้หลายชั้น

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- EA ควรทำงานแบบไหนในยุคที่ทุกโครงการเพิ่มแอป API cloud และ AI
- สถาปนิกแต่ละระดับมีหน้าที่และ KPI อะไร ต่อกันอย่างไร

**ทำไมตอนนี้:** AI agent และ data product ทำให้จำนวนสิ่งที่ต้องเชื่อมกันเพิ่มขึ้นเร็วมาก ถ้าไม่มีของกลาง (governance, integration, security) แต่ละฝ่ายจะทำเองจนคุมไม่ได้ — ตรงกับปัญหาที่เราเขียนในโพสต์ LinkedIn เรื่อง modernization (แต่ละฝ่ายทำ AI เอง ต่อข้อมูลเอง ไม่มีใครคิดเรื่อง security)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| EA ไม่ใช่ governance function แต่คือ enterprise operating system (เรียบเรียง) | ตรงกับ [[2026-11-11-ea-stop-enforcing-start-influencing]] — EA เป็นปั๊ม ไม่ใช่ด่าน |
| องค์กรไม่ได้ติดเพราะขาดเทคโนโลยี แต่เพราะกลยุทธ์ capability แพลตฟอร์ม วิศวกรรม ข้อมูล และ AI พัฒนาแยกกัน สร้างความซับซ้อนเร็วกว่ามูลค่า (เรียบเรียง) | วัด "ความซับซ้อนต่อมูลค่า" ได้ เช่น จำนวน integration ต่อรายได้ หรือจำนวนแอปต่อ capability |
| EA ไม่ใช่ลำดับชั้นของตำแหน่ง แต่เป็นระบบที่เชื่อมด้วยการตัดสินใจและ feedback ต่อเนื่อง (เรียบเรียง) | ห้าชั้นในภาพคือ "ระดับของการตัดสินใจ" ไม่ใช่สายบังคับบัญชา |
| ความสำเร็จของ EA ไม่ได้วัดด้วยจำนวน framework มาตรฐาน หรือไดอะแกรม (เรียบเรียง) | ใช้ KPI ต่อชั้นในภาพเป็นจุดเริ่ม แล้วผูกกับผลธุรกิจ |
| สถาปนิกในอนาคตถูกยอมรับจากการจัดการสร้างมูลค่าทั้งองค์กร ไม่ใช่การจดบันทึกระบบ (เรียบเรียง) | ตรงกับจุดขายใน [[hub-my-positioning]] |

## หลักการสำคัญ (7 ข้อในภาพ)
1. **Business alignment** — สถาปัตยกรรมตามกลยุทธ์ธุรกิจ
2. **Value driven** — ทุกการตัดสินใจต้องนำไปสู่มูลค่าที่วัดได้
3. **Simplicity** — ลดความซับซ้อน มาตรฐาน ใช้ซ้ำ
4. **Security & trust** — ปลอดภัยโดยการออกแบบ, Zero Trust
5. **Agility** — ทำให้เปลี่ยนได้ เร่งการส่งมอบ
6. **Data & AI first** — ข้อมูลเป็น product, AI เป็น capability
7. **Sustainability** — ต้นทุน ประสิทธิภาพ และผลกระทบสิ่งแวดล้อม

## เฟรมเวิร์ก

### ห้าชั้น + ผลธุรกิจ (จากภาพ)
| ชั้น | บทบาท | ถือ/ทำอะไร | KPI ในภาพ |
|---|---|---|---|
| 1 | Enterprise architect (มุมมองทั้งองค์กร) | business architecture, enterprise capabilities, technology strategy, AI strategy, governance & standards, portfolio & value management | strategy alignment %, portfolio ROI, technology rationalization, business value realization |
| 2 | Domain architects (เจ้าของ domain) | domain capabilities, applications & services, APIs & interfaces, data products, AI use cases & analytics, domain roadmaps | domain complexity, API reuse %, data quality, time-to-market, technical debt |
| 3 | Platform / transversal architects (enable, standardize, secure) | cloud platforms, data platform, integration platform, AI/ML platform, security & identity, DevSecOps & FinOps | platform adoption %, availability (99.99%+), deployment frequency, security posture, cloud cost optimization |
| 4 | Solution architects (แปลงความต้องการเป็นแบบ) | solution blueprints, API design, data design, integration design, AI/ML components, infrastructure & security design | architecture compliance, delivery predictability, solution reusability, design quality, delivery speed |
| 5 | Engineering teams (build, test, deploy, operate) | agile delivery, CI/CD & automation, infrastructure as code, testing & quality, SRE & reliability, operations & support | lead time, change failure rate, mean time to recover, production reliability |
| 6 | Business outcomes (realize, measure, grow) | revenue growth, customer experience, cost optimization, operational excellence, risk & compliance reduction, AI adoption & ROI, innovation & speed | — |

### เทียบกับ TOGAF (อนุมาน)
| ภาพ | TOGAF |
|---|---|
| Enterprise architect | Strategic architecture · Enterprise Architect |
| Domain architect | Segment architecture · Segment Architect |
| Solution architect | Capability architecture / solution level · Solution Architect |
| Platform / transversal architect | ไม่มีบทบาทแยกใน TOGAF — ใกล้กับ platform engineering ในโลกปัจจุบัน |
| Engineering teams | อยู่นอกขอบเขต architecture ของ TOGAF |

### ของกลางที่ครอบทุกชั้น (8)
AI governance (responsible AI, model risk, ethics) · data products (คุณภาพ เจ้าของ lineage) · knowledge graph (context, ความสัมพันธ์, semantic layer) · integration fabric (APIs, events, streaming) · security (Zero Trust, IAM, privacy, compliance) · observability (logs, metrics, traces, AIOps) · FinOps (cost visibility, unit economics) · agentic AI (AI agents, automation, orchestration)

### วงตัดสินใจและ feedback ต่อเนื่อง
telemetry & data (จากแอป แพลตฟอร์ม ผู้ใช้ ธุรกิจ) → insights & analytics (pattern, anomaly, โอกาส) → AI-powered insights (คำแนะนำ การพยากรณ์ simulation) → architecture governance (การตัดสินใจ มาตรฐาน ข้อยกเว้น guardrail) → investment & prioritization (เงิน ลำดับ ปรับพอร์ต) → execution & delivery (ส่งมอบต่อเนื่อง ผลที่วัดได้) → กลับไป telemetry

### ผลงานหลักของ EA (8)
enterprise roadmaps · capability models · target architecture · standards & guardrails · architecture blueprints · technology portfolio · investment portfolio · value realization

## วิเคราะห์ 5 มุม
### Business
- บอร์ด CEO CFO CIO อยู่บนสุดของภาพ — EA เริ่มที่กลยุทธ์และการตัดสินใจลงทุน
- ผลธุรกิจ 7 ข้อคือชั้นสุดท้ายที่ทุกชั้นต้องโยงถึง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทุกการตัดสินใจทางสถาปัตยกรรมบอกได้ว่าช่วยผลธุรกิจข้อไหน

### Process
- architecture governance อยู่ในวง feedback ไม่ใช่ด่านก่อนโครงการ — มีทั้งมาตรฐานและการให้ "ข้อยกเว้น" อย่างมีเหตุผล
- ข้อมูลจริงจาก telemetry ย้อนกลับไปปรับการลงทุน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ARB ตัดสินใจจากข้อมูลการใช้งานจริง ไม่ใช่สไลด์

### People
- ห้าบทบาทที่มีขอบเขตต่างกัน ป้องกันไม่ให้ EA ลงไปออกแบบ solution เอง หรือ engineer ตัดสินเรื่องมาตรฐานทั้งองค์กร
- domain architect ทำให้ฝ่ายธุรกิจมีเจ้าของสถาปัตยกรรมของตัวเอง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ความเร็วของทีมเพิ่มเพราะไม่ต้องรอ EA ทุกเรื่อง

### Technology
- platform/transversal architect ทำของกลาง (cloud, data, integration, AI/ML, security, DevSecOps & FinOps)
- knowledge graph + data products + integration fabric = ฐานที่ AI agent ใช้ได้อย่างปลอดภัย
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: API reuse และ platform adoption เพิ่ม จำนวน integration แบบสายตรงลด

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Domain architect | สถาปนิกที่ดูแล capability แอป API และข้อมูลของ domain หนึ่ง (เช่น การขาย ซัพพลายเชน) ใกล้กับ segment architect ของ TOGAF | หัวหน้าช่างประจำชั้นของตึก รู้ทุกห้องในชั้นนั้น | ฝ่ายธุรกิจมีเจ้าของสถาปัตยกรรม ตัดสินใจได้เร็วโดยไม่ต้องรอส่วนกลาง | domain architect ซัพพลายเชนดูแล WMS, TMS, API สต็อก | แต่ละ domain ทำมาตรฐานของตัวเองจนต่อกันไม่ได้ |
| Platform / transversal architect | สถาปนิกที่ออกแบบของกลางที่ทุก domain ใช้ร่วม (cloud, data, integration, AI/ML, security) | ทีมวางระบบไฟ น้ำ ลิฟต์ของตึกทั้งหลัง | ลดงานซ้ำ ทุกทีมสร้างเร็วขึ้นบนฐานเดียว | integration platform กลางที่ทุก domain ใช้ส่ง event | สร้างแพลตฟอร์มใหญ่ก่อนมีคนใช้ |
| Knowledge graph | การเก็บข้อมูลเป็นสิ่งของ (entity) และความสัมพันธ์ เพื่อให้คนและ AI เข้าใจบริบท | แผนผังเครือญาติที่บอกว่าใครเป็นอะไรกับใคร | ให้ AI ตอบได้ถูกบริบท (ลูกค้า → สัญญา → สินค้า → ซัพพลายเออร์) | ถาม "ลูกค้ารายไหนกระทบถ้าซัพพลายเออร์ A ส่งช้า" | สร้างกราฟใหญ่โดยไม่มีเจ้าของข้อมูลแต่ละส่วน |
| Agentic AI | AI ที่วางแผนและลงมือทำงานหลายขั้นเองผ่านเครื่องมือและ API ภายใต้ขอบเขตที่กำหนด | ผู้ช่วยที่ไม่ได้แค่ตอบ แต่จองตั๋ว ส่งอีเมล และกรอกฟอร์มให้ | ทำงานอัตโนมัติข้ามระบบ | agent ตรวจใบแจ้งหนี้ เทียบ PO แล้วส่งอนุมัติ | ให้สิทธิ์เกินจำเป็น ไม่มี audit trail |

ศัพท์ที่มีแล้ว: [[glossary#Enterprise Architect vs Solution Architect]] · [[glossary#Data product]] · [[glossary#Data mesh]] · [[glossary#Ontology]] · [[glossary#Semantic layer]] · [[glossary#Architecture Review Board (ARB)]] · [[glossary#Platform engineering / IDP]] · [[glossary#Observability]] · [[glossary#Zero Trust]] · [[glossary#SLO / FinOps]] · [[glossary#DORA metrics]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ภาพวาง AI ไว้สองที่ — เป็นสิ่งที่ต้องกำกับ (AI governance, agentic AI) และเป็นเครื่องมือของ EA เอง (AI-powered insights ในวง feedback) (ความเห็น)
| งาน EA | AI ช่วยได้ | คนต้องทำ |
|---|---|---|
| วิเคราะห์ telemetry หา pattern และ anomaly | ✓ | ตีความผลต่อธุรกิจ |
| ตรวจแบบ solution กับ standards & guardrails | ✓ ร่างผลตรวจ | ARB ตัดสินข้อยกเว้น |
| อัปเดต technology portfolio จากข้อมูลจริง | ✓ | ยืนยันกับเจ้าของ |
| จำลองผลการลงทุน | ✓ simulation | ผู้บริหารตัดสิน |
| กำหนดขอบเขตและสิทธิ์ของ AI agent | — | EA + security + เจ้าของ process |

**สัญญาณว่าใช้ผิดทาง:** ให้ AI ตัดสินข้อยกเว้นทางสถาปัตยกรรมเอง · เปิด agentic AI โดยไม่มี integration fabric และ identity กลาง

## มุมวิพากษ์
- **ห้าชั้นเป็นแบบของผู้เขียน:** TOGAF ใช้สามระดับ (strategic / segment / capability) และบทบาท enterprise / segment / solution architect; "transversal architect" ไม่ใช่บทบาทมาตรฐาน — ใช้ได้ แต่ต้องนิยามในองค์กร
- **องค์กรขนาดกลางไม่มีคนห้าชั้น:** หนึ่งคนถือ EA + domain + solution ได้; สำคัญคือแยก "ระดับการตัดสินใจ" ไม่ใช่จำนวนคน (ความเห็น)
- **ภาพยังดูเป็นลำดับชั้น:** แม้โพสต์บอกว่า "ไม่ใช่ลำดับชั้นของตำแหน่ง" ภาพวางเป็นชั้นบนลงล่าง ลูกศรลงทางเดียว — วง feedback อยู่ด้านล่างแยกออกไป
- **KPI บางตัววัดยาก:** strategy alignment %, design quality — ต้องนิยามให้วัดได้ก่อนใช้
- **ไม่มีตัวเลขเป้าในภาพ** (ต่างจากซีรีส์ modernization) ยกเว้น availability 99.99%+ ซึ่งไม่ควรเป็นเป้าของทุกระบบ ([[2026-11-13-target-enterprise-architecture-layers]])
- **ข้อดีที่ควรเก็บ:** KPI ต่อชั้น และ cross-cutting 8 ข้อที่รวม knowledge graph กับ agentic AI ซึ่งเป็นเรื่องใหม่ที่ภาพ EA ส่วนใหญ่ยังไม่มี

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| นิยามระดับการตัดสินใจ 5 ชั้น และใครถือแต่ละชั้น | CIO + Chief Architect | ซ้อนกับตำแหน่งเดิม · ไม่ทำ = EA ลงไปทำทุกเรื่อง | — |
| ตั้ง KPI 1–2 ตัวต่อชั้น | Chief Architect | วัดไม่ได้ | % ชั้นที่มี KPI พร้อม baseline |
| ตั้ง AI governance + integration fabric ก่อนเปิด agentic AI | CAIO + CISO + platform architect | ฝ่ายต่าง ๆ ทำ AI เองก่อน | จำนวน AI use case ที่ลงทะเบียน / ทั้งหมดที่พบ |
| ใช้ telemetry ในการประชุม ARB | Chief Architect | ข้อมูลไม่พร้อม | % การตัดสินใจ ARB ที่มีข้อมูลการใช้งานจริงประกอบ |
| กำหนดกระบวนการขอข้อยกเว้นที่เร็ว | ARB | ข้อยกเว้นกลายเป็นปกติ | เวลาเฉลี่ยในการตัดสินข้อยกเว้น |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** สยามฟู้ดส์ ([[2026-11-13-strategy-to-capability-map]]) มี EA 1 คน + พาร์ตเนอร์ — ใช้ห้าชั้นเป็น "ระดับการตัดสินใจ": EA ถือ roadmap และ portfolio · domain lead ของการขายและซัพพลายเชน (คนจากฝ่ายธุรกิจ + IT) · platform: พาร์ตเนอร์ cloud ดูแล integration hub และ identity กลาง · solution: ทีมโครงการ · engineering: ทีมพัฒนาเล็ก; ก่อนให้ฝ่ายการตลาดเปิด AI agent ต้องผ่าน identity กลางและลงทะเบียน use case (ตัวอย่างสมมติ)

**คำถามสำหรับที่ประชุม**
1. EA ของเราวัดผลด้วยอะไร — จำนวนเอกสาร หรือผลธุรกิจ
2. ใครเป็นเจ้าของสถาปัตยกรรมของแต่ละ domain
3. มีของกลางตัวไหนที่ทุกทีมสร้างซ้ำกันเอง
4. AI ที่ฝ่ายต่าง ๆ ใช้อยู่ตอนนี้ มีใครรู้ครบไหมว่ามีกี่ตัวและแตะข้อมูลอะไร

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: EA เหมือนระบบปฏิบัติการในมือถือ ไม่มีใครเห็น แต่ทำให้ทุกแอปทำงานร่วมกันได้
- ทีม: ทุกชั้นมี KPI ของตัวเอง และทุกการตัดสินใจต้องโยงถึงผลธุรกิจ
- ผู้บริหาร: EA ควรถูกวัดด้วย time-to-market ต้นทุนเทคโนโลยี การใช้ซ้ำ ความเสี่ยงที่ลด และ AI ที่ใช้ได้จริง

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): domain architect ต่างจาก solution architect ยังไง → ตอบ: domain ดูทั้งพอร์ตของ domain ระยะยาว solution ออกแบบโครงการเดียวให้เข้ากับ domain และของกลาง
- ถาม (ท้าทาย): เราไม่มีคนห้าชั้น → ตอบ: ไม่จำเป็น แยก "ระดับการตัดสินใจ" ให้ชัด หนึ่งคนถือหลายระดับได้
- ถาม (ท้าทาย): ถ้า EA ไม่ใช่ governance แล้วใครดูมาตรฐาน → ตอบ: ยังมี governance แต่อยู่ในวง feedback ใช้ข้อมูลจริง และมีทางขอข้อยกเว้นที่เร็ว
- ถาม (เริ่มยังไง): → ตอบ: ตั้ง KPI 1 ตัวต่อชั้น แล้วเริ่มใช้ข้อมูลการใช้งานจริงในการประชุม ARB

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: ห้าชั้นของสถาปนิกในภาพคืออะไร → ตอบ: enterprise → domain → platform/transversal → solution → engineering (แล้วถึงผลธุรกิจ)
2. ถาม: TOGAF แบ่งระดับ architecture landscape อย่างไร → ตอบ: strategic · segment · capability architecture
3. ถาม: ของกลาง 8 อย่างที่ครอบทุกชั้น → ตอบ: AI governance · data products · knowledge graph · integration fabric · security · observability · FinOps · agentic AI
4. ถาม: วงตัดสินใจต่อเนื่องมีขั้นอะไร → ตอบ: telemetry → insight → AI insight → governance → investment → delivery แล้ววนกลับ
5. ถาม: EA ควรถูกวัดด้วยอะไร → ตอบ: ผลธุรกิจ (time-to-market, ต้นทุน, การใช้ซ้ำ, ความเสี่ยง, AI adoption) ไม่ใช่จำนวน framework หรือไดอะแกรม

## เชื่อมโยง
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — EA เป็นปั๊มไม่ใช่ด่าน = governance ในวง feedback ภาพนี้
- [[2026-11-11-ea-15-second-pitch-boardroom]] — ชั้นบนสุดของภาพคือบอร์ด ต้องพูดภาษาผลธุรกิจ
- [[2026-11-12-architecture-lifecycle-management]] — ARB, ADR และวงจรของ standards & guardrails
- [[2026-11-13-target-enterprise-architecture-layers]] — target คือ "สิ่งที่ออกแบบ" ภาพนี้คือ "ใครออกแบบและตัดสินใจระดับไหน"
- [[2026-11-13-app-modernization-executive-operating-model]] — operating model ของ modernization; ภาพนี้คือ operating model ของ EA เอง
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — AI governance ในของกลาง ต้องมี RACI
- [[2026-11-12-context-ontology-semantic-layer]] — knowledge graph + semantic layer = context ที่ AI ใช้ได้
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — ฐานกลางร่วมและ coherence ทั้งองค์กร
- **[[2026-11-16-newsroom-multi-agent-architecture]]:** รายละเอียดของ agentic AI ในของกลาง: guardrail, critic, governor
- [[2026-11-16-transition-to-ea-executive-operating-tools]] — วงตัดสินใจของ EA ลงรายละเอียดเป็น 10 เครื่องมือหน้าเดียว
- [[2026-11-17-ea-operating-model-transformation]] — EA เป็นระบบปฏิบัติการขององค์กร ภาพนี้แตกเป็นส่วนที่ EA ออกแบบกับส่วนที่ operating model กำหนด
- [[2026-11-23-ea-function-influences-ceo-cio-cfo]] — EA เป็นระบบปฏิบัติการขององค์กร
- [[2026-12-08-three-levels-of-change]] — มุม EA ที่ใช้วางว่าการเปลี่ยนแต่ละระดับแตะชั้นไหนขององค์กร
- [[2026-12-14-growth-without-architecture]] — EA เป็นระบบปฏิบัติการขององค์กร

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน พื้นขาว แถบน้ำเงินเข้ม ห้าชั้นสีน้ำเงิน เขียว ฟ้า ม่วง ส้ม ไม่มีชื่อผู้เขียน (ความละเอียดต่ำ ตัวเล็กบางส่วนอ่านไม่ชัด)

**หัวเรื่อง:** ENTERPRISE ARCHITECTURE: THE ENTERPRISE OPERATING SYSTEM
**หัวรอง:** Connecting Strategy, Capabilities, Platforms, Engineering, AI and Governance to Deliver Measurable Business Value

#### แถบบน
Board · CEO · CFO · CIO → Enterprise Strategy (vision · priorities · risk appetite) → Investment Decisions (portfolio · funding · value)

#### Architecture principles
Business Alignment (architecture follows business strategy) · Value Driven (every design decision drives measurable value) · Simplicity (eliminate complexity, standardize, reuse) · Security & Trust (secure by design, Zero Trust) · Agility (enable change, accelerate delivery) · Data & AI First (treat data as a product, AI as a capability) · Sustainability (optimize cost, performance and environmental impact)

#### ห้าชั้น + ผลธุรกิจ
1. **Enterprise Architect** — enterprise-wide perspective · owns & orchestrates: Business Architecture, Enterprise Capabilities, Technology Strategy, AI Strategy, Governance & Standards, Portfolio & Value Management · KPIs: Strategy Alignment %, Portfolio ROI, Technology Rationalization, Business Value Realization
2. **Domain Architects** — domain ownership · design & govern domain capabilities: Domain Capabilities, Applications & Services, APIs & Interfaces, Data Products, AI Use Cases & Analytics, Domain Roadmaps · KPIs: Domain Complexity, API Reuse %, Data Quality, Time-to-Market, Technical Debt
3. **Platform / Transversal Architects** — enable, standardize, secure · build & operate shared platforms: Cloud Platforms, Data Platform, Integration Platform, AI/ML Platform, Security & Identity, DevSecOps & FinOps · KPIs: Platform Adoption %, Availability (99.99%+), Deployment Frequency, Security Posture, Cloud Cost Optimization
4. **Solution Architects** — translate needs into solution blueprints · translate & design solutions: Solution Blueprints, API Design, Data Design, Integration Design, AI/ML Components, Infrastructure & Security Design · KPIs: Architecture Compliance, Delivery Predictability, Solution Reusability, Design Quality, Delivery Speed
5. **Engineering Teams** — build, test, deploy, operate · build & deliver with quality: Agile Delivery, CI/CD & Automation, Infrastructure as Code, Testing & Quality, SRE & Reliability, Operations & Support · KPIs: Lead Time, Change Failure Rate, Mean Time to Recover, Production Reliability
6. **Business Outcomes** — realize, measure, grow: Revenue Growth · Customer Experience · Cost Optimization · Operational Excellence · Risk & Compliance Reduction · AI Adoption & ROI · Innovation & Speed

#### Key deliverables
Enterprise Roadmaps · Capability Models · Target Architecture · Standards & Guardrails · Architecture Blueprints · Technology Portfolio · Investment Portfolio · Value Realization

#### Business outcomes & executive metrics (ขวา)
Revenue Growth (new revenue streams, market expansion, customer lifetime value) · Cost Optimization (lower TCO, cloud optimization, automation and productivity) · Time-to-Market (faster delivery, continuous innovation, first-mover advantage) · Platform Reuse (higher reuse, standardization, engineering efficiency) · AI ROI & Adoption (AI use case scaling, model governance, measurable ROI) · Risk Reduction (stronger security, compliance, resilience and business continuity) · Customer Experience (personalized, seamless, reliable, data-driven experiences)

#### Cross-cutting capabilities (applied across all layers)
AI Governance (responsible AI, model risk, ethics) · Data Products (data quality, ownership, lineage) · Knowledge Graph (context, relationships, semantic layer) · Integration Fabric (APIs, events, streaming) · Security (Zero Trust, IAM, privacy, compliance) · Observability (logs, metrics, traces, AIOps) · FinOps (cost visibility, unit economics) · Agentic AI (AI agents, automation, orchestration)

#### Continuous decision & feedback loop
Telemetry & Data (from apps, platforms, users, and business) → Insights & Analytics (patterns, anomalies, and opportunities) → AI-powered Insights (recommendations, predictions, simulations) → Architecture Governance (decisions, standards, exceptions, guardrails) → Investment & Prioritization (funding, sequencing, portfolio adjustments) → Execution & Delivery (continuous delivery, measurable results) → กลับไปจุดเริ่ม

#### Value multipliers
Aligned Strategy & Execution · Intelligent Automation · Reusable Platforms · Data & AI as Strategic Assets · Resilient & Adaptive Enterprise

#### แถบล่าง
"Enterprise Architecture is not a hierarchy of roles. It is the operating system that connects business strategy, domain capabilities, engineering execution, AI governance, and measurable business outcomes through continuous decision-making and feedback."

**การจัดกลุ่มในภาพ**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| บน | บอร์ด → กลยุทธ์ → การลงทุน | จุดเริ่มของการตัดสินใจ |
| ซ้าย | principles + deliverables | หลักและผลงาน |
| กลาง | ห้าชั้น + ผลธุรกิจ (มี KPI ทุกชั้น) | ใครตัดสินใจระดับไหน |
| ขวา | business outcomes & executive metrics | สิ่งที่วัด |
| ล่าง | cross-cutting 8 + feedback loop + value multipliers | ของกลางและวงปรับปรุง |

### โครงสร้างภาพ
- **ประเภทโครง:** ชั้นซ้อนบนลงล่าง (แต่ละชั้นมีลูกศรไปขวาสู่ผลลัพธ์) + แถบ cross-cutting + วง feedback แนวนอน
- **ความสัมพันธ์:** กลยุทธ์ไหลลง → แต่ละชั้นสร้างผลลัพธ์ → telemetry ไหลกลับไปปรับการลงทุน
- **ลำดับการอ่าน:** หัวเรื่อง → แถบบอร์ด → ชั้น 1–6 → ผลลัพธ์ขวา → cross-cutting → loop → คำคม
- **ข้อความสำคัญ:** คำคมล่าง "not a hierarchy of roles… the operating system"

**สิ่งที่ภาพเพิ่มจากข้อความ:** KPI ต่อชั้น, รายการงานแต่ละชั้น, cross-cutting 8 ข้อ, วง feedback 6 ขั้น และ value multipliers

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| TOGAF แบ่ง architecture landscape เป็น strategic / segment / capability architecture | ✅ ปฐมภูมิ | [TOGAF 9 — ch. 20 Architecture Landscape](https://pubs.opengroup.org/architecture/togaf91-doc/arch/chap20.html) · [ch. 19](https://pubs.opengroup.org/architecture/togaf9-doc/arch/chap19.html) |
| TOGAF skills framework มีบทบาท Enterprise / Segment / Solution Architect | ✅ ผ่านแหล่งรอง | [Graham Berrisford](https://www.grahamberrisford.com/00EAframeworks/01Fundamentals/How%20does%20TOGAF%20differ%20from%20EA.htm) · [Good e-Learning — segment architect](https://goodelearning.com/the-missing-role-of-the-segment-architect/) |
| "Platform / transversal architect" เป็นบทบาทมาตรฐาน | ⚠️ ไม่พบใน TOGAF — เป็นการตั้งชื่อของผู้เขียน/บางองค์กร | — |
| Availability 99.99%+ | ✅ คำนวณ: หยุดได้ ≈ 53 นาที/ปี (ดู [[2026-11-13-target-enterprise-architecture-layers]]) | ตรวจเลขเอง |
| Lead time, change failure rate, MTTR เป็น DORA metrics | ✅ (ชุดเก่า; ปัจจุบัน 5 ตัว) | [dora.dev](https://dora.dev/guides/dora-metrics/history/) |

### แหล่งอ้างอิง
- Infographic + โพสต์ LinkedIn ที่ผู้ใช้ส่ง (ไม่ทราบผู้เขียน)
- The Open Group — TOGAF 9 chapters 19–20
- Graham Berrisford; Good e-Learning — บทบาทสถาปนิกใน TOGAF
