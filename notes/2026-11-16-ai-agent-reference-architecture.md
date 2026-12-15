---
title: AI Agent Reference Architecture — จากการคิดของ AI สู่การลงมือที่มีคนกำกับ
source: AI Agent Reference Architecture — A governed, stateful, observable enterprise agent system (infographic + LinkedIn post "From Intelligent Reasoning to Governed Execution") — ผู้เขียนไม่ระบุในภาพ — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-16
type: infographic
tags: [#AI-agent, #agentic-AI, #AI-governance, #enterprise-architecture, #MCP, #SRE, #AIOps]
related: [[2026-11-16-newsroom-multi-agent-architecture]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-12-ai-agent-context-types]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-13-ea-enterprise-operating-system]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-16-levi-strauss-17-agents-sdlc]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-decision-models-plus-llms]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-17-ai-replayability]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-ai-agent-end-to-end-loop]], [[2026-11-18-claude-ai-operating-system]], [[2026-11-18-enterprise-ai-platform-before-use-cases]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-23-aws-enterprise-multimodal-ai-architecture]], [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]], [[2026-12-01-agentic-sandbox-pattern]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]], [[2026-12-02-as-is-to-be-ai-harness-secure-rag]], [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-12-03-enterprise-ready-ai-agent]], [[2026-12-03-agent-delegation-architecture]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-08-production-agentic-reference-architecture]]
---

# AI Agent Reference Architecture — จากการคิดของ AI สู่การลงมือที่มีคนกำกับ

**Infographic:** [ai-agent-reference-architecture-infographic.html](../assets/ai-agent-reference-architecture-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)
**Replica (โครงและสีตามภาพต้นฉบับ):** [ai-agent-reference-architecture-replica.html](../assets/ai-agent-reference-architecture-replica.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)
**ภาพประกอบโพสต์ LinkedIn:** [post-ai-agent-approval.png](../assets/post-ai-agent-approval.png) (1080×1350, ตัวอย่างงานบัญชีเจ้าหนี้)
**Infographic ปัญหา + ทางแก้ (งานบัญชีเจ้าหนี้):** [ai-agent-approval-infographic.html](../assets/ai-agent-approval-infographic.html) · [PNG สำหรับโพสต์](../assets/ai-agent-approval-infographic.png) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)
**ภาพหน้าเดียวสำหรับโพสต์ (1080×1350):** [ai-agent-approval-onepage.png](../assets/ai-agent-approval-onepage.png) · [HTML](../assets/ai-agent-approval-onepage.html) · English: [PNG](../assets/ai-agent-approval-onepage-en.png) · [HTML](../assets/ai-agent-approval-onepage-en.html)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** AI agent ในองค์กรคือระบบซอฟต์แวร์ที่มีหกส่วน (คิด · จำ · เชื่อมเครื่องมือ · อนุญาต · ลงมือ · ตรวจผล) โดยที่โมเดลมีหน้าที่แค่ "เสนอ" การตัดสินว่าทำได้หรือไม่ต้องอยู่นอกโมเดลเสมอ

**ภาพเปรียบ:** เหมือนช่างซ่อมบำรุงในโรงงาน ช่างวินิจฉัยและเสนอวิธีซ่อมได้ (reasoning) เปิดคู่มือและประวัติเครื่อง (memory) เบิกเครื่องมือจากห้องเครื่องมือ (tools) แต่ก่อนจะเข้าไปซ่อมเครื่องที่กำลังเดินสายการผลิตต้องได้ใบอนุญาตทำงาน (work permit) จากหัวหน้ากะ (policy) ซ่อมตามขั้นตอนที่ย้อนกลับได้ (execution) แล้วลงบันทึกในสมุดซ่อมบำรุง (observability) ช่างพูดเก่งแค่ไหนก็เซ็นใบอนุญาตให้ตัวเองไม่ได้ (อนุมาน)

**จำ 3 ข้อ**
1. **โมเดลเสนอ ระบบอนุญาต** — Policy (identity, RBAC, least privilege, approval) บังคับใช้ที่ tool gateway และขอบเขตการรัน ไม่ใช่ใน prompt
2. **เครื่องมือทุกตัวต้องมีสัญญา** — input schema, สิทธิ์, side effect, timeout, error, version; การลงมือต้อง idempotent, retry มีเพดาน, rollback ได้, งานเสี่ยงส่งคน
3. **วัดผลที่ยืนยันแล้ว ไม่ใช่คำตอบของโมเดล** — task success, policy ที่บล็อก, อัตราส่งคน, recovery, ต้นทุนต่องานที่สำเร็จ

**คำช่วยจำ:** "คิดเสนอ · จำบริบท · เครื่องมือเชื่อม · กฎอนุญาต · ลงมือ · ตรวจยืนยัน" (6 คำกริยาของภาพ: proposes · contextualizes · connect · authorizes · acts · verifies)

