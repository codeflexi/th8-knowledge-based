---
title: Newsroom multi-agent architecture — บรรณาธิการ ผู้เชี่ยวชาญ นักวิจารณ์ที่วีโต้ได้ และชั้นผู้คุม
source: Newsroom: Multi-Agent Architecture (infographic + Facebook/LinkedIn post ของ AI engineer) — ผู้เขียนไม่ระบุในภาพ — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-16
type: infographic
tags: [#AI-agent, #multi-agent, #agentic-AI, #AI-governance, #system-design]
related: [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-12-ai-agent-context-types]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-13-ea-enterprise-operating-system]], [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-decision-models-plus-llms]]
---

# Newsroom multi-agent architecture — บรรณาธิการ ผู้เชี่ยวชาญ นักวิจารณ์ที่วีโต้ได้ และชั้นผู้คุม

**Infographic:** [newsroom-multi-agent-infographic.html](../assets/newsroom-multi-agent-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)
**Replica (โครงและสีตามภาพต้นฉบับ):** [newsroom-multi-agent-replica.html](../assets/newsroom-multi-agent-replica.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** multi-agent ที่ใช้ในงานจริงไม่ได้วัดที่ "agent ทำเองได้แค่ไหน" แต่ที่ระบบรอบตัวมัน — ด่านกรองก่อนเข้า หัวหน้าแบ่งงาน ความจำร่วม ผู้ตรวจที่ตีกลับได้ และชั้นผู้คุมงบ จำนวนรอบ และการติดตาม

**ภาพเปรียบ:** เหมือนกองบรรณาธิการข่าว: ยามหน้าตึกคัดคนเข้า (guardrail) · บรรณาธิการแบ่งงาน (orchestrator) · นักข่าวภาคสนาม คนทำกราฟิก นักวิเคราะห์ (specialists) · กระดานกลางห้องข่าว (blackboard) · บรรณาธิการตรวจทานที่สั่งแก้ได้ (critic) · ฝ่ายบริหารคุมงบและเส้นตาย (governor) ข่าวจะออกได้ต้องผ่านคนตรวจทาน ไม่ใช่นักข่าวเขียนแล้วกดเผยแพร่เอง (อนุมาน)

**จำ 3 ข้อ**
1. **กรองก่อนเข้า** — prompt injection, ข้อมูลส่วนบุคคล (PII), ขอบเขตงาน ก่อนถึง agent ตัวไหน
2. **แบ่งงาน → ทำ → วางบนกระดานกลาง → ตรวจ** — orchestrator แตกงาน, specialist (Scout/Builder/Analyst) ทำ, เขียนผลลง blackboard, critic ตัดสิน PASS หรือ VETO พร้อมเหตุผลแล้ววนกลับ
3. **ผู้คุมครอบทั้งหมด** — งบต่อคำขอ, จำกัดจำนวนรอบ, tracing ทุกขั้น, evals อัตโนมัติ

**คำช่วยจำ:** "กรอง · แบ่ง-ทำ-วาง-ตรวจ · คุม"

**ภาพรวมเป็นขั้นตอน:** Request → Guardrail → Editor → Specialists → Blackboard → Critic (PASS → Answer / VETO → Editor) · Governor คุมทุกขั้น

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรเริ่มมี AI agent หลายตัว แต่ยังไม่กล้าให้ใช้กับงานจริง มีสามเรื่อง… **ปัญหา:** agent ตอบได้เร็ว แต่บางครั้งตอบผิดอย่างมั่นใจ วนไม่จบ หรือกินงบเกิน **สาเหตุ:** เราออกแบบตัว agent แต่ไม่ได้ออกแบบสิ่งที่อยู่ระหว่าง agent ไม่มีด่านกรอง ไม่มีคนตรวจ ไม่มีเพดานงบ และไม่มีบันทึกว่าแต่ละขั้นทำอะไร **ทางแก้:** ใช้โครงแบบกองบรรณาธิการ มีด่านกรองก่อนเข้า หัวหน้าแบ่งงานให้ผู้เชี่ยวชาญ ผลวางบนกระดานกลาง มีผู้ตรวจที่ตีกลับได้ และมีชั้นผู้คุมงบ รอบ และการติดตาม ยกตัวอย่างงานสรุปข้อมูลคู่แข่งให้ผู้บริหาร ถ้าผู้ตรวจพบว่าตัวเลขไม่มีแหล่ง ก็ตีกลับให้ค้นใหม่ก่อนส่ง — ระบบ agent ของคุณมีใครทำหน้าที่ตีกลับหรือยัง?

**ทำพรุ่งนี้ได้เลย:** หยิบ AI use case ที่ทำอยู่หนึ่งตัว แล้วเช็กหกช่องนี้: มีด่านกรองไหม · มีคนแบ่งงานไหม · ผลเก็บที่ไหน · ใครตรวจ · ตีกลับได้ไหม · มีเพดานงบ/รอบ และ log ทุกขั้นไหม

**⚠️ ข้อควรระวัง:** critic ที่เป็น LLM ก็มี bias (เช่น ชอบคำตอบแบบตัวเอง ตัดสินต่างกันเมื่อสลับลำดับ) — ไม่ใช่ผู้ตรวจที่สมบูรณ์ · guardrail ที่ประตูหน้าไม่พอ ข้อมูลที่ Scout ดึงมาจากเว็บก็พา prompt injection แบบอ้อมเข้ามาได้

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- จะออกแบบระบบหลาย agent ให้เชื่อถือได้ ตรวจสอบได้ และควบคุมได้อย่างไร
- สิ่งที่อยู่ "ระหว่าง" agent มีอะไรบ้าง

**ทำไมตอนนี้:** แต่ละฝ่ายเริ่มทำ AI agent ใช้เอง ต่อข้อมูลเอง และใช้เครื่องมือผ่าน API/MCP — ถ้าไม่มีโครงกลางแบบนี้ จะเกิดปัญหาเดียวกับที่เราเขียนในโพสต์เรื่อง modernization (ต่างคนต่างทำ ไม่มีใครคิดเรื่อง security ข้อมูลไม่ถูกตรวจ) · ภาพนี้คือ "agentic AI" ที่อยู่ในของกลางของ [[2026-11-13-ea-enterprise-operating-system]] ในระดับรายละเอียด

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| multi-agent ไม่ใช่แค่เอา LLM หลายตัวมารวมกัน ส่วนที่น่าสนใจคือสิ่งที่เกิดระหว่าง agent (เรียบเรียง) | งานออกแบบหลักอยู่ที่ orchestration, state, verification และการรับมือเมื่อพัง ไม่ใช่ prompt ของ agent แต่ละตัว |
| guardrail ตรวจ prompt injection, PII, scope | ควรมีทั้งขาเข้าและหลังเรียกเครื่องมือ (ผลจากเว็บ/เอกสารก็เป็นช่องทาง injection) |
| critic ตรวจข้อเท็จจริง ตรรกะ และสิ่งที่ขาด แล้ว VETO เพื่อลองใหม่ (เรียบเรียง) | คือ "ผู้ตรวจอิสระ" แบบเดียวกับ second line ในธนาคาร — แต่ควรใช้โมเดล/วิธีตรวจต่างจากผู้ทำ |
| governor คุมงบ จำนวนรอบ tracing evals | คือ FinOps + observability + quality gate ของ agent |
| เป้าหมายไม่ใช่ทำให้ agent อิสระ แต่ทำให้เชื่อถือได้ สังเกตได้ ควบคุมได้ ตรวจสอบได้ (เรียบเรียง) | ตรงกับ "อิสระในรั้ว" ใน [[2026-11-11-multi-agent-orchestration-vs-swarm]] |

## หลักการสำคัญ
1. **กรองก่อนทำ** — ปฏิเสธคำขอที่อยู่นอกขอบเขตหรือมีข้อมูลอ่อนไหวตั้งแต่ต้น ถูกกว่าแก้ปลายทาง
2. **แยกบทบาท** — แต่ละ specialist มีเครื่องมือและสิทธิ์เท่าที่จำเป็น (least privilege)
3. **state กลางที่ตรวจได้** — blackboard เก็บ facts, sources, drafts, tool results ให้ critic ย้อนดูได้ว่าคำตอบมาจากไหน
4. **ผู้ทำไม่ใช่ผู้ตรวจ** — critic แยกจากคนทำ และตีกลับพร้อมเหตุผล
5. **มีเพดานทุกอย่าง** — งบ token ต่อคำขอ และจำนวนรอบสูงสุด กันวนไม่จบ
6. **ทุกขั้นมีร่องรอย** — tracing + evals อัตโนมัติ ทำให้รู้ว่าพังตรงไหนและคุณภาพลดลงเมื่อไร

## เฟรมเวิร์ก

### หกส่วนของระบบ (จากภาพ)
| # | ส่วน | ทำอะไร |
|---|---|---|
| 1 | Guardrail gate | prompt injection · PII scan · scope check |
| 2 | Editor agent (orchestrator) | แตกคำขอเป็นงานย่อย · มอบให้ผู้เชี่ยวชาญที่เหมาะ |
| 3 | Specialists | **Scout:** web search + RAG ดึงและจัดอันดับแหล่ง เขียน facts ลงกระดาน · **Builder:** รันโค้ดใน sandbox เรียก API + MCP tools เขียนผลลงกระดาน · **Analyst:** ประมวลข้อมูล คิดทีละขั้น ร่างคำตอบ |
| 4 | Blackboard (shared memory) | facts · drafts · sources · tool results |
| 5 | Critic agent | ตรวจข้อเท็จจริง ตรรกะ ช่องว่าง → PASS หรือ VETO + เหตุผล (วนกลับไป editor) |
| 6 | Governor layer | budget cap ต่อคำขอ · retry limit (ไม่วนไม่จบ) · tracing ทุกขั้น · evals อัตโนมัติ |

### เส้นทาง
```
Request → Guardrail → Editor → [Scout | Builder | Analyst] → Blackboard → Critic
                         ↑                                                │
                         └────────── VETO + reason (retry loop) ──────────┘
                                                                     PASS → Verified answer
Governor (budget · retry limit · tracing · evals) คุมทุกขั้น
```

### สิ่งที่ควรเพิ่มสำหรับองค์กร (ความเห็น)
| ช่องว่างในภาพ | ทำไมสำคัญ | เพิ่มอะไร |
|---|---|---|
| guardrail แค่ขาเข้า | ผลจากเว็บ/เอกสาร/เครื่องมือพา injection แบบอ้อมเข้ามา | ตรวจผลจากเครื่องมือก่อนเขียนลง blackboard |
| ไม่มีคนในวง | งานความเสี่ยงสูง (การเงิน ลูกค้า กฎหมาย) ต้องมีคนอนุมัติ | human approval เมื่อ critic ไม่แน่ใจ หรืองานเกินวงเงิน |
| critic ใช้ LLM ตัวเดียว | LLM judge มี bias | ใช้โมเดลต่างจากผู้ทำ + rule-based checks (มีแหล่งไหม ตัวเลขตรงไหม) |
| สิทธิ์ของเครื่องมือ | Builder เรียก API/MCP ได้ | identity กลาง, least privilege, audit trail |
| retry ไม่จบแล้วทำอะไร | ถึงเพดานรอบแล้วยังไม่ PASS | ตอบแบบมีข้อจำกัดหรือส่งให้คน ไม่ส่งคำตอบที่ยังไม่ผ่าน |

## วิเคราะห์ 5 มุม
### Business
- คำตอบที่ "ตรวจแล้ว" ทำให้ผู้บริหารกล้าเอาไปใช้ตัดสินใจ
- budget cap ทำให้ต้นทุนต่อคำขอคาดการณ์ได้
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: AI use case ขยายจาก pilot ไปงานจริงได้ เพราะมีหลักฐานคุณภาพ

### Process
- critic = quality gate อัตโนมัติ แบบเดียวกับ review ก่อน release
- VETO พร้อมเหตุผลทำให้รู้ว่าพลาดที่ไหน (ค้นไม่พอ วิเคราะห์ผิด หรือข้อมูลขาด)
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: อัตรา VETO เป็น KPI คุณภาพตัวหนึ่ง

### People
- ต้องมีเจ้าของ use case, เจ้าของ evals และผู้อนุมัติงานความเสี่ยงสูง ([[2026-11-12-ai-governance-raci-who-owns-ai]])
- ทีม AI engineering ต้องคิดเรื่อง security และ cost ตั้งแต่ออกแบบ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ฝ่าย security และ risk เข้ามาตั้งแต่แรก ไม่ใช่ตอนจะ go-live

### Technology
- orchestration (เช่น LangGraph), RAG, sandbox, MCP, tracing, evals คือชุดเครื่องมือของภาพนี้
- blackboard ต้องมีโครงสร้างและที่มาของข้อมูล ไม่ใช่กองข้อความ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เปลี่ยนโมเดลหรือเพิ่ม specialist ได้โดยไม่รื้อทั้งระบบ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Guardrail | ชั้นตรวจขาเข้า/ขาออกของ AI เช่น prompt injection, PII, ขอบเขตงาน, เนื้อหาต้องห้าม | ยามหน้าตึกที่ตรวจบัตรและกระเป๋า | ลดความเสี่ยงข้อมูลรั่วและการถูกสั่งให้ทำนอกขอบเขต | ปฏิเสธคำขอที่มีเลขบัตรประชาชนลูกค้า | ตรวจแค่ขาเข้า ลืมผลจากเครื่องมือ |
| Prompt injection | การแทรกคำสั่งให้ LLM ทำสิ่งที่ผู้ออกแบบไม่ต้องการ — ตรง (ผู้ใช้พิมพ์เอง) หรืออ้อม (ซ่อนในเว็บ/เอกสารที่ AI อ่าน) เป็นอันดับ 1 ใน OWASP LLM Top 10 (2025) | จดหมายที่แอบเขียนว่า "ผู้อ่านจงโอนเงินให้ผู้ส่ง" | agent ที่มีสิทธิ์เรียกเครื่องมือถูกหลอกให้ทำธุรกรรมได้ | เว็บที่ Scout อ่านมีข้อความซ่อนสั่งให้ส่งข้อมูลออก | คิดว่า filter คำต้องห้ามแล้วปลอดภัย — ต้องป้องกันหลายชั้น |
| Critic agent / LLM-as-a-judge | ใช้ LLM ตรวจและให้คะแนนผลงานของ LLM อื่น | บรรณาธิการตรวจทานก่อนข่าวออก | เพิ่มคุณภาพโดยไม่ต้องใช้คนตรวจทุกชิ้น | ตรวจว่าทุกตัวเลขในคำตอบมีแหล่งบน blackboard | judge มี bias (ชอบแบบตัวเอง, ลำดับคำตอบ) ต้องเทียบกับคนเป็นระยะ |
| Governor layer | ชั้นควบคุมระบบ agent: งบ token, จำนวนรอบ, tracing, evals | ฝ่ายบริหารที่คุมงบ เส้นตาย และบันทึกการทำงาน | ต้นทุนคาดได้ ระบบไม่วนไม่จบ ตรวจย้อนได้ | หยุดหลัง VETO 3 รอบ แล้วส่งให้คนตรวจ | ตั้งเพดานแต่ไม่มีแผนเมื่อชนเพดาน |

ศัพท์ที่มีแล้ว: [[glossary#Multi-agent system (MAS) / Orchestrator]] · [[glossary#Blackboard / Shared context]] · [[glossary#Handoff]] · [[glossary#Evals]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Observability]] · [[glossary#Agentic AI]] · [[glossary#Zero Trust]] · [[glossary#Context rot]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ทั้งระบบคือ AI — คำถามที่ถูกคือ "ส่วนไหนควรเป็น AI ส่วนไหนควรเป็นกฎหรือคน" (ความเห็น)
| ส่วน | AI | กฎ/โค้ด | คน |
|---|---|---|---|
| Guardrail | ✓ จับ injection ที่ซับซ้อน | ✓ PII pattern, scope list | — |
| Orchestrator | ✓ | ✓ workflow ที่แน่นอนสำหรับงานมีกฎ | — |
| Specialists | ✓ | ✓ sandbox, สิทธิ์เครื่องมือ | — |
| Critic | ✓ | ✓ ตรวจว่ามีแหล่ง ตัวเลขตรง | ✓ งานความเสี่ยงสูง |
| Governor | — | ✓ เพดาน งบ รอบ | ✓ ตั้งเพดานและดู evals |

**สัญญาณว่าใช้ผิดทาง:** ให้ LLM ตัวเดียวทำทั้งทำและตรวจ · ไม่มี log ว่า agent เรียกเครื่องมืออะไร · ไม่มีเพดานงบ

## มุมวิพากษ์
- **critic ไม่ได้รับประกันความถูก:** งานวิจัย LLM-as-a-judge พบ bias เช่น self-preference และ position bias และความสอดคล้องกับคนระดับปานกลาง — ต้องสุ่มให้คนตรวจและเทียบ
- **ต้นทุนและเวลา:** ระบบหลาย agent + critic + retry ใช้ token มากกว่าแชตเดี่ยวหลายเท่า (โน้ตก่อนหน้ามีตัวเลขจากแหล่งรอง ~15 เท่า ยังไม่ได้เทียบต้นฉบับ) — งานง่ายไม่ควรใช้โครงนี้
- **blackboard เป็นเป้าโจมตีได้:** ถ้า Scout เขียนข้อมูลที่มี injection ลงกระดาน agent อื่นจะอ่านต่อ — ต้องติดป้ายที่มาและความน่าเชื่อถือ
- **ภาพไม่มี human-in-the-loop:** สำหรับธนาคารหรืองานที่กระทบลูกค้า ต้องมีคนอนุมัติ (แนวทาง AI ของ ธปท. — ดู [[2026-11-11-how-a-bank-works-interview]])
- **ข้อดีที่ควรเก็บ:** VETO พร้อมเหตุผล + retry limit + governor เป็นแบบที่ใช้ได้จริงและอธิบายให้ผู้บริหารเข้าใจง่าย
- **บริบทผู้เขียน:** โพสต์เป็นของ AI engineer ที่เล่าสิ่งที่ตัวเองสำรวจ ไม่ได้อ้างผลวัดใด ๆ — ไม่มีตัวเลขต้องตรวจ

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ตั้ง guardrail ขาเข้าและหลังเรียกเครื่องมือ | AI platform lead + CISO | false positive ปฏิเสธงานดี · ไม่ทำ = ข้อมูลรั่ว/ถูกหลอก | อัตราคำขอที่ถูกบล็อก, เหตุ injection ที่หลุด |
| แยกโมเดลหรือวิธีตรวจของ critic จากผู้ทำ | AI engineering lead | ต้นทุนเพิ่ม | อัตรา VETO, ความสอดคล้องของ critic กับคน (ต้องวัด baseline ก่อน) |
| ตั้งเพดานงบต่อคำขอและจำนวนรอบ + แผนเมื่อชน | เจ้าของ use case + FinOps | งานถูกตัดกลางคัน | ต้นทุนต่อคำขอ, % คำขอที่ชนเพดาน |
| tracing ทุกขั้น + evals ใน CI | AI platform lead | ข้อมูล log มีข้อมูลส่วนบุคคล | % ขั้นที่มี trace, คะแนน eval ต่อรุ่น |
| กำหนดงานที่ต้องมีคนอนุมัติ | เจ้าของ process + risk | ช้าลง | จำนวนงานที่คนตีกลับ |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ธนาคารทำ agent ตอบคำถามพนักงานสาขาเรื่องผลิตภัณฑ์และกฎเกณฑ์: guardrail ตัดคำขอที่มีข้อมูลลูกค้าจริง · Scout ค้นเฉพาะเอกสารภายในที่ certified · Analyst ร่างคำตอบ · critic ตรวจว่าทุกประโยคมีเอกสารอ้างอิงและเป็นฉบับล่าสุด · ถ้า VETO เกิน 2 รอบ ส่งให้ฝ่าย product ตอบ · governor บันทึกทุกขั้นเพื่อ audit (ตัวอย่างสมมติ)

**คำถามสำหรับที่ประชุม**
1. AI use case ที่ทำอยู่ ใครเป็นคนตรวจคำตอบก่อนถึงผู้ใช้
2. ถ้า agent วนไม่จบหรือกินงบเกิน เราจะรู้เมื่อไร
3. agent ของเราเรียกเครื่องมือหรือ API อะไรได้บ้าง และด้วยสิทธิ์ของใคร
4. เราเก็บ log ทุกขั้นพอจะตอบ auditor ได้ไหม

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: เหมือนกองบรรณาธิการ ข่าวต้องผ่านคนตรวจก่อนออก AI ก็เหมือนกัน
- ทีม: ออกแบบสิ่งที่อยู่ระหว่าง agent ให้ครบหกส่วน ก่อนเพิ่ม agent ตัวใหม่
- ผู้บริหาร: AI ที่ใช้งานจริงต้องมีด่านกรอง ผู้ตรวจ เพดานงบ และบันทึกทุกขั้น ไม่งั้นขยายจาก pilot ไม่ได้

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): blackboard ต่างจากให้ agent ส่งงานต่อกันยังไง → ตอบ: ส่งต่อ (handoff) ข้อมูลไหลเป็นเส้น blackboard ทุกตัวเห็นของกลางเดียวกัน critic ย้อนดูที่มาได้ครบ
- ถาม (ท้าทาย): ใช้ LLM ตรวจ LLM เชื่อได้เหรอ → ตอบ: ไม่ทั้งหมด judge มี bias ต้องใช้โมเดลต่างกัน มีกฎตรวจที่แน่นอน และสุ่มให้คนตรวจ
- ถาม (ท้าทาย): แพงไหม → ตอบ: แพงกว่าแชตหลายเท่า ใช้กับงานที่ความผิดพลาดมีราคาสูง และตั้งเพดานงบต่อคำขอ
- ถาม (เริ่มยังไง): → ตอบ: เริ่มจาก agent เดียว + critic + governor (งบ รอบ trace) ก่อน แล้วค่อยแยก specialist เมื่องานซับซ้อนขึ้น

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: หกส่วนของ newsroom architecture → ตอบ: guardrail · editor/orchestrator · specialists · blackboard · critic · governor
2. ถาม: specialist สามตัวทำอะไร → ตอบ: Scout ค้นเว็บ + RAG · Builder รันโค้ดใน sandbox + API/MCP · Analyst ประมวลข้อมูลและร่างคำตอบ
3. ถาม: critic ตัดสินอะไร และถ้าไม่ผ่านเกิดอะไร → ตอบ: PASS หรือ VETO + เหตุผล แล้ววนกลับไปให้ editor แบ่งงานใหม่
4. ถาม: governor คุมอะไรสี่อย่าง → ตอบ: budget cap · retry limit · tracing · evals
5. ถาม: prompt injection อยู่อันดับเท่าไรใน OWASP LLM Top 10 (2025) และมีกี่แบบ → ตอบ: อันดับ 1 · แบบตรงและแบบอ้อม

## เชื่อมโยง
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — ภาพนี้เป็น orchestrator-worker + blackboard + critic แบบ "อิสระในรั้ว"
- [[2026-11-12-ai-agent-context-types]] — blackboard คือ context ร่วม; least privilege ของเครื่องมือ
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — ใครเป็นเจ้าของ use case, evals และการอนุมัติ
- [[2026-11-13-ea-enterprise-operating-system]] — agentic AI และ AI governance ในของกลางของ EA
- [[2026-11-11-integration-architecture-design-for-failure]] — retry limit, idempotency และการรับมือเมื่อพัง ใช้กับ agent ได้เหมือนกัน
- [[2026-11-13-finops-financial-value-realization]] — budget cap = ต้นทุนต่อคำขอ (unit economics ของ AI)
- [[2026-11-12-context-ontology-semantic-layer]] — Scout ควรค้นจากข้อมูลที่ certified และมีความหมายชัด
- [[2026-11-16-ai-agent-reference-architecture]] — ภาคต่อ: agent ที่ลงมือกับระบบองค์กร guardrail → policy นอกโมเดล, governor → observability + autonomy by risk
- [[2026-11-17-decision-models-plus-llms]] — guardrail ด่านแรกกรองคำขอ คล้ายกับชั้นคัดกรองนี้

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** แผนภาพแนวตั้ง พื้นน้ำเงินเข้ม กล่องขอบสีส้ม ม่วง เขียว มีหมายเลข 1–6 ไม่มีชื่อผู้เขียน

**หัวเรื่อง:** Newsroom: Multi-Agent Architecture
**หัวรอง:** One editor. Specialist agents. A critic with veto power.

- **User request**
- **① Guardrail gate** — Prompt injection • PII scan • Scope check
- **② Editor agent (orchestrator)** — Breaks the request into sub-tasks · Assigns the right specialist
- **③ Scout** — Web search + RAG · Fetches and ranks sources · Writes facts to board
- **③ Builder** — Runs code in sandbox · API + MCP tool calls · Writes results to board
- **③ Analyst** — Crunches the data · Step-by-step reasoning · Drafts the answer
- **④ Blackboard: shared memory** — Facts • Drafts • Sources • Tool results
- **⑤ Critic agent** — Checks facts, logic and gaps · Verdict: PASS or VETO
  - เส้นประสีส้ม "VETO + reason" · "retry loop" กลับไปที่ Editor
  - ลูกศรเขียว "PASS" → **Verified answer**
- **⑥ Governor layer: watches everything** — Budget cap (per request) · Retry limit (no infinite loops) · Tracing (every agent step) · Evals (automated checks)
- แถบล่าง: Request > Guardrail > Editor > Specialists > Blackboard > Critic > Answer

**การจัดกลุ่มในภาพ**
| สี | กลุ่ม | ความหมาย |
|---|---|---|
| ส้ม/แดง | guardrail, critic, governor, เส้น VETO | การควบคุมและตรวจ |
| ม่วง | editor | การสั่งงาน |
| เขียว | specialists, blackboard, PASS | การทำงานและผลที่ผ่าน |

### โครงสร้างภาพ
- **ประเภทโครง:** flow บนลงล่าง + วงย้อนกลับ (retry loop) + ชั้นครอบด้านล่าง
- **ความสัมพันธ์:** ลำดับขั้น; specialist ทำขนาน; critic เป็นจุดแยก PASS/VETO; governor ครอบทั้งหมด
- **ลำดับการอ่าน:** 1 → 6 ตามหมายเลข แล้วแถบสรุปล่างสุด
- **ข้อความสำคัญ:** "A critic with veto power" และเส้น VETO สีส้ม

**สิ่งที่ภาพเพิ่มจากข้อความ:** สีที่แยก "ควบคุม" กับ "ทำงาน" ชัด และวงย้อนกลับเห็นได้ทันที

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Prompt injection เป็น LLM01 ใน OWASP Top 10 for LLM Applications 2025 มีแบบตรงและอ้อม | ✅ ผ่านแหล่งรองหลายแหล่ง | [HackerOne](https://www.hackerone.com/blog/owasp-top-10-llms-2025-how-genai-risks-are-evolving) · [Invicti](https://invicti.com/blog/web-security/owasp-top-10-risks-llm-security-2025) |
| LLM-as-a-judge มี self-preference และ position bias และสอดคล้องกับคนระดับปานกลาง | ✅ งานวิจัยหลายชิ้น (preprint) ผลยังถกเถียงเรื่องขนาดของ bias | [arXiv 2408.13006](https://arxiv.org/html/2408.13006v1) · [Position bias study (review)](https://www.themoonlight.io/review/judging-the-judges-a-systematic-study-of-position-bias-in-llm-as-a-judge) |
| orchestrator-worker แบบหลาย agent ได้ผลดีกว่า agent เดี่ยวในงาน research | ✅ ตรวจแล้วในโน้ตก่อนหน้า (Anthropic) | [[2026-11-11-multi-agent-orchestration-vs-swarm]] |
| multi-agent ใช้ token ~15 เท่าของแชต | ⚠️ แหล่งรอง ยังไม่เทียบต้นฉบับ | [[2026-11-11-multi-agent-orchestration-vs-swarm]] |
| โพสต์ไม่มีตัวเลขผลลัพธ์ | — | ไม่มีอะไรต้องตรวจเพิ่ม |

### แหล่งอ้างอิง
- Infographic + โพสต์ของ AI engineer ที่ผู้ใช้ส่ง (ไม่ทราบผู้เขียน)
- OWASP Top 10 for LLM Applications 2025 (ผ่าน HackerOne, Invicti)
- งานวิจัย LLM-as-a-judge (arXiv 2408.13006 และงาน position bias)
