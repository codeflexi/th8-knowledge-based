---
title: Multi-agent แบบมีหัวหน้า vs แบบ swarm — อิสระได้ แต่ต้องอยู่ในรั้ว
source: AI Swarms vs. Multi-Agent Systems (post) + "Orchestrated Multi-Agent Systems vs. Decentralized AI Swarms" (reference architecture infographic) — ผู้โพสต์ไม่ระบุ — LinkedIn
source_date: unknown
captured: 2026-11-11
type: infographic
tags: [#agentic-AI, #multi-agent, #AI-architecture, #governance, #enterprise-architecture]
related: [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-11-ea-stop-enforcing-start-influencing]], [[2026-11-11-redis-ten-use-cases]], [[2026-11-11-how-a-bank-works-interview]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-12-ai-agent-context-types]], [[2026-11-16-newsroom-multi-agent-architecture]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-decision-models-plus-llms]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-12-04-six-agent-design-patterns]], [[2026-12-13-governed-autonomy-agent-orchestration-manager]], [[2026-12-14-mosaic-multi-agent-clinical-trial]]
---

# Multi-agent แบบมีหัวหน้า vs แบบ swarm — อิสระได้ แต่ต้องอยู่ในรั้ว

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** ระบบ AI หลาย agent มีสองแบบ คือมีหัวหน้าสั่งงาน (orchestrated MAS) กับให้ agent รับงานกันเอง (swarm) งานที่มีกฎและต้องตรวจสอบได้ควรมีหัวหน้า งานสำรวจปลายเปิดให้อิสระได้ แต่ไม่ว่าแบบไหน ต้องออกแบบ 5 เรื่องเดียวกัน และความอิสระต้องอยู่ในรั้วของ security, การตรวจ และการอนุมัติ