**ภาพรวมเป็นขั้นตอน:** รับเป้าหมาย → วางแผน → ดึงความจำ → เลือกเครื่องมือ → ตรวจ policy → ลงมือ → ยืนยันผล → บันทึกและปรับปรุง

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> AI agent ที่ลงมือได้จริงในองค์กรยังมีน้อย และเหตุผลมีสามเรื่อง… **ปัญหา:** ทีมเอา LLM ไปต่อ API แล้วปล่อยให้มันทำงาน พอถึงงานที่แตะระบบจริง เช่นรีสตาร์ตเซิร์ฟเวอร์หรือแก้ข้อมูลลูกค้า ก็ไม่มีใครกล้าเปิดให้ใช้ **สาเหตุ:** สิทธิ์อยู่ในตัว agent เอง ไม่มีด่านอนุญาตแยก ทำแล้วย้อนไม่ได้ และไม่มีหลักฐานว่าทำอะไรไป **ทางแก้:** แยก agent เป็นหกส่วน ให้โมเดลแค่เสนอ ให้ policy นอกโมเดลเป็นคนอนุญาต ให้การลงมือย้อนกลับได้ และให้ observability ยืนยันผล ยกตัวอย่าง agent ดูแล Kubernetes เจอ pod ล่มซ้ำ มันเสนอให้รีสตาร์ตหรือเพิ่ม memory ได้ แต่ policy ของ production เป็นคนตัดสินว่าทำได้ไหม แล้วค่อยตรวจว่าบริการกลับมาจริงและลงบันทึกใน ServiceNow — agent ของคุณ ใครเป็นคนเซ็นอนุญาต?

**ทำพรุ่งนี้ได้เลย:** หยิบ agent หรือ automation ที่มีอยู่หนึ่งตัว แล้วเขียนตาราง 3 คอลัมน์: งานที่มันทำ · ระดับความอิสระ (อัตโนมัติ / อัตโนมัติในขอบเขต / ต้องอนุมัติ) · ใครหรืออะไรเป็นคนอนุญาต ช่องไหนตอบว่า "ตัว agent เอง" คือจุดเสี่ยงแรก

**⚠️ ข้อควรระวัง:** ภาพเขียนว่า "Closed Loop: Continuous Learning" แต่โพสต์บอกชัดว่า telemetry ต้องกลับไปปรับ prompt, policy, runbook ผ่านการรีวิว ไม่ใช่ให้ agent เรียนรู้เองโดยไม่มีคนดู · ป้ายบน MCP tool (เช่น บอกว่าอ่านอย่างเดียว) เชื่อไม่ได้ถ้าไม่ได้มาจาก server ที่ไว้ใจ — ต้องบังคับสิทธิ์ที่ปลายทางเอง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- AI agent ระดับองค์กรต้องมีส่วนประกอบอะไรบ้าง ถึงจะยอมให้มัน "ลงมือ" กับระบบจริงได้
- ควรให้ agent อิสระแค่ไหน และใครเป็นคนอนุญาต

**ทำไมตอนนี้:** agent เริ่มต่อเครื่องมือได้ง่ายผ่าน MCP และ API ทำให้แต่ละฝ่ายทำ agent ใช้เองได้เร็ว คำถามจึงย้ายจาก "ทำได้ไหม" เป็น "ปล่อยให้ทำได้แค่ไหน และพิสูจน์ได้ไหมว่าทำอะไรไป" · ภาพนี้คือภาพขยายของ "agentic AI" ใน [[2026-11-13-ea-enterprise-operating-system]] และเป็นภาค single-agent ระดับองค์กรของ [[2026-11-16-newsroom-multi-agent-architecture]]

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| agent ในองค์กรไม่ใช่แค่ LLM ต่อ API แต่เป็นระบบที่มี state และมี policy กำกับ (เรียบเรียง) | ต้องออกแบบแบบระบบซอฟต์แวร์ทั่วไป มี contract, สิทธิ์, transaction, log — โมเดลเป็นแค่ส่วนหนึ่ง |
| Reasoning เสนอการกระทำ แต่ไม่ควรให้สิทธิ์ตัวเองลงมือ (เรียบเรียง) | แยก "ผู้เสนอ" กับ "ผู้อนุมัติ" แบบ maker–checker ในธนาคาร |
| บังคับ policy นอกโมเดล ที่ tool gateway และขอบเขตการรัน คำตอบที่โน้มน้าวเก่งไม่ใช่การอนุญาต (เรียบเรียง) | ตรงกับ OWASP LLM06 Excessive Agency ที่ให้ทำ authorization ในระบบปลายทาง และแนวคิด PDP/PEP ของ Zero Trust |
| memory ต้องไม่ข้ามสิทธิ์การเข้าถึงข้อมูล (เรียบเรียง) | RAG ต้องกรองตามสิทธิ์ของผู้ใช้ที่ขอ ไม่ใช่สิทธิ์ของ agent — ไม่งั้น agent กลายเป็นทางลัดอ่านเอกสารลับ |
| วัดผลที่ยืนยันแล้ว ไม่ใช่คำตอบของโมเดล (เรียบเรียง) | KPI ของ agent คือผลลัพธ์ทางธุรกิจที่ตรวจได้ (บริการกลับมาจริง) ไม่ใช่ความแม่นของข้อความ |
| autonomy ตามความเสี่ยง: อ่าน log อัตโนมัติ · diagnostics อัตโนมัติในขอบเขต · เปลี่ยน production ต้องอนุมัติ | ความอิสระเป็นค่าต่อ "งาน" ไม่ใช่ต่อ "agent" — agent ตัวเดียวมีหลายระดับได้ |

