---
title: แยกการคิดของ agent ออกจากสิทธิ์ลงมือ — Intelligence ≠ Authority (Zero Trust ตาม NIST SP 800-207)
source: "Separating Agent Reasoning from Privileged Execution" — Enterprise Architecture Practitioner Series (ผู้เขียนไม่ระบุในภาพ) — LinkedIn post + infographic (แนบโดยผู้ใช้)
captured: 2026-12-13
type: infographic
tags: [#agentic-AI, #zero-trust, #AI-governance, #agent-harness, #CloudOps]
related: [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-12-03-agent-delegation-architecture]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]], [[2026-12-13-defense-in-depth-autonomous-agents]], [[2026-12-13-governed-autonomy-agent-orchestration-manager]], [[2026-12-13-ai-driven-adaptive-backfill]], [[2026-12-15-agentic-orchestration-when-not-to]]
---

# แยกการคิดของ agent ออกจากสิทธิ์ลงมือ — agent รู้ว่าต้องทำอะไร ไม่ได้แปลว่าควรถือกุญแจ

**Replica TH8 theme:** [2026-12-13-agent-reasoning-execution-th8.html](../assets/2026-12-13-agent-reasoning-execution-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-reasoning-execution-th8.html)

**Infographic:** [2026-12-13-agent-reasoning-execution-infographic.html](../assets/2026-12-13-agent-reasoning-execution-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-reasoning-execution-infographic.html)

## คำถาม
ถ้าให้ AI agent ดูแลระบบ production ได้ ทำไมไม่ให้สิทธิ์ admin ไปเลย และถ้าไม่ให้ agent จะทำงานได้อย่างไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** คืนแคมเปญ 11.11 ของร้านค้าออนไลน์ไทยแห่งหนึ่ง ระบบตะกร้าสินค้าเริ่มช้าเพราะ CPU เต็ม SRE agent ตรวจ telemetry แล้วเสนอให้ขยาย deployment จาก **3 เป็น 5 replica** คำถามคือ agent ควรสั่ง `kubectl` เองด้วยสิทธิ์ cluster-admin หรือส่งข้อเสนอให้ระบบอื่นตัดสินและลงมือ

**แก่น:** ความฉลาดกับอำนาจเป็นคนละเรื่อง agent คิดและเสนอได้ แต่ไม่ถือสิทธิ์ถาวร ระบบแยกเป็นสามระนาบหลัก **Reasoning (คิด ไม่มีสิทธิ์) → Zero Trust Control (ตัดสิน) → Privileged Execution (ลงมือด้วยสิทธิ์ชั่วคราว)** แล้วมีผู้ตรวจอิสระยืนยันผล และ audit ที่แก้ไม่ได้

### 3 เรื่องที่ต้องจำ
1. **Agent ส่ง "ข้อเสนอที่มีโครง" ไม่ส่งคำสั่ง shell** — ข้อเสนอบอก what · where · why · scope เช่น "scale checkout จาก 3 เป็น 5 เพราะ CPU 92%" ระบบตรวจได้ทีละช่อง agent ไม่มี standing admin credentials
2. **ระนาบควบคุมตัดสินแยกจาก agent** — ตรวจตัวตน agent, policy engine ตรวจกฎ, ประเมินความเสี่ยง (blast radius, change window), อนุมัติแบบจำกัดขอบเขต ในฉาก: ช่วง replica ที่อนุญาตคือ 3–8 อยู่ในช่วงคืนแคมเปญที่เปิดให้เปลี่ยนได้ จึงอนุมัติ
3. **Broker ลงมือด้วยสิทธิ์อายุสั้น แล้วมีคนอื่นตรวจผล** — execution broker ขอ JIT credential เฉพาะงาน สั่งผ่าน PEP/gateway ใน sandboxed worker เสร็จแล้วถอนสิทธิ์ ผู้ตรวจอิสระเช็กว่าบริการฟื้นและนิ่งที่ 5 replica จริง ไม่เชื่อรายงานของ agent เอง

### ระวัง
แยกระนาบแล้วช้าลงและซับซ้อนขึ้น ถ้าทุกงานเล็กต้องรออนุมัติ ทีมจะหาทางลัด ต้องแบ่งระดับความเสี่ยงให้งานเสี่ยงต่ำผ่านอัตโนมัติ

