---
title: Agent Delegation Architecture — ส่งงาน ไม่ส่งกุญแจทั้งพวง
source: "Agent Delegation Architecture — Safe propagation of authority across autonomous agents" (ภาพ + โพสต์ LinkedIn, Enterprise Architecture Practitioner Series) — ผู้เขียนไม่ระบุ — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#multi-agent, #AI-governance, #identity, #least-privilege, #CloudOps]
related: [[2026-12-03-agent-policy-decision-point]], [[2026-12-03-enterprise-ready-ai-agent]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-11-24-four-agentic-loops]], [[2026-12-03-digital-twin-simulation-agent]], [[2026-12-03-ai-agent-security-control-map]], [[2026-12-13-agent-reasoning-vs-privileged-execution]]
---

# Agent Delegation Architecture — ส่งงาน ไม่ส่งกุญแจทั้งพวง

**Infographic:** [agent-delegation-infographic.html](../assets/agent-delegation-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/agent-delegation-infographic.html)

**Replica:** [agent-delegation-replica.html](../assets/agent-delegation-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/agent-delegation-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** เมื่อ agent ตัวหนึ่งส่งงานต่อให้อีกตัว ตัวที่รับงานควรได้อำนาจแค่ไหน และจะกันไม่ให้สิทธิ์ขยายตัวไปเรื่อย ๆ ได้อย่างไร

## เข้าใจใน 2 นาที
คืนแคมเปญลดราคาของร้านค้าออนไลน์ ระบบชำระเงินเริ่มช้า agent หัวหน้าทีม SRE รับเหตุ แล้วส่งงานต่อให้ agent วินิจฉัยไปดู log และสถานะ pod ใน Kubernetes ถ้า agent วินิจฉัยได้สิทธิ์เท่าหัวหน้า มันอาจ "ช่วย" restart ระบบเองกลางแคมเปญ หรือส่งงานต่อให้ agent ตัวอื่นที่ไม่มีใครรู้จัก (ตัวอย่างสมมติ)

แก่นของภาพคือ ส่งงาน ไม่ส่งสิทธิ์ทั้งชุด ทุกครั้งที่ส่งงานต่อคือด่านความไว้ใจใหม่ที่ต้องตรวจอีกรอบ และสิทธิ์ต้องเท่าเดิมหรือแคบลงเท่านั้น เหมือนหนังสือมอบอำนาจที่ระบุว่าทำเรื่องอะไร กับทรัพย์สินไหน หมดอายุเมื่อไร และมอบต่อได้หรือไม่ token (บัตรผ่านดิจิทัลที่ระบบออกให้) ในภาพก็ทำหน้าที่เป็นหนังสือมอบอำนาจฉบับนั้น

### 3 เรื่องที่ต้องจำ
1. **สิทธิ์แคบลงทุกทอด** — ผู้ใช้มีขอบเขตหนึ่ง orchestrator (agent ที่วางแผนและแจกงาน) ได้ไม่เกินนั้น specialist ได้แคบกว่า และ agent วินิจฉัยได้แค่อ่าน สิทธิ์ที่ใช้ได้จริงคือส่วนที่ซ้อนกันของทุกเงื่อนไข · *ในฉากของเรา:* agent วินิจฉัยอ่าน log และ metrics ได้ แต่แก้ production ไม่ได้
2. **ทุกทอดผ่านด่านและได้บัตรใหม่** — delegation gateway (ด่านกลางที่ตรวจทุกการส่งงาน) ยืนยันตัวตน ตรวจ policy แล้วออก token อายุสั้นที่ระบุผู้รับ ขอบเขต วันหมดอายุ และจำนวนทอดที่ส่งต่อได้ · *ในฉากของเรา:* token ของ agent วินิจฉัยใช้ได้กับ namespace ของระบบชำระเงิน หมดอายุใน 15 นาที และห้ามส่งต่อ
3. **แยกวินิจฉัย อนุมัติ ลงมือ และตรวจผล** — ตัวที่หาสาเหตุไม่ใช่ตัวที่แก้ การแก้ต้องผ่านคนอนุมัติ และใช้ได้แค่ runbook ที่อนุมัติไว้ แล้วมีอีกตัวตรวจว่าฟื้นจริง ทุกทอดถูกบันทึกและเพิกถอนได้ · *ในฉากของเรา:* วิศวกรเวรอนุมัติให้ agent แก้ไข scale ระบบชำระเงินตาม runbook เดียว แล้ว agent ตรวจผลดู error rate กลับสู่ปกติก่อนปิดเหตุ

**คำช่วยจำ:** แคบลงทุกทอด · ทุกทอดมีบัตรใหม่ · คนหา คนอนุมัติ คนทำ คนตรวจ แยกกัน

### ระวัง
- "15 นาที" และระดับสิทธิ์ในภาพเป็นตัวอย่าง ต้องตั้งตามความเสี่ยงของงานจริง
- กติกาสิทธิ์ต้องบังคับนอกโมเดล ถ้าเขียนไว้ใน prompt ว่า "ห้ามแก้ production" ยังไม่นับเป็นการควบคุม

### เล่าต่อใน 1 นาที
> เวลา agent ส่งงานต่อกัน อย่าส่งกุญแจทั้งพวงไปด้วยครับ คืนแคมเปญที่ระบบชำระเงินช้า agent หัวหน้าส่งงานให้ agent วินิจฉัยไปดู log เรื่องแรก สิทธิ์ต้องแคบลงทุกทอด ตัววินิจฉัยอ่านได้อย่างเดียว เรื่องที่สอง ทุกการส่งต่อต้องผ่านด่านที่ออกบัตรอายุสั้น ระบุว่าใช้กับอะไร หมดเมื่อไร และห้ามส่งต่อ เรื่องสุดท้าย คนหาสาเหตุ คนอนุมัติ คนแก้ และคนตรวจ ต้องแยกกัน เหมือนหนังสือมอบอำนาจที่เขียนเรื่อง วงเงิน และวันหมดอายุไว้ชัด

### ทำพรุ่งนี้
ทีม platform เลือกงาน multi-agent หนึ่งเส้น แล้ววาดว่าแต่ละทอดส่งงานอะไร ได้สิทธิ์อะไร หมดอายุเมื่อไร และส่งต่อได้กี่ทอด

---

## เจาะลึก
### โครงของต้นฉบับ
หกส่วน: 1 Reference architecture (User → Orchestrator → Delegation Gateway → Specialist → Tool Gateway → Enterprise Resources พร้อม registry, IdP, policy engine, token exchange, audit) · 2 Lifecycle แปดขั้น · 3 Authority attenuation · 4 Delegation contract แปดช่อง · 5 CloudOps in action · 6 Mandatory guardrails หกข้อ (ป้ายครบในส่วนถ้อยคำจากต้นฉบับ)

| ทอด | ได้อะไร | ห้ามอะไร |
|---|---|---|
| Orchestrator | read / write / execute ภายในขอบเขตผู้ใช้ | เกินขอบเขตผู้ใช้ |
| Specialist | read / write ตามงานที่รับ | execute นอกงาน |
| Diagnostic | read only | แก้ทรัพยากร |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Effective authority is the intersection of… | สิทธิ์จริง = ส่วนซ้อนของสิทธิ์ผู้ใช้ สิทธิ์ที่มอบต่อได้ ความสามารถผู้รับ ขอบเขตงาน และ policy **(เรียบเรียง)** |
| Every delegation is a new trust boundary | ไม่เชื่อ token ของทอดก่อนโดยอัตโนมัติ ต้องแลก token ใหม่ทุกทอด **(อนุมาน)** |
| Prevent cycles · Redelegation limit | กันวงส่งงานไม่รู้จบ และจำกัดความเสียหายเมื่อ agent ถูกหลอก **(เรียบเรียง)** |
| The policy layer determines what is permitted | ตรงกับ "agent เสนอ กติกาตัดสิน" และ PDP ในโน้ตคู่กัน **(ความเห็น)** |

### มุมวิพากษ์
- ภาพไม่พูดถึงต้นทุนความหน่วงของการแลก token ทุกทอด งานที่ต้องตอบไวต้องออกแบบ cache หรือ token ที่ยาวขึ้นเล็กน้อย **(ความเห็น)**
- มาตรฐานติดตามสายการมอบหลายทอดยังเป็นร่าง RFC 8693 มีแค่ act claim ส่วนการตรวจสายต่อเนื่องยังเป็น Internet-Draft
- ภาพใช้ CloudOps เป็นตัวอย่าง งานธุรกิจ (เงิน ลูกค้า) ต้องเพิ่มเกณฑ์อนุมัติตามวงเงินด้วย **(ความเห็น)**
- โพสต์ไม่มีตัวเลขหรือกรณีจริงที่ตรวจได้

### นำไปใช้
- **หัวหน้า platform / IAM** · ตัดสินรูปแบบ delegation contract และใครออก token · วัดสัดส่วนการส่งงานที่มี token เฉพาะทอด (เป้า 100%)
- **SRE lead** · ตัดสิน runbook ที่ agent แก้ไขใช้ได้และผู้อนุมัติ · วัดเวลาตั้งแต่เกิดเหตุถึงอนุมัติ และจำนวนการแก้ที่ไม่มีใบอนุมัติ (เป้าศูนย์)
- **Security** · ตัดสินจำนวนทอดสูงสุดและอายุ token ตามระดับความเสี่ยง · วัดเวลาเพิกถอน token ทั้งสายเมื่อเกิดเหตุ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"ให้ agent ใช้ service account ตัวเดียวไม่ง่ายกว่าหรือ"** — ง่ายกว่าแต่ทุกตัวได้สิทธิ์เท่ากัน ถ้าตัวหนึ่งถูกหลอก ความเสียหายลามทั้งระบบ
- **"มีมาตรฐานรองรับไหม"** — มี OAuth 2.0 Token Exchange (RFC 8693) สำหรับแลก token และระบุผู้กระทำ ส่วนการตามสายหลายทอดยังเป็นร่าง
- **"เริ่มยังไง"** — แยก agent วินิจฉัยให้อ่านได้อย่างเดียวก่อน แล้วค่อยเพิ่มด่านอนุมัติสำหรับ agent แก้ไข

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Delegation gateway | ด่านกลางที่ตรวจตัวตน ประเมิน policy ลดสิทธิ์ และออก token ให้ทุกการส่งงานระหว่าง agent | นายทะเบียนที่ประทับตราหนังสือมอบอำนาจ | ทุกการส่งงานตรวจและบันทึกได้ที่จุดเดียว | orchestrator ขอส่งงานวินิจฉัย ด่านออก token อ่านอย่างเดียว | agent ส่งงานกันตรงโดยข้ามด่าน |
| Authority attenuation | การที่สิทธิ์เท่าเดิมหรือแคบลงในทุกทอดของการส่งงาน | ยิ่งมอบต่อ ยิ่งทำได้น้อยลง | จำกัดความเสียหายเมื่อ agent ทอดปลายผิดพลาด | execute → read/write → read only | ทอดหลังขอสิทธิ์เพิ่มแล้วได้ |
| Delegation contract | ข้อมูลที่ต้องมีในทุกการส่งงาน: ผู้ถูกกระทำแทน ผู้ส่ง งาน action ขอบเขต ผู้รับ อายุ จำนวนทอด trace และสถานะอนุมัติ | หนังสือมอบอำนาจ | ตรวจย้อนได้ว่าใครให้ใครทำอะไรในนามใคร | token หมดใน 15 นาที ส่งต่อได้ 0 ทอด | ไม่มี trace ID จึงต่อสายเหตุการณ์ไม่ได้ |
| Token exchange | การแลก token เดิมเป็น token ใหม่ที่ขอบเขตแคบลงและระบุผู้กระทำ | แลกบัตรผ่านใหญ่เป็นบัตรเข้าห้องเดียว | ไม่ต้องแจก credential หลักให้ agent ทุกตัว | ใช้ RFC 8693 แลก token ของ orchestrator ให้ specialist | ส่ง token เดิมต่อทั้งใบ |
| Redelegation limit | จำนวนทอดสูงสุดที่ส่งงานต่อได้ | ห้ามมอบอำนาจช่วง | กันสายส่งงานยาวจนไม่มีใครควบคุม | agent วินิจฉัยส่งต่อได้ 0 ทอด | ไม่ตั้ง ทำให้เกิดวงวน |
| Execution lineage | สายบันทึกตั้งแต่คำขอของผู้ใช้จนถึงการกระทำสุดท้ายผ่านทุก agent | ใบส่งต่อเรื่องที่มีลายเซ็นทุกโต๊ะ | ตอบ audit และสืบเหตุได้ครบ | trace ID เดียวจาก incident ถึง runbook | log แยกระบบ ต่อกันไม่ได้ |

**คำที่มีอยู่แล้ว:** [[glossary#Delegation of authority (DoA)]] — แนวคิดเดียวกันฝั่งคน ที่นี่ใช้กับ agent · [[glossary#Agent identity]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Policy-as-code]]

## ทบทวนความจำ
1. หลักของการส่งงานระหว่าง agent คืออะไร → ส่งงาน ไม่ส่งสิทธิ์ทั้งชุด
2. สิทธิ์ของทอดถัดไปเทียบกับทอดก่อนเป็นอย่างไร → เท่าเดิมหรือแคบลง ไม่ขยาย
3. token ของแต่ละทอดต้องระบุอะไร → ผู้รับ ขอบเขต action อายุ จำนวนทอดที่ส่งต่อได้ trace ID
4. ในเหตุ CloudOps ทำไมต้องแยก agent วินิจฉัยกับ agent แก้ไข → ตัวหาสาเหตุอ่านอย่างเดียว การแก้ต้องผ่านคนอนุมัติและใช้ runbook เดียว
5. กับดักที่พบบ่อยคืออะไร → ใช้ service account ร่วมหรือเขียนกติกาใน prompt แทนการบังคับนอกโมเดล

## เชื่อมโยง
- [[2026-12-03-agent-policy-decision-point]] — ภาพคู่กันในซีรีส์เดียวกัน: delegation gateway ส่งคำถามให้ PDP ตัดสิน
- [[2026-12-03-enterprise-ready-ai-agent]] — Agent Identity, Tool Registry, Approval Queue ในห้าวง คือชิ้นส่วนที่ delegation ใช้
- [[2026-12-02-agent-evolution-mcp-api-identity]] — Identity → Policy → Tool → Action → Audit ขยายเป็นหลายทอด
- [[2026-11-16-ai-agent-reference-architecture]] — policy นอกโมเดลและลงมือแบบย้อนได้
- [[2026-12-03-core-banking-to-ai-first-banking]] — scoped, audited actions ในธนาคารใช้หลักเดียวกัน
- [[2026-11-24-four-agentic-loops]] — loop แบบ event-driven ต้องมีการส่งงานต่อที่คุมสิทธิ์
- [[2026-12-03-digital-twin-simulation-agent]] — เมื่อ agent ส่งงานต่อให้ agent อื่น สิทธิ์ต้องแคบลง
- [[2026-12-03-ai-agent-security-control-map]] — สิทธิ์ที่ส่งต่อกันต้องแคบลง กันการสืบทอดสิทธิ์เกิน
- [[2026-12-13-agent-reasoning-vs-privileged-execution]] — สิทธิ์แคบลงทุกทอด แยกวินิจฉัย อนุมัติ แก้ ตรวจ (CloudOps เหมือนกัน)

## ภาคผนวก
### โครงสร้างภาพ
ภาพแนวตั้งโทนน้ำเงินกรมท่า หกแผงมีหัวแถบเข้มและเลขในวงกลม แผง 1 เป็น flow ซ้ายไปขวามีบริการสี่กล่องด้านบนและกล่องประ Audit ด้านล่าง แผง 2 การ์ดแปดใบสองแถว แผง 3 กรวยสี่ชั้น แผง 4 ตารางแปดแถว แผง 5 หกขั้นมีลูกศร (ส้มสำหรับเหตุและคนอนุมัติ เขียวสำหรับตรวจผล) แผง 6 การ์ดหกใบ ท้ายเป็นแถบคำขวัญ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| OAuth token exchange ใช้แลก token และระบุผู้กระทำแบบ delegation ได้ | ✅ ยืนยัน (RFC 8693 ม.ค. 2020 มี actor_token และ act claim) | มาตรฐาน — [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693) |
| การตามสายมอบหลายทอดยังไม่มีมาตรฐานสมบูรณ์ | ✅ ยืนยัน (ร่าง SPICE actor chain ระบุว่า RFC 8693 ไม่กำหนดการตรวจสายต่อเนื่อง) | Internet-Draft — [draft-mw-spice-actor-chain](https://datatracker.ietf.org/doc/html/draft-mw-spice-actor-chain) |
| A2A, MCP, OpenTelemetry เป็นชิ้นส่วนที่ใช้ได้ | ⚠️ ความเห็นของผู้เขียน ยังไม่ได้ตรวจสถานะล่าสุดของแต่ละตัว | โพสต์ต้นฉบับ |

### แหล่งอ้างอิง
- Agent Delegation Architecture (ภาพ + โพสต์ LinkedIn) — ผู้เขียนไม่ระบุ · RFC 8693 · draft-mw-spice-actor-chain

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: AGENT DELEGATION ARCHITECTURE · Safe propagation of authority across autonomous agents
- 1 REFERENCE ARCHITECTURE: Agent Registry (Discover, manage and version agents) · Identity Provider (Agent and user identity, authentication and trust) · Policy Engine (Evaluate policies, scopes and constraints) · Token Exchange Service (Issue scoped, short-lived credentials for delegation) · User / Business Request → Orchestrator Agent (Plan, delegate and coordinate) → Delegation Gateway (Enforce policy, attenuate authority and issue scoped credentials) → [Scoped, short-lived credential] → Specialist Agent (Perform domain task within delegated scope) → Tool Gateway (Secure, policy-enforced access to tools and APIs) → Enterprise Resources (Cloud & Infrastructure · Applications & APIs · Data & Observability · IT Operations (CloudOps)) · Audit, Trace & Revocation (End-to-end trace, delegation lineage, policy decisions and credential revocation)
- 2 DELEGATION LIFECYCLE: 1 Discover · 2 Authenticate · 3 Authorize · 4 Issue Token · 5 Execute · 6 Validate · 7 Audit · 8 Expire / Revoke
- 3 AUTHORITY ATTENUATION: User: authorized scope · Orchestrator: read / write / execute · Specialist: read / write · Diagnostic: read only · No privilege expansion at any hop.
- 4 DELEGATION CONTRACT: Subject + Actor · Task ID · Allowed Actions · Resource Scope · Audience + Expiry (e.g., specialist agent, expires in 15 minutes) · Redelegation Limit (e.g., 0, 1, 2) · Trace ID · Approval Status (e.g., pending, approved, denied)
- 5 CLOUDOPS IN ACTION: Incident → SRE Orchestrator → Diagnostic Agent (Read logs / pods) → Human Approval → Remediation Agent (Approved runbook only) → Recovery Validation
- 6 MANDATORY GUARDRAILS: Least privilege · Verify every hop · Deny by default · Bound scope and lifetime · Prevent cycles · Audit and revoke
- ท้าย: Delegate tasks, not unrestricted privileges. · ENTERPRISE ARCHITECTURE PRACTITIONER SERIES

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `what authority should Agent B receive?` — แปล: agent B ควรได้อำนาจแค่ไหน
2. `Every delegation is a new trust boundary` — แปล: ทุกการมอบงานคือเขตความไว้ใจใหม่
3. `delegate the task, not the entire permission set` — แปล: มอบงาน ไม่มอบสิทธิ์ทั้งชุด
4. `Enforce least privilege outside the LLM` — แปล: บังคับสิทธิ์น้อยที่สุดนอกโมเดล
5. `how reliably it operates within authorized boundaries` — แปล: วัดความเป็นอิสระด้วยการอยู่ในขอบเขตได้สม่ำเสมอ

**อ้างตรง:** "Delegate tasks, not unrestricted privileges."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Agent Delegation Architecture (Enterprise Architecture Practitioner Series) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03