## หลักการสำคัญ
1. **โมเดลเสนอ ระบบอนุญาต** — เพราะโมเดลถูกชักนำได้ (prompt injection) การอนุญาตจึงต้องอยู่ที่ที่โมเดลแตะไม่ได้
2. **สิทธิ์ของ agent ≤ สิทธิ์ของผู้สั่ง** — ทำงานในนามผู้ใช้ด้วยสิทธิ์น้อยที่สุด กันไม่ให้ agent เป็นช่องยกระดับสิทธิ์
3. **เครื่องมือมีสัญญาชัด** — schema, สิทธิ์, side effect, timeout, error, version ทำให้ตรวจและทดสอบได้ก่อนเปิดให้ใช้
4. **ทุกการลงมือย้อนกลับได้หรือชดเชยได้** — idempotency key, retry มีเพดาน, ตรวจเงื่อนไขก่อนทำ, rollback/compensating action
5. **ความอิสระไล่ตามความเสี่ยง** — งานอ่านปล่อยได้ งานแก้ production ต้องมีคนอนุมัติ
6. **พิสูจน์ได้ว่าเกิดอะไรขึ้น** — trace, tool call, policy decision, ต้นทุน, ผลที่ยืนยัน และใช้ข้อมูลนี้ปรับระบบผ่านการรีวิว

## เฟรมเวิร์ก

**6 ความสามารถ (แถวบนของภาพ)**
| ส่วน | หน้าที่ (คำกริยา) | ประกอบด้วย |
|---|---|---|
| Reasoning | proposes — ตีความเป้าหมาย สร้างแผนที่มีขอบเขต | goal interpretation · task decomposition · model routing · replanning & verification |
| Memory | contextualizes — บริบทระหว่างทำงานและความรู้ระยะยาว | session state · checkpoints · RAG · persistent memory with provenance |
| Tools | connect — เชื่อม agent กับระบบองค์กร | MCP/API · databases & cloud SDKs · ITSM & automation · structured tool contracts |
| Policy | authorizes — ตัดสินว่า agent ทำอะไรได้ | identity & access · least privilege · approval gates · policy-as-code |
| Execution | acts — รันการกระทำที่อนุมัติแล้วแบบเชื่อถือได้ | orchestration & job queues · idempotency & retries · rollback & recovery · human escalation |
| Observability | verifies — วัด ตรวจ ปรับปรุง | logs/metrics/traces · cost & latency · outcome verification · evaluation & audit evidence |

**7 ชั้นสถาปัตยกรรม (บนลงล่าง):** Interaction → Reasoning & Orchestration → Context & Memory → Tools & Integration → Policy Decision & Enforcement → Governed Execution → Observability & Evaluation · ด้านข้างมี Data Flow, Agent Control Boundary, Execution Boundary

**Autonomy by risk**
| งาน | ระดับ | การควบคุม |
|---|---|---|
| อ่าน metrics และ log | Automatic | RBAC checks |
| รัน diagnostics | Bounded automatic | allowlisted actions |
| เปลี่ยน production | Governed | ต้องผ่าน approval และ policy |

**ลำดับในตัวอย่าง Kubernetes SRE agent:** CrashLoopBackOff alert → ดึง runbook และประวัติ incident → query Kubernetes + Prometheus → ตรวจ policy สิทธิ์ production → รัน diagnostics/แก้ไขที่อนุมัติ → ยืนยันว่าบริการกลับมา และบันทึกหลักฐาน

## วิเคราะห์ 5 มุม
### Business
- ลดเวลาแก้ incident ได้โดยไม่ต้องยอมรับความเสี่ยงที่ agent แก้ production เอง
- ผู้ตรวจสอบ (audit, regulator) ต้องการหลักฐานว่าใครอนุมัติอะไร — สถาปัตยกรรมนี้ให้หลักฐานนั้น
- ต้นทุนต่องานที่สำเร็จ ใช้เทียบกับต้นทุนคนทำได้ตรงกว่าต้นทุน token
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ผู้บริหารกล้าอนุมัติ agent ที่แตะระบบจริง เพราะรู้ว่ามีเบรกและมีบันทึก

### Process
- ต้องมีตาราง "งาน × ระดับความอิสระ × ผู้อนุมัติ" เป็นเอกสารที่ทุกฝ่ายตกลงร่วมกัน
- runbook ที่ทีม SRE ใช้อยู่กลายเป็นความรู้ให้ agent — runbook ที่ไม่อัปเดตจะทำให้ agent ทำผิดตาม
- การเปลี่ยน production ผ่าน change management เดิม (ITSM) ไม่สร้างทางลัดใหม่
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** incident ปิดเร็วขึ้น และทุกการกระทำมี ticket ตามหลัง

### People
- หัวหน้ากะ/on-call เปลี่ยนจากคนลงมือเป็นคนอนุมัติและตรวจ
- ต้องมีเจ้าของ policy ชัด (security, platform) ไม่ใช่ทีม AI ตัดสินเอง — ดู [[2026-11-12-ai-governance-raci-who-owns-ai]]
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** คนเชื่อใจ agent เพราะเห็นว่ามันขออนุญาตก่อนทุกครั้งในงานเสี่ยง