### เล่าต่อใน 1 นาที
"agent ฉลาดพอจะรู้ว่าต้อง scale ระบบ แต่ไม่ควรถือสิทธิ์ cluster-admin หลักคือแยกสามส่วน agent คิดแล้วเสนอเป็นแบบฟอร์ม ระบบกลางตรวจตัวตน กฎ และความเสี่ยงแล้วอนุมัติเฉพาะงานนั้น จากนั้นตัวลงมือขอสิทธิ์ชั่วคราว ทำเสร็จก็ถอน แล้วมีผู้ตรวจแยกต่างหากเช็กว่าระบบฟื้นจริง ทุกขั้นบันทึกไว้แก้ไม่ได้ ผลคือ agent ทำงานได้เร็ว แต่ไม่มีวันมีกุญแจทั้งพวง"

### ทำพรุ่งนี้
เลือก agent หรือ automation หนึ่งตัวที่แตะระบบ production แล้วเขียนว่ามันใช้ credential ของใคร อายุเท่าไร และถ้าถูกหลอกด้วย prompt injection จะทำอะไรได้บ้าง

## เจาะลึก

### โครงของต้นฉบับ
- สามระนาบ: Reasoning (Intent · Context · Planning · Structured Action Proposal · No standing admin credentials) → Proposal gateway → Zero Trust Control (Identity verification · Policy Engine · Risk evaluation · Approval · Policy Administrator) → Execution gateway → Privileged Execution (PEP/Tool gateway · Execution broker · Scoped JIT credentials · Sandboxed workers · Cloud/K8s/ITSM APIs)
- แถบ Independent Verification & Immutable Audit Feedback
- หกขั้น: Propose → Authenticate → Authorize → Execute → Verify → Revoke
- ตาราง NIST SP 800-207 (PE · PA · PEP) · ตัวอย่าง CloudOps สามขั้น · Safeguards หกข้อ
- ปิดด้วย "Intelligence ≠ Authority"
- โพสต์เพิ่มระนาบที่ 4 (Independent Verification) และ 5 (Governance & Audit) แยกจากกัน

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Treat agent-generated plans as untrusted proposals | เหมือนใบขอเบิกที่ต้องมีคนเซ็น ไม่ใช่เช็คเงินสด (ความเห็น) |
| Isolate execution credentials from model context | credential ไม่เคยเข้า prompt จึงรั่วผ่าน prompt injection ไม่ได้ (อนุมาน) |
| Bind approvals to precise actions and parameters | อนุมัติ "scale เป็น 5" ไม่ใช่อนุมัติ "แก้ deployment" |
| ไม่ได้ต้องการลด autonomy แต่ให้ governable, observable, accountable | ตรงกับหลัก "agent เสนอ กฎตัดสิน" ที่ TH8 ใช้ (ความเห็น) |

### เทียบให้เห็นในฉากเดียว (ตัวอย่างสมมติ)
| ขั้น | ทำอะไร | ในคืน 11.11 |
|---|---|---|
| Propose | agent ส่งข้อเสนอ | scale checkout 3 → 5 เหตุ CPU 92% |
| Authenticate | ตรวจตัวตนและความครบของคำขอ | agent ID ถูกต้อง คำขอไม่ถูกแก้ระหว่างทาง |
| Authorize | ตรวจกฎและความเสี่ยง | อยู่ในช่วง 3–8 และ change window คืนแคมเปญ → อนุมัติ |
| Execute | broker ลงมือผ่าน PEP | credential อายุ 10 นาที ใช้ได้กับ deployment นี้เท่านั้น |
| Verify | ผู้ตรวจอิสระเช็กผล | latency กลับปกติ pod 5 ตัว healthy |
| Revoke | ถอนสิทธิ์ ปิด session | credential หมดอายุ บันทึก audit ครบ |

### มุมวิพากษ์
- **NIST SP 800-207 เขียนเพื่อการเข้าถึงทรัพยากร ไม่ได้เขียนเพื่อ agent โดยตรง** — การ map PE/PA/PEP มาใช้กับ agent เป็นการประยุกต์ของผู้เขียน ใช้ได้ดีแต่ไม่ใช่ข้อกำหนดของ NIST
- **ภาพไม่พูดถึงต้นทุนและ latency** — งานด่วนตอนระบบล่มอาจรอขั้นอนุมัติไม่ได้ ต้องมี playbook ที่อนุมัติไว้ล่วงหน้า
- **ผู้ตรวจอิสระต้องรู้ว่า "สำเร็จ" คืออะไร** — ถ้าไม่มี postcondition ที่เขียนไว้ ผู้ตรวจก็ตรวจได้แค่ว่าคำสั่งรันผ่าน
- **ข้อดีที่ชัด** — ลด blast radius ของ prompt injection เพราะ agent ไม่มีสิทธิ์จริงให้ถูกหลอกใช้

