---
title: Target Enterprise Architecture — สถาปัตยกรรมองค์กรเป้าหมายที่พร้อม AI ใน 7 ชั้น
source: Target Enterprise Architecture — AI-Ready · Cloud-Native · Secure · Composable · Resilient · Scalable (infographic #4 + LinkedIn post) — ผู้เขียนไม่ระบุในภาพ (ซีรีส์เดียวกับ modernization blueprint) — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-13
type: infographic
tags: [#enterprise-architecture, #target-architecture, #AI-ready, #cloud-native, #security]
related: [[2026-11-13-enterprise-app-modernization-blueprint]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-13-cio-10-questions-before-transformation]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]], [[2026-11-13-application-portfolio-assessment-7r]], [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-13-app-modernization-executive-operating-model]], [[2026-11-13-ea-enterprise-operating-system]], [[2026-11-16-evolution-of-enterprise-architecture]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-ea-investments-to-ebitda]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-ea-operating-model-transformation]], [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-11-19-value-stream-in-enterprise-architecture]], [[2026-11-23-ea-transition-domain-to-enterprise-leadership]], [[2026-11-23-board-questions-architecture-spectrum]], [[2026-12-02-ea-reference-model-smart-manufacturing]], [[2026-12-08-architecting-artefact-to-capability]]
---

# Target Enterprise Architecture — สถาปัตยกรรมองค์กรเป้าหมายที่พร้อม AI ใน 7 ชั้น