### Technology
- tool gateway ที่บังคับ policy (ไม่ใช่ให้ agent ต่อตรง), policy-as-code (เช่น OPA) และ durable workflow
- RAG ต้องกรองตามสิทธิ์ผู้ใช้ และเก็บแหล่งที่มา (provenance)
- tracing ทุกขั้น รวม policy decision ไม่ใช่แค่ prompt/response
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** เปลี่ยนโมเดลได้โดยไม่ต้องเปลี่ยนระบบควบคุม

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Excessive agency | ความเสี่ยงที่ agent มีเครื่องมือ สิทธิ์ หรือความอิสระเกินจำเป็น จนผลลัพธ์ผิดหรือถูกชักนำกลายเป็นการกระทำที่เสียหาย (OWASP LLM06:2025) | ให้กุญแจทุกห้องกับพนักงานใหม่ที่ใครหลอกก็เชื่อ | ความเสียหายจาก AI มาจากสิทธิ์ที่ให้ไป มากกว่าจากความฉลาดของโมเดล | agent ที่ใช้อ่านอีเมลแต่มีสิทธิ์ส่งและลบอีเมลด้วย | คิดว่าเขียน prompt ห้ามไว้แล้วพอ |
| Tool contract | ข้อกำหนดของเครื่องมือที่ agent เรียก: input schema, สิทธิ์, side effect, timeout, error, version | ใบกำกับเครื่องมือในห้องเครื่องมือ: ใช้ทำอะไร ใครเบิกได้ อันตรายตรงไหน | ทดสอบ อนุมัติ และเปลี่ยนเวอร์ชันเครื่องมือได้แบบควบคุม | MCP tool มี inputSchema / outputSchema / annotations | เชื่อป้าย annotations จาก server ที่ไม่ได้ไว้ใจ |
| Tool gateway / Policy enforcement point | จุดกลางที่ทุกการเรียกเครื่องมือต้องผ่าน และเป็นที่บังคับ policy | ป้อมยามหน้าห้องเครื่องจักร ตรวจใบอนุญาตก่อนเข้า | ที่เดียวที่ security คุมได้และเก็บหลักฐานได้ | agent ขอ `kubectl rollout restart` → gateway เช็กสิทธิ์ prod → ส่งขออนุมัติ | ปล่อยให้บาง agent ต่อ API ตรงโดยไม่ผ่าน gateway |
| Autonomy by risk | ระดับความอิสระของ agent กำหนดต่อประเภทงานตามความเสี่ยง | พนักงานใหม่เบิกของเล็กได้เอง ของแพงต้องให้หัวหน้าเซ็น | เปิดใช้ agent ได้เร็วในงานเสี่ยงต่ำ โดยไม่ต้องรอระบบอนุมัติที่สมบูรณ์ | อ่าน log = อัตโนมัติ · แก้ prod = ต้องอนุมัติ | ตั้งระดับต่อ agent ทั้งตัว แทนที่จะตั้งต่องาน |
| CrashLoopBackOff | สถานะใน kubectl ที่บอกว่า container ใน pod ล่มและรีสตาร์ตซ้ำ ๆ โดยรอนานขึ้นทุกครั้ง (เป็น status สำหรับแสดงผล ไม่ใช่ pod phase) | เครื่องที่สตาร์ตแล้วดับซ้ำ ช่างจึงเว้นช่วงลองสตาร์ตใหม่นานขึ้นเรื่อย ๆ | บริการใช้ไม่ได้หรือใช้ได้บางส่วน ต้องหาสาเหตุ ไม่ใช่แค่รีสตาร์ต | config ผิด, memory ไม่พอ, dependency ล่ม | รีสตาร์ตซ้ำโดยไม่ดูสาเหตุ |

