---
title: จาก integration สู่ enterprise orchestration — บทบาทใหม่ของหัวหน้า EAI
source: infographic "From Integration Architecture to Autonomous Enterprise Orchestration — EAI Practice Heads" (ไม่ระบุผู้เขียน, แชร์บน LinkedIn)
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#integration-architecture, #event-driven, #agentic-AI, #enterprise-architecture]
related: [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-decision-models-plus-llms]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-17-digital-workforce-system-challenges]], [[2026-11-18-supply-chain-platform-integration]], [[2026-11-23-gartner-boat-orchestration]], [[2026-12-04-anatomy-of-a-data-product]], [[2026-12-13-seven-cloud-architecture-patterns]], [[2026-12-15-banking-api-platform]]
---

# จาก integration สู่ enterprise orchestration — บทบาทใหม่ของหัวหน้า EAI

**Infographic:** [integration-orchestration-infographic.html](../assets/integration-orchestration-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [integration-orchestration-replica.html](../assets/integration-orchestration-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** งาน integration ไม่ได้จบที่ "ต่อระบบให้คุยกันได้" แต่ต้องออกแบบว่าเหตุการณ์ทางธุรกิจไหลไปที่ไหน ใครตัดสินใจ และระบบลงมือทำเองได้แค่ไหน โดยยังคุมได้และตามรอยได้
**ภาพเปรียบ:** ศูนย์ควบคุมรถไฟฟ้า ไม่ได้สร้างรางหรือขับรถเอง แต่เห็นทุกขบวนพร้อมกัน เมื่อขบวนหนึ่งเสีย ระบบปรับระยะห่างขบวนอื่นอัตโนมัติ และเรียกคนเมื่อเกินกฎ รางคือ integration ศูนย์ควบคุมคือ orchestration
**จำ 3 ข้อ**
1. **รางก่อนสมอง** — API-led, event streaming, canonical data contract, observability ต้องมีก่อน AI จะตัดสินใจแทนได้
2. **วัดที่ความเร็วการตัดสินใจ** — KPI ย้ายจาก "ต่อได้กี่ระบบ" ไปเป็น decision latency, cycle time, อัตรางานที่จบเองโดยไม่ต้องมีคนแตะ
3. **บทบาทเปลี่ยนจากคนต่อท่อเป็นคนออกแบบพฤติกรรม** — ออกแบบว่าข้อมูลไหลไปไหน การตัดสินใจเกิดที่ไหน การกระทำเกิดที่ใคร
**คำช่วยจำ:** "รางก่อนสมอง · วัดเวลาตัดสินใจ · ออกแบบพฤติกรรม"
**ภาพรวมเป็นขั้นตอน:** Intelligence flows → Decisions trigger → Actions execute → Business outcomes
**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future
> วันนี้ผมอยากพูดเรื่องเดียว คือ integration กำลังเปลี่ยนจากงานต่อท่อเป็นงานออกแบบการตัดสินใจขององค์กร… อดีต เราวัดทีม integration จากจำนวน interface ที่ส่งมอบ ต่อแบบจุดต่อจุด จ่ายงบไปกับการดูแลของเดิม… ปัจจุบัน ธุรกิจถามว่าทำไมคำสั่งซื้อที่มีปัญหาต้องรอคนเป็นวัน คำตอบคือข้อมูลถึงแล้ว แต่ไม่มีใครออกแบบว่าใครตัดสินใจ… อนาคต ทีมนี้จะออกแบบให้ event ไหลถึง กฎและ AI ตัดสินใจ และระบบลงมือทำ โดยคนดูแค่ข้อยกเว้น เหมือนศูนย์ควบคุมรถไฟฟ้า… กลับมาที่คำถาม คำสั่งซื้อที่มีปัญหาในองค์กรคุณ ใช้เวลากี่ชั่วโมงกว่าจะมีคนตัดสินใจ
**ทำพรุ่งนี้ได้เลย:** เลือกเส้น order-to-cash หนึ่งเส้น จับเวลาจากที่ข้อยกเว้นเกิด จนมีคนตัดสินใจ นี่คือ baseline ของ decision latency
**⚠️ ข้อควรระวัง:** ตัวเลข KPI และผลทางการเงินในภาพ (20–35% TCO, ROI 12–18 เดือน, < 5 วินาที) ไม่มีแหล่งอ้าง · "30–40% ของงบ IT" ใกล้กับตัวเลขของ vendor ที่วัดคนละอย่าง (ดูภาคผนวก)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** หัวหน้าทีม EAI ควรเปลี่ยนบทบาท งบ ทักษะ และตัวชี้วัดอย่างไร เมื่อองค์กรเริ่มใช้ AI agent ทำงานข้ามระบบ · **ทำไมตอนนี้:** agent ต้องเรียก API และรับ event ข้ามระบบ ถ้ารางยังเป็นจุดต่อจุดและข้อมูลไม่ตรงกัน agent จะตัดสินใจผิดเร็วขึ้น
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| EAI ไม่ใช่การเชื่อมแอปอีกต่อไป แต่เป็นระบบประสาทขององค์กร | หน้าที่ขยายจากส่งข้อมูล เป็นรับรู้ ตัดสินใจ และสั่งการ แต่การส่งข้อมูลให้ถูกยังเป็นฐานของทุกอย่าง |
| ย้ายงบ 40–60% จากการต่อแบบโครงการ ไปเป็นแพลตฟอร์ม API + event + AI orchestration | เลิกจ่ายงบต่อ interface ทีละโครงการ หันมาสร้างของกลางที่ใช้ซ้ำ ตัวเลขเป็นเป้าในภาพ ไม่ใช่ข้อมูลจริง (อนุมาน) |
| Agentic AI workflows ใช้ route การตัดสินใจและแก้ข้อยกเว้น | AI รับงานข้อยกเว้นที่มีรูปแบบซ้ำ งานที่เสี่ยงยังต้องผ่านกฎและคนอนุมัติ |
| ทักษะย้ายจาก middleware, ETL, point-to-point ไปเป็น domain-driven, workflow modeling, behavioral design | ทีมต้องเข้าใจธุรกิจและการตัดสินใจ ไม่ใช่แค่เครื่องมือ |
| Governance, security และ policy control ฝังในแกน | รั้วต้องอยู่ในทางเดินของ event และ action ไม่ใช่ตรวจทีหลัง |

## หลักการสำคัญ
1. **Agent อยู่บนราง ไม่ใช่แทนราง** — ถ้า API และ event ยังไม่นิ่ง agent จะเพิ่มความผิดพลาด ไม่ใช่ลด
2. **Canonical data contract ก่อน autonomy** — ระบบต่างกันนิยาม "ลูกค้า" ไม่ตรงกัน AI จะตัดสินใจบนข้อมูลที่ขัดกันเอง
3. **ข้อยกเว้นคือที่ที่คุ้มที่สุด** — งานปกติเร็วอยู่แล้ว เวลาหายไปตอนรอคนตัดสินใจเรื่องที่ไม่ตรงกฎ
4. **ตามรอยได้ทุกการตัดสินใจ** — ระบบที่ทำเองต้องตอบได้ว่าตัดสินใจเพราะอะไร ไม่งั้น audit ไม่ผ่าน

## เฟรมเวิร์ก
**Enterprise Orchestration Fabric** (แกนกลาง: AI-driven orchestration engine — Sense · Decide · Act · Learn · Adapt · Optimize)
| ชั้น | ทำอะไร |
|---|---|
| Domains (8) | Sales, Procurement, Inventory, Manufacturing, Finance, Customer Service, HCM, Asset & Field Service ส่ง event เข้าและรับคำสั่งกลับ |
| 6 ส่วนรอบแกน | API-led connectivity · Event streaming · Canonical data contracts · Agentic AI workflows · Observability · Governance & policy |
| Intelligent outcomes (5) | Autonomous decisioning · Dynamic rerouting · Real-time exception resolution · Predictive insights · Business agility |
| Foundation pillars (6) | Cloud-native · Data platform & lakehouse · MDM · Metadata & catalog · Security & zero trust · Compliance & audit |
**ตัวอย่าง order-to-cash:** Order received → Event captured → AI risk & demand assessment → Dynamic workflow orchestration → Automated execution → Exception handled autonomously → Settlement & reconciliation → Insights & continuous optimization
**การเปลี่ยนบทบาท:** Integration Executor (build & connect) → Enterprise Behavior Architect (design intelligence & outcomes)

## วิเคราะห์ 5 มุม
- **Business:** วัดผลที่ cycle time ของ order-to-cash และ procure-to-pay ไม่ใช่จำนวน interface · งบย้ายจาก CAPEX ต่อโครงการเป็น OPEX ของแพลตฟอร์ม
- **People:** ทีม integration ต้องเรียนรู้ domain modeling และการออกแบบการตัดสินใจ คนที่ถนัดแค่เครื่องมือ middleware จะถูกบีบ
- **Technology:** API gateway + event backbone + data contract + tracing คือราง ส่วน AI orchestration เป็นชั้นบน
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ข้อยกเว้นที่เคยรอคนครึ่งวัน จบเองในนาที และคนดูเฉพาะเรื่องที่เกินกฎ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Enterprise orchestration | ชั้นที่รับ event จากหลายระบบ ตัดสินใจตามกฎหรือโมเดล แล้วสั่งระบบอื่นทำงานต่อ พร้อมบันทึกเหตุผล | ศูนย์ควบคุมรถไฟฟ้าที่เห็นทุกขบวนและสั่งปรับระยะเมื่อมีขบวนเสีย | งานข้ามฝ่ายเดินต่อเองโดยไม่ต้องรอคนส่งต่อ | สินค้าไม่พอ ระบบแบ่งส่งจากคลังอื่นและแจ้งลูกค้าเอง | กลายเป็นกล่องดำศูนย์กลางที่ทุกอย่างต้องผ่าน ถ้าล่มทั้งองค์กรหยุด |
| API-led connectivity | ออกแบบ API เป็นชั้น (system, process, experience) ให้ใช้ซ้ำได้ แทนการต่อตรงทีละคู่ | ปลั๊กพ่วงมาตรฐานในบ้าน เสียบอะไรก็ได้ ไม่ต้องเดินสายใหม่ทุกเครื่อง | โครงการใหม่ใช้ API เดิมได้ ส่งมอบเร็วขึ้น | API "ข้อมูลลูกค้า" เดียวใช้ทั้งแอปขาย call center และ agent | ทำชั้นเยอะเกินจนช้าและดูแลยาก |
| Canonical data model | นิยามกลางของข้อมูลหลัก (ลูกค้า คำสั่งซื้อ สินค้า) ที่ทุกระบบแปลงเข้าออก | แบบฟอร์มกลางของราชการ ทุกหน่วยงานกรอกแบบเดียวกัน | ตัวเลขข้ามระบบตรงกัน ตัดสินใจบนข้อมูลเดียว | "ลูกค้าใช้งานอยู่" นิยามเดียวทั้ง CRM และ ERP | พยายามทำโมเดลเดียวครอบทั้งองค์กร จนไม่มีใครใช้ ทำทีละ domain ดีกว่า |
| Decision latency | เวลาจากที่เหตุการณ์เกิด จนมีการตัดสินใจและลงมือ | เวลาจากไฟแดงดับ จนมีคนมาโบกรถ | ยิ่งสั้น เสียโอกาสและค่าปรับน้อยลง | คำสั่งซื้อติดเครดิต รอฝ่ายสินเชื่ออนุมัติ 6 ชั่วโมง | วัดแค่ส่วนของระบบ ไม่นับเวลารอคน |
**คำที่มีอยู่แล้ว:** [[glossary#API-first & event-driven]] — ภาพนี้วางเป็นรางของ orchestration · [[glossary#Data contract]] — ภาพเรียก canonical data contracts ข้าม domain · [[glossary#Observability]] — ขยายเป็น end-to-end process intelligence · [[glossary#Agentic AI]] — ใช้ route การตัดสินใจและแก้ข้อยกเว้น

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้ แต่เป็นชั้นสุดท้าย (ความเห็น) ภาพเองวาง AI เป็นแกน แต่งานส่วนใหญ่ในภาพ (API, event, data contract, observability) ไม่ต้องใช้ AI
| คำถาม | ถ้าใช่ |
|---|---|
| ข้อยกเว้นมีรูปแบบซ้ำและมีประวัติการตัดสินใจ | ใช้ AI แนะนำหรือตัดสินใจในวงเงินที่กำหนด |
| กฎเขียนได้ชัด | ใช้ decision model/rules ก่อน AI ([[2026-11-17-decision-models-plus-llms]]) |
| ผิดแล้วเสียหายสูงหรือมีผลทางกฎหมาย | ให้ AI เตรียมข้อมูล คนตัดสินใจ |

## มุมวิพากษ์
- ภาพเป็นวิสัยทัศน์เชิงขาย ตัวเลข KPI และการเงินไม่มีแหล่ง ค่า "Baseline" ในตารางไม่บอกว่าเริ่มจากเท่าไร
- "Autonomous" ในบริบทการเงินและบัญชีต้องมี segregation of duties ภาพไม่พูดถึงว่าใครรับผิดเมื่อระบบตัดสินใจผิด
- แกนกลาง "AI-driven orchestration engine" อาจกลายเป็นจุดล่มจุดเดียวและ lock-in vendor ถ้าซื้อเป็นก้อนเดียว
- ขาดลำดับการไปถึง ภาพบอกปลายทาง แต่ไม่บอกว่าองค์กรที่ยังต่อแบบ batch จะเริ่มตรงไหน
- เป็นภาพของคนในวงการ integration platform ซึ่งได้ประโยชน์ถ้าองค์กรย้ายงบมาที่แพลตฟอร์ม

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เลือก value stream นำร่องหนึ่งเส้น (เช่น order-to-cash) | หัวหน้า EAI + เจ้าของกระบวนการ | เลือกเส้นที่ข้อมูลยังไม่นิ่ง · ไม่ทำ = งบยังจมกับการดูแล interface | decision latency ของข้อยกเว้น (ต้องวัด baseline ก่อน) |
| กำหนด canonical contract ของ domain นำร่อง | Data owner ของ domain | ทำครอบทั้งองค์กรจนไม่จบ | สัดส่วน interface ที่ใช้ contract กลาง |
| กำหนดวงเงินและประเภทข้อยกเว้นที่ระบบจบเองได้ | เจ้าของกระบวนการ + Risk/Compliance | ระบบตัดสินใจผิดโดยไม่มีคนเห็น | % ข้อยกเว้นที่จบเอง และ % ที่ถูกย้อนแก้ |
| ย้ายงบจากต่อรายโครงการเป็นของกลาง | CIO | โครงการแรกช้ากว่าเดิม ทีมธุรกิจไม่พอใจ | % โครงการใหม่ที่ reuse API/event เดิม |
**ตัวอย่างในบริบทไทย (สมมติ):** ผู้ผลิตอาหารส่งออก คำสั่งซื้อจากตัวแทนจำหน่ายติดวงเงินเครดิต วันละ 40 รายการ รอฝ่ายสินเชื่อเฉลี่ย 5 ชั่วโมง ทีม EAI ส่ง event "OrderCreditHold" เข้าชั้น orchestration ที่ตรวจประวัติชำระเงินจาก ERP ถ้าเกินวงเงินไม่ถึง 10% และไม่เคยค้างชำระ ปล่อยอัตโนมัติพร้อมบันทึกเหตุผล ที่เหลือส่งให้คนพร้อมข้อมูลครบ ตัวชี้วัดคือเวลารอเฉลี่ยและจำนวนที่ต้องย้อนแก้

## เล่าต่อ
- **ถาม (เข้าใจ):** orchestration ต่างจาก integration ยังไง → **ตอบ:** integration ทำให้ข้อมูลไปถึง orchestration ตัดสินใจว่าเมื่อถึงแล้วใครต้องทำอะไรต่อ และบันทึกว่าทำไม
- **ถาม (ท้าทาย):** ปล่อยให้ระบบตัดสินใจเองไม่เสี่ยงเหรอ → **ตอบ:** เสี่ยงถ้าไม่มีวงเงินและกฎ จึงเริ่มจากข้อยกเว้นความเสี่ยงต่ำ บันทึกทุกการตัดสินใจ และวัดอัตราที่ต้องย้อนแก้ก่อนขยาย
- **ถาม (เริ่มยังไง):** องค์กรยังต่อแบบ batch อยู่จะเริ่มตรงไหน → **ตอบ:** เลือกหนึ่งเส้นทาง เปลี่ยนจุดที่ต้องการความเร็วเป็น event และวัด decision latency ก่อนพูดถึง AI

## ทบทวนความจำ
1. ภาพนี้บอกว่า EAI เปลี่ยนจากอะไรเป็นอะไร → จากการต่อแอป เป็นระบบประสาทที่รับรู้ ตัดสินใจ และสั่งการข้ามองค์กร
2. รางที่ต้องมีก่อน AI ตัดสินใจแทนได้มีอะไรบ้าง → API-led, event streaming, canonical data contract, observability, governance
3. KPI ใหม่ที่ภาพเน้นคืออะไร → decision latency, process automation rate, cycle time, อัตราข้อยกเว้นที่จบเอง
4. บทบาทหัวหน้า EAI ในภาพคืออะไร → Enterprise Behavior Architect ออกแบบว่าข้อมูลไหล การตัดสินใจเกิด และการกระทำเกิดที่ไหน
5. ตัวเลข 30–40% ของงบ IT ในภาพตรวจแล้วเป็นอย่างไร → ไม่พบตามที่เขียน ใกล้สุดคือ MuleSoft 39% ของเวลาทีม IT สร้าง integration และ Digibee ~40% ของงบ integration ไปที่ดูแลและฝึกอบรม

## เชื่อมโยง
- [[2026-11-17-event-driven-architecture-tech-lead]] — event streaming ที่เป็นรางหนึ่งในหกของ orchestration fabric รวมวินัยของ event
- [[2026-11-11-integration-architecture-design-for-failure]] — ภาพนี้ต่อจาก design for failure ไปสู่การให้ระบบแก้ข้อยกเว้นเอง
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — agentic AI workflows ในภาพใช้แบบ orchestrator ที่มีรั้ว ไม่ใช่ swarm
- [[2026-11-17-enterprise-context-fabric]] — canonical data contracts และ metadata ในภาพคือ context ที่ agent ต้องใช้ตัดสินใจ
- [[2026-11-17-decision-models-plus-llms]] — "Autonomous decisioning" ควรใช้ decision model คุมกฎ แล้วให้ LLM ช่วยส่วนที่เป็นภาษา
- [[2026-11-17-traditional-vs-agentic-development]] — ภาพนั้นมองจากฝั่ง integration ภาพนี้มองจากฝั่งทีมพัฒนา ข้อสรุปตรงกันว่า API และข้อมูลต้องพร้อมก่อน
- [[2026-11-17-eaga-constitutional-governance-architecture]] — orchestration fabric ในภาพนั้นต้องมีชั้น governance แบบนี้ครอบ
- [[2026-11-17-digital-workforce-system-challenges]] — ปัญหา "ระบบไม่เชื่อมกัน" ต้องแก้ที่ชั้น integration ก่อน
- [[2026-11-18-supply-chain-platform-integration]] — เส้นทางจาก integration ไปสู่ orchestration อัตโนมัติ ซึ่งเป็นเฟส 4 ของภาพนี้
- [[2026-11-23-gartner-boat-orchestration]] — เส้นทางจาก integration สู่ orchestration ที่ BOAT สรุปเป็นหมวดตลาด
- [[2026-12-04-anatomy-of-a-data-product]] — data contract เป็น "ราง" ก่อน agent
- [[2026-12-13-seven-cloud-architecture-patterns]] — API, event และ data contract
- [[2026-12-15-banking-api-platform]] — รางก่อนสมอง: API, event, data contract, observability

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน ไม่มีชื่อผู้เขียนหรือลายน้ำ
**หัวเรื่อง:** From Integration Architecture to Autonomous Enterprise Orchestration · EAI Practice Heads: Designing the Enterprise Behavior Architecture for an Autonomous Future
**แถบหลัก:** EAI is no longer connecting apps. It is the nervous system of the enterprise. · From Connectivity to Cognition | From Integration to Intelligence | From Systems of Record to Systems of Action
**Core business problems:** Fragmented order-to-cash and procure-to-pay cycles · High decision latency (hours/days instead of seconds/minutes) · 30–40% IT spend locked in brittle integration maintenance · Data inconsistency across ERP/CRM/SCM · Manual intervention in exception handling and workflow failures
**Budget shift pattern:** FROM project-based point-to-point, CAPEX-heavy, fragmented delivery, high maintenance → TO platform-led reusable assets, OPEX consumption-based, standardized delivery & governance, innovation focused · 40–60% of integration budget reallocated to API + event platforms + AI orchestration layers
**Enterprise orchestration fabric:** ชั้นควบคุมการตัดสินใจชั้นเดียวที่รับรู้ ตัดสินใจ และลงมือแบบ real time ทั่วองค์กร (เรียบเรียง) · แกน AI-driven orchestration engine (Sense · Decide · Act · Learn · Adapt · Optimize) · รอบแกน: API-led connectivity · Event streaming (business event backbone) · Canonical data contracts · Agentic AI workflows · Observability intelligence layer · Governance, security & policy control
**Domains:** Sales & order management · Procurement & sourcing · Inventory & supply chain · Manufacturing operations · Finance & accounting · Customer service & experience · Human capital management · Asset & field service
**Intelligent outcomes:** Autonomous decisioning · Dynamic workflow rerouting · Real-time exception resolution · Predictive insights & actions · Business agility at scale
**KPIs & metrics shift (traditional → orchestration → impact):** Decision latency hours/days → < 5 seconds (10x–100x faster) · Process automation rate ~35% → 80%+ (2x+) · Integration failure recovery time hours → minutes (90%+) · Order-to-cash cycle time baseline → 20–45% reduction · Event resolution accuracy manual/rule-based → 90%+ autonomous · System-to-system latency baseline → 25–60% reduction · Business transaction throughput baseline → 2–3x
**Financial impact & cost model:** 20–35% reduction in integration TCO · 15–25% reduction in operational support cost via automation · 10–18% reduction in duplicate system/process overhead · 2–3x throughput without proportional IT spend · ROI typically within 12–18 months in large enterprises
**Foundation pillars:** Cloud-native infrastructure · Data platform & lakehouse · Master data management · Metadata & data catalog · Security & zero trust · Compliance & audit
**Technical transformation approach (7):** EDA replacing batch-heavy integration · API-led connectivity with governed domain APIs · Real-time streaming · Canonical data contracts across domains · Agentic AI workflows for decision routing and exception resolution · Observability for end-to-end process intelligence · Governance, security and policy control embedded
**Autonomous orchestration in action (order-to-cash):** Order received → Event captured → AI risk & demand assessment → Dynamic workflow orchestration → Automated execution → Exception handled autonomously → Settlement & reconciliation → Insights & continuous optimization · "Real-time visibility & intelligence across the end-to-end value chain"
**Traditional (yesterday) → Autonomous (tomorrow):** Point-to-point → Platform-led · Batch → Real-time event-driven · Static workflows → Adaptive & self-optimizing · Manual exception handling → AI-driven exception resolution · Siloed visibility → End-to-end observability · High maintenance & tech debt → Reusable assets & scalable governance
**Skills & capabilities evolution:** FROM middleware engineering, API development, ETL/data mapping, infrastructure management, point-to-point integration, technical troubleshooting → TO AI-driven orchestration engineering, event-driven & stream processing, domain-driven architecture, autonomous workflow modeling, enterprise intelligence mapping, behavioral design & optimization · Mindset shift: Integration Executor (build & connect) → Enterprise Behavior Architect (design intelligence & outcomes)
**แถบล่าง:** The role of an EAI practice head — ไม่ใช่ผู้ลงมือต่อระบบ แต่ออกแบบว่าข้อมูลไหล การตัดสินใจเกิด และการกระทำเกิดที่ไหนในองค์กร (เรียบเรียง) · Intelligence flows → Decisions trigger → Actions execute → Business outcomes · The future: integration is evolving into autonomy, connectivity into cognition
**โครงสร้างภาพ:** สามคอลัมน์ ซ้าย = ปัญหาและการย้ายงบ/แนวทาง · กลาง = วงกลม fabric มี AI engine เป็นแกน 6 ส่วนรอบ, domains ซ้าย outcomes ขวา, ฐาน 6 เสา, ตัวอย่าง order-to-cash และตารางเมื่อวาน/พรุ่งนี้ · ขวา = KPI, การเงิน, ทักษะ · แถบล่างสรุปบทบาท อ่านซ้าย → กลาง → ขวา → ล่าง ข้อความหลักอยู่แถบน้ำเงินด้านบน
**สิ่งที่ภาพเพิ่มจากข้อความ:** วาง AI orchestration เป็นแกนที่ล้อมด้วยรางเดิมของ integration ทำให้เห็นว่า AI ใช้ได้เมื่อรางครบ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| 30–40% ของงบ IT จมกับการดูแล integration ที่เปราะ | ❌ ขัดกับแหล่งบางส่วน — ไม่พบตามที่เขียน ใกล้สุดคือ 39% ของ **เวลา** ทีม IT ใช้สร้าง custom integration (MuleSoft 2025) และเกือบ 40% ของ **งบ integration** ไปที่ดูแลรวมฝึกอบรม (Digibee 2023) ทั้งสองเป็น vendor | vendor: [Salesforce/MuleSoft 2025](https://www.salesforce.com/blog/mulesoft-connectivity-benchmark-2025/) · [Digibee 2023](https://www.digibee.com/en/budget-and-spend-insights-from-2023-enterprise-integration-report/) |
| ย้ายงบ 40–60% ไปที่แพลตฟอร์ม API + event + AI | ⚠️ ยังไม่ได้ตรวจ — ภาพไม่ระบุแหล่ง | — |
| KPI: decision latency < 5 วินาที, automation 80%+, O2C ลด 20–45% | ⚠️ ไม่มีแหล่ง และไม่บอก baseline | — |
| TCO ลด 20–35%, ROI ภายใน 12–18 เดือน | ⚠️ ไม่มีแหล่ง | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับ (ผู้ใช้แนบมา, ไม่ระบุผู้เขียน)
- [MuleSoft Connectivity Benchmark 2025 — Salesforce blog](https://www.salesforce.com/blog/mulesoft-connectivity-benchmark-2025/)
- [Digibee 2023 State of Enterprise Integration — budget & spend](https://www.digibee.com/en/budget-and-spend-insights-from-2023-enterprise-integration-report/)