**ภาพเปรียบ:** เหตุน้ำท่วมใหญ่ อาสาสมัครหลายกลุ่มรับงานกันเองผ่านกลุ่มไลน์และแผนที่ที่แชร์กัน ใครอยู่ใกล้ใครถนัดก็ไป (swarm) ได้ทั่วถึงและเร็ว แต่การจ่ายเงินช่วยเหลือหรือการเข้าพื้นที่อันตราย ต้องผ่านศูนย์บัญชาการที่มีผู้รับผิดชอบชัดและมีบันทึก (orchestrator) เหตุการณ์จริงจึงมักผสมกัน คืออิสระในพื้นที่ที่ศูนย์กำหนด (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **ต่างกันที่ใครตัดสินว่าใครทำอะไร** — MAS: orchestrator วางแผน ส่งงาน คุม state ผลลัพธ์คาดเดาได้และตามรอยเป็นเส้นตรง แต่หัวหน้าล่มทั้งระบบหยุด · Swarm: agent รับงานเองผ่าน shared context ยืดหยุ่นและพังบางส่วนได้ แต่ตามรอยยากและต้นทุนไม่แน่นอน
2. **เลือกตามงาน** — งานที่มีกฎและต้อง audit (สินไหม, ข้อยกเว้นทางการเงิน, compliance review) ใช้ MAS · งานสำรวจ (research, หาสาเหตุ, สำรวจสถานการณ์) ให้อิสระได้ · ในองค์กรส่วนใหญ่ควรผสม: สำรวจอิสระ แต่ security, validation และการอนุมัติอยู่ที่ศูนย์กลาง
3. **5 เรื่องต้องมีเสมอ** — Context (state ร่วมและความสด) · Coordination (ส่งต่อและแก้ความขัดแย้ง) · Resilience (กันพังลุกลาม) · Observability (ตามรอยทุก tool call และ handoff) · Governance (สิทธิ์ ความรับผิดชอบ และคนอนุมัติ)

**คำช่วยจำ:** "หัวหน้าหรือเพื่อนร่วมทีม · งานมีกฎใช้หัวหน้า · อิสระในรั้ว"
**5 เรื่อง:** "บริบท · ประสาน · ทนพัง · ตามรอย · กำกับ"

**ภาพรวมเป็นขั้นตอน:** เป้าหมายผู้ใช้ → ถามว่างานมีขั้นตอนตายตัวและต้อง audit ไหม → ใช่: orchestrator (planner, router, state, guardrails) ส่งงานให้ agent เฉพาะทาง · ไม่: agent สำรวจกันเองบน shared context → ทั้งสองแบบผ่านรั้วกลาง (policy, guardrails, human approval) → tracing และ evals

**Think on Your Feet (60–90 วินาที)** — โครง: 3 ด้าน (Triangle)
> คำถามว่า AI หลาย agent ควรมีหัวหน้าหรือให้คุยกันเอง ผมมองเป็นสามด้านครับ
> ด้านแรกคือ **การควบคุม** แบบมีหัวหน้า orchestrator วางแผนและส่งงาน ผลลัพธ์คาดเดาได้ ตามรอยได้เป็นเส้นตรง เหมาะกับงานที่มีกฎอย่างการพิจารณาสินไหม แต่ถ้าหัวหน้าล่ม ทั้งระบบก็หยุด
> ด้านที่สองคือ **ความยืดหยุ่น** แบบ swarm ให้ agent รับงานเองและแลกข้อมูลกัน เหมาะกับงานสำรวจอย่างหาสาเหตุไลน์ผลิตหยุด แต่ตามรอยยากและต้นทุนเดายาก
> ด้านที่สามคือ **สิ่งที่ต้องมีเหมือนกัน** ไม่ว่าแบบไหนต้องจัดการ context, การประสาน, การกันพังลุกลาม, การตามรอย และคนอนุมัติ
> สรุปคือ ความอิสระของ agent ไม่ใช่ข้อดีในตัวเอง องค์กรควรให้อิสระในการสำรวจ แต่เก็บ security และการอนุมัติไว้ตรงกลาง

**ทำพรุ่งนี้ได้เลย:** เอา use case agent ที่ทีมกำลังทำมาหนึ่งงาน แล้วตอบว่าขั้นไหนต้องตรวจสอบย้อนหลังได้ ขั้นไหนปล่อยให้สำรวจได้ และใครเป็นคนอนุมัติขั้นสุดท้าย

**⚠️ ข้อควรระวัง:** คำว่า "swarm" ในเครื่องมือจริง (OpenAI Swarm, langgraph-swarm) ส่วนใหญ่หมายถึง agent ส่งงานต่อกันเอง (handoff) ไม่ใช่ฝูงที่เกิดพฤติกรรมร่วมแบบในภาพ และ OpenAI Swarm เป็นโครงการทดลองที่ถูกแทนด้วย Agents SDK แล้ว · ตัวเลข "multi-agent ใช้ token ราว 15 เท่าของแชต" มาจากแหล่งรองที่สรุปบทความของ Anthropic ยังไม่ได้เทียบกับต้นฉบับ

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** เมื่อ AI agent หลายตัวทำงานร่วมกัน ควรให้มีศูนย์กลางควบคุม หรือให้ agent ประสานกันเอง และต้องออกแบบอะไรให้ระบบเชื่อถือได้
- **ทำไมสำคัญตอนนี้:** องค์กรไทยเริ่มขยับจาก chatbot ตัวเดียวไปเป็นหลาย agent ที่เรียกระบบจริง (SAP, CRM, core banking) ถ้าเลือกแบบผิด จะได้ระบบที่ audit ไม่ได้ในงานที่ต้อง audit หรือระบบที่แข็งเกินไปในงานที่ต้องสำรวจ (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ทั้งสองแบบอยู่ใต้ร่ม multi-agent แต่วิธีประสานต่างกัน | คำถามจริงคือ "ใครตัดสินลำดับงาน" ไม่ใช่จำนวน agent |
| MAS: supervisor คุม state, retry, error handling ตามรอยได้ | เหมือน orchestration ใน integration ([[2026-11-11-integration-architecture-design-for-failure]]) |
| Swarm: ความท้าทายเปลี่ยนจากจัดการ workflow เป็นจัดการพฤติกรรมรวม | เหมือน choreography คือยืดหยุ่นแต่ไม่มีใครเห็นภาพรวม |
| ความท้าทายจริงคือ 5 มิติ: context, coordination, resilience, observability, governance | 5 เรื่องนี้คือ checklist ใช้รีวิว agent architecture ได้ทันที |
| ความอิสระอย่างเดียวไม่ใช่ข้อได้เปรียบทาง architecture | ระวังการขายว่า "autonomous" เป็นจุดเด่น ([[glossary#Agent washing / Error compounding]]) |
| hybrid: สำรวจแบบกระจาย ภายในขอบเขต security, validation, approval ที่บังคับจากศูนย์กลาง | คำตอบที่ใช้กับองค์กรไทยส่วนใหญ่ได้ |

## หลักการสำคัญ
1. **ใครตัดสินลำดับงานคือแกนของการออกแบบ** — ส่งผลต่อการตามรอย ต้นทุน และความเสี่ยง
2. **งานมีกฎต้องตามรอยได้** — ผู้ตรวจต้องดูได้ว่าใครตัดสินอะไรจากข้อมูลไหน
3. **งานสำรวจได้ประโยชน์จากความหลากหลาย** — หลายมุมคิดพร้อมกันเจอคำตอบที่เส้นทางเดียวไม่เจอ
4. **อิสระในรั้ว** — สำรวจได้ แต่สิทธิ์ การตรวจผล และการอนุมัติอยู่ตรงกลาง
5. **ความผิดพลาดลุกลามได้** — agent หนึ่งผิด agent ต่อไปรับข้อมูลผิดต่อ ต้องมีจุดตรวจระหว่างทาง
6. **ทุกการตัดสินใจต้องมีเจ้าของ** — agent ทำงานได้ แต่ความรับผิดชอบยังเป็นของคน

## เฟรมเวิร์ก
**ตารางเปรียบเทียบ (จากภาพ)**
| มิติ | MAS (orchestrated) | Swarm (decentralized) |
|---|---|---|
| Coordination | Central orchestrator | Peer-to-peer |
| Task allocation | Planned & routed | Self-claimed |
| Control | Workflow-driven | Distributed |
| Execution | Deterministic | Emergent |
| Failure mode | Orchestrator = SPOF | Graceful degradation |
| Auditability | High · linear trace | Harder · graph trace |
| Cost / latency | Predictable | Variable |
| Best for | Regulated workflows | Open-ended problems |

**ชิ้นส่วนของแต่ละแบบ**
```
MAS:   Client → Orchestrator (Planner · Router · State Mgr · Guardrails) → Data / Analysis / Retrieval / Action agents
       Shared platform services: Memory · Tools (MCP) · Policy · Observability (tracing, evals)
Swarm: Client → Retrieval ↔ Investigation ↔ Pricing ↔ Reasoning ↔ Compliance (ไม่มีศูนย์กลาง, shared context · event mesh)
       Swarm runtime services: Blackboard · Consensus (voting, merge) · Guardrails (per-agent) · Tracing (emergent paths)
```

**Hybrid ที่ใช้ได้จริง** (ตีความจาก "My Perspective")
```
Orchestrator กำหนดเป้า งบ และขอบเขต → กลุ่ม agent สำรวจอิสระ (swarm) → Orchestrator รวมผล + ตรวจ (validation) → คนอนุมัติ → Action agent ลงมือในระบบจริง
```

## วิเคราะห์ 5 มุม
### Business
- MAS ต้นทุนคาดเดาได้ เหมาะกับงานปริมาณมากที่ต้องคุมงบ
- swarm อาจเจอคำตอบดีกว่าในงานวิเคราะห์ แต่ต้นทุนต่องานแกว่ง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เลือก architecture ตาม use case แทนตามกระแส

### Process
- ต้องกำหนดจุดที่คนอนุมัติ (human approval) ในทุกงานที่มีผลต่อเงิน ลูกค้า หรือกฎหมาย
- ต้องมี eval ทดสอบระบบก่อนและหลังปล่อย
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ผ่าน audit และ risk review ได้เร็วขึ้น

### People
- ต้องมีเจ้าของ agent แต่ละตัว และเจ้าของผลลัพธ์ทั้งเส้น
- ทีม risk และ compliance ต้องเข้าใจว่าตามรอยแบบ graph อ่านยังไง
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เลิกถามว่า "AI ตัดสินเอง ใครรับผิดชอบ"

### Technology
- ใช้ framework ที่มี state, checkpoint และ tracing (เช่น LangGraph) แทนเขียน loop เอง
- shared context ต้องมีกติกาความสดและการล็อก (เทียบได้กับ lock และ blackboard บน Redis)
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ย้อนดูได้ว่า agent ไหนเรียก tool อะไรด้วยข้อมูลอะไร

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Multi-agent system (MAS) / Orchestrator | ระบบ AI หลาย agent ที่มีตัวกลางวางแผน ส่งงาน และคุม state | หัวหน้าเชฟสั่งงานแต่ละสเตชันในครัว | ผลลัพธ์คาดเดาได้ ตรวจสอบได้ | supervisor ส่งงานให้ data, analysis, retrieval, action agent | orchestrator กลายเป็นคอขวดและจุดล่มจุดเดียว |
| AI swarm | กลุ่ม agent ที่ประสานกันเองโดยไม่มีศูนย์กลาง รับงานเองและแชร์ข้อมูล | อาสาสมัครรับงานผ่านกลุ่มไลน์และแผนที่ร่วม | สำรวจปัญหาปลายเปิดได้หลายมุม | investigation, pricing, compliance agent ช่วยกันหาสาเหตุ | ตามรอยยาก ต้นทุนบานปลาย |
| Handoff | การที่ agent หนึ่งส่งงานและบริบทต่อให้อีก agent | ส่งเวรพร้อมสมุดบันทึก | กลไกหลักของ "swarm" ในเครื่องมือจริง | agent ฝ่ายขายส่งต่อให้ agent ฝ่ายเทคนิค | บริบทหายระหว่างส่งต่อ |
| Blackboard / Shared context | พื้นที่กลางที่ทุก agent อ่านเขียนผลงานและสถานะ | กระดานกลางที่ทุกทีมอัปเดตสถานการณ์ | ให้ agent รู้ว่าคนอื่นทำอะไรแล้ว | event mesh, shared memory | ข้อมูลเก่าหรือเขียนทับกัน |
| Single point of failure (SPOF) | ส่วนที่ถ้าล่ม ทั้งระบบหยุด | สะพานเดียวเข้าหมู่บ้าน | ความเสี่ยงของการรวมศูนย์ | orchestrator ล่ม งานทั้งหมดหยุด | ลืมทำสำรองหรือ checkpoint |
| Human-in-the-loop / Approval gate | จุดที่คนต้องตรวจหรืออนุมัติก่อน agent ทำต่อ | ลายเซ็นผู้จัดการก่อนจ่ายเงิน | รักษาความรับผิดชอบและลดความเสียหาย | อนุมัติก่อนจ่ายสินไหมเกินวงเงิน | ให้คนกดอนุมัติทุกเรื่องจนกลายเป็นพิธี |
| Evals | ชุดทดสอบวัดคุณภาพผลลัพธ์ของ AI อย่างสม่ำเสมอ | ข้อสอบมาตรฐานที่ใช้ซ้ำทุกครั้งที่แก้ระบบ | รู้ว่าแก้แล้วดีขึ้นหรือแย่ลง | ชุดเคสสินไหม 200 เคสพร้อมคำตอบที่ถูก | วัดแค่ความเร็ว ไม่วัดความถูก |
| MCP (Model Context Protocol) | มาตรฐานเปิดให้ AI เรียกใช้ tool และข้อมูลภายนอก | ปลั๊กมาตรฐานที่เสียบได้ทุกเครื่อง | เชื่อม agent กับระบบองค์กรแบบเดียวกัน | MCP server ของ CRM หรือฐานข้อมูล | เปิดสิทธิ์ tool กว้างเกินจำเป็น |

คำที่มีแล้ว: [[glossary#Agent washing / Error compounding]] — swarm ที่ส่งต่อกันหลายทอดเสี่ยงความผิดพลาดสะสม · [[glossary#Saga / Compensating transaction]] — orchestrator กับ choreography ใน saga คือ trade-off เดียวกับ MAS กับ swarm · [[glossary#Observability]] · [[glossary#DRI]] — governance ต้องมีเจ้าของผลลัพธ์ · [[glossary#Shared enterprise foundations]] — memory, tools, policy, observability ในภาพคือฐานร่วมของทุก agent

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** เรื่องนี้คือ AI โดยตรง คำถามที่ควรถามจึงเป็น "ต้องใช้หลาย agent ไหม" ซึ่งหลายงานใช้ workflow ธรรมดาหรือ agent ตัวเดียวก็พอ (ความเห็น)

| สถานการณ์ | แนวทาง |
|---|---|
| ขั้นตอนตายตัว กฎชัด | workflow / โปรแกรมปกติ + LLM เฉพาะขั้นที่อ่านเอกสาร |
| งานเดียว ใช้ tool ไม่กี่ตัว | agent ตัวเดียว |
| หลายขั้นที่ต้องความเชี่ยวชาญต่างกันและต้อง audit | MAS แบบ orchestrated |
| สำรวจปลายเปิด แตกงานทำขนานได้ | orchestrator + subagent ขนาน หรือ swarm ในรั้ว |

- **สัญญาณว่าใช้ผิดทาง:** เพิ่ม agent เพราะดูทันสมัย, ไม่มี eval, ไม่รู้ต้นทุนต่องาน, agent สั่งงานในระบบจริงโดยไม่มีจุดอนุมัติ

## มุมวิพากษ์
- **"Swarm เหมาะกับ research" ไม่ใช่คำตอบเดียว:** ระบบ research หลาย agent ของ Anthropic ใช้รูปแบบ orchestrator-worker คือหัวหน้าแตกงานให้ subagent ทำขนาน แล้วได้ผลดีกว่า agent เดี่ยว งานสำรวจจึงไม่จำเป็นต้องไร้ศูนย์กลาง
- **ภาพ swarm ในภาพเป็นแบบอุดมคติ:** blackboard, consensus voting และ emergent paths ใกล้กับงานวิจัยมากกว่าเครื่องมือที่ใช้ในองค์กรวันนี้ ซึ่งเป็นการส่งงานต่อกัน (handoff)
- **ต้นทุนไม่ได้ถูกพูดถึงมากพอ:** multi-agent ใช้ token มากกว่าแชตหลายเท่า (แหล่งรองอ้าง ~15 เท่า) งานปริมาณมากต้องคำนวณก่อน
- **"graceful degradation" ของ swarm มีเงื่อนไข:** agent ตัวหนึ่งพังแล้วระบบไปต่อได้ แต่ถ้าข้อมูลผิดถูกเขียนลง shared context ความผิดจะลามไปทุกตัว
- **ข้อดี:** การยก 5 มิติขึ้นมาเหนือเรื่องรวมศูนย์ vs กระจาย เป็นมุมที่ถูก และ hybrid ที่เสนอใช้กับองค์กรได้จริง

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| จัดประเภท use case agent เป็น "มีกฎ/ต้อง audit" กับ "สำรวจ" | เจ้าของ use case + AI architect | จัดผิดประเภท · ไม่ทำ = ใช้ architecture เดียวกับทุกงาน | % use case ที่ระบุประเภทและเหตุผล |
| กำหนดจุดอนุมัติของคน (approval gate) | เจ้าของ process + risk/compliance | อนุมัติมากจนช้า · ไม่ทำ = agent ทำเรื่องเสียหายโดยไม่มีใครรู้ | จำนวน action ที่ผ่าน/ไม่ผ่าน gate |
| บังคับ tracing ทุก tool call และ handoff | หัวหน้า AI platform | ต้นทุนเก็บ log · ไม่ทำ = อธิบาย auditor ไม่ได้ | % ธุรกรรมที่ย้อนดูได้ครบ |
| ตั้งงบ token และเวลาต่องาน | เจ้าของ use case + FinOps | งานถูกตัดกลางคัน · ไม่ทำ = ค่าใช้จ่ายบานปลาย | ต้นทุนต่องาน (ต้องวัด baseline ก่อน) |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):**
  - **บริษัทประกันไทย พิจารณาสินไหมรถยนต์** — ใช้ MAS: orchestrator ส่งงานให้ agent อ่านเอกสาร, agent ตรวจกรมธรรม์, agent ประเมินราคา แล้วรวมผล เคสเกินวงเงินต้องให้เจ้าหน้าที่อนุมัติ ทุกขั้นมี trace ให้ฝ่าย compliance
  - **โรงงานเครื่องดื่ม ไลน์ผลิตหยุดบ่อย** — ใช้แบบผสม: agent หลายตัวสำรวจพร้อมกัน (ข้อมูลเครื่องจักร, บันทึกซ่อมบำรุง, คุณภาพวัตถุดิบ, ตารางกะ) เขียนสมมติฐานลงกระดานกลาง แล้ว orchestrator รวมผลให้วิศวกรตัดสิน agent ไม่สั่งหยุดหรือเปลี่ยนค่าเครื่องจักรเอง

**คำถามสำหรับที่ประชุม (รีวิว agent architecture)**
1. ถ้า auditor ถามว่าทำไม agent ตัดสินแบบนี้ เราตอบได้ภายในกี่นาที
2. ถ้า agent ตัวหนึ่งให้ข้อมูลผิด อะไรกันไม่ให้ตัวอื่นใช้ข้อมูลนั้นต่อ
3. agent ไหนสั่งงานในระบบจริงได้ และต้องผ่านใครอนุมัติ
4. ต้นทุนต่องานเท่าไหร่ และใครดูงบ

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): MAS กับ swarm ต่างกันตรงไหน → ตอบ: MAS มีหัวหน้าวางแผนและส่งงาน swarm ให้ agent รับงานเองและแชร์ข้อมูลกัน ตัวแรกตามรอยง่าย ตัวหลังยืดหยุ่นกว่า
- ถาม (ท้าทาย): swarm ทนพังกว่า ทำไมไม่ใช้ทุกงาน → ตอบ: ทนต่อ agent ตัวเดียวล่ม แต่ไม่ทนต่อข้อมูลผิดที่ลามผ่าน shared context และ audit ยาก งานที่มีกฎจึงเสี่ยงกว่า
- ถาม (ท้าทาย): orchestrator เป็นจุดล่มจุดเดียว แก้ยังไง → ตอบ: เก็บ state เป็น checkpoint ให้กลับมาทำต่อได้ และแยก orchestrator ตามโดเมนไม่ให้ตัวเดียวคุมทุกอย่าง
- ถาม (เริ่มยังไง): องค์กรควรเริ่มแบบไหน → ตอบ: เริ่ม MAS กับงานที่มีกฎ เพราะคุมและวัดผลได้ แล้วเปิดพื้นที่สำรวจอิสระทีละส่วนภายในรั้ว security และการอนุมัติ

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: MAS กับ swarm ต่างกันที่อะไร → ตอบ: ใครตัดสินว่าใครทำอะไร — orchestrator วางแผนและส่งงาน vs agent รับงานเองผ่าน shared context
2. ถาม: งานแบบไหนเหมาะกับ MAS และแบบไหนเหมาะกับ swarm → ตอบ: MAS: งานมีกฎต้อง audit (สินไหม, การเงิน, compliance) · swarm: งานสำรวจปลายเปิด (research, หาสาเหตุ)
3. ถาม: 5 เรื่องที่ต้องออกแบบไม่ว่าแบบไหน → ตอบ: Context · Coordination · Resilience · Observability · Governance
4. ถาม: hybrid ที่ต้นฉบับเสนอคืออะไร → ตอบ: สำรวจแบบกระจาย ภายในขอบเขต security, validation และการอนุมัติที่บังคับจากศูนย์กลาง
5. ถาม: คำว่า swarm ในเครื่องมือจริงมักหมายถึงอะไร → ตอบ: agent ส่งงานต่อกันเอง (handoff) เช่น langgraph-swarm ส่วน OpenAI Swarm เป็นโครงการทดลองที่ถูกแทนด้วย Agents SDK

## เชื่อมโยง
- [[2026-11-11-integration-architecture-design-for-failure]] — MAS กับ swarm คือ orchestration กับ choreography ของ saga ในโลก agent: trade-off ระหว่างตามรอยง่ายกับยืดหยุ่นเหมือนกัน
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — agent ที่ไม่มีเจ้าของ ไม่มี eval และ audit ไม่ได้ คือเหตุผลที่ติด pilot ในองค์กรที่มีกฎ
- [[2026-11-11-ea-stop-enforcing-start-influencing]] — "อิสระในรั้ว" คือ Governance as a Service ในโลก agent: ให้ทีมสำรวจได้ แต่รั้วกลางเป็นบริการที่ใช้ร่วม
- [[2026-11-11-redis-ten-use-cases]] — blackboard และ shared context ของ swarm ต้องคิดเรื่องความสด การเขียนทับ และ lock แบบเดียวกับ Redis
- [[2026-11-11-how-a-bank-works-interview]] — งาน financial exception และ compliance ในภาพตรงกับ three lines: agent อยู่ line 1 การตรวจและอนุมัติต้องผ่าน line 2
- **[[2026-11-12-ai-governance-raci-who-owns-ai]]:** "อิสระในรั้ว" ต้องมีเจ้าของรั้ว: model owner และจุดอนุมัติของคน
- **[[2026-11-12-ai-agent-context-types]]:** Context เรื่องแรกใน 5 เรื่อง ขยายเป็น 10 แบบ: รู้ · ทำ · รั้ว
- **[[2026-11-16-newsroom-multi-agent-architecture]]:** ตัวอย่างละเอียดของ orchestrator + blackboard + critic ที่วีโต้ได้ + governor
- [[2026-11-16-ai-agent-reference-architecture]] — "อิสระในรั้ว" ทำเป็นตาราง autonomy by risk และ tool gateway
- [[2026-11-17-decision-models-plus-llms]] — router เลือกว่าคำขอไปหา agent ตัวไหน
- [[2026-11-17-integration-to-autonomous-orchestration]] — agentic AI workflows ในภาพใช้แบบ orchestrator ที่มีรั้ว ไม่ใช่ swarm
- [[2026-11-17-enterprise-ai-orchestration-engine]] — tool orchestration engine เป็นแบบ orchestrator ที่มีรั้ว
- [[2026-12-04-six-agent-design-patterns]] — orchestrator-workers ในภาพนี้คือแบบมีหัวหน้า ต่างจาก swarm
- [[2026-12-13-governed-autonomy-agent-orchestration-manager]] — orchestrator กับ swarm
- [[2026-12-14-mosaic-multi-agent-clinical-trial]] — supervisor vs swarm

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ไม่มีชื่อหรือลายน้ำผู้สร้าง

**หัวบน:** REFERENCE ARCHITECTURE · AGENTIC AI COORDINATION PATTERNS
**ชื่อเรื่อง:** Orchestrated Multi-Agent Systems vs. Decentralized AI Swarms
**คำอธิบายสี:** Pattern A — Hub-and-spoke control (ม่วง) · Pattern B — Peer-to-peer coordination (เขียว)

#### Pattern A — Multi-Agent System (MAS) · Orchestrated · Centralized
- Client / User Goal → **Orchestrator / Supervisor** (CONTROL PLANE): Planner · Router · State Mgr · Guardrails
- task dispatch → Data Agent (SQL · APIs) · Analysis Agent (Models · stats) · Retrieval Agent (RAG · search) · Action Agent (Write-back)
- tool / state calls → **SHARED PLATFORM SERVICES:** Memory (session state) · Tools (MCP servers) · Policy (governance) · Observability (tracing · evals)
- Flow: hub-and-spoke · single coordinator · deterministic, replayable

#### Pattern B — AI Swarm · Decentralized · Adaptive
- Client / User Goal → วงของ agent: Retrieval · Investigation · Pricing · Reasoning · Compliance เชื่อมกันทุกคู่ ตรงกลางเขียน "no central controller"
- ฐานวง: shared context · event mesh
- **SWARM RUNTIME SERVICES:** Blackboard (shared context) · Consensus (voting · merge) · Guardrails (per-agent policy) · Tracing (emergent paths)
- Flow: peer-to-peer · dynamic task claiming · emergent, exploratory

#### KEY DIFFERENCES
(ดูตารางเปรียบเทียบในส่วนเฟรมเวิร์ก — คัดลอกครบ 8 แถว)

#### WHEN TO USE
- **MAS:** Financial exception handling, claims processing, compliance reviews
- **Swarm:** Research, root-cause analysis, scenario exploration, multi-domain investigation

#### แถบล่าง: CROSS-CUTTING — Enterprise Architecture Considerations
01 Context — Shared state & freshness · 02 Coordination — Handoff & conflict resolution · 03 Resilience — Failure handling & recovery · 04 Observability — Tracing, metrics & evals · 05 Governance — Access, guardrails, human approval

**การจัดกลุ่มในภาพ:**
| ตำแหน่ง/สี | กลุ่ม | ความหมาย |
|---|---|---|
| ซ้าย ม่วง | Pattern A | ควบคุมจากศูนย์กลาง |
| กลาง เขียว | Pattern B | ประสานกันเอง |
| ขวา | Key differences + When to use | ช่วยเลือก |
| ล่าง พื้นดำ | Cross-cutting | ต้องมีทั้งสองแบบ |

### โครงสร้างภาพ
- **ประเภทโครง:** เปรียบเทียบสองฝั่ง + ตารางสรุป + แถบข้อพิจารณาร่วม
- **ความสัมพันธ์:** สองแบบเป็นทางเลือกคู่กัน และใช้ข้อพิจารณา 5 ข้อชุดเดียวกัน
- **ลำดับการอ่าน:** Pattern A → Pattern B → Key differences → When to use → Cross-cutting
- **ข้อความสำคัญ:** แถบล่าง 5 ข้อ ซึ่งตรงกับข้อสรุปของโพสต์

**สิ่งที่ภาพเพิ่มจากข้อความ:** ชิ้นส่วนบริการของแต่ละแบบ (Memory, Tools/MCP, Policy, Observability vs Blackboard, Consensus, per-agent Guardrails, Tracing), ตาราง 8 มิติ และตัวอย่าง use case ที่ชัดเจน

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| LangGraph รองรับ stateful workflow, conditional routing และการส่งต่อระหว่าง agent | ✅ ยืนยันจากแหล่งรอง (มีทั้งแบบ supervisor และ langgraph-swarm) | แหล่งรอง: [DEV — Supervisor vs Swarm in LangGraph](https://dev.to/focused_dot_io/multi-agent-orchestration-in-langgraph-supervisor-vs-swarm-tradeoffs-and-architecture-1b7e), [DEV — LangGraph Swarm](https://dev.to/sreeni5018/building-multi-agent-systems-with-langgraph-swarm-a-new-approach-to-agent-collaboration-15kj) |
| ระบบ research หลาย agent ใช้ orchestrator-worker ได้ผลดีกว่า agent เดี่ยว | ✅ ยืนยัน — Anthropic รายงานดีกว่า agent เดี่ยว 90.2% ใน eval ภายใน | ต้นทาง: [Anthropic Engineering — multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) |
| multi-agent ใช้ token ราว 15 เท่าของแชต | ⚠️ ยังไม่ได้ตรวจกับต้นฉบับ (มาจากแหล่งรอง) | แหล่งรอง: [ByteByteGo](https://blog.bytebytego.com/p/how-anthropic-built-a-multi-agent) |
| OpenAI Swarm เป็นโครงการทดลอง ถูกแทนด้วย Agents SDK (มี.ค. 2025) | ✅ ยืนยันจากแหล่งรอง | แหล่งรอง: [Simon Willison](https://www.simonwillison.net/2025/Mar/11/openai-agents-sdk), [PromptLayer](https://www.promptlayer.com/glossary/openai-swarm) |
| swarm เสื่อมเมื่อส่งต่อเกิน 8–10 ครั้ง | ⚠️ ข้อสังเกตจากบล็อกเดียว ไม่ใช่ benchmark | แหล่งรอง: [Channel](https://www.channel.tel/blog/supervisor-vs-swarm-cx-agents) |
| ตาราง 8 มิติ (SPOF, graceful degradation ฯลฯ) | ความเห็นเชิงออกแบบของผู้ทำภาพ ไม่ใช่ข้อเท็จจริงที่ตรวจได้ | — |

### แหล่งอ้างอิง
- โพสต์ LinkedIn "AI Swarms vs. Multi-Agent Systems" + infographic (ผู้โพสต์ไม่ระบุในข้อความที่วาง)
- Anthropic, How we built our multi-agent research system — https://www.anthropic.com/engineering/multi-agent-research-system
- แหล่งรองเรื่อง LangGraph supervisor/swarm และ OpenAI Swarm → Agents SDK (ลิงก์ในตาราง)