### นำไปใช้
- **หัวหน้า SRE / platform** · ตัดสินว่างานไหนผ่านอัตโนมัติ งานไหนต้องคนอนุมัติ · วัดจำนวน standing credential ที่ agent ถืออยู่ (เป้า 0)
- **ทีม security** · ตัดสินกฎใน policy engine และอายุ JIT credential · วัดคำขอที่ถูกปฏิเสธ และความพยายาม bypass gateway
- **เจ้าของบริการ** · ตัดสิน postcondition ที่ถือว่าสำเร็จ · วัดเวลาจากข้อเสนอถึงบริการฟื้น (ต้องวัดก่อน)

### คนฟังอาจถาม
1. ช้าลงไหม → ช้าลงเป็นวินาทีสำหรับงานที่อนุมัติอัตโนมัติตามกฎ งานเสี่ยงสูงช้าเพราะรอคน ซึ่งเป็นสิ่งที่ต้องการ
2. ต่างจาก RBAC ธรรมดาอย่างไร → RBAC ให้สิทธิ์ตามบทบาทค้างไว้ แบบนี้ให้สิทธิ์ต่องาน ต่อพารามิเตอร์ แล้วถอนทันที
3. ถ้า policy engine ผิดเองล่ะ → จึงต้องมีผู้ตรวจผลอิสระและ audit ที่แก้ไม่ได้ เพื่อจับและย้อนดูได้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Policy Engine (PE) | ส่วนที่ตัดสินว่าจะอนุญาต ปฏิเสธ หรือถอนการเข้าถึง ตาม NIST SP 800-207 | ผู้ตัดสิน | กฎอยู่นอก agent ตรวจสอบได้ | ตรวจช่วง replica และ change window | ใส่กฎไว้ใน prompt แทน |
| Policy Administrator (PA) | ส่วนที่เปิดหรือปิด session ตามคำตัดสินของ PE | ผู้เปิดปิดประตูตามคำสั่ง | สิทธิ์มีอายุและถอนได้ | ออก JIT credential 10 นาที | ลืมปิด session |
| Policy Enforcement Point (PEP) | จุดที่บังคับใช้คำตัดสิน คั่นระหว่างผู้ขอกับทรัพยากร | ด่านตรวจหน้าระบบ | ไม่มีทางเลี่ยงไปแตะระบบตรง | tool gateway หน้า Kubernetes API | มีทางลัดที่ไม่ผ่านด่าน |
| Execution broker | ตัวกลางที่ลงมือแทน agent หลังได้รับอนุมัติ | พนักงานที่ถือกุญแจชั่วคราว | agent ไม่ต้องถือสิทธิ์ | broker สั่ง scale ผ่าน PEP | ให้ broker ถือสิทธิ์ถาวร |
| JIT credentials | สิทธิ์ที่ออกเมื่อจำเป็น อายุสั้น จำกัดงาน | บัตรผ่านใช้ครั้งเดียว | ลดความเสียหายถ้ารั่ว | token ใช้ได้กับ deployment เดียว 10 นาที | อายุยาวจนเท่ากับสิทธิ์ถาวร |

