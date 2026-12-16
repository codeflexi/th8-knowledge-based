---
title: จาก shadow agent สู่ agent ที่มีคนดูแล — ไม่ห้ามสร้าง แต่ต้องรู้จัก มีตัวตน มีกติกา และมีบันทึก
source: Infographic "From Shadow Agents to Governed Agents" + โพสต์ "Shadow agents are the new Shadow IT" — Raju Dandigam (@raju-dandigam) — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#agentic-ai, #ai-governance, #shadow-ai, #agent-identity, #audit-trail, #policy-engine]
related: [[2026-12-16-agentic-ai-governance-quick-guide]], [[2026-12-13-agent-control-plane-seven-capabilities]], [[2026-12-02-eight-ai-risks-cto-owners]], [[2026-12-13-defense-in-depth-autonomous-agents]], [[2026-12-14-probabilistic-ai-deterministic-world]], [[2026-12-16-industrial-ai-four-levels-build-from-bottom]], [[2026-12-16-erp-to-erx-five-questions-ladder]]
---

# จาก shadow agent สู่ agent ที่มีคนดูแล — ไม่ห้ามสร้าง แต่ต้องรู้จัก มีตัวตน มีกติกา และมีบันทึก

**Infographic:** [2026-12-16-shadow-agents-governed-infographic.html](../assets/2026-12-16-shadow-agents-governed-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-shadow-agents-governed-infographic.html)

