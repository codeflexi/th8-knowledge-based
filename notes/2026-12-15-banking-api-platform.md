---
title: Banking API platform — ข้างหลัง gateway มีอะไร
source: API Management, Integration and Orchestration — Why a modern banking API platform is far more than an API gateway (Banking platform reference view) — ผู้เขียนไม่ระบุ — โพสต์ + ภาพที่ผู้ใช้แนบ
source_date: unknown
captured: 2026-12-15
type: infographic
tags: [#banking, #api, #integration-architecture, #agentic-AI]
related: [[2026-12-15-core-banking-ea-strategy]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-12-03-core-banking-to-ai-first-banking]]
---

# Banking API platform — ข้างหลัง gateway มีอะไร

**Infographic:** [2026-12-15-banking-api-platform-infographic.html](../assets/2026-12-15-banking-api-platform-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-banking-api-platform-infographic.html)

**Replica TH8 theme:** [2026-12-15-banking-api-platform-th8.html](../assets/2026-12-15-banking-api-platform-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-banking-api-platform-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ธนาคารที่บอกว่า "มี API platform แล้ว" มีจริงแค่ไหน และพร้อมให้ AI agent เรียกใช้หรือยัง

## เข้าใจใน 2 นาที
ลูกค้าเปิดแอปขอเปลี่ยนวงเงินบัตรเครดิต คำขอผ่าน API gateway สวยงาม แต่ข้างหลัง แอปต้องเรียกระบบบัตร ระบบ CRM และระบบ AML ทีละตัวแบบต่อตรง ขั้นตอนอนุมัติเขียนไว้ในแอปมือถือ เว็บ และสาขาแยกกันสามชุด พอปีหน้าธนาคารจะให้ AI agent ช่วยลูกค้าทำเรื่องเดียวกัน ก็ต้องเขียนชุดที่สี่ (ตัวอย่างสมมติ)

แก่นคือแพลตฟอร์ม API ที่ใช้ได้จริงมีหลายชั้นที่ต้องออกแบบด้วยกัน ตั้งแต่ gateway ความปลอดภัย orchestration (ตัวคุมขั้นตอนข้ามระบบ) integration การส่ง event และ observability ไปจนถึงบริการโดเมนที่เป็นเจ้าของข้อมูลตัวเอง เหมือนบ้านที่ประตูหน้าใหม่ แต่ถ้าสายไฟข้างในยังพันกันอยู่ ก็ยังไม่ใช่บ้านใหม่

### 3 เรื่องที่ต้องจำ
1. **Gateway เป็นแค่ประตูหน้า** — ข้างหลังต้องมี identity, orchestration, integration, event streaming และ observability · *ในฉากของเรา:* gateway ตรวจ token แล้ว แต่การเรียกสามระบบยังต่อตรงทุกช่องทาง
2. **ขั้นตอนอยู่ที่เดียว ใช้ได้ทุกช่องทาง** — workflow, BPMN, กติกา (DMN) และ saga (ขั้นตอนที่ย้อนกลับได้ถ้าพังกลางทาง) อยู่ในชั้น orchestration · *ในฉากของเรา:* ขั้นเปลี่ยนวงเงินเขียนครั้งเดียว แอป เว็บ สาขา และ agent เรียกใช้ชุดเดียวกัน
3. **Agent คือผู้ใช้ API รายใหม่ที่คาดเดายาก** — จะเรียกบ่อยกว่าแอปมาก จึงต้องผ่าน API ที่มีการกำกับ ปลอดภัย และตรวจดูได้ · *ในฉากของเรา:* agent ขอเปลี่ยนวงเงินผ่าน API ที่ตรวจสิทธิ์และ quota เหมือนช่องทางอื่น

**คำช่วยจำ:** ประตูหน้ายังไม่พอ · ขั้นตอนเขียนครั้งเดียว · agent ต้องผ่านด่านเดียวกัน

### ระวัง
- ห้าขั้นความพร้อมในภาพเป็นกรอบของผู้เขียน ธนาคารแต่ละแห่งอาจอยู่คนละขั้นในแต่ละโดเมน
- รายชื่อมาตรฐาน (PSD2, FAPI, ISO 20022) เป็นบริบทต่างประเทศ ข้อกำหนดในไทยต้องเช็กกับ compliance

### เล่าต่อใน 1 นาที
> ธนาคารหลายแห่งบอกว่ามี API platform แล้ว พอถามว่าข้างหลัง gateway มีอะไร ก็มักเจอการต่อตรงระบบต่อระบบ ขั้นตอนเขียนไว้ในแต่ละแอป ภาพนี้บอกว่าแพลตฟอร์มจริงมีหลายชั้น ความปลอดภัย ตัวคุมขั้นตอน การแปลงข้อมูล event และการตรวจดู ทั้งหมดต้องออกแบบด้วยกัน และตอนนี้มีผู้ใช้รายใหม่คือ AI agent ที่จะเรียก API บ่อยกว่าและคาดเดายากกว่าแอปมือถือ คำถามจึงเปลี่ยนจาก "มี API ไหม" เป็น "สถาปัตยกรรมทำงานแบบแพลตฟอร์มได้หรือยัง"

### ทำพรุ่งนี้
หัวหน้าทีม integration เลือกหนึ่ง journey แล้วนับว่าขั้นตอนเดียวกันถูกเขียนซ้ำในกี่ช่องทาง

---

## เจาะลึก
### โครงของต้นฉบับ
API consumers (6) → API management (WAF and DDoS · API gateway · 6 ความสามารถ) → Platform capabilities (Identity and security · Orchestration and process · Integration layer · Event streaming platform · Observability & governance) → Service mesh (Istio + 5) → Domain services (8 บริการ แต่ละตัว owns its data) → Five stages of maturity ดูถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The front door looks modern. The rest of the house hasn't changed. | วัดความพร้อมจากจำนวนการต่อตรง ไม่ใช่จำนวน API ใน catalogue (ความเห็น) |
| Identity and security… not something to add at the end | agent ต้องมีตัวตนของตัวเอง แยกจากผู้ใช้ (อนุมาน) |
| In payments, this is where most of the real effort sits | งบ integration ต้องตั้งแยกและมากพอ (ความเห็น) |
| Agents use governed APIs safely (ขั้น 5) | MCP ควรวางบน API ที่กำกับแล้ว ไม่ใช่ต่อตรง core (อนุมาน) |

### มุมวิพากษ์
- ภาพครบมาก แต่ไม่บอกลำดับว่าควรสร้างชั้นไหนก่อน
- ไม่มีต้นทุนหรือจำนวนคนที่ต้องใช้ดูแลแพลตฟอร์ม
- Domain services "owns its data" ต้องมีเจ้าของธุรกิจจริง ภาพไม่ได้พูดถึงคน

### นำไปใช้
- **หัวหน้าสถาปัตยกรรม** · ตัดสินว่า journey ไหนย้ายเข้า orchestration ก่อน · วัดจำนวนการต่อตรงที่ลดลง (ต้องวัดก่อน)
- **ทีมความปลอดภัย** · ตัดสินตัวตนและสิทธิ์ของ agent · วัดสัดส่วนการเรียก API ที่ผ่าน policy check
- **ทีม event** · ตัดสิน schema ของ event สำคัญ · วัดจำนวน event contract ที่พังโดยไม่รู้ตัว

### คนฟังอาจถาม
1. มี gateway แล้วยังไม่พอหรือ → gateway คุมทางเข้า ไม่ได้คุมขั้นตอนหรือการต่อระบบข้างหลัง
2. ทำไม agent ต่างจากแอป → เรียกบ่อยกว่า ลำดับการเรียกคาดเดายาก และอาจถูกหลอกด้วยข้อความ
3. เริ่มตรงไหน → identity กับ observability ก่อน เพราะทุกชั้นใช้ (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Point-to-point integration | ระบบต่อกันตรงทีละคู่ | สายไฟพันกัน | แก้ที่เดียวกระทบหลายที่ | แอปเรียกระบบบัตรตรง | เพิ่มช่องทางทีไรต่อใหม่ทุกครั้ง |
| Saga coordinator | ตัวคุมขั้นตอนหลายระบบที่ย้อนกลับได้ถ้าพังกลางทาง | ทำทีละขั้น พังก็ถอย | ธุรกรรมข้ามระบบไม่ค้างครึ่งทาง | จองวงเงินแล้วยกเลิกถ้า AML ไม่ผ่าน | ลืมเขียนขั้นย้อนกลับ |
| Change data capture (CDC) | ดึงการเปลี่ยนแปลงจากฐานข้อมูล core ส่งเป็น event | จับทุกการเปลี่ยนแล้วประกาศ | ระบบอื่นรู้ทันทีโดยไม่ต้องถาม core | ยอด CASA เปลี่ยน | ใช้แทน event ทางธุรกิจที่มีความหมาย |
| Schema registry | ที่เก็บสัญญารูปแบบของ event | ทะเบียนแบบฟอร์ม | event ไม่พังเงียบ | เวอร์ชัน payment event | เปลี่ยน field โดยไม่ลงทะเบียน |
| Service mesh | ชั้นคุมการเรียกระหว่างบริการ | ตำรวจจราจรระหว่างบริการ | zero-trust และ tracing ทั่วระบบ | mTLS east-west | ใช้ก่อนมีบริการมากพอ |
**คำที่มีอยู่แล้ว:** [[glossary#API Gateway]] — เป็นแค่ประตูหน้า

## ทบทวนความจำ
1. ห้าชั้นความสามารถของแพลตฟอร์ม → Identity and security · Orchestration and process · Integration layer · Event streaming platform · Observability & governance
2. ห้าขั้นความพร้อม → Point-to-point → API gateway → Managed APIs → Integrated platform → AI-ready platform
3. ทำไม agent ต้องผ่าน API ที่กำกับ → เรียกบ่อยกว่าและคาดเดายากกว่าแอป
4. Domain service ที่ดีมีลักษณะอะไร → owns its data
5. คำถามจริงตามภาพ → "Can your architecture operate as a platform?"

## เชื่อมโยง
- [[2026-12-15-core-banking-ea-strategy]] — journey ย้ายออกจาก core ต้องมีชั้น orchestration นี้รองรับ
- [[2026-12-02-agent-evolution-mcp-api-identity]] — MCP บน API และ agent มีตัวตนของตัวเอง
- [[2026-11-17-integration-to-autonomous-orchestration]] — รางก่อนสมอง: API, event, data contract, observability
- [[2026-12-03-core-banking-to-ai-first-banking]] — ห่อ core ด้วย API ก่อนแยก

## ภาคผนวก
### โครงสร้างภาพ
หัวน้ำเงิน ชื่อเรื่องซ้าย ป้าย ENTERPRISE ARCHITECTURE ขวา · แถบชั้นตามแนวตั้งซ้าย: API consumers · API management · Platform capabilities · Service mesh · Domain services · ห้าคอลัมน์สีในชั้น platform (แดง ม่วง น้ำเงิน ส้ม เขียว) เส้นประเขียว telemetry จากทุกบริการ · ล่าง: ห้าขั้นความพร้อมไล่สีแดงถึงน้ำเงิน และแถบ THE REAL QUESTION
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ภาพเป็นสถาปัตยกรรมอ้างอิง ไม่มีตัวเลขให้ตรวจ ชื่อมาตรฐาน (OAuth 2.0, OIDC, ISO 20022, ISO 8583) เป็นมาตรฐานที่มีอยู่จริง | ⚠️ ไม่ได้ค้นในรอบนี้ | ภาพต้นฉบับ |
### แหล่งอ้างอิง
- โพสต์และภาพที่ผู้ใช้แนบ ผู้เขียนไม่ระบุ (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: API Management, Integration and Orchestration · Why a modern banking API platform is far more than an API gateway · ENTERPRISE ARCHITECTURE · Banking platform reference view
- API consumers: Mobile apps (Native iOS and Android) · Web channels (Internet banking, BFF) · Open banking partners (TPPs, PSD2 and FAPI) · Fintech ecosystem (Embedded finance, BaaS) · Internal applications (Branch, operations, CRM) · AI assistants and agents (Tool calls via governed APIs)
- API management: WAF and DDoS protection · API GATEWAY (Routing • Throttling • Token validation • Transformation • Caching) · Developer portal (Docs, sandbox, API keys) · API catalogue (Discover, version, retire) · API monetisation (Plans, metering, billing) · API federation (Multi-gateway, multi-cloud) · Policy manager (Security, quota, mediation) · API analytics (Usage, latency, errors) · Authenticated, policy-checked calls
- IDENTITY AND SECURITY: Identity provider (IdP) · OAuth 2.0 / OIDC · JWT validation · mTLS, certificate-bound · Consent management · Secrets vault and HSM
- ORCHESTRATION AND PROCESS: Workflow orchestration · Business process engine (BPMN) · Business rules engine (DMN) · Case management · Saga coordinator · Human task inbox and SLAs
- INTEGRATION LAYER: Enterprise integration services · Data transformation · Message mediation · Intelligent routing · Protocol adapters · ISO 20022 · ISO 8583 · SOAP · MQ · SFTP
- EVENT STREAMING PLATFORM: Kafka cluster (brokers, partitions, replication) · Event bus (domain topics, publish / subscribe) · CASA · Loans · Payments · Cards · Trade · Change data capture (CDC) from core · Stream processing (fraud, limits, alerts) · Schema registry (contracts, versioning)
- OBSERVABILITY & GOVERNANCE: OpenTelemetry collector · AIOps (anomaly detection) · Grafana dashboards · SIEM (security events) · SLOs and alerting · API audit and governance · Telemetry from every service
- Service mesh: Istio service mesh (Sidecar proxies, control plane) · Service discovery (Dynamic endpoints) · Traffic policies (Canary, retries, timeouts) · mTLS east-west (Zero-trust between services) · Distributed tracing (End-to-end request view) · Circuit breaking (Contain failures early) · Service-to-service calls
- Domain services: CASA services (Accounts, balances) · Loans services (Origination, servicing) · Payments services (ISO 20022, real-time) · Cards services (Issuing, authorisation) · Trade finance services (LCs, guarantees) · CRM services (Customer 360, leads) · AML services (Monitoring, screening) · KYC services (Onboarding, refresh) · Owns its data
- FROM GATEWAY TO PLATFORM: FIVE STAGES OF MATURITY: 1 Point-to-point (Every link hand-built) · 2 API gateway (Security and routing at the edge) · 3 Managed APIs (Catalogue, portal, policies, analytics) · 4 Integrated platform (Orchestration, integration, events) · 5 AI-ready platform (Agents use governed APIs safely)
- THE REAL QUESTION: Not "Do you have APIs?" but "Can your architecture operate as a platform?"

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `what happens behind the gateway?` — แปล: ข้างหลัง gateway มีอะไร
2. `The front door looks modern. The rest of the house hasn't changed.` — แปล: ประตูหน้าใหม่ บ้านยังเหมือนเดิม
3. `a customer journey spanning five products is not rebuilt in every channel` — แปล: journey ไม่ต้องสร้างใหม่ทุกช่องทาง
4. `They will call your APIs far more often, and far less predictably` — แปล: agent เรียกบ่อยกว่าและคาดเดายากกว่า

**อ้างตรง:** "Can your architecture operate as a platform?"
**อ้างอิง:** ผู้เขียนไม่ระบุ · API Management, Integration and Orchestration · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