[[glossary#Zero Trust]] · [[glossary#Least privilege (สำหรับ agent)]]

## ทบทวนความจำ
1. สามระนาบหลักในภาพคืออะไร → Reasoning · Zero Trust Control · Privileged Execution
2. หกขั้นของวงจรคืออะไร → Propose · Authenticate · Authorize · Execute · Verify · Revoke
3. PE, PA, PEP ทำอะไร → PE ตัดสิน · PA เปิดปิด session · PEP บังคับใช้ที่ขอบระบบ
4. ทำไมต้องมีผู้ตรวจอิสระ → เพื่อยืนยันผลจริงของระบบ ไม่เชื่อรายงานความสำเร็จของ agent เอง
5. ในตัวอย่าง CloudOps agent ต้องมีสิทธิ์ cluster-admin ไหม → ไม่ต้อง agent ส่งข้อเสนอ broker ลงมือด้วยสิทธิ์ชั่วคราว

## เชื่อมโยง
- [[2026-11-23-zero-trust-ai-agents-reference]] — Zero Trust สำหรับ agent หกตัวควบคุม
- [[2026-12-03-agent-delegation-architecture]] — สิทธิ์แคบลงทุกทอด แยกวินิจฉัย อนุมัติ แก้ ตรวจ (CloudOps เหมือนกัน)
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — ตัวตรวจภายนอกตัดสินว่าจบ และอนุมัติการเขียนที่ย้อนไม่ได้
- [[2026-12-08-ai-security-eight-checkpoints]] — คุมเครื่องมือและคนอนุมัติรอบโมเดล
- [[2026-12-13-data-governance-evolves-into-ai-governance-lumay]] — แยกการคิดของ agent ออกจากสิทธิ์ลงมือ
- [[2026-12-13-defense-in-depth-autonomous-agents]] — ภาพก่อนหน้าของซีรีส์เดียวกัน: แยกการคิดออกจากสิทธิ์ลงมือ (ชั้น 3–5 ขยายจากภาพนั้น)
- [[2026-12-13-governed-autonomy-agent-orchestration-manager]] — Intelligence ≠ Authority
- [[2026-12-13-ai-driven-adaptive-backfill]] — agent คิด แต่การลงมือที่มีสิทธิ์สูงต้องผ่านชั้นอื่น
- [[2026-12-15-agentic-orchestration-when-not-to]] — agent คิด ระบบอื่นถือสิทธิ์ลงมือ

## ภาคผนวก
### โครงสร้างภาพ
หัว "Enterprise Architecture Practitioner Series" · ชื่อเรื่อง · แถบ "Zero Trust Agent Architecture | NIST SP 800-207 aligned design" · สามคอลัมน์ (น้ำเงิน · เขียวน้ำทะเล · ม่วง) ต่อด้วยลูกศร Proposal gateway (Controlled) และ Execution gateway (Enforced) · แถบ verification · หกขั้นเป็นการ์ด · สามกล่องล่าง (NIST mapping · CloudOps example · Safeguards) · แถบกรมท่า "INTELLIGENCE ≠ AUTHORITY"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| NIST SP 800-207: PE ตัดสินให้/ไม่ให้/ถอน · PA เปิดปิดเส้นทางผ่าน PEP · PEP คั่นระหว่างผู้ขอกับทรัพยากร · PE+PA = PDP | ✅ ยืนยัน (NIST) | [NIST NCCoE glossary](https://pages.nist.gov/zero-trust-architecture/glossary.html) · [NIST ZTA architecture](https://pages.nist.gov/zero-trust-architecture/VolumeB/architecture.html) |
| SP 800-207 เป็นแนวทาง ไม่ใช่การรับรอง | ✅ ยืนยัน | [Palo Alto — NIST SP 800-207](https://www.paloaltonetworks.com/cyberpedia/what-is-nist-sp-800-207) |
| การ map PE/PA/PEP กับ agent | ⚠️ เป็นการประยุกต์ของผู้เขียน | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "Enterprise Architecture Practitioner Series" · "SEPARATING AGENT REASONING FROM PRIVILEGED EXECUTION" · "Zero Trust Agent Architecture | NIST SP 800-207 aligned design"
- REASONING PLANE (Unprivileged – Agent): Intent · Context · Planning · Structured Action Proposal · No standing admin credentials (reasoning only, no direct execution)
- PROPOSAL GATEWAY (Controlled) · EXECUTION GATEWAY (Enforced)
- ZERO TRUST CONTROL PLANE (Trust Decision & Authorization): Identity Verification · Policy Engine (PE) · Risk Evaluation (blast radius, change window) · Approval · Policy Administrator (PA)
- PRIVILEGED EXECUTION PLANE (Controlled – Tool & Infrastructure Access): PEP / Tool Gateway · Execution Broker · Scoped JIT Credentials · Sandboxed Workers · Cloud / Kubernetes / ITSM APIs
- Independent Verification & Immutable Audit Feedback (request, decision, execution, verification, revocation)
- Propose → Authenticate → Authorize → Execute → Verify → Revoke
- CloudOps Example: SRE agent proposes scaling from 3 → 5 replicas · broker validates and executes via PEP / Kubernetes API · verifier confirms healthy and stable at 5 replicas
- Safeguards: Deny by default · Least privilege · No bypass · Egress controls · Short-lived credentials · Audit evidence
- ปิด: "INTELLIGENCE ≠ AUTHORITY" · Autonomous reasoning • Independent authorization • Controlled execution • Verified outcomes
- คำพูดเด่นจากโพสต์: "Intelligence is not authority."
