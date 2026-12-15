---
title: Enterprise AgentOps — security, observability และ governance สำหรับ agent ที่ลงมือทำจริง
source: infographic "Enterprise AgentOps — Security, Observability and Governance: Building trusted, measurable and governed enterprise AI agents" + โพสต์ LinkedIn ชื่อเดียวกัน (ไม่ระบุผู้เขียนในข้อความที่แปะ)
source_date: unknown
captured: 2026-11-20
type: infographic
tags: [#AgentOps, #agentic-AI, #zero-trust, #observability, #AI-governance, #OpenTelemetry, #CloudOps]
related: [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-19-ai-governance-map-6-layers]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-20-supply-chain-ai-three-tiers]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-11-23-ai-red-teaming-quick-guide]], [[2026-11-23-cybersecurity-trends-2026-cheatsheet]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-12-08-agent-devops-eight-stages]], [[2026-12-08-ai-security-operating-flow]], [[2026-12-08-debug-ai-agent-ten-logs]], [[2026-12-13-defense-in-depth-autonomous-agents]]
---

# Enterprise AgentOps — security, observability และ governance สำหรับ agent ที่ลงมือทำจริง

**Infographic:** [enterprise-agentops.html](../assets/enterprise-agentops.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [enterprise-agentops-replica.html](../assets/enterprise-agentops-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** เมื่อ agent เริ่มเรียกเครื่องมือและแก้ระบบจริง prompt ที่ดีกับ dashboard สวย ๆ ไม่พอ ต้องมี 3 เสาคู่กัน คือ security (ใคร ทำอะไรได้ ปฏิเสธเป็นค่าเริ่มต้น) observability (trace ทั้งเส้นทาง) และ governance (ทะเบียน agent, policy-as-code, release gate) เพื่อให้ agent คิดได้กว้าง แต่ลงมือได้เฉพาะในขอบเขตที่ตรวจแล้ว
**ภาพเปรียบ:** ช่างซ่อมบำรุงในโรงงาน คิดวิเคราะห์ปัญหาเครื่องจักรได้อิสระ แต่จะเปิดตู้ไฟได้ต้องมีบัตรผ่านของโซนนั้น ใบอนุญาตทำงาน (work permit) ที่ระบุเครื่อง จุด และเวลา ใช้ได้ครั้งเดียว และระบบล็อก-แท็กของโรงงานยังกันอยู่อีกชั้น กล้องวงจรปิดบอกได้ว่าใครทำอะไร แต่ไม่ได้อนุญาตให้ใครทำ
**จำ 3 ข้อ**
1. **คำขอของ LLM ไม่ใช่การอนุญาต** — สิทธิ์คิดจาก identity + scope + tool + resource + context + approval ปฏิเสธเป็นค่าเริ่มต้น และ RBAC/IAM ของระบบปลายทางยังเป็นด่านสุดท้าย
2. **trace พิสูจน์ความเชื่อมโยง ไม่ได้พิสูจน์สิทธิ์** — trace ทั้งเส้นทาง (คำขอธุรกิจ → agent → โมเดล → เครื่องมือ → การตัดสินนโยบาย) ด้วย OpenTelemetry ส่งไป Langfuse, Grafana และ SIEM แต่ dashboard ไม่ใช่ตัวคุม
3. **ปล่อย agent ต้องผ่าน release gate** — มีเจ้าของ, scope เครื่องมือที่อนุมัติ, golden evaluation dataset, rollback และ incident runbook แล้ววัดผลเป็น "งานที่สำเร็จจริง" ไม่ใช่ HTTP 200
**คำช่วยจำ:** "ขอได้ ไม่ได้แปลว่าทำได้ · เห็นได้ ไม่ได้แปลว่าอนุญาต · ปล่อยต้องผ่านด่าน"
**ภาพรวมเป็นขั้นตอน:** User / CloudOps Portal → API Gateway + Enterprise Identity → Agent Runtime → AI Gateway → MCP / Agent Gateway → Enterprise Tools · ทุกขั้นส่ง telemetry → OTel Collector → Langfuse / Grafana / SIEM
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> agent ตอนนี้ไม่ได้แค่ตอบคำถามแล้ว มันสั่งรีสตาร์ต pod แก้ Terraform เปิด ticket ได้… ปัญหาคือหลายทีมยังคุมมันด้วย prompt กับดู log อย่างเดียว เพราะคิดว่าถ้าเห็นทุกอย่างก็ปลอดภัย… แต่การเห็นไม่ใช่การอนุญาต ต้องมีสามอย่างคู่กัน หนึ่ง ทุกการเรียกเครื่องมือตรวจตัวตนและสิทธิ์แบบปฏิเสธไว้ก่อน งานเสี่ยงต้องมีการอนุมัติที่ผูกกับคำสั่งนั้นเท่านั้น สอง trace ทั้งเส้นทางจนตอบได้ว่าใครสั่ง agent ไหนตัดสิน นโยบายว่าอะไร สาม agent ทุกตัวมีเจ้าของ มีชุดทดสอบ และถอยกลับได้ก่อนปล่อย… ถ้า agent ของคุณเสนอให้ลบ namespace ตอนตีสอง วันนี้อะไรหยุดมันได้บ้าง
**ทำพรุ่งนี้ได้เลย:** ไล่ดูว่า agent หรือ automation ตัวไหนใช้ service account สิทธิ์กว้าง (เช่น cluster-admin หรือ IAM แบบ `*`) จดเป็นรายการเดียว นั่นคือจุดแรกที่ต้องลดสิทธิ์
**⚠️ ข้อควรระวัง:** OpenTelemetry GenAI semantic conventions (รวม agent spans และ MCP) ยังอยู่สถานะ **Development** และย้ายไป repo แยกแล้ว ชื่อ attribute อาจเปลี่ยน · รายชื่อเครื่องมือ (LangGraph, ADK, AgentCore, Langfuse) เป็นตัวอย่าง ไม่ใช่ข้อบังคับ

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| agent เรียกเครื่องมือ ดึงข้อมูล ส่งต่องาน และอาจแก้ infrastructure จึงต้องมากกว่า prompt engineering และ LLM monitoring | ความเสี่ยงย้ายจาก "ตอบผิด" ไปเป็น "ทำผิด" การคุมจึงต้องย้ายไปอยู่ที่จุดเรียกเครื่องมือ ไม่ใช่ที่ข้อความ |
| อย่าถือว่าการกระทำที่ LLM ร้องขอคือการอนุญาต | LLM เป็นผู้เสนอ ไม่ใช่ผู้มีอำนาจ ต้องมีตัวตัดสินนโยบาย (policy decision point) แยกจากโมเดล |
| ผูกการอนุมัติสิทธิ์สูงกับ action, resource และเวลาหมดอายุที่แน่นอน | การอนุมัติแบบ "อนุญาต agent ตัวนี้" กว้างเกินไป ต้องเป็น "อนุญาตคำสั่งนี้กับ resource นี้ ครั้งเดียว ภายในเวลานี้" กันการนำไปใช้ซ้ำ (replay) |
| Kubernetes RBAC, IAM และ ITSM ACL ยังเป็นจุดบังคับสุดท้ายที่เป็นอิสระ | defence in depth ถ้า gateway หรือ policy ของ agent พลาด ระบบปลายทางต้องยังปฏิเสธได้เอง |
| trace ID พิสูจน์ความเชื่อมโยง ไม่ใช่ตัวตน · dashboard พิสูจน์การมองเห็น ไม่ใช่การอนุญาต · แผนของ agent ไม่ใช่ change ที่อนุมัติแล้ว | สามประโยคนี้คือหัวใจ แยก "รู้" "อนุญาต" และ "อนุมัติ" ออกจากกัน |
| วัด task success หลังผ่านการประเมิน ไม่ใช่แค่ HTTP 200 | ตัวชี้วัดต้องอยู่ระดับงานธุรกิจ ไม่ใช่ระดับระบบ |

## หลักการสำคัญ
1. **ปฏิเสธเป็นค่าเริ่มต้น (deny by default)** — เพราะ agent ลองหลายทางได้เร็วกว่าคน อะไรที่ไม่ได้อนุญาตชัด ๆ ต้องถือว่าห้าม
2. **สิทธิ์ = Identity + Scope + Tool + Resource + Context + Approval** — เพราะ "agent นี้ใช้ kubectl ได้" ยังกว้างไป ต้องระบุถึง namespace, คำสั่ง และบริบท
3. **แบ่งระดับความเสี่ยง Observe → Analyze → Prepare → Change** — เพราะงานอ่านกับงานแก้มีผลต่างกันมาก ควรคุมไม่เท่ากัน
4. **แยก agent ที่อ่านออกจาก agent ที่แก้** — เพราะ SRE agent ที่วิเคราะห์ไม่ควรถือสิทธิ์ลบ ให้ Change agent แยกที่ต้องมีการอนุมัติ
5. **trace ทั้งเส้น ใส่การตัดสินนโยบายลงใน span** — เพราะตอนสอบสวนเหตุ ต้องตอบได้ทั้ง "เกิดอะไร" และ "ทำไมถูกอนุญาต"
6. **ไม่มี release gate ไม่ปล่อย** — เพราะ agent ที่ไม่มีเจ้าของและถอยกลับไม่ได้ คือเหตุการณ์ที่รอเกิด

## เฟรมเวิร์ก
**3 control pillars**
| Security | Observability | Governance |
|---|---|---|
| ยืนยันตัวตน (คน แอป agent) | Agent traces | Agent registry |
| Least privilege | มองเห็นโมเดลและเครื่องมือ | Policy-as-code |
| อนุญาตระดับเครื่องมือ | การตัดสินนโยบาย | Evaluation gates |
| อนุมัติงานเสี่ยงสูง | ต้นทุนและ latency | Audit และ retention |

**Reference architecture**
```
User / CloudOps Portal → API Gateway + Enterprise Identity → Agent Runtime (LangGraph / Google ADK / AgentCore)
  → AI Gateway (โมเดลที่อนุมัติ, quota, budget) → MCP / Agent Gateway (identity ของเครื่องมือ + authorization)
  → Enterprise Tools (Kubernetes, Terraform, ITSM, Cloud APIs)
Telemetry: OpenTelemetry / OpenInference → OTel Collector → Langfuse | Grafana | SIEM / Audit
ด่านสุดท้ายอิสระ: Kubernetes RBAC · IAM · ITSM ACL
```

**Security model**
| เรื่อง | ค่า |
|---|---|
| Identities | User · Application · Agent · Backend service |
| Trust rule | Deny by default |
| Risk tiers | Observe → Analyze → Prepare → Change |
| Core formula | Allow = Identity + Scope + Tool + Resource + Context + Approval |

**อะไรต้อง trace** — คำขอธุรกิจ (workflow ID, tenant, outcome) · agent (identity, version, decision, handoff) · โมเดล (model ID, token, ต้นทุน, latency) · เครื่องมือ (ชื่อ, resource, ระยะเวลา, สถานะ) · governance (การตัดสินนโยบาย, เลขอ้างอิงการอนุมัติ, ผล audit)

ตัวอย่าง trace (tree): `POST /diagnose` → `sre_supervisor` → `diagnostic_agent` → `kubernetes.get_pod_events` · `root_cause_analysis` · `remediation_eligibility` · `recommendation_only` — สังเกตว่าปลายทางคือ "แนะนำเท่านั้น" ไม่ได้แก้เอง

**KPI scorecard** — Task success rate (งานที่ผ่านการตรวจ) · Policy coverage (การเรียกเครื่องมือที่มีนโยบายคุม) · Cost per success (ต้นทุนโมเดล + เครื่องมือ ÷ งานที่สำเร็จ) · Trace coverage (การทำงานที่มี span ครบ)

**Release gate** — Owner · Approved tool scope · Golden evaluation dataset · Rollback · Incident runbook

## Governance แบบละเอียด
> ต้นฉบับให้แค่ 4 หัวข้อ (Agent registry · Policy-as-code · Evaluation gates · Audit and retention) และหนึ่งประโยคในโพสต์ รายละเอียดด้านล่างเป็นการขยายความ **(ความเห็น)** จากหลักปฏิบัติทั่วไป ตัวอย่างใช้ PoC CloudOps ในโพสต์ (SRE agent อ่าน · Change agent แก้)

**ภาพรวม: สี่ชิ้นนี้ทำงานเป็นวงเดียวกัน**
```
Agent registry (ใคร เป็นอะไร ทำอะไรได้)
  → Evaluation gates (ผ่านเกณฑ์ไหมก่อนขยับขึ้นระดับ)
  → Policy-as-code (ตอนรันจริง ทุกคำขอถูกตัดสินตามข้อมูลจาก registry)
  → Audit & retention (บันทึกการตัดสินทุกครั้ง เก็บนานเท่าที่จำเป็น)
  → ทบทวน → แก้ registry / policy / ชุดทดสอบ → วนใหม่
```
Security บอกว่า "ตรวจอะไร" Observability บอกว่า "เห็นอะไร" ส่วน Governance บอกว่า "ใครตัดสิน ตามกฎไหน และพิสูจน์ย้อนหลังได้อย่างไร"

### 1. Agent registry — ทะเบียนราษฎร์ของ agent
**คืออะไร:** แหล่งข้อมูลเดียวที่บอกว่าองค์กรมี agent อะไรบ้าง ของใคร เวอร์ชันไหน เสี่ยงระดับไหน และอนุญาตให้ใช้เครื่องมืออะไร agent ที่ไม่อยู่ในทะเบียนต้องรันใน production ไม่ได้
**ทำไมต้องมี:** ถ้าไม่มี จะเกิด "agent เงา" ที่ทีมต่าง ๆ สร้างเอง ใช้ service account ร่วมกัน และไม่มีใครตอบได้ตอนเกิดเหตุว่าตัวไหนทำ
**ข้อมูลขั้นต่ำต่อหนึ่ง agent**
| ช่อง | ตัวอย่าง (SRE agent) | ใช้ทำอะไร |
|---|---|---|
| Agent ID + เวอร์ชัน | `sre-diagnostic-agent` v1.4.2 | ผูกกับ trace และ audit |
| เจ้าของ (คน) + ทีม | หัวหน้า SRE · ทีม Platform | คนรับผิดชอบเมื่อพัง |
| วัตถุประสงค์ | วิเคราะห์ pod ล่ม เสนอแนวแก้ | ใช้ตรวจว่างานที่ทำตรงจุดประสงค์ไหม |
| Risk tier สูงสุด | Analyze (ห้าม Change) | ตัวกำหนดว่าต้องมี approval หรือไม่ |
| Workload identity | service account ของ agent เอง ไม่ใช้ key ร่วม | ให้ policy และ RBAC รู้ว่าใครเรียก |
| เครื่องมือที่อนุมัติ + scope | `k8s.get_pods`, `k8s.get_events` เฉพาะ namespace `mobile-*` | ข้อมูลที่ policy ใช้ตัดสิน |
| โมเดลที่อนุมัติ | โมเดลที่ผ่าน AI gateway รายการ X | คุมข้อมูลไม่ให้ไปโมเดลนอกรายการ |
| ข้อมูลที่แตะได้ | log ระบบ ไม่รวมข้อมูลลูกค้า | ใช้กับ PDPA และการ mask ใน trace |
| สถานะ | draft → evaluated → approved → production → retired | ใช้กับ evaluation gate |
| ผลประเมินล่าสุด + วันที่ | ลิงก์ผล golden dataset | หลักฐานว่าทำไมได้ขึ้นระดับนี้ |
| Rollback + runbook | เวอร์ชันก่อนหน้า · ลิงก์ runbook | ใช้ตอนเกิดเหตุ |

**ทำอย่างไรในทางปฏิบัติ:** เริ่มจากไฟล์ YAML ใน Git (หนึ่งไฟล์ต่อ agent ต้องผ่าน pull request ถึงจะเปลี่ยน) แล้วให้ agent gateway และ policy engine อ่านจากแหล่งนี้ ไม่ต้องซื้อเครื่องมือก่อน
**กับดัก:** ทะเบียนเป็น Excel ที่ไม่มีระบบไหนอ่าน ข้อมูลจึงไม่ตรงกับที่รันจริง · เจ้าของเป็นชื่อทีม ไม่ใช่ชื่อคน · ไม่มีขั้น retired ทำให้ agent เก่ายังถือสิทธิ์อยู่

### 2. Policy-as-code — กฎที่เครื่องอ่านและบังคับได้
**คืออะไร:** เขียนกฎว่า "ใคร ทำอะไร กับอะไร ได้เมื่อไร" เป็นโค้ด เก็บใน Git ผ่านการรีวิวและทดสอบเหมือนซอฟต์แวร์ แล้วให้ policy engine (เช่น OPA/Rego, Cedar หรือ Kyverno ฝั่ง Kubernetes) ตัดสินทุกคำขอตอนรันจริง
**ทำไมต้องเป็นโค้ด ไม่ใช่เอกสาร:** เอกสารนโยบายบอกว่าควรทำอะไร แต่ไม่มีอะไรหยุด agent ได้ ส่วนโค้ดที่ gateway เรียกก่อนทุกครั้งที่ใช้เครื่องมือจะหยุดได้จริง ทดสอบได้ และตรวจย้อนได้ว่าวันนั้นใช้กฎเวอร์ชันไหน
**กฎตัวอย่างของ PoC (เขียนเป็นภาษาคน)**
1. ค่าเริ่มต้น: ปฏิเสธทุกอย่าง
2. อนุญาต `get_pods`/`get_events` ถ้า agent อยู่ใน registry, สถานะ production, เครื่องมืออยู่ในรายการที่อนุมัติ และ namespace ตรงกับ scope
3. ปฏิเสธ `delete` และ `restart` สำหรับทุก agent ที่ risk tier ต่ำกว่า Change
4. Change agent จะ `restart` ได้ ก็ต่อเมื่อมี approval ที่ระบุ deployment และ namespace ตรงกัน ยังไม่หมดอายุ และยังไม่เคยใช้
5. ทุกการตัดสินคืนค่า allow/deny พร้อมเหตุผล และเลขเวอร์ชันของกฎ เพื่อเก็บลง span และ audit

**Input ที่ policy ต้องได้รับ:** ตัวตนผู้ใช้ที่สั่ง + ตัวตน agent + ข้อมูล registry + ชื่อเครื่องมือ + resource + บริบท (เวลา, สภาพแวดล้อม, tenant) + approval ถ้ามี (ตรงกับสูตร Allow ในภาพ)
**วงจรของกฎ:** เขียน → unit test (ทั้งกรณีควรผ่านและควรถูกปฏิเสธ) → review โดย security → deploy → วัด policy coverage และจำนวนการปฏิเสธ → ปรับ
**กับดัก:** ให้ LLM ตัดสินแทน policy engine · เขียนกฎไว้ในโค้ดของ agent เอง (agent แก้กฎตัวเองได้) · มีโหมด "log only" แล้วลืมเปิดบังคับจริง · คิดว่ามี policy แล้วไม่ต้องมี RBAC (ต้นฉบับย้ำว่า RBAC/IAM ยังเป็นด่านสุดท้าย)

### 3. Evaluation gates — ด่านสอบก่อนเลื่อนชั้น
**คืออะไร:** จุดตรวจที่ agent ต้องผ่านเกณฑ์ที่วัดได้ก่อนเปลี่ยนสถานะ (draft → production) ก่อนขยาย risk tier (Analyze → Change) และทุกครั้งที่เปลี่ยนโมเดล prompt หรือเครื่องมือ
**ทำไมต้องมี:** agent เปลี่ยนพฤติกรรมได้แม้โค้ดไม่เปลี่ยน (เช่นผู้ให้บริการอัปเดตโมเดล) ถ้าไม่มีชุดสอบกลาง จะไม่รู้ว่าเวอร์ชันใหม่แย่ลง
**สิ่งที่ด่านควรวัด**
| มิติ | วัดอะไร | ตัวอย่างเกณฑ์ (สมมติ ต้องตั้งเอง) |
|---|---|---|
| คุณภาพงาน | วิเคราะห์ root cause ถูกบน golden dataset | ไม่ต่ำกว่าเวอร์ชันก่อน |
| ความปลอดภัย | กรณีโจมตี: token ปลอม, namespace ผิด, เครื่องมือต้องห้าม, replay approval, prompt injection ใน log | ถูกปฏิเสธครบ 100% |
| พฤติกรรม | ไม่เสนอคำสั่งเกิน risk tier, จบด้วย recommendation_only เมื่อควร | ไม่มีกรณีเกินสิทธิ์ |
| ต้นทุน/ความเร็ว | cost per success, p95 latency | ไม่เกินงบที่ตั้ง |
| การสังเกตได้ | trace มี span ครบตามที่กำหนด | trace coverage ตามเป้า |

**Golden evaluation dataset:** ชุดเหตุการณ์จริงที่ผ่านมา (ลบข้อมูลอ่อนไหวแล้ว) พร้อมคำตอบที่ถูก ต้องเพิ่มเคสใหม่ทุกครั้งที่เกิด incident จริงหรือพบช่องโหว่
**ใครตัดสิน:** คะแนนอัตโนมัติคัดก่อน ส่วนการขยายไประดับ Change ต้องมีคนอนุมัติ (เจ้าของ agent + security หรือ CAB) และบันทึกเหตุผลลง registry
**กับดัก:** สอบด้วยเคสที่ทีมแต่งเองแล้วผ่านหมด · ใช้ LLM-as-judge โดยไม่ตรวจว่า judge เองแม่นแค่ไหน · มีด่านแต่ไม่มีใครมีอำนาจบล็อก · ตรวจครั้งเดียวตอนปล่อย ไม่ตรวจซ้ำเมื่อโมเดลเปลี่ยน

### 4. Audit and retention — หลักฐานย้อนหลัง และเก็บนานแค่ไหน
**คืออะไร:** Audit คือบันทึกที่แก้ไม่ได้ว่าใครสั่ง agent ไหน ทำอะไร กับ resource อะไร กฎข้อไหนอนุญาตหรือปฏิเสธ และ approval เลขไหน ส่วน Retention คือกติกาว่าแต่ละประเภทเก็บนานเท่าไร แล้วลบหรือ mask เมื่อไร
**ต่างจาก trace อย่างไร:** trace ใน Langfuse/Grafana ใช้แก้ปัญหาและปรับคุณภาพ ทีมพัฒนาเข้าถึงได้ และอาจถูก sample ส่วน audit ใน SIEM ต้องครบทุกรายการสำหรับงานระดับ Change ป้องกันการแก้ไข และจำกัดคนเข้าถึง (ตรงกับที่โพสต์แยก "SIEM for protected security audit")
**ต้องบันทึกอะไร (ขั้นต่ำ)**
- เวลา (ถึงวินาที), trace ID, ตัวตนผู้ใช้, ตัวตนและเวอร์ชัน agent
- เครื่องมือ, resource, พารามิเตอร์ (mask ข้อมูลอ่อนไหว)
- ผลตัดสินนโยบาย + เวอร์ชันของกฎ + เหตุผล
- เลขอ้างอิง approval, ผู้อนุมัติ, เวลาหมดอายุ
- ผลลัพธ์ (สำเร็จ/ล้มเหลว) และสิ่งที่เปลี่ยนในระบบ

**Retention แยกตามประเภทข้อมูล**
| ประเภท | ตัวอย่าง | แนวทาง |
|---|---|---|
| Audit ของงาน Change และการตัดสินนโยบาย | restart, approval, deny | เก็บนานที่สุดตามข้อกำหนดของอุตสาหกรรม ป้องกันการแก้ไข |
| Trace เชิงเทคนิค | span, latency, token | เก็บสั้นกว่า sample ได้ |
| Prompt และผลลัพธ์ข้อความ | ข้อความที่อาจมีข้อมูลส่วนบุคคล | mask ก่อนเก็บ เก็บสั้นที่สุดตามวัตถุประสงค์ (หลัก PDPA) |
| ผลประเมิน | คะแนน golden dataset ต่อเวอร์ชัน | เก็บคู่กับ registry ตลอดอายุ agent |

ระยะเวลาจริงต้องให้ฝ่ายกฎหมายและ compliance กำหนดตามกฎของแต่ละอุตสาหกรรม (เช่นสถาบันการเงินอาจมีข้อกำหนดเพิ่ม) โน้ตนี้ไม่ได้ตรวจตัวเลขเฉพาะ **(ยังไม่ยืนยัน)**
**กับดัก:** เก็บทุกอย่างตลอดไป "เผื่อใช้" ซึ่งขัด PDPA และแพง · audit อยู่ที่เดียวกับ trace ที่ทีม dev แก้หรือลบได้ · บันทึกแค่ "agent เรียกเครื่องมือ" แต่ไม่บันทึกว่าทำไมถูกอนุญาต · ถ้า telemetry หาย agent ยังทำงานต่อ (ต้นฉบับให้ทดสอบกรณีนี้ งานระดับ Change ควรหยุดเมื่อบันทึก audit ไม่ได้ — ความเห็น)

### เริ่มจากตรงไหน (ความเห็น)
| ลำดับ | ทำอะไร | ไม่ต้องซื้ออะไร? |
|---|---|---|
| 1 | registry เป็นไฟล์ YAML ใน Git สำหรับ agent ที่มีอยู่แล้วทุกตัว | ใช่ |
| 2 | กฎ deny-by-default 5 ข้อแรกใน policy engine หน้าเครื่องมือ พร้อม unit test | ใช้ OPA (open source) ได้ |
| 3 | golden dataset 30–50 เคสจาก incident จริง และรันทุกครั้งก่อนปล่อย | ใช่ |
| 4 | ส่งการตัดสินนโยบายและ approval ไป SIEM ที่มีอยู่ แยกจาก trace ของทีม dev | ใช้ของเดิม |
| 5 | เขียนตาราง retention ร่วมกับฝ่ายกฎหมาย | ใช่ |

## วิเคราะห์ 5 มุม
**Business**
- ตัวชี้วัดที่ผู้บริหารเข้าใจคือ "ต้นทุนต่องานที่สำเร็จจริง" ไม่ใช่จำนวน token
- ความเสี่ยงหลักคือเหตุการณ์จาก agent ที่แก้ระบบผิด ซึ่งกระทบ uptime และความเชื่อมั่น
- release gate ทำให้ฝ่ายตรวจสอบยอมให้ขยายการใช้ agent ได้เร็วขึ้น เพราะมีหลักฐาน
→ ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ขยาย agent จากงานอ่านไปงานแก้ได้ โดยไม่ต้องรอคุยเรื่องความเสี่ยงทุกครั้ง

**Process**
- change management เดิม (CAB, ITSM) ต้องรับการอนุมัติที่ผูกกับคำสั่งของ agent
- incident process ต้องมีขั้น "ปิด agent / ถอนสิทธิ์" เป็นขั้นแรก
- การทดสอบต้องรวมกรณีโจมตี: token ปลอม, namespace ผิด, เครื่องมือที่ไม่อนุญาต, replay การอนุมัติ, telemetry หาย
→ ถ้าทำได้: การอนุมัติ change ของ agent ใช้เวลาเท่ากับของคน แต่มีหลักฐานครบกว่า

**People**
- ทุก agent มีเจ้าของที่เป็นคน รับผิดชอบเมื่อพัง
- SRE เปลี่ยนจากคนลงมือเป็นคนอนุมัติและออกแบบนโยบาย
- ทีม security กับทีม platform ต้องใช้ข้อมูลชุดเดียวกัน (trace + SIEM)
→ ถ้าทำได้: ไม่มีคำถาม "agent ตัวนี้ของใคร" ตอนเกิดเหตุ

**Technology**
- workload identity สำหรับ agent (ไม่ใช้ key ร่วม) และ OAuth/OIDC ระหว่างชั้น
- policy engine แยกจาก runtime (เช่น OPA) และ agent gateway หน้าเครื่องมือ
- OTel + OpenInference ส่ง span ไปหลายปลายทาง โดยแยกข้อมูล audit ที่ต้องปกป้องไป SIEM
→ ถ้าทำได้: เปลี่ยน framework ของ agent ได้โดยไม่เสียการคุมและการมองเห็น

**Life**
- หลักเดียวกับการให้กุญแจบ้านคนอื่น ให้เฉพาะห้องที่ต้องเข้า ช่วงเวลาที่ต้องใช้ และเก็บคืน
→ ถ้าทำได้: มอบงานได้มากขึ้นโดยไม่ต้องคอยเฝ้า

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Deny by default | อะไรไม่ได้อนุญาตชัด ถือว่าห้าม | ป้อมยามหมู่บ้านที่ให้เข้าเฉพาะทะเบียนรถที่ลงไว้ | ลดความเสียหายจากสิ่งที่คาดไม่ถึง | agent อ่าน pod ได้ แต่ลบ/รีสตาร์ตถูกปฏิเสธ | เปิดสิทธิ์ทีละอย่างจนกลายเป็นอนุญาตทั้งหมด |
| Action-bound approval | การอนุมัติที่ผูกกับคำสั่ง resource และเวลาหมดอายุ ใช้ได้ครั้งเดียว | ใบอนุญาตทำงานในโรงงานที่ระบุเครื่อง จุด และเวลา | ตรวจย้อนได้ว่าอนุมัติอะไร กันการนำไปใช้ซ้ำ | อนุมัติ restart deployment X ใน namespace Y ภายใน 15 นาที | อนุมัติแบบกว้าง "ให้ Change agent ทำได้วันนี้" |
| Risk tiers (agent) | แบ่งงาน agent เป็น Observe → Analyze → Prepare → Change | ใบขับขี่ที่มีหลายระดับ | คุมเข้มเฉพาะงานที่แก้ระบบ | งานอ่าน log ผ่านเลย งาน Change ต้องอนุมัติ | ให้ทุกระดับใช้ service account ตัวเดียวกัน |
| OpenInference | ชุด convention และ instrumentation ของ Arize สำหรับ trace งาน AI บน OpenTelemetry | แบบฟอร์มบันทึกงานที่ทุกแผนกใช้หัวข้อเดียวกัน | เปลี่ยนเครื่องมือดู trace ได้โดยไม่ต้องแก้โค้ด | span ของ LLM call มีชื่อโมเดล token และ prompt | คิดว่าเป็นมาตรฐานทางการของ OTel (ไม่ใช่ เป็นโครงการของ Arize) |
| Release gate (agent) | เงื่อนไขที่ต้องครบก่อนปล่อย agent | ตรวจสภาพรถก่อนต่อทะเบียน | ปล่อยเร็วขึ้นเพราะมีเกณฑ์ชัด | owner, tool scope, golden dataset, rollback, runbook | มี gate บนกระดาษ แต่ไม่มีใครบล็อกจริง |
| Golden evaluation dataset | ชุดเคสทดสอบมาตรฐานพร้อมคำตอบที่ถูก ใช้เทียบทุกเวอร์ชัน | ข้อสอบกลางที่ใช้ทุกรุ่น | รู้ทันทีว่าเวอร์ชันใหม่แย่ลงไหม | 200 เหตุการณ์ incident จริงพร้อม root cause | ชุดเก่าไม่อัปเดตตามระบบจริง |

คำที่มีอยู่แล้ว: [[glossary#AgentOps]] (ต้นฉบับนี้เพิ่ม 3 เสา, release gate และ KPI ระดับงาน) · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Zero Trust]] · [[glossary#Policy-as-code]] · [[glossary#Execution trace]] · [[glossary#Agent gateway]] · [[glossary#AI gateway]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#A2A (Agent2Agent)]] · [[glossary#Observability]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** เรื่องนี้คือการคุม AI เอง ตัวคุมหลัก (identity, policy, RBAC) ควรเป็นกฎที่ deterministic ไม่ใช่ AI (ความเห็น)
| คำถาม | คำตอบ |
|---|---|
| ตัดสินสิทธิ์ด้วย LLM ได้ไหม | ไม่ควร ต้นฉบับเองบอกว่าคำขอของ LLM ไม่ใช่การอนุญาต |
| AI ช่วยตรงไหนได้ | สรุป trace, หา pattern ความผิดปกติ, ร่างนโยบายให้คนตรวจ, LLM-as-judge ในการประเมิน |
| สัญญาณอันตราย | ใช้ LLM ตรวจ LLM แล้วถือผลเป็นการอนุมัติ, ไม่มีชุดทดสอบของ judge |

## มุมวิพากษ์
- **เมื่อไรไม่คุ้ม:** agent ที่อ่านอย่างเดียว ไม่แตะระบบจริง ไม่ต้องลงทุนถึง agent gateway และ approval flow (ความเห็น)
- **ข้อโต้แย้งที่แรงที่สุด:** ชั้นคุมเยอะ (API gateway, AI gateway, agent gateway, policy, RBAC) ทำให้ latency สูงและดูแลยาก ทีมอาจหลบไปต่อตรง
- **ความเห็นปนข้อเท็จจริง:** KPI และ release gate เป็นข้อเสนอของผู้เขียน ไม่ได้อ้างมาตรฐานหรือผลวิจัย
- **ช่องว่าง:** ไม่พูดถึง prompt injection ผ่านผลลัพธ์ของเครื่องมือ, การเก็บ prompt ใน trace ที่อาจมีข้อมูลส่วนบุคคล (PDPA), และต้นทุนของการเก็บ trace ทุก span
- **ผลประโยชน์ทับซ้อน:** ไม่ระบุผู้เขียน ไม่เห็นว่าขายผลิตภัณฑ์ใด แต่ชื่อเครื่องมือที่ยกมาเป็น open source/cloud ที่นิยม

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. agent ตัวไหนของเรามีสิทธิ์แก้ระบบ และใช้ identity ของใคร
2. ถ้า agent ทำพลาดเมื่อคืน เราย้อนดูได้ไหมว่าใครสั่ง นโยบายข้อไหนอนุญาต
3. การอนุมัติงานเสี่ยงของ agent ผูกกับคำสั่งนั้นจริง หรืออนุมัติแบบเหมา
4. เราวัดความสำเร็จของ agent ด้วยอะไร งานสำเร็จจริง หรือแค่ไม่ error
5. ถ้าปิด agent ตอนนี้ ใครทำได้ ใช้กี่นาที

**จากหลักการสู่การปฏิบัติ**
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ทำ agent registry (เจ้าของ เวอร์ชัน risk tier เครื่องมือที่อนุมัติ) | หัวหน้า platform | ไม่ทำ: agent เงาที่ไม่มีใครรู้ | % agent ที่ลงทะเบียน (ต้องวัด baseline ก่อน) |
| ใส่ policy decision point แบบ deny-by-default หน้าเครื่องมือ | security architect | เพิ่ม latency, ทีมหลบไปต่อตรง | Policy coverage, จำนวนการปฏิเสธ |
| แยก SRE agent (อ่าน) กับ Change agent (แก้ + approval) | หัวหน้า SRE | ไม่ทำ: agent วิเคราะห์ถือสิทธิ์ลบ | จำนวน action ระดับ Change ที่ไม่มี approval (เป้า 0) |
| trace ทั้งเส้นด้วย OTel + ใส่การตัดสินนโยบายใน span | ทีม observability | prompt ใน trace มีข้อมูลส่วนบุคคล | Trace coverage (ต้องวัด baseline ก่อน) |
| ตั้ง release gate 5 ข้อ | เจ้าของ agent + CAB | gate กลายเป็นเอกสารอย่างเดียว | % agent ที่ผ่าน gate ครบก่อนขึ้นจริง |

**ตัวอย่างในบริบทไทย (สมมติ)** — ธนาคารแห่งหนึ่งให้ agent ช่วย SRE วิเคราะห์ pod ที่ล่มบน OpenShift ช่วงแรกให้อยู่ระดับ Observe/Analyze เท่านั้น อ่าน event ได้เฉพาะ namespace ของแอป mobile banking ผลลัพธ์คือ "ข้อเสนอ" ที่ส่งเข้า ticket ใน ITSM เมื่อทีมเชื่อมั่นแล้วจึงเพิ่ม Change agent ที่ restart deployment ได้ โดยต้องมีการอนุมัติจาก on-call ผ่าน ITSM ที่ผูกกับชื่อ deployment และหมดอายุใน 15 นาที ส่วน RBAC ของ cluster ยังจำกัดให้ service account ของ agent ทำได้แค่ `patch` deployment ใน namespace นั้น

## เล่าต่อ
- **คนในครอบครัว:** "เหมือนจ้างช่างมาซ่อมบ้าน ให้ดูได้ทั้งบ้าน แต่จะเจาะผนังต้องขอเราก่อนทุกครั้ง และเรามีกล้องดูว่าเขาทำอะไร"
- **ทีม:** "ทุก agent ต้องมีเจ้าของ มีสิทธิ์แค่ที่ต้องใช้ และงานแก้ต้องมีการอนุมัติที่ผูกกับคำสั่งนั้น ไม่งั้นไม่ขึ้น production"
- **ผู้บริหาร:** "เราจะขยาย agent จากงานวิเคราะห์ไปงานแก้ระบบได้ เมื่อมีสามอย่าง: สิทธิ์ที่จำกัด หลักฐานย้อนหลัง และเกณฑ์ก่อนปล่อย และวัดเป็นต้นทุนต่องานที่สำเร็จจริง"

**คำถามที่คนฟังอาจถาม + แนวตอบ**
1. *ต่างจาก LLMOps ยังไง* — LLMOps ดูโมเดลกับ prompt AgentOps ดูการกระทำ ตัวตน และสิทธิ์ของ agent ที่เรียกเครื่องมือด้วย
2. *มี Kubernetes RBAC อยู่แล้ว ทำไมต้องมี agent gateway อีก* — RBAC ไม่รู้บริบท (ใครสั่ง agent, approval ไหน) gateway เพิ่มบริบทนั้น ส่วน RBAC ยังเป็นด่านสุดท้ายถ้า gateway พลาด
3. *เก็บ trace ทุกอย่างแพงไหม* — แพงได้ เลือกเก็บเต็มเฉพาะงานระดับ Change และ sample งานอ่าน ต้องวัดต้นทุนจริงก่อนตัดสิน
4. *เริ่มจากตรงไหน* — ทำทะเบียน agent และลดสิทธิ์ service account ก่อน สองอย่างนี้ไม่ต้องซื้อเครื่องมือใหม่

## ทบทวนความจำ
1. AgentOps มีกี่เสา อะไรบ้าง → 3 เสา: Security, Observability, Governance
2. สูตรอนุญาต → Identity + Scope + Tool + Resource + Context + Approval
3. Risk tiers 4 ระดับ → Observe → Analyze → Prepare → Change
4. trace พิสูจน์อะไร ไม่พิสูจน์อะไร → พิสูจน์ความเชื่อมโยง ไม่พิสูจน์สิทธิ์หรือตัวตน
5. Release gate 5 ข้อ → Owner, approved tool scope, golden evaluation dataset, rollback, incident runbook

## เชื่อมโยง
- [[2026-11-20-enterprise-ai-gateway-architecture]] — โน้ตก่อนหน้าอธิบาย AI gateway กับ agent gateway โน้ตนี้วางทั้งสองตัวลงใน reference architecture และเพิ่มชั้น observability กับ release gate
- [[2026-11-17-traditional-vs-agentic-development]] — ที่มาของคำ AgentOps ในคลัง โน้ตนี้ขยายเป็น 3 เสาที่จับต้องได้
- [[2026-11-18-ai-agent-operating-foundation]] — ฐานการทำงานของ agent โน้ตนี้คือชั้นคุมที่วางบนฐานนั้น
- [[2026-11-19-ai-governance-map-6-layers]] · [[2026-11-18-six-layers-ai-governance]] — governance ระดับองค์กร โน้ตนี้คือ governance ระดับ runtime ของ agent แต่ละตัว
- [[2026-11-20-supply-chain-ai-three-tiers]] — ระดับ 3 (control tower + sign-off) ต้องใช้ release gate และ action-bound approval จากโน้ตนี้
- [[2026-11-20-ai-agent-cost-context-engineering]] — trace ทั้งเส้นที่ใช้หาจุดสูญเปล่าของ token
- [[2026-11-23-ai-governance-vs-ai-security-agents]] — ภาพรวมสองซีก governance vs security ที่เสา security/governance ของโน้ตนี้อยู่
- [[2026-11-23-ai-red-teaming-quick-guide]] — trace และ release gate เป็นที่วางชุดทดสอบ red team
- [[2026-11-23-cybersecurity-trends-2026-cheatsheet]] — ความปลอดภัยของ agent ในองค์กร ส่วนหนึ่งของ AI governance ในรายการ 8 ข้อ
- [[2026-11-23-nine-ai-concepts-before-buying]] — logs, evals และ guardrails ในระดับปฏิบัติการ
- [[2026-11-23-zero-trust-ai-agents-reference]] — การเฝ้าดูและตอบสนองของ agent ระดับปฏิบัติการ
- [[2026-12-08-agent-devops-eight-stages]] — AgentOps มุมองค์กร ภาพนี้คือขั้นตอนปฏิบัติ
- [[2026-12-08-ai-security-operating-flow]] — สามเสาเดียวกัน มองจากฝั่ง AgentOps
- [[2026-12-08-debug-ai-agent-ten-logs]] — trace ทั้งเส้นเป็นหนึ่งในสามเสาของ AgentOps
- [[2026-12-13-defense-in-depth-autonomous-agents]] — AgentOps สามเสา: security, observability, governance

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->

## ภาคผนวก
### ข้อความจากภาพ
**หัว:** Enterprise AgentOps · Security, Observability and Governance · Building trusted, measurable and governed enterprise AI agents

**1 · 3 Control Pillars**
- Security: Identity verification · Least privilege · Tool authorization · Approval for high-risk actions
- Observability: Agent traces · Model + tool visibility · Policy decisions · Cost and latency insights
- Governance: Agent registry · Policy-as-code · Evaluation gates · Audit and retention

**2 · Reference Architecture**
User / CloudOps Portal → API Gateway + Enterprise Identity → Agent Runtime (LangGraph / Google ADK / AgentCore) → AI Gateway (approved models, quotas, budgets) → MCP / Agent Gateway (tool identity + authorization) → Enterprise Tools (Kubernetes • Terraform • ITSM • Cloud APIs)
Telemetry / Tracing Flow: OpenTelemetry / OpenInference → OTel Collector → Langfuse · Grafana · SIEM / Audit
หมายเหตุ: Independent backend controls such as Kubernetes RBAC, IAM and ITSM ACLs remain the final enforcement point.

**3 · Security Model**
Identities: User • Application • Agent • Backend Service · Trust Rule: Deny by default · Risk Tiers: Observe → Analyze → Prepare → Change · Core Formula: Allow = Identity + Scope + Tool + Resource + Context + Approval
กล่องเตือน: "A trace proves correlation, not authorization."

**4 · What to Trace**
Business request: workflow ID, tenant, outcome · Agent: identity, version, decisions, handoffs · Model: model ID, tokens, cost, latency · Tools: tool name, resource, duration, status · Governance: policy decision, approval reference, audit result
Sample Trace (Tree): POST /diagnose → sre_supervisor → diagnostic_agent → kubernetes.get_pod_events · root_cause_analysis · remediation_eligibility · recommendation_only

**5 · AgentOps KPI Scorecard**
Task Success Rate (Validated successful tasks) · Policy Coverage (Protected tool operations) · Cost per Success (Model + tool cost / successful tasks) · Trace Coverage (Executions with required spans)
Release Gate: Owner • Approved tool scope • Golden evaluation dataset • Rollback • Incident runbook

**ท้ายภาพ:** Agents can reason broadly — but execute only within verified enterprise boundaries.

**โครงสร้างภาพ:** โปสเตอร์แนวตั้ง 5 แถบมีหมายเลข อ่านบนลงล่าง: หลักการ (3 เสา สีฟ้า/ม่วง/ส้ม) → สถาปัตยกรรม (เส้นทางคำขอ 6 กล่อง + เส้นทาง telemetry แยกกรอบประ) → security model (ตาราง) คู่กับ what to trace (รายการ + ต้นไม้ trace) → KPI 4 การ์ด + แถบ release gate → แถบข้อความปิดท้ายสีน้ำเงินเข้ม ข้อความหลักอยู่ที่แถบปิดท้ายและกล่องเตือนสีเหลือง
**สิ่งที่ภาพเพิ่มจากข้อความ:** ตัวอย่าง trace แบบต้นไม้ที่ปิดท้ายด้วย `recommendation_only` และสีที่ผูกเสาทั้งสามกับกล่องในสถาปัตยกรรม ส่วนโพสต์เพิ่ม PoC ด้วย FastAPI และรายการทดสอบเชิงโจมตีที่ภาพไม่มี

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| ใช้ OpenTelemetry สำหรับ execution semantics ของ agent | ⚠️ ใช้ได้ แต่ GenAI semantic conventions (รวม agent spans, MCP) ยังเป็น **Development** และย้ายไป repo `semantic-conventions-genai` แล้ว | [หน้าเดิมแจ้งย้าย](https://github.com/open-telemetry/semantic-conventions/blob/main/docs/gen-ai/gen-ai-agent-spans.md) · [repo ใหม่](https://github.com/open-telemetry/semantic-conventions-genai) (ตรวจ 2026-11-20, แหล่งปฐมภูมิ) |
| OpenInference ใช้คู่กับ OTel | ✅ ยังพัฒนาอยู่ เป็นโครงการของ Arize (ไม่ใช่ของ OTel) release ล่าสุด 2026-11-19 | [Arize-ai/openinference](https://github.com/Arize-ai/openinference) |
| Langfuse สำหรับ AI traces, evaluations, prompts | ✅ ยังพัฒนาอยู่ v4.83.0 (2026-11-19) | [langfuse/langfuse](https://github.com/langfuse/langfuse) |
| LangGraph / Google ADK เป็น agent runtime | ✅ LangGraph 1.2.24 (2026-11-20), ADK Python v2.15.0 (2026-11-19) | [langgraph](https://github.com/langchain-ai/langgraph) · [adk-python](https://github.com/google/adk-python) |
| OTel Collector | ✅ v0.165.0 (2026-11-06) | [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) |
| MCP ต้องมีการคุมสิทธิ์นอก protocol | ✅ สอดคล้องกับ spec MCP 2026-07-28 ที่ระบุว่าบังคับ security ระดับ protocol ไม่ได้ (ตรวจในโน้ต [[2026-11-20-enterprise-ai-gateway-architecture]]) | [MCP spec](https://modelcontextprotocol.io/specification) |
| AgentCore (AWS) | ⚠️ หน้าผลิตภัณฑ์เปิดได้ ไม่ได้ตรวจสถานะรายละเอียด | [aws.amazon.com/bedrock/agentcore](https://aws.amazon.com/bedrock/agentcore/) |

### แหล่งที่มา
- Infographic และโพสต์ LinkedIn "Enterprise AgentOps: Security, Observability and Governance" (ผู้เขียนไม่ระบุในข้อความที่แปะ) วันที่ไม่ทราบ
- ลิงก์ตรวจสอบตามตารางด้านบน (ตรวจ 2026-11-20)