**Infographic:** [target-enterprise-architecture-infographic.html](../assets/target-enterprise-architecture-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Infographic v2 (ตัดจาก reference):** [target-enterprise-architecture-v2-infographic.html](../assets/target-enterprise-architecture-v2-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** target architecture คือภาพเดียวที่โยงช่องทางลูกค้า → capability → value stream → แอปและ API → ข้อมูลและ AI → platform → ความปลอดภัยและกำกับดูแล ให้ทุกชั้นเปลี่ยนได้โดยไม่รื้อชั้นอื่น

**ภาพเปรียบ:** เหมือนผังเมืองของกรุงเทพฯ ที่วางถนน รถไฟฟ้า ท่อประปา และสายไฟใต้ดินไว้ล่วงหน้า ตึกแต่ละหลัง (แอป) สร้างใหม่หรือรื้อได้เอง โดยต่อเข้าโครงข่ายกลางแบบมาตรฐานเดียวกัน ถ้าไม่มีผังเมือง ทุกตึกต้องขุดท่อและเดินสายเอง (อนุมาน)

**จำ 3 ข้อ**
1. **บนลงล่าง: ธุรกิจนำ เทคโนโลยีตาม** — ช่องทาง → capability → value stream → แอป → ข้อมูลและ AI → platform → foundation
2. **ต่อกันด้วยสัญญา ไม่ใช่สายตรง** — API-first + event-driven ทำให้ชั้นและแอปเปลี่ยนได้ทีละส่วน (composable)
3. **ของที่ครอบทุกชั้น** — หลักการ, quality attributes (availability, security), FinOps, governance และ KPI วัดผล

**คำช่วยจำ:** "ธุรกิจนำ · ต่อด้วยสัญญา · ครอบทุกชั้น"

**ภาพรวมเป็นขั้นตอน:** Experience → Business capability → Value stream → Application (+ integration) → Data & AI → Platform & infrastructure → Foundation (identity, security, governance, risk, FinOps) · ครอบด้วยหลักการ + quality attributes + KPI

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กร modernize แอป ย้ายขึ้น cloud และลงทุน AI แล้ว แต่ยังติด มีสามเรื่อง… **ปัญหา:** แต่ละส่วนพัฒนาแยกกัน แอป ข้อมูล integration และความปลอดภัยไม่ไปทางเดียวกัน **สาเหตุ:** ไม่มีภาพเป้าหมายร่วม แต่ละโครงการต่อสายตรงหากันจนเปลี่ยนชิ้นเดียวกระทบทั้งระบบ **ทางแก้:** วาง target architecture เป็นชั้น ให้ธุรกิจนำ ใช้ API และ event เป็นสัญญาระหว่างชั้น และให้ความปลอดภัย FinOps และ governance ครอบทุกชั้น ยกตัวอย่าง ถ้าการคำนวณราคาเป็น API กลาง ช่องทางหน้าร้าน แอป และ AI agent ใช้สูตรเดียวกันได้ เปลี่ยนสูตรที่เดียว — แต่ภาพเป้าหมายอย่างเดียวไม่พอ ต้องรู้ว่าวันนี้อยู่ไหน และจะไปทีละขั้นยังไง องค์กรคุณมีแผนช่วงเปลี่ยนผ่านหรือยัง?

**ทำพรุ่งนี้ได้เลย:** หยิบ process หลักหนึ่งตัว (เช่น Order to Fulfill) แล้ววาดว่าผ่านกี่ระบบ เชื่อมกันแบบสายตรงหรือผ่าน API/event และข้อมูลหลักอยู่ที่ไหน

**⚠️ ข้อควรระวัง:** ภาพนี้เป็น **reference architecture ทั่วไป** ไม่ใช่ target ขององค์กรใด ต้องตัดให้เหลือเฉพาะส่วนที่กลยุทธ์ต้องใช้ · ตัวเลขผลลัพธ์ (ลดต้นทุน 20–40%, deploy เร็วขึ้น 5–10x, ROI 3–5x) **ไม่มีแหล่ง** · 99.99% = หยุดได้ราว 53 นาทีต่อปี ไม่ควรเป็นเป้าของทุกระบบ

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- สถาปัตยกรรมเป้าหมายขององค์กรที่พร้อม AI มีกี่ชั้น แต่ละชั้นมีอะไร และต่อกันยังไง
- ทำไม modernize ทีละแอปแล้วยังไม่ได้ผล

**ทำไมตอนนี้:** AI agent ต้องเรียกใช้ API ข้อมูล และ workflow ข้ามระบบ ถ้าระบบต่อกันแบบสายตรงและข้อมูลไม่มีความหมายร่วม agent ทำงานข้ามระบบไม่ได้ (ความเห็น) · เป็นโดเมน 3 ของ blueprint ([[2026-11-13-enterprise-app-modernization-blueprint]])

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| EA ไม่ใช่การจดบันทึกเทคโนโลยีอีกต่อไป แต่คือการออกแบบองค์กรที่พร้อม AI (เรียบเรียง) | ผลงานของ EA คือการตัดสินใจที่ทำให้ชั้นต่าง ๆ เปลี่ยนได้อิสระ ไม่ใช่ไดอะแกรมที่ครบ |
| ปัญหาคือแอป ข้อมูล integration ความปลอดภัย และ capability พัฒนาแยกกัน (เรียบเรียง) | ต้องมีภาพเป้าหมายร่วมและสัญญาระหว่างชั้น (API, event, data contract) |
| ย้ายขึ้น cloud อย่างเดียวไม่พอ ต้อง composable, API-first, event-driven, cloud-native, secure-by-design, AI-enabled | หกคุณสมบัตินี้ใช้เป็นเกณฑ์ตรวจโครงการใน ARB ได้ |
| Target architecture ไม่ใช่ปลายทาง แต่เป็นพิมพ์เขียวที่ให้องค์กรพัฒนาต่อเนื่อง (เรียบเรียง) | ต้องมีวงจรทบทวน และแผนช่วงเปลี่ยนผ่าน (transition) ซึ่งภาพไม่ได้แสดง |
| เป้าหมายไม่ใช่ IT landscape ที่ดีขึ้น แต่องค์กรที่ทุกการลงทุนเร่งนวัตกรรม (เรียบเรียง) | ผูกแต่ละชั้นกับ KPI ธุรกิจและ FinOps ([[2026-11-13-finops-financial-value-realization]]) |

## หลักการสำคัญ
1. **ธุรกิจนำ** — capability และ value stream อยู่เหนือแอป ทุกแอปต้องบอกได้ว่ารองรับ capability ไหน
2. **ต่อด้วยสัญญา** — API-first และ event-driven แทนการต่อตรงฐานข้อมูล ลดผลกระทบเมื่อเปลี่ยน
3. **ประกอบได้ (composable)** — แยกเป็นชิ้นตาม capability ซื้อหรือสร้างแต่ละชิ้นได้
4. **ข้อมูลเชื่อถือได้ก่อน AI** — data governance, lineage, glossary อยู่ในชั้นเดียวกับ AI platform
5. **ปลอดภัยโดยการออกแบบ** — Zero Trust, identity, policy เป็น foundation ไม่ใช่สิ่งเติมทีหลัง
6. **วัดได้** — availability, deployment frequency, change failure rate, MTTR, business KPI impact

## เฟรมเวิร์ก

### 7 ชั้น + สิ่งที่ครอบทุกชั้น (จากภาพ)
| ชั้น | คำกำกับในภาพ | มีอะไร (ย่อ) |
|---|---|---|
| Experience | omnichannel, personalized | web/portal, mobile, partner portal, API/developers, contact center, email, social, IoT, wearables, kiosk/POS · personas: ลูกค้า คู่ค้า พนักงาน ผู้ขาย ประชาชน |
| Business capability | composable, modular | 12 capability (ลูกค้า, สินค้าบริการ, การตลาด, ขายและคำสั่งซื้อ, fulfillment, การเงิน, จัดซื้อ, สินทรัพย์และสต็อก, บริการ, คนและ HR, ความเสี่ยง, analytics) + cross-cutting: workflow, document, master data, notification, audit, configuration, policy |
| Value stream | end-to-end, outcome driven | Lead to Cash · Source to Pay · Order to Fulfill · Request to Service · Hire to Retire · Record to Report · Idea to Market |
| Application | cloud-native, API-first | experience apps, domain apps (CRM, ERP, SCM, HCM), digital platforms, AI apps · application services (API gateway, service mesh, identity, tenant) · integration (event streaming, integration hub, workflow, process orchestration, message queue, iPaaS) · แถบ API-first & event-driven |
| Data & AI | intelligent, trusted | data architecture (operational, master, reference, metadata) · data platforms (lake, warehouse, mart, OLAP, real-time) · AI/ML (feature store, MLOps/LLMOps, AI governance, model serving) · governance & quality · insights |
| Platform & infrastructure | elastic, resilient, automated | public/private/hybrid/sovereign cloud · Kubernetes, serverless · CI/CD, GitOps, IaC · observability · IT operations (service desk, incident, change, CMDB) |
| Foundation | secure, compliant, governed | identity (IAM, SSO/MFA, RBAC/ABAC, PAM) · security (Zero Trust, WAF, endpoint, vulnerability, threat detection) · governance · risk & compliance · FinOps |
| **ครอบทุกชั้น** | cross-cutting | architecture principles · quality attributes · sustainability · stakeholder enablement · measurement & KPIs |

### หกคุณสมบัติที่ต้องมี (จากโพสต์)
composable · API-first · event-driven · cloud-native · secure-by-design · AI-enabled

### Value stream 7 เส้น (ชื่อที่ใช้กันทั่วไป)
| Value stream | ขั้นในภาพ |
|---|---|
| Lead to Cash | acquire → sell → bill → collect |
| Source to Pay | source → procure → pay |
| Order to Fulfill | order → fulfill → deliver |
| Request to Service | request → resolve → improve |
| Hire to Retire | recruit → onboard → retire |
| Record to Report | record → close → report |
| Idea to Market | ideate → build → launch |

### สิ่งที่ภาพไม่มี แต่ต้องมีจริง (ความเห็น)
current state → gap → transition architectures (ช่วงเปลี่ยนผ่าน) → roadmap → การกำกับผ่าน ARB/ADR ([[2026-11-12-architecture-lifecycle-management]])

## วิเคราะห์ 5 มุม
### Business
- ทุกการลงทุนชี้กลับไปที่ capability และ value stream ได้ ([[2026-11-13-strategy-to-capability-map]])
- capability กลาง (ราคา ลูกค้า สต็อก) ใช้ซ้ำได้ทุกช่องทาง ลดงานซ้ำ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เปิดช่องทางใหม่โดยไม่สร้าง logic ใหม่

### Process
- value stream เป็นเส้นวัดผลข้ามฝ่าย (เช่น lead-to-cash ใช้กี่วัน)
- ARB ใช้หกคุณสมบัติเป็นเกณฑ์ตรวจโครงการ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: โครงการใหม่ไม่ต่อสายตรงเพิ่ม

### People
- ต้องมีเจ้าของ capability และเจ้าของ platform (platform team)
- developer enablement: self-service platform, reusable components, centers of excellence
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทีมใหม่เริ่มงานเร็วขึ้นโดยใช้ของกลาง

### Technology
- API gateway + event streaming + iPaaS เป็นแกนเชื่อม
- data governance และ AI governance อยู่ชั้นเดียวกัน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: AI agent เรียกใช้ capability ผ่าน API ที่มีสิทธิ์และ audit

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Target architecture | ภาพสถาปัตยกรรมที่องค์กรต้องการไปถึง ใช้คู่กับ current state, gap และ transition architecture | ผังบ้านหลังรีโนเวต ต้องใช้คู่กับผังบ้านปัจจุบันและแผนว่าทำห้องไหนก่อน | ทำให้ทุกโครงการเดินไปทางเดียวกัน | ภาพ 7 ชั้นที่ตัดตามกลยุทธ์ขององค์กร | ลอก reference architecture ทั้งภาพมาเป็น target |
| Composable enterprise / PBC | องค์กรที่ประกอบระบบจากชิ้นตาม business capability (Packaged Business Capability) ซื้อหรือสร้าง เปลี่ยนแยกกันได้ | เฟอร์นิเจอร์แบบ modular เปลี่ยนตู้ทีละใบได้ ไม่ต้องรื้อทั้งห้อง | ปรับตัวเร็วเมื่อธุรกิจเปลี่ยน | ระบบโปรโมชันแยกจาก ERP ต่อด้วย API | แยกชิ้นละเอียดเกิน จนต้นทุน integration สูงกว่าประโยชน์ |
| Zero Trust | หลักความปลอดภัยที่ไม่เชื่อใจโดยปริยายตามตำแหน่งเครือข่าย ตรวจตัวตน สิทธิ์ และสถานะทุกครั้งที่เข้าถึง (NIST SP 800-207) | ตึกที่ต้องแตะบัตรทุกชั้นทุกห้อง ไม่ใช่แค่ประตูหน้า | ลดความเสียหายเมื่อมีคนหลุดเข้ามา | พนักงานในออฟฟิศก็ต้อง MFA เข้าระบบการเงิน | คิดว่าซื้อผลิตภัณฑ์ชื่อ Zero Trust แล้วจบ — NIST บอกว่าเป็นชุดหลักการ |
| API-first & event-driven | API-first = ออกแบบสัญญา API ก่อนสร้างระบบ; event-driven = ระบบประกาศเหตุการณ์ (เช่น "สั่งซื้อแล้ว") ให้ระบบอื่นรับไปทำต่อ | API = เมนูที่สั่งได้; event = ประกาศเสียงตามสายในตลาด ใครเกี่ยวก็ไปทำ | เพิ่มช่องทางหรือระบบใหม่โดยไม่แก้ระบบเดิม | "OrderPlaced" event ให้คลัง บัญชี และ loyalty รับพร้อมกัน | event ไม่มีเจ้าของและไม่มี schema จนกลายเป็นความยุ่งแบบใหม่ |

ศัพท์ที่มีแล้ว: [[glossary#Business capability]] · [[glossary#Value stream]] · [[glossary#API Gateway]] · [[glossary#Event bus / Message broker]] · [[glossary#Observability]] · [[glossary#Platform engineering / IDP]] · [[glossary#NFR (Non-functional requirement)]] (= quality attributes ในภาพ) · [[glossary#Master data (ข้อมูลหลัก)]] · [[glossary#DORA metrics]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** สถาปัตยกรรมนี้ออกแบบ "เพื่อ" AI มากกว่า "ด้วย" AI; AI ช่วยงาน EA ได้บางส่วน (ความเห็น)
| งาน | AI ช่วยได้ | คนต้องทำ |
|---|---|---|
| ทำ inventory แอปและ API จากเอกสารและโค้ด | ✓ | ยืนยันเจ้าของ |
| ร่าง current state และ gap เทียบกับ reference | ✓ | ตัดสินว่าอะไรสำคัญ |
| ตรวจโครงการกับหกคุณสมบัติ | ✓ ร่าง checklist | ARB ตัดสิน |
| ให้ AI agent ทำงานข้ามระบบ | — ต้องมี API, สิทธิ์, audit ก่อน | ออกแบบรั้วและเจ้าของ |

**สัญญาณว่าใช้ผิดทาง:** ให้ AI วาด target architecture ทั้งองค์กรแล้วนำไปใช้โดยไม่ตัดตามกลยุทธ์

## มุมวิพากษ์
- **Reference ไม่ใช่ target:** ภาพใส่ทุกอย่างที่องค์กรใหญ่อาจมี (sovereign cloud, wearables, service mesh) องค์กร 5 พันล้านในไทยไม่ต้องมีทั้งหมด ([[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]]: ระบบหลัก 2–3 ตัวก็พอเริ่ม)
- **ไม่มีเส้นทาง:** ไม่มี current state, gap, transition หรือลำดับ — เป็นภาพปลายทางล้วน
- **ตัวเลขไม่มีแหล่ง:** ลดต้นทุน 20–40%, TTM เร็วขึ้น 30–50%, ลดแอปซ้ำซ้อน 25–40%, ส่งมอบ AI เร็วขึ้น 50–70%, deploy 5–10x, productivity 40–60%, ROI 3–5x
- **99.99% ทุกระบบแพงเกินจำเป็น:** 99.99% = หยุดได้ราว 52.6 นาทีต่อปี เทียบ 99.9% ≈ 8.8 ชั่วโมง ควรตั้งตามความสำคัญของระบบ (ความเห็น)
- **ตำแหน่ง value stream:** ภาพวาง value stream ใต้ capability เป็นชั้น แต่ในทางปฏิบัติสองอย่างนี้โยงกันเป็นตาราง (value stream แต่ละขั้นใช้หลาย capability)
- **ข้อดีที่ควรเก็บ:** เป็น checklist ที่ดีว่าไม่ลืมชั้นไหน โดยเฉพาะ cross-cutting (master data, audit, policy) และการวาง FinOps ไว้ใน foundation

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตัด reference ให้เหลือ target ตามกลยุทธ์ | Chief Architect + CIO | ใส่ทุกอย่างเพราะกลัวขาด · ไม่ทำ = ทุกทีมวาดภาพของตัวเอง | จำนวน capability ที่ target ระบุเจ้าของ |
| ตั้งมาตรฐาน API-first + event สำหรับโครงการใหม่ | Integration lead + ARB | ทีมหลีกเลี่ยงเพราะช้า · ไม่ทำ = สายตรงเพิ่มทุกโครงการ | % integration ใหม่ที่ผ่าน API/event |
| กำหนด quality attributes ตามระดับระบบ (tiering) | CTO | ตั้ง 99.99% ทุกระบบ = แพงเกิน | availability จริงต่อ tier |
| วาง transition architecture 2–3 ช่วง | EA | ภาพปลายทางไม่มีทางไป | milestone ต่อช่วง |
| ใส่ Zero Trust + identity กลางก่อนเปิดให้ AI agent ใช้ระบบ | CISO | agent มีสิทธิ์เกิน | % ระบบที่ใช้ SSO/MFA + RBAC |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** สยามฟู้ดส์ ([[2026-11-13-strategy-to-capability-map]]) ตัด target เหลือ: Experience (B2B portal, marketplace, แอปพนักงานขาย) · capability ที่เลือก (พยากรณ์, ราคา, ข้อมูลหลัก) · value stream Order to Fulfill + Record to Report · ERP clean core + integration hub + event "OrderPlaced" · data platform + semantic layer · cloud สาธารณะรายเดียว · identity กลาง + FinOps showback; ข้าม service mesh, sovereign cloud และ wearables

**คำถามสำหรับที่ประชุม**
1. ภาพ target ของเรามีส่วนไหนที่กลยุทธ์ไม่ได้ต้องการ
2. วันนี้ระบบต่อกันแบบสายตรงกี่เส้น
3. ระบบไหนต้อง 99.99% จริง และระบบไหน 99.5% ก็พอ
4. ช่วงเปลี่ยนผ่านแรกคืออะไร และจบเมื่อไร

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: เหมือนวางผังเมืองก่อนสร้างตึก ทุกตึกต่อท่อกลางได้ ไม่ต้องขุดเอง
- ทีม: โครงการใหม่ต้องบอกได้ว่าอยู่ชั้นไหน ต่อด้วย API/event และใช้ของกลางอะไร
- ผู้บริหาร: target architecture คือแผนที่ ส่วนเงินลงทุนต้องจัดตามช่วงเปลี่ยนผ่านและ capability ที่เลือก

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): capability กับ value stream ต่างกันยังไง → ตอบ: capability คือ "ทำอะไรได้" value stream คือ "เส้นทางสร้างคุณค่าตั้งแต่ต้นจนจบ" ที่ผ่านหลาย capability เช่น Order to Fulfill ใช้ทั้งขาย สต็อก และขนส่ง
- ถาม (ท้าทาย): ต้องมีทุกชั้นในภาพไหม → ตอบ: ไม่ ภาพเป็น reference ให้ตรวจว่าไม่ลืม ต้องตัดตามกลยุทธ์และขนาดองค์กร
- ถาม (ท้าทาย): event-driven จะทำให้ระบบซับซ้อนขึ้นไหม → ตอบ: ได้ ถ้า event ไม่มีเจ้าของ schema และการจัดการ error ต้องใช้หลัก design for failure (idempotency, DLQ) ([[2026-11-11-integration-architecture-design-for-failure]])
- ถาม (เริ่มยังไง): ไม่มีทีม EA → ตอบ: เริ่มจาก value stream เดียว วาด current state ว่าผ่านระบบไหนบ้าง แล้วกำหนด target ของเส้นนั้นก่อน

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: 7 ชั้นของ target architecture ในภาพเรียงจากบนลงล่างอะไรบ้าง → ตอบ: Experience → Business capability → Value stream → Application → Data & AI → Platform & infrastructure → Foundation
2. ถาม: หกคุณสมบัติที่โพสต์บอกว่าต้องมี → ตอบ: composable, API-first, event-driven, cloud-native, secure-by-design, AI-enabled
3. ถาม: 99.99% availability หยุดได้กี่นาทีต่อปี → ตอบ: ราว 53 นาที (99.9% ≈ 8.8 ชั่วโมง)
4. ถาม: สิ่งที่ภาพไม่มีแต่ต้องมีจริงคืออะไร → ตอบ: current state, gap, transition architecture และ roadmap
5. ถาม: Zero Trust ตาม NIST คืออะไร → ตอบ: ชุดหลักการที่ไม่เชื่อใจตามตำแหน่งเครือข่าย ตรวจตัวตนและสิทธิ์ทุกครั้งที่เข้าถึง ไม่ใช่ผลิตภัณฑ์

## เชื่อมโยง
- [[2026-11-13-enterprise-app-modernization-blueprint]] — ภาพนี้ขยายโดเมน 3 (target enterprise architecture) ของ blueprint ผู้เขียนเดียวกัน
- [[2026-11-13-strategy-to-capability-map]] — ชั้น business capability และ value stream ในภาพ คือผลของ 8 ขั้นในโน้ตนั้น
- [[2026-11-13-finops-financial-value-realization]] — FinOps อยู่ใน foundation layer และวัดต้นทุนต่อชั้น
- [[2026-11-13-cio-10-questions-before-transformation]] — ข้อ 4 (ความซับซ้อน) และข้อ 10 (รับโต 2 เท่า) ตอบด้วย target architecture
- [[2026-11-12-architecture-lifecycle-management]] — target ต้องมีวงจร: draft → approved → implemented → monitored และ ADR
- [[2026-11-12-modern-data-platform-meaning-layers]] — ชั้น Data & AI ในภาพ ขยายเป็น medallion, semantic layer, ontology, context
- [[2026-11-11-integration-architecture-design-for-failure]] — แถบ API-first & event-driven ต้องออกแบบทางพังด้วย
- [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] — ฉบับย่อสำหรับองค์กรขนาดกลาง: ตัด reference ให้เหลือ 2–3 ระบบหลัก
- **[[2026-11-13-application-portfolio-assessment-7r]]:** portfolio assessment คือ current state ที่ภาพ target ขาด
- **[[2026-11-13-business-capability-value-stream-architecture]]:** ชั้น capability + value stream ขยายเต็มหน้า (ชื่อ value stream ไม่ตรงกับภาพนี้ 4 จาก 7 เส้น)
- **[[2026-11-13-app-modernization-executive-operating-model]]:** ภาพ #1 ของซีรีส์ วาง target architecture ไว้ในส่วน architecture & platforms ของ operating model
- **[[2026-11-13-ea-enterprise-operating-system]]:** คู่กัน: target คือสิ่งที่ออกแบบ ส่วน EA operating system คือใครตัดสินใจระดับไหน
- [[2026-11-16-evolution-of-enterprise-architecture]] — ชั้นของ target EA มาจากการหลอมรวมสี่สาย (Zachman, Spewak, TOGAF, FEAF/DoDAF)
- [[2026-11-17-self-service-data-platform-ai-agents]] — ชั้น data ของ target architecture ขยายเป็น platform 6 ชั้นและชั้น AI agent
- [[2026-11-17-ea-investments-to-ebitda]] — ตัวเลข executive value ของภาพนี้ต้องผ่านโซ่ห้าข้อและให้ Finance ยืนยันก่อนใช้ (โมเดล EA → EBITDA)
- [[2026-11-17-medallion-architecture-three-infographics]] — ชั้น Data & AI ของภาพนี้ใช้ medallion จัดข้อมูล: เก็บไม่แก้ · ล้างที่เดียว · นับที่เดียว
- [[2026-11-17-enterprise-context-fabric]] — context fabric อยู่ระหว่างชั้น Data & AI กับชั้น Application ของ target EA
- [[2026-11-17-ea-operating-model-transformation]] — ส่วน target architecture ของภาพนี้เป็นฉบับย่อของ Target EA 7 ชั้น
- [[2026-11-17-event-driven-architecture-tech-lead]] — แถบ API-first & event-driven ในชั้น application ของ Target EA
- [[2026-11-19-value-stream-in-enterprise-architecture]] — ชั้นสถาปัตยกรรมที่ห่วงโซ่สืบย้อนไล่ลงไป
- [[2026-11-23-ea-transition-domain-to-enterprise-leadership]] — target architecture 7 ชั้นวาง security และ FinOps เป็นแกนครอบ ต่างจากภาพนี้ที่วางเป็นชั้นล่าง
- [[2026-11-23-board-questions-architecture-spectrum]] — ผังชั้นแบบ target architecture เทียบกับผังเต็มสเปกตรัมของ itarch.info
- [[2026-12-02-ea-reference-model-smart-manufacturing]] — target architecture แบบชั้น ที่ไม่ได้เจาะโรงงาน
- [[2026-12-08-architecting-artefact-to-capability]] — ชั้นของสถาปัตยกรรมเป้าหมาย ใช้จัดกลุ่ม artefact

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน หมายเลข "4" มุมซ้ายบน พื้นครีม แถบชั้นสีน้ำเงิน/เขียว/ม่วงด้านซ้าย ไม่มีชื่อผู้เขียน (ความละเอียดต่ำ ตัวเล็กบางส่วนอ่านไม่ชัด)

**หัวเรื่อง:** TARGET ENTERPRISE ARCHITECTURE
**หัวรอง:** AI-Ready • Cloud-Native • Secure • Composable • Resilient • Scalable

#### Enterprise outcomes (หัวขวา)
20–40% Cost Optimization · 30–50% Faster Time to Market · 99.99% Resilience & Availability · 3–5x Innovation Throughput · 50–70% AI Productivity Gain · Zero Trust Secure by Design

#### Experience layer (omnichannel, personalized)
- Customer & user channels: Web/Portal · Mobile Apps · Partner Portal · API/Developers · Contact Center · Email/Messaging · Social · IoT/Devices · Wearables · Kiosk/POS
- Personas: Customers · Partners · Employees · Suppliers · Citizens

#### Business capability layer (composable, modular) — aligned to value streams
Customer Management · Product & Service Management · Marketing & Campaign Management · Sales & Order Management · Fulfillment & Logistics · Finance & Accounting · Procurement & Sourcing · Asset & Inventory Management · Service & Support · People & HR Management · Risk & Compliance · Analytics & Insights
Cross-cutting capabilities: Workflow · Document Management · Master Data · Notifications · Audit · Configuration · Policy Management

#### Value stream layer (end-to-end, outcome driven)
Lead to Cash (Acquire → Sell → Bill → Collect) · Source to Pay (Source → Procure → Pay) · Order to Fulfill (Order → Fulfill → Deliver) · Request to Service (Request → Resolve → Improve) · Hire to Retire (Recruit → Onboard → Retire) · Record to Report (Record → Close → Report) · Idea to Market (Ideate → Build → Launch)
Value stream enablement: Business Rules · Process Orchestration · Decision Automation · SLA Management · Exception Handling · Continuous Improvement

#### Application layer (cloud-native, API-first)
- Composable application landscape: Experience Apps (customer, partner, employee, mobile app) · Domain/Line of Business Apps (CRM, ERP, SCM, HCM, service management) · Digital Products & Platforms (product platforms, subscription platform, digital commerce, partner platform) · AI & Intelligent Apps (AI assistants, predictive analytics, recommendations, automation bots)
- Application services: API Gateway · Service Mesh · App Marketplace · Identity Services · Access Management · Tenant Management
- Integration & orchestration: Event Streaming · Integration Hub · Workflow Engine · Process Orchestration · Message Queue · iPaaS Connectors
- แถบ: API-FIRST & EVENT-DRIVEN ARCHITECTURE — REST/GraphQL · Async APIs · Events · Webhooks · Streaming · Microservices · Domain Services

#### Data & AI layer (intelligent, trusted)
- Data architecture: Operational Data · Master Data · Reference Data · Metadata · Unstructured Data · External Data
- Data platforms: Data Lake (Raw) · Data Warehouse · Data Marts · OLAP/Analytics · Real-time Store
- AI/ML platform: Feature Store · Model Lifecycle · MLOps/LLMOps · AI Governance · Model Serving
- Data governance & quality: Data Catalog · Data Lineage · Data Quality · Business Glossary · Data Ownership · Privacy & Consent · Retention · Policy Enforcement
- Insights & intelligence: BI/Reporting · Advanced Analytics · Predictive Analytics · AI Insights · Natural Language Query · Data Visualization

#### Platform & infrastructure layer (elastic, resilient, automated)
- Cloud platforms: Public Cloud (AWS/Azure/GCP) · Private Cloud · Hybrid Cloud · Sovereign Cloud
- Container & runtime: Kubernetes · Serverless · Container Registry · Service Runtime
- DevSecOps platform: CI/CD Pipelines · GitOps · Artifacts Repository · IaC/Terraform
- Observability platform: Monitoring · Logging · Tracing · Alerting
- IT operations: Service Desk · Incident Mgmt · Change Mgmt · CMDB/Asset Mgmt
- Infrastructure services: Compute · Storage · Network · Database · Backup & DR · Load Balancing · DNS · CDN · Edge · IoT

#### Foundation layer (secure, compliant, governed)
- Identity & access: IAM · SSO/MFA · RBAC/ABAC · PAM
- Security: Zero Trust · WAF · Endpoint Security · Vulnerability Mgmt · Threat Detection
- Governance: Architecture Governance · Policy Framework · Standards · Compliance Mgmt
- Risk & compliance: Risk Assessment · Control Monitoring · Audit Management · Regulatory Reporting
- FinOps: Cost Visibility · Budgeting · Chargeback/Showback · Cost Optimization

#### Cross-cutting capabilities (คอลัมน์ขวา)
- Architecture principles: Business Outcome Driven · AI-Ready & Data-Driven · Cloud-Native & Composable · Security & Privacy by Design · Standardized & Reusable · Scalable & Resilient
- Quality attributes: High Availability · Scalability & Elasticity · Performance · Reliability · Maintainability · Portability · Interoperability
- Sustainability: Green IT · Energy Efficiency · Resource Optimization · Sustainable Operations
- Stakeholder enablement: Developer Enablement · Self-Service Platform · Reusable Components · Centers of Excellence · Training & Adoption
- Measurement & KPIs: Application Availability · API Performance · Deployment Frequency · Change Failure Rate · MTTR · Business KPI Impact · Customer Satisfaction

#### Enterprise principles (แถบล่าง)
Customer Centric · Security by Design · API First · Cloud Smart · Data Driven · AI Everywhere · Automation First · Composability · Resilience · Sustainability

**การจัดกลุ่มในภาพ**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| ซ้าย (แถบสี) | ชื่อชั้น 7 ชั้น + คำกำกับ | ลำดับจากธุรกิจลงไปเทคโนโลยี |
| กลาง | เนื้อหาแต่ละชั้น | ส่วนประกอบของชั้น |
| ขวา | cross-cutting | สิ่งที่ครอบทุกชั้น |
| บน/ล่าง | outcomes / enterprise principles | ผลที่หวังและหลักนำ |

### โครงสร้างภาพ
- **ประเภทโครง:** layered architecture (ชั้นซ้อนแนวนอน) + คอลัมน์ cross-cutting ด้านขวา
- **ความสัมพันธ์:** ชั้นบนใช้บริการชั้นล่าง; แถบ API-first & event-driven เป็นตัวเชื่อมในชั้น application; ลูกศรจาก application services → integration → ขวา
- **ลำดับการอ่าน:** หัวเรื่อง → outcomes → ชั้นบนลงล่าง → cross-cutting → enterprise principles
- **ข้อความสำคัญ:** หัวรองหกคำ และแถบ API-first & event-driven

**สิ่งที่ภาพเพิ่มจากข้อความ:** รายการส่วนประกอบครบทุกชั้น และ cross-cutting capabilities; ภาพไม่มี current state, gap หรือ transition

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Zero Trust เป็นชุดหลักการ (NIST SP 800-207, ส.ค. 2020) ไม่ใช่เทคโนโลยีเฉพาะ | ✅ ผ่านแหล่งรอง (ไม่ได้เปิดต้นฉบับ NIST) | [Palo Alto Networks — NIST SP 800-207](https://www.paloaltonetworks.com/cyberpedia/what-is-nist-sp-800-207) · [NetScout](https://www.netscout.com/what-is/nist-sp-800-207) |
| Composable / PBC: Gartner นิยาม PBC ว่าชิ้นซอฟต์แวร์ของ business capability ที่ผู้ใช้ธุรกิจจำได้ (เริ่มปี 2019) | ✅ ผ่านแหล่งรอง (รายงาน Gartner ต้องเสียเงิน) | [Magnolia](https://www.magnolia-cms.com/blog/packaged-business-capabilities.html) · [Mambu](https://www.mambu.com/post/composable-enterprise-as-innovation-strategy) |
| 99.99% availability | ✅ คำนวณ: หยุดได้ ≈ 52.6 นาที/ปี (99.9% ≈ 525.6 นาที ≈ 8.8 ชม.) | ตรวจเลขเอง |
| Deployment frequency, change failure rate, MTTR เป็นตัววัด | ⚠️ เป็นชุด DORA เก่า — ปัจจุบัน 5 ตัว (ดู [[2026-11-13-enterprise-app-modernization-blueprint]]) | [dora.dev](https://dora.dev/guides/dora-metrics/history/) |
| ตัวเลขผลลัพธ์ทั้งหมด (20–40%, 30–50%, 3–5x, 50–70%, 25–40%, 5–10x, 40–60%) | ⚠️ ไม่มีแหล่ง | — |
| ชื่อ value stream (Lead to Cash, Record to Report ฯลฯ) | ⚠️ (อนุมาน) เป็นชื่อที่ใช้ทั่วไปในวงการ ไม่ได้ตรวจกับมาตรฐานใดในรอบนี้ | — |

### แหล่งอ้างอิง
- Infographic #4 + โพสต์ LinkedIn ที่ผู้ใช้ส่ง (ไม่ทราบผู้เขียน)
- NIST SP 800-207 (ผ่านสรุปของ Palo Alto Networks, NetScout)
- Gartner — Packaged Business Capabilities (ผ่าน Magnolia, Mambu)