**Replica TH8 theme:** [2026-12-16-shadow-agents-governed-th8.html](../assets/2026-12-16-shadow-agents-governed-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-shadow-agents-governed-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทีมต่าง ๆ สร้าง agent กันเองแล้ว ฝ่ายไอทีควรห้าม หรือควรทำอย่างไร

## เข้าใจใน 2 นาที
ฝ่ายการเงินของบริษัทหนึ่งเขียน script ชื่อ invoice-bot ให้ตอบลูกค้าเรื่องใบแจ้งหนี้และคืนเงิน ใช้ API key ของพนักงานคนหนึ่ง ฝ่ายบริการลูกค้ามี faq-helper บน SaaS อีกตัว และมี pr-reviewer ที่ไม่มีใครรู้ว่าใครสร้าง วันหนึ่งมีการคืนเงินผิดบัญชี ไม่มีใครตอบได้ว่า agent ตัวไหนทำ ใช้สิทธิ์ของใคร และใครอนุมัติ (ตัวอย่างสมมติ ใช้ชื่อ agent จากภาพ)

แก่นคือ **shadow agent คือ shadow IT ยุคใหม่ ทางแก้คือดูแลมันแบบเดียวกับระบบ production แทนการห้ามทีมสร้าง** Raju Dandigam วางไว้สี่เสา: ทะเบียน agent · ตัวตนและสิทธิ์ · policy engine · audit trail แล้วกั้นด้วยด่านอนุมัติก่อนขึ้น production และหมุนเป็นวง ค้นหา → ลงทะเบียน → กำหนดขอบเขต → เฝ้าดู

### 3 เรื่องที่ต้องจำ
1. **รู้จักก่อน แล้วให้ตัวตน** — ทะเบียนเดียวของทุก agent ทั้งที่สร้างเอง ซื้อมา หรือเจอใน script และ SaaS พร้อมเจ้าของและระดับความเสี่ยง · แต่ละ agent มีตัวตนของตัวเอง สิทธิ์อายุสั้นและแคบ ไม่ใช้ key ร่วม · *ในฉากของเรา:* invoice-bot เจ้าของคือฝ่ายการเงิน ความเสี่ยงสูง อ่าน CRM ได้ ร่างอีเมลได้ และใช้ระบบจ่ายเงินแบบมีด่าน
2. **กติกาอยู่ในโค้ด และทุกการกระทำมีบันทึก** — policy engine ตรวจทุกครั้งที่เรียกเครื่องมือ นอก prompt เช่น issue_refund ขอบเขต orders:write ไม่เกิน 5 ครั้งต่อชั่วโมง ส่งข้อมูลออกได้เฉพาะปลายทางที่อนุญาต · audit trail แบบเขียนเพิ่มได้อย่างเดียว บอกว่าใคร ทำอะไร ให้ใคร และใครอนุมัติ · *ในฉากของเรา:* เปิด log ก็เห็นว่า 10:42 invoice-bot คืนเงิน อนุมัติโดย K.S.
3. **ไม่มีอะไรขึ้น production โดยไม่ลงทะเบียน** — ด่านอนุมัติมีสี่ข้อ: มีเจ้าของ · สิทธิ์น้อยที่สุด · ผ่าน eval · เปิด logging ไม่ผ่านก็ส่งกลับให้ทีมแก้แล้วยื่นใหม่ และทำเป็นวงต่อเนื่อง ไม่ใช่ตรวจครั้งเดียว · *ในฉากของเรา:* pr-reviewer ไม่มีเจ้าของ จึงถูกส่งกลับจนกว่าจะมีคนรับ

**คำช่วยจำ:** รู้จัก · ตัวตน · กติกา · บันทึก

### ระวัง
- ตัวเลข 90% กับ 52% ในภาพมาจากรายงานของ Okta ซึ่งขายระบบจัดการตัวตน มีส่วนได้เสียกับข้อสรุป
- กระบวนการอนุมัติที่ช้าเกินไป จะผลักทีมกลับไปสร้าง agent นอกระบบอีก (ความเห็น)

### เล่าต่อใน 1 นาที
> ทีมการเงินเขียน invoice-bot เอง ใช้ key ของพนักงานคนหนึ่ง วันที่คืนเงินผิด ไม่มีใครตอบได้ว่าใครทำ Raju Dandigam เรียกสิ่งนี้ว่า shadow agent และบอกว่าอย่าห้าม แต่ให้ดูแลแบบระบบ production สี่เสา คือ ทะเบียนที่บอกเจ้าของและความเสี่ยง ตัวตนของ agent เองพร้อมสิทธิ์อายุสั้น กติกาในโค้ดที่ตรวจทุกครั้งที่เรียกเครื่องมือ และบันทึกที่ตอบได้ในไม่กี่นาทีว่าใครทำอะไร ก่อนขึ้น production ต้องมีเจ้าของ สิทธิ์น้อยที่สุด ผ่าน eval และเปิด log และทำเป็นวง ค้นหา ลงทะเบียน กำหนดขอบเขต เฝ้าดู ซ้ำไปเรื่อย ๆ

### ทำพรุ่งนี้
หัวหน้าความปลอดภัยไอทีส่งแบบฟอร์มสั้น ๆ ให้ทุกฝ่าย: "ฝ่ายคุณมี agent หรือ script อัตโนมัติตัวไหน ใช้สิทธิ์ของใคร แตะระบบอะไร" โดยบอกชัดว่าไม่ได้จะปิด แต่จะลงทะเบียน

---

## เจาะลึก
### โครงของต้นฉบับ
| ส่วน | สาระ | ป้ายสรุปในภาพ |
|---|---|---|
| The Problem | agent เกิดใน script, SaaS, LLM platform ไม่มีเจ้าของ ไม่มีทะเบียน ไม่รู้ว่าเข้าถึงอะไร · 90% ผู้บริหารเชื่อว่ามองเห็น AI · 52% พนักงานใช้ AI ที่ไม่ได้อนุมัติ | — |
| The Solution | อย่าห้าม ให้ดูแลแบบ production: รู้จัก มีตัวตน มีกติกา มีบันทึก มีด่านอนุมัติ | Inventory · Identity · Policy · Audit |
| Agent Inventory | ทะเบียนเดียว: invoice-bot (Finance, High) · faq-helper (Support, Low) · pr-reviewer (?, ?) | You can't govern what you can't see. |
| Identity & Access | ตัวตนของ agent + token อายุสั้น: CRM·read · Email·draft · Payments | Every agent has a name and an owner. |
| Policy Engine | issue_refund: scope orders:write · rate max 5/hour · egress allowlist only → Allow / Deny | Rules live in code, not in prompts. |
| Audit Trail | append-only log: agent · tool · user · approver | Answer "who did this?" in minutes. |
| Control Layer | team-built / SaaS / script → Approval Gate (owner · least-agency scopes · evals · logging) → Production หรือ Back to team | Nothing reaches production unregistered |
| How to run it | Discover → Register → Scope → Monitor (วนซ้ำ) | a loop, not a one-off audit |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| อย่าห้าม ให้ดูแล | ถ้าด่านอนุมัติช้า ทีมจะกลับไปทำนอกระบบ ต้องตั้งเป้าเวลาอนุมัติ (ความเห็น) |
| กติกาอยู่ในโค้ด ไม่ใช่ใน prompt | prompt ถูกโน้มน้าวได้ กติกาที่ระบบบังคับตรวจซ้ำได้ ตรงกับ [[2026-12-14-probabilistic-ai-deterministic-world]] |
| ไม่มี key ร่วม | key ร่วมทำให้ log บอกได้แค่ว่า "ระบบทำ" ไม่รู้ว่า agent ตัวไหน (อนุมาน) |
| เป็นวง ไม่ใช่ audit ครั้งเดียว | agent เปลี่ยนเร็ว ต้องค้นหา agent ใหม่เป็นรอบ เช่น ทุกเดือน (ความเห็น) |

### มุมวิพากษ์
- ไม่พูดถึงต้นทุนและคนที่ต้องดูแลทะเบียนและ policy engine
- ใช้ได้ดีกับ agent ที่ทีมสร้าง แต่ SaaS ที่มี agent ฝังในตัว อาจตั้งตัวตนหรือ policy เองไม่ได้ ต้องคุมผ่านสัญญาและการตั้งค่าของผู้ขาย (ความเห็น)
- ตัวเลขสำรวจมาจากผู้ขายระบบตัวตน ใช้เป็นสัญญาณ ไม่ใช่ข้อพิสูจน์

### นำไปใช้
- **หัวหน้าความปลอดภัยไอที** · ตัดสินเกณฑ์ด่านอนุมัติ · วัดจำนวน agent ที่เจอ เทียบกับจำนวนที่ลงทะเบียน (ต้องวัดก่อน)
- **เจ้าของ agent ในแต่ละฝ่าย** · ตัดสินขอบเขตสิทธิ์และ rate limit · วัดจำนวนครั้งที่ policy ปฏิเสธ (ต้องวัดก่อน)
- **ฝ่ายตรวจสอบภายใน** · ตัดสินว่า log ต้องมีอะไร · วัดเวลาตอบคำถาม "ใครทำ" ของเหตุการณ์หนึ่ง (ต้องวัดก่อน)

### คนฟังอาจถาม
- **ต่างจาก shadow IT เดิมอย่างไร** → agent ลงมือทำงานแทนคนได้ เช่น คืนเงิน ส่งอีเมล ความเสียหายจึงเกิดเร็วกว่า
- **ทำไมกติกาไม่ใส่ใน prompt ก็พอ** → prompt ถูกชักจูงหรือถูกแก้ได้ กติกาในระบบตรวจทุกครั้งและพิสูจน์ได้
- **ต้องมีเครื่องมือราคาแพงไหม** → เริ่มจากทะเบียนในตารางและ API key แยกต่อ agent ได้ก่อน (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Shadow agent | agent ที่ทีมสร้างหรือใช้ โดยไม่มีทะเบียน เจ้าของ หรือการควบคุมจากส่วนกลาง | agent นอกสายตา | ความเสี่ยงที่ไม่มีใครรับผิดชอบ | pr-reviewer ที่ไม่รู้เจ้าของ | ห้ามทั้งหมด ทีมเลยไปทำแบบลับ ๆ |
| Agent registry | ทะเบียนกลางของ agent ทุกตัว พร้อมเจ้าของและระดับความเสี่ยง | สมุดรายชื่อ agent | เห็นภาพรวมความเสี่ยง | invoice-bot · Finance · High | มีแต่ที่สร้างเอง ลืม SaaS และ script |
| Policy engine | ระบบที่ตรวจกติกาทุกครั้งที่ agent เรียกเครื่องมือ | ยามหน้าประตูเครื่องมือ | กติกาบังคับใช้ได้จริง ตรวจสอบได้ | issue_refund ≤ 5 ครั้ง/ชม. | เขียนกติกาไว้ใน prompt แทน |
| Egress allowlist | รายการปลายทางที่อนุญาตให้ส่งข้อมูลออกได้ | ส่งออกได้เฉพาะที่อนุญาต | กันข้อมูลรั่ว | ส่งได้เฉพาะระบบจ่ายเงินของบริษัท | อนุญาตทุกโดเมน |
| Approval gate (agent) | ด่านที่ agent ต้องผ่านก่อนขึ้น production | ตรวจคุณสมบัติก่อนเข้างาน | ไม่มีอะไรขึ้นจริงโดยไม่ลงทะเบียน | เจ้าของ · สิทธิ์น้อย · eval · log | ช้าจนทีมเลี่ยงไปทำนอกระบบ |

**คำที่มีอยู่แล้ว:** [[glossary#Shadow AI]] · [[glossary#Agent identity]] · [[glossary#Tamper-proof audit trail]]

## ทบทวนความจำ
1. สี่เสาของ governed agent → ทะเบียน · ตัวตนและสิทธิ์ · policy engine · audit trail
2. ด่านอนุมัติก่อน production มีอะไรบ้าง → มีเจ้าของ · สิทธิ์น้อยที่สุด · ผ่าน eval · เปิด logging
3. วงการดูแลมีกี่ขั้น → ค้นหา → ลงทะเบียน → กำหนดขอบเขต → เฝ้าดู แล้ววนซ้ำ
4. ทำไมห้ามใช้ key ร่วม → log บอกไม่ได้ว่า agent ตัวไหนทำ และสิทธิ์กว้างเกินงาน
5. ตัวเลข 90% และ 52% มาจากไหน → รายงาน AI Agents at Work 2026 ของ Okta (ผู้บริหารมั่นใจว่าเห็น AI ทั้งหมด · พนักงานยอมรับว่าใช้ AI ที่ไม่ได้อนุมัติ)

## เชื่อมโยง
- [[2026-12-16-agentic-ai-governance-quick-guide]] — control ชุดเดียวกัน ในมุมกฎหมาย มาตรฐาน และบทบาท
- [[2026-12-13-agent-control-plane-seven-capabilities]] — control plane ที่รวมสี่เสานี้ไว้
- [[2026-12-02-eight-ai-risks-cto-owners]] — ความเสี่ยงที่ต้องมีเจ้าของ
- [[2026-12-13-defense-in-depth-autonomous-agents]] — ชั้นป้องกันหลายชั้นของ agent
- [[2026-12-14-probabilistic-ai-deterministic-world]] — กติกาอยู่ในโค้ด ให้ LLM เสนอ ให้ระบบตัดสิน
- [[2026-12-16-industrial-ai-four-levels-build-from-bottom]] — ด่านอนุมัติก่อน agent ขึ้น production
- [[2026-12-16-erp-to-erx-five-questions-ladder]] — ด่านอนุมัติก่อน agent ขึ้น production

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| 90% ของผู้บริหารมั่นใจว่ามองเห็นการใช้ AI · 52% ของพนักงานใช้ AI ที่ไม่ได้อนุมัติ | ✅ ยืนยัน (Okta จ้างสำรวจ 292 ผู้บริหาร 492 พนักงาน 7 ประเทศ · ผู้ขายระบบตัวตน) | รายงานผู้ขาย: [okta.com](https://www.okta.com/newsroom/articles/ai-agents-at-work-2026-agentic-enterprise-security/) · ข่าว: [The Register](https://www.theregister.com/ai-ml/2026/05/27/bosses-blinded-by-confidence-about-shadow-ai-use-by-workers/5247275) |
| องค์กรมักมั่นใจว่าคุม agent ได้ แต่ไม่รู้เจ้าของจริง | ✅ สอดคล้อง (คนละการสำรวจ นิยามต่างกัน) | ข่าว: [VentureBeat](https://venturebeat.com/security/85-of-it-teams-claim-every-ai-agent-is-under-control-only-42-actually-know-who-owns-them) · [Dark Reading (EY)](https://darkreading.com/cyberattacks-data-breaches/ey-survey-autonomous-ai-implementation-outpaces-oversight) |
| สี่เสาและวงการดูแล | ⚠️ กรอบของผู้เขียน | — |

### แหล่งอ้างอิง
- Raju Dandigam (@raju-dandigam) — "From Shadow Agents to Governed Agents" (ภาพ) และโพสต์ที่แนบ

## คำแปลโพสต์ (อังกฤษคู่ไทย)
> แปลจากโพสต์ของ Raju Dandigam · แต่ละบรรทัดอังกฤษตามด้วยคำแปลไทย

Shadow agents are the new Shadow IT.
Shadow agent คือ Shadow IT ยุคใหม่

Across enterprises, teams are building AI agents using scripts, SaaS tools and LLM platforms without centralized visibility, ownership or security controls.
ในองค์กรต่าง ๆ ทีมงานกำลังสร้าง AI agent ด้วย script, เครื่องมือ SaaS และแพลตฟอร์ม LLM โดยไม่มีการมองเห็นจากส่วนกลาง ไม่มีเจ้าของ และไม่มีการควบคุมด้านความปลอดภัย

The solution isn't to stop teams from building agents. It's to establish a governance framework that enables innovation without compromising security.
ทางแก้ไม่ใช่การห้ามทีมสร้าง agent แต่คือการวางกรอบการกำกับดูแลที่เปิดทางให้สร้างสิ่งใหม่ได้ โดยไม่ลดทอนความปลอดภัย

Here are the four pillars of governed AI agents:
นี่คือสี่เสาหลักของ AI agent ที่มีการกำกับดูแล:

### 1. Agent Inventory · ทะเบียน agent
→ Maintain a centralized registry of every agent.
→ ดูแลทะเบียนกลางของ agent ทุกตัว

→ Assign ownership and classify risk levels.
→ กำหนดเจ้าของ และจัดระดับความเสี่ยง

### 2. Identity & Access · ตัวตนและสิทธิ์การเข้าถึง
→ Give every agent a unique identity.
→ ให้ agent ทุกตัวมีตัวตนเฉพาะของตัวเอง

→ Enforce least-privilege access and short-lived credentials.
→ บังคับใช้สิทธิ์น้อยที่สุดที่จำเป็น และข้อมูลยืนยันตัวตนที่มีอายุสั้น

### 3. Policy Engine · ระบบบังคับกติกา
→ Enforce tool permissions, rate limits and data boundaries.
→ บังคับสิทธิ์การใช้เครื่องมือ ขีดจำกัดความถี่ และขอบเขตของข้อมูล

→ Implement security policies in code, not just prompts.
→ เขียนนโยบายความปลอดภัยไว้ในโค้ด ไม่ใช่แค่ใน prompt

### 4. Audit Trail · บันทึกการตรวจสอบ
→ Log every action, tool invocation and approval.
→ บันทึกทุกการกระทำ ทุกการเรียกใช้เครื่องมือ และทุกการอนุมัติ

→ Ensure traceability and accountability.
→ ทำให้ตามรอยได้ และระบุผู้รับผิดชอบได้

Before any agent reaches production, it must have a designated owner, defined permissions, successful evaluations and active logging.
ก่อนที่ agent ตัวใดจะขึ้น production ต้องมีเจ้าของที่ระบุชัด สิทธิ์ที่กำหนดไว้ ผ่านการประเมิน (evaluation) และเปิดการบันทึก log อยู่

Governance should also be a continuous lifecycle:
การกำกับดูแลควรเป็นวงจรต่อเนื่องด้วย:

Discover → Register → Scope → Monitor → Repeat.
ค้นหา → ลงทะเบียน → กำหนดขอบเขต → เฝ้าดู → ทำซ้ำ

The enterprises that successfully scale AI won't just build more powerful agents. They'll build agents they can trust, control and monitor.
องค์กรที่ขยาย AI ได้สำเร็จ จะไม่ได้แค่สร้าง agent ที่เก่งขึ้น แต่จะสร้าง agent ที่ไว้ใจได้ ควบคุมได้ และเฝ้าดูได้

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: From Shadow Agents to Governed Agents · Raju Dandigam @raju-dandigam
- The Problem: Teams build agents in scripts, SaaS tools and LLM platforms. No owner, no inventory, unknown access. · 90% of ecxecs [sic] trust their AI visibility · 52% of workers use unsanctioned AI · ภาพ bot มีเครื่องหมายคำถามรอบ "Your org systems"
- The Solution: Don't ban them. Govern them like production services: every agent is known, identified, policy-bound and logged, with an approval gate before it reaches production · Inventory · Identity · Policy · Audit (โล่กลาง)
- Agent Inventory: One registry of every agent: built in-house, bought, or found in scripts and SaaS. · Scripts / LLM platforms / SaaS bots → ตาราง Agent · Owner · Risk: invoice-bot Finance High · faq-helper Support Low · pr-reviewer ? ? · You can't govern what you can't see.
- Identity & Access: Each agent gets its own identity and short-lived, scoped credentials. No shared API keys. · Agent Id: invoice-bot · owner: Finance · token: short-lived → CRM · read · Email · draft · Payments · Every agent has a name and an owner.
- Policy Engine: Per-tool rules (scope, rate limits, egress allowlists) checked on every call, outside the prompt. · tool call → issue_refund: scope orders:write · rate max 5 / hour · egress allowlist only → Allow / Deny · Rules live in code, not in prompts.
- Audit Trail: Every action logged: which agent, which tool for whom, and who approved it. · agent · tool · user · approver → append-only log: 10:42 invoice-bot refund ✓K.S. · 10:44 faq-helper reply auto · who · what · for whom · approved by · Answer "who did this?" in minutes.
- กลาง: กองสี่ชั้น Agent Inventory · Identity & Access · Policy Engine · Audit Trail
- The Control Layer: Nothing Reaches Production Unregistered · Team-built agent · SaaS agent · Script / automation → Approval Gate (before production): Owner named · Least-ageny [sic] scopes · Evals passed · Logging on → Production (in registry · own identity · policy-bound · logged) / Back to team (fix owner, scopes or evals then resubmit)
- How to run it — a loop, not a one-off audit: Discover (scan scripts, SaaS, LLM tools) → Register (owner + risk tier) → Scope (Identity + polcies [sic]) → Monitor (audit, review, retire)

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Shadow agents are the new Shadow IT` — แปล: shadow agent คือ shadow IT ยุคใหม่
2. `You can't govern what you can't see` — แปล: สิ่งที่มองไม่เห็น ดูแลไม่ได้
3. `Rules live in code, not in prompts` — แปล: กติกาอยู่ในโค้ด ไม่ได้อยู่ใน prompt
4. `a loop, not a one-off audit` — แปล: เป็นวง ไม่ใช่การตรวจครั้งเดียว

**อ้างตรง:** "Nothing Reaches Production Unregistered"

**อ้างอิง:** Raju Dandigam (@raju-dandigam) · From Shadow Agents to Governed Agents · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