**คำที่มีอยู่แล้ว:**
- [[glossary#Least privilege (สำหรับ agent)]] — ที่นี่เพิ่ม "ทำงานในนามผู้ใช้" คือสิทธิ์ของ agent ต้องไม่เกินสิทธิ์ของคนที่สั่ง
- [[glossary#Human-in-the-loop / Approval gate]] — ใช้กับงาน Governed (เปลี่ยน production) เท่านั้น ไม่ใช่ทุกงาน
- [[glossary#Idempotency]] · [[glossary#Saga / Compensating transaction]] — คือชั้น Execution ของ agent
- [[glossary#Shift left / Policy as code]] — policy ของ agent เขียนเป็นโค้ดและทดสอบได้
- [[glossary#MCP (Model Context Protocol)]] — spec แนะนำให้มีคนปฏิเสธการเรียกเครื่องมือได้ และให้ server บังคับ access control เอง
- [[glossary#Observability]] · [[glossary#Evals]] · [[glossary#Agentic AI]] · [[glossary#Prompt injection]] · [[glossary#Zero Trust]] · [[glossary#SRE (Site Reliability Engineering)]]

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** เรื่องนี้คือการออกแบบ AI เอง คำถามที่ถูกคือ "ส่วนไหนต้องไม่ใช่ AI" (ความเห็น)
| ส่วน | ใช้ LLM | ไม่ควรใช้ LLM |
|---|---|---|
| Reasoning | ✅ ตีความ วางแผน เสนอ | — |
| Memory | ✅ สรุป ค้น RAG | ❌ ตัดสินสิทธิ์การเข้าถึง |
| Policy | ⚠️ ช่วยอธิบายเหตุผลให้คนอนุมัติ | ❌ เป็นผู้อนุญาตเอง |
| Execution | — | ❌ ตัดสิน retry/rollback แบบไม่มีกฎ |
| Observability | ✅ สรุป trace, LLM-as-judge ช่วยประเมิน | ❌ แก้ prompt/policy เองโดยไม่มีรีวิว |
- **สัญญาณว่าใช้ผิดทาง:** policy เขียนอยู่ใน system prompt · agent ใช้ service account ที่สิทธิ์สูงกว่าผู้ใช้ · ไม่มีใครตอบได้ว่าเมื่อวาน agent แก้อะไรไปบ้าง

## มุมวิพากษ์
- **เมื่อไม่เหมาะ:** งานถามตอบล้วน ๆ ที่ไม่ลงมือกับระบบไม่ต้องมีครบหกส่วน — ทำครบตั้งแต่วันแรกจะช้าและแพงเกินงาน
- **ข้อโต้แย้งที่แรงที่สุด:** ถ้าทุกอย่างต้องผ่าน approval agent ก็ไม่ต่างจาก ticket system เดิม คุณค่าจริงอยู่ที่งานระดับ Automatic และ Bounded ซึ่งต้องกล้าขยายเมื่อมีหลักฐาน
- **ความไม่สอดคล้องในต้นฉบับ:** ภาพเขียน "Closed Loop: Continuous Learning" แต่โพสต์เตือนเรื่อง self-learning loop ที่ไม่มีคนรีวิว · ภาพมี 7 ชั้น (เพิ่ม Interaction) แต่ความสามารถมี 6 · ตัวอย่าง Kubernetes ในภาพมี 6 ขั้น ในโพสต์มี 8 ขั้น — สาระไม่ขัดกัน แต่ถ้าเล่าต่อให้ใช้ตัวเลขชุดเดียว
- **ความเห็น vs หลักฐาน:** เป็นสถาปัตยกรรมอ้างอิงจากประสบการณ์ ไม่มีตัวเลขผลลัพธ์ประกอบ แต่หลักใหญ่ตรงกับ OWASP และ MCP spec (ดูภาคผนวก)
- **Conflict of interest:** ผู้เขียนไม่ระบุ ไม่มีชื่อผลิตภัณฑ์ขาย

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทุก agent ต้องเรียกเครื่องมือผ่าน tool gateway เดียว | Head of Platform / Security Architect | ช้าลงช่วงแรก · ถ้าไม่ทำ: agent ต่อตรง ไม่มีหลักฐาน | % tool call ที่ผ่าน gateway (ต้องวัด baseline ก่อน) |
| ตาราง autonomy by risk ต่อ use case | AI Product Owner + เจ้าของระบบ | ตั้งเข้มเกินจนไม่มีใครใช้ · ถ้าไม่ทำ: agent แก้ prod เอง | จำนวนงานในแต่ละระดับ · อัตราส่งคน |
| RAG กรองตามสิทธิ์ผู้ใช้ + เก็บ provenance | Data Owner + CISO | ต้นทุนทำ index ตามสิทธิ์ · ถ้าไม่ทำ: ข้อมูลรั่วผ่าน agent | จำนวนเอกสารที่ไม่ผ่านการกรองสิทธิ์ (ต้องวัด baseline ก่อน) |
| วัด agent ด้วย verified outcome + cost per successful task | AI Platform Lead + FinOps | วัดยาก ต้องเชื่อมกับ ITSM · ถ้าไม่ทำ: รายงานแต่ความแม่นของคำตอบ | task success rate, cost per successful task |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** โรงงานชิ้นส่วนยานยนต์ที่ทีม IT อยากใช้ agent ดูแลระบบ MES ตอนกลางคืน
- Automatic: อ่าน log ของ MES และ alert แล้วสรุปให้ on-call
- Bounded automatic: รันสคริปต์ตรวจ connection ไปยัง PLC gateway จากรายการที่อนุญาต
- Governed: รีสตาร์ต service ของ MES ระหว่างกะผลิต → ต้องให้หัวหน้ากะอนุมัติผ่าน ticket ใน ITSM
- หลังทำ: ตรวจว่าสถานีงานกลับมาส่งข้อมูลจริง แล้วแนบหลักฐานใน ticket

**คำถามสำหรับที่ประชุม**
1. agent ตัวนี้ใช้สิทธิ์ของใคร — ของผู้ใช้หรือ service account
2. ถ้า agent ทำผิดตอนตีสอง เราย้อนกลับได้ไหม และรู้ได้อย่างไรว่ามันทำอะไรไป
3. งานไหนที่เราพร้อมให้เป็น Automatic วันนี้ และหลักฐานอะไรจะทำให้เราขยายระดับ

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: AI ที่ทำงานแทนคนได้ต้องมีคนเซ็นอนุญาตก่อนทำเรื่องใหญ่ เหมือนเด็กฝึกงาน
- ทีม: โมเดลเสนอ gateway อนุญาต workflow ลงมือ trace ยืนยัน — อย่าใส่ policy ใน prompt
- ผู้บริหาร: เราเปิดใช้ agent ในงานเสี่ยงต่ำได้เลย และขยายเมื่อมีหลักฐาน โดยทุกการกระทำมีบันทึกให้ audit

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): ต่างจาก chatbot ที่ต่อ API ยังไง → ตอบ: chatbot ตอบแล้วจบ agent ลงมือกับระบบจริง จึงต้องมีชั้นอนุญาต การรันที่ย้อนได้ และหลักฐาน
- ถาม (ท้าทาย): ใส่ approval ทุกอย่างแบบนี้ agent จะเร็วกว่าคนตรงไหน → ตอบ: approval ใช้แค่งานเสี่ยงสูง งานอ่านและ diagnostics ที่อยู่ในรายการอนุญาตทำได้เอง ซึ่งเป็นงานส่วนใหญ่ของ incident
- ถาม (ท้าทาย): ใช้ LLM ตรวจ policy แทนได้ไหม → ตอบ: ช่วยอธิบายได้ แต่ไม่ควรเป็นผู้อนุญาต เพราะโมเดลถูกชักนำได้ OWASP แนะนำให้ทำ authorization ในระบบปลายทาง
- ถาม (เริ่มยังไง): ไม่มีเงินทำครบหกส่วนจะเริ่มตรงไหน → ตอบ: เริ่มจาก gateway + log ทุก tool call + ตาราง autonomy by risk สามอย่างนี้คุมความเสี่ยงได้มากที่สุดก่อน

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: 6 ความสามารถของ AI agent และคำกริยาของแต่ละตัว → ตอบ: Reasoning proposes · Memory contextualizes · Tools connect · Policy authorizes · Execution acts · Observability verifies
2. ถาม: ทำไม policy ต้องอยู่นอกโมเดล → ตอบ: โมเดลถูกชักนำได้ คำตอบที่โน้มน้าวเก่งไม่ใช่การอนุญาต ต้องบังคับที่ tool gateway / ระบบปลายทาง
3. ถาม: autonomy by risk สามระดับ → ตอบ: Automatic (อ่าน log, RBAC) · Bounded automatic (diagnostics, allowlist) · Governed (เปลี่ยน prod, ต้องอนุมัติ)
4. ถาม: tool contract มีอะไรบ้าง → ตอบ: input schema, สิทธิ์, side effect, timeout, error behavior, version
5. ถาม: key metrics ของ agent ในภาพ → ตอบ: task success rate, tool success rate, policy violations blocked, human escalation rate, recovery success rate, cost per successful task

## เชื่อมโยง
- [[2026-12-01-assess-before-building-ai-agent]] — ก่อนออกแบบ agent ประเมินว่าองค์กรมีอะไรแล้ว 5 ด้าน
- [[2026-11-16-newsroom-multi-agent-architecture]] — ภาพนั้นคือ multi-agent ที่มี critic และ governor ภาพนี้คือ agent ตัวเดียวที่ลงมือกับระบบองค์กร guardrail ↔ policy, governor ↔ observability
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — "อิสระในรั้ว" ที่นี่ทำเป็นตาราง autonomy by risk
- [[2026-11-12-ai-agent-context-types]] — ชั้น Memory: session state, checkpoint, RAG, persistent memory
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — ใครเป็นเจ้าของ policy และใครอนุมัติงาน Governed
- [[2026-11-11-integration-architecture-design-for-failure]] — idempotency, retry, compensating transaction คือชั้น Execution
- [[2026-11-13-ea-enterprise-operating-system]] · [[2026-11-13-target-enterprise-architecture-layers]] — agent เป็นชั้นหนึ่งใน target architecture และต้องผ่าน guardrail ขององค์กร
- [[2026-11-13-finops-financial-value-realization]] — cost per successful task
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — ทำไม agent ค้างที่ pilot: ไม่มีใครกล้าเปิดให้ลงมือเพราะไม่มีชั้นควบคุม
- [[2026-11-16-levi-strauss-17-agents-sdlc]] — กรณีจริงของ "agent ลงมือ คนตัดสินใจ" ใน SDLC พร้อม quality gates
- [[2026-11-17-self-service-data-platform-ai-agents]] — ภาพ agent 6 ตัวบน data platform ที่ยังขาด autonomy ตามความเสี่ยง
- [[2026-11-17-enterprise-context-fabric]] — โมเดลเสนอ policy อนุญาต ลงมือแบบย้อนได้ ตรงกับการแยก intelligence ออกจาก deterministic execution
- [[2026-11-17-decision-models-plus-llms]] — autonomy ตามระดับความเสี่ยง ตรงกับขั้น risk + confidence ก่อนให้ agent ลงมือ
- [[2026-11-17-traditional-vs-agentic-development]] — ชั้นสถาปัตยกรรม agent ละเอียดกว่ามิติที่ 2 และ 6 ของภาพนี้
- [[2026-11-17-eaga-constitutional-governance-architecture]] — หลัก "โมเดลเสนอ policy นอกโมเดลอนุญาต" คือแกนเดียวกับ Decision runtime แยกจาก Execution runtime
- [[2026-11-17-enterprise-ai-orchestration-engine]] — 6 ส่วนของ agent ระดับองค์กร ทับกับ 6 ขั้นนี้ แต่เน้น policy นอกโมเดลและการลงมือแบบย้อนได้มากกว่า
- [[2026-11-17-ai-replayability]] — การลงมือแบบย้อนได้และยืนยันผล ต้องอาศัยหลักฐานแบบเดียวกัน
- [[2026-11-17-enterprise-ai-data-leak-points]] — policy นอกโมเดลและ tool gateway คือที่อุดข้อ 10–12
- [[2026-11-17-ai-agent-end-to-end-loop]] — 6 ส่วนของ agent ระดับองค์กรเน้นด่าน policy นอกโมเดล ซึ่งคือ safety check ในขั้น 3
- [[2026-11-18-claude-ai-operating-system]] — ฝั่งองค์กรต้องมี policy และสิทธิ์รอบ agent ที่ภาพนี้ข้ามไป
- [[2026-11-18-enterprise-ai-platform-before-use-cases]] — ชั้น 4 แบบละเอียด: policy นอกโมเดล ลงมือแบบย้อนได้
- [[2026-11-18-ai-agent-operating-foundation]] — ตำแหน่งของ identity, tool gateway และ monitoring ในสถาปัตยกรรม
- [[2026-11-20-enterprise-ai-gateway-architecture]] — ตำแหน่งของ gateway ในสถาปัตยกรรม agent
- [[2026-11-23-ai-governance-vs-ai-security-agents]] — ลำดับ request → policy check → authorise tool → execute → log และเจ้าของสองฝั่ง
- [[2026-11-23-aws-enterprise-multimodal-ai-architecture]] — reference architecture ฝั่ง agent เทียบกับชั้น 4 ของภาพนี้
- [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — reference architecture ของ agent อีกแบบ เทียบชั้นกัน
- [[2026-12-01-agentic-sandbox-pattern]] — policy นอกโมเดล และลงมือแบบย้อนได้ ตรงกับ snapshot และ gate
- [[2026-12-02-agent-evolution-mcp-api-identity]] — "โมเดลเสนอ policy นอกโมเดลอนุญาต" ตรงกับขั้น Policy ในภาพ 3
- [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]] — สถาปัตยกรรม agent องค์กรทั่วไป เทียบกับแปดชั้นของธนาคาร
- [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — harness และสถาปัตยกรรม agent องค์กร
- [[2026-12-03-core-banking-to-ai-first-banking]] — policy นอกโมเดลอนุญาต ลงมือแบบตรวจย้อนได้ ตรงกับ policy gate และ scoped audited actions
- [[2026-12-03-enterprise-ready-ai-agent]] — หกส่วนของ agent ระดับองค์กร: policy นอกโมเดล ลงมือย้อนได้ ตรงกับวง Tools และ Security
- [[2026-12-03-agent-delegation-architecture]] — policy นอกโมเดลและลงมือแบบย้อนได้
- [[2026-12-03-agent-policy-decision-point]] — policy นอกโมเดลอนุญาต แนวคิดเดียวกัน
- [[2026-12-08-production-agentic-reference-architecture]] — หกส่วนของ agent ระดับองค์กร: โมเดลเสนอ policy อนุญาต ตรงกับแถบ tool authorization ในภาพนี้

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->

## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวตั้ง พื้นขาวอมฟ้า กล่องสีน้ำเงิน เขียวอมฟ้า ม่วง ไม่มีชื่อผู้เขียนหรือโลโก้

**หัวเรื่อง:** AI Agent Reference Architecture
**หัวรอง:** A governed, stateful, observable enterprise agent system
**คำอธิบาย (เรียบเรียง):** agent ในองค์กรวางแผน ดึงบริบท เรียกเครื่องมือ ใช้ policy รันการกระทำที่อนุมัติแล้ว และเฝ้าดูผลต่อเนื่อง

#### แถบลำดับ
Reasoning → Memory → Tools → Policy → Execution → Observability · ลูกศรวนกลับ "Closed Loop: Continuous Learning and Improvement"

#### 6 การ์ดความสามารถ
- **Reasoning** — Interprets goals and creates a bounded plan · Goal interpretation · Task decomposition · Model routing · Replanning and verification
- **Memory** — Provides working context and long-term knowledge · Session state · Checkpoints · RAG and knowledge retrieval · Persistent memory with provenance
- **Tools** — Connects the agent to enterprise systems and actions · MCP and API integration · Databases and cloud SDKs · ITSM and automation tools · Structured tool contracts
- **Policy** — Decides what the agent is allowed to do · Identity and access control · Least privilege · Approval gates · Policy-as-code enforcement
- **Execution** — Runs approved actions through reliable workflows · Orchestration and job queues · Idempotency and retries · Rollback and recovery · Human escalation when needed
- **Observability** — Measures, audits, and improves the agent · Logs, metrics, traces · Cost and latency tracking · Outcome verification · Evaluation and audit evidence

#### Reference Architecture Layers
- ซ้าย: User Requests (Goals, Tasks, Events) · Data & Context Flow (↓/↑) · Control Boundaries (Policy, Access, Approvals)
- ชั้น: Interaction Layer (Users, Chat/UI, APIs, ServiceNow, Events) → Reasoning & Orchestration Layer (goal understanding, planning, task decomposition, model routing) → Context & Memory Layer (session state, checkpoints, RAG, persistent memory with provenance) → Tools & Integration Layer (MCP, enterprise APIs, databases, cloud SDKs, ITSM, automation) → Policy Decision & Enforcement Layer (authorization, least privilege, approval gates, policy-as-code) → Governed Execution Layer (workflow orchestration, job queues, retries, rollback, human escalation) → Observability & Evaluation Layer (logs, metrics, traces, cost/latency, outcome verification, audit evidence)
- ขวา: Data Flow (Context, Memory, Tool I/O, Results) · Agent Control Boundary (Policy & Access Enforcement) · Execution Boundary (Actions in Enterprise Systems)

#### End-to-End Agent Lifecycle (8 ขั้น)
1. Receive goal — รับเป้าหมายจากผู้ใช้ ระบบ หรือ event (เช่น alert, request, task)
2. Reason and plan — ตีความและสร้างแผนที่มีขอบเขตและทำได้
3. Retrieve memory — โหลดบริบท session state และความรู้ในอดีต
4. Select tools — เลือกเครื่องมือและ input ที่ผ่านการตรวจ (APIs, MCP, ITSM, databases)
5. Evaluate policy — ตรวจสิทธิ์ ความเสี่ยง และเงื่อนไขอนุมัติ
6. Execute — รันการกระทำที่อนุมัติผ่าน workflow ที่เชื่อถือได้และมีการเฝ้าดู
7. Verify outcome — ตรวจผล (state เปลี่ยน, service health) และรับมือเมื่อพัง
8. Observe and improve — บันทึก telemetry หลักฐาน audit และ feedback (ทั้งหมด เรียบเรียง)

#### Autonomy by Risk
| Activity / Task | Autonomy Level | Control / Guardrail |
|---|---|---|
| Read metrics and logs | Automatic | RBAC checks |
| Run diagnostics | Bounded automatic | Allowlisted actions |
| Production changes | Governed | Approval and policy required |

#### Enterprise Use Case: Kubernetes SRE Agent
CrashLoop BackOff alert → Retrieve runbooks and incident history → Query Kubernetes and Prometheus → Policy check for production access → Run approved diagnostics / remediation → Verify service recovery and record evidence

#### Key Metrics
Task success rate · Tool success rate · Policy violations blocked · Human escalation rate · Recovery success rate · Cost per successful task

#### Core Architecture Principles
Reasoning proposes · Memory contextualizes · Tools connect · Policy authorizes · Execution acts · Observability verifies

#### ข้อความปิด (เรียบเรียง)
agent ในองค์กรไม่ใช่ LLM ที่มีเครื่องมือ แต่เป็นระบบซอฟต์แวร์ที่มีการกำกับ มี state กู้คืนได้ และสังเกตได้

**การจัดกลุ่มในภาพ**
| สี | กลุ่ม | ความหมาย |
|---|---|---|
| น้ำเงิน | Reasoning, Tools | การคิดและการเชื่อมต่อ |
| เขียวอมฟ้า | Memory, Execution | state และการลงมือ |
| ม่วง | Policy, Observability | การควบคุมและการตรวจ |

### โครงสร้างภาพ
- **ประเภทโครง:** หลายแผงซ้อนกัน — flow 6 ขั้น (บน) → รายละเอียด 6 การ์ด → ชั้นสถาปัตยกรรม (ซ้าย) คู่กับ lifecycle 8 ขั้น (ขวา) → ตาราง autonomy คู่กับ use case → metrics → principles → ข้อความปิด
- **ความสัมพันธ์:** หกความสามารถคือแกน ชั้นสถาปัตยกรรมคือ "อยู่ตรงไหน" lifecycle คือ "ทำตามลำดับอะไร" autonomy คือ "อิสระแค่ไหน" use case คือ "หน้าตาจริง" metrics คือ "วัดอะไร"
- **ลำดับการอ่าน:** บนลงล่าง ซ้ายไปขวา
- **ข้อความสำคัญ:** แถบล่างสุด — agent คือระบบที่มีการกำกับ ไม่ใช่ LLM + tools
**สิ่งที่ภาพเพิ่มจากข้อความ:** ตาราง Autonomy by Risk, 7 ชั้นพร้อมขอบเขต (control/execution boundary), และ key metrics 6 ตัว ไม่มีในโพสต์ ส่วนโพสต์เพิ่มรายละเอียด tool contract และคำเตือนเรื่อง self-learning loop ที่ภาพไม่มี

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ควรบังคับการอนุญาตนอกโมเดล ไม่ให้ LLM ตัดสินเองว่าทำได้หรือไม่ | ✅ ยืนยัน — OWASP LLM06:2025 Excessive Agency แนะนำ complete mediation: ทำ authorization ในระบบปลายทาง, จำกัดเครื่องมือและสิทธิ์, ให้คนอนุมัติงาน high-impact; สาเหตุมี 3 แบบ (functionality, permissions, autonomy เกิน) | หลัก: [OWASP GenAI LLM06:2025](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) |
| เครื่องมือต้องมีสัญญาชัด (schema, ฯลฯ) และควรมีคนอนุมัติ | ✅ ยืนยันบางส่วน — MCP spec (2025-06-18) กำหนด tool มี name, description, inputSchema, outputSchema (ไม่บังคับ), annotations; บอกว่า SHOULD มี human in the loop ที่ปฏิเสธได้; client MUST ถือว่า annotations ไม่น่าเชื่อถือถ้าไม่ได้มาจาก server ที่ไว้ใจ; server MUST ตรวจ input, ทำ access control, rate limit; client SHOULD ตั้ง timeout และ log เพื่อ audit · ส่วน "permissions, side effects, version" ใน contract เป็นข้อเสนอของผู้เขียน ไม่ใช่ field ใน spec | หลัก: [MCP spec — Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) |
| CrashLoopBackOff คือ pod ที่ล้มเหลวซ้ำ | ✅ ยืนยัน — เป็น status ที่ kubectl แสดงเมื่อ pod เริ่มไม่สำเร็จซ้ำ ไม่ใช่ pod phase · ⚠️ ค่าหน่วงเวลา (เริ่ม ~10 วิ เพิ่มเท่าตัว สูงสุด 5 นาที) ยังไม่ได้ตรวจกับหน้าเอกสาร และรุ่นใหม่อาจปรับได้ | หลัก: [Kubernetes — Pod Lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/) |
| แยก policy decision กับ enforcement point | ✅ ยืนยัน (ตรวจในโน้ตก่อนหน้า) — NIST SP 800-207 ใช้ PDP/PEP | หลัก: [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) |
| ตัวเลขในต้นฉบับ | ℹ️ ไม่มีสถิติ — มีแค่จำนวนส่วน (6 ความสามารถ, 7 ชั้น, 8 ขั้น lifecycle, 6 ขั้น use case ในภาพ vs 8 ขั้นในโพสต์) | ภาพและโพสต์ต้นฉบับ |

### แหล่งอ้างอิง
- ภาพ "AI Agent Reference Architecture" + โพสต์ LinkedIn "AI Agent Reference Architecture: From Intelligent Reasoning to Governed Execution" (ผู้เขียนไม่ระบุ)
- OWASP GenAI Security Project — LLM06:2025 Excessive Agency
- Model Context Protocol Specification 2025-06-18 — Tools
- Kubernetes Documentation — Pod Lifecycle
- NIST SP 800-207 Zero Trust Architecture
