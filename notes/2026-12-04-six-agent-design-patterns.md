---
title: 6 รูปแบบออกแบบ agent — เลือกแบบที่ง่ายที่สุดที่งานยังผ่าน
source: 6 agent design patterns — AI Coach John (ProITBridge) — โพสต์ LinkedIn (ภาพ + ข้อความ) อิงจาก Anthropic "Building effective agents" (ธ.ค. 2024)
source_date: unknown
captured: 2026-12-04
type: infographic
tags: [#agentic-AI, #agent-patterns, #AI-architecture]
related: [[2026-12-04-workflow-vs-agent-refund]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-24-four-agentic-loops]], [[2026-12-08-production-agentic-reference-architecture]], [[2026-12-08-self-verifying-agent-anatomy]]
---

# 6 รูปแบบออกแบบ agent — เลือกแบบที่ง่ายที่สุดที่งานยังผ่าน

**Infographic:** [2026-12-04-six-agent-patterns-infographic.html](../assets/2026-12-04-six-agent-patterns-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-six-agent-patterns-infographic.html)

**Infographic:** [2026-12-04-six-agent-patterns-replica.html](../assets/2026-12-04-six-agent-patterns-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-six-agent-patterns-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** งาน AI ชิ้นนี้ต้องใช้ agent อิสระจริงไหม หรือแค่ต่อขั้นตอนให้ดีก็พอ

## เข้าใจใน 2 นาที
ร้านออนไลน์ได้ข้อความจากลูกค้าว่า "ออร์เดอร์ #2048 มาถึงแล้วแตก" ทีมอยากให้ AI ช่วยตอบ คำถามแรกไม่ใช่ "ใช้โมเดลไหน" แต่คือ "ขั้นตอนตอบเรื่องนี้เดาล่วงหน้าได้แค่ไหน" ถ้าทุกเรื่องเดินเหมือนกัน แค่ต่อขั้นก็พอ ถ้าแต่ละเรื่องต้องค้นต่างกัน จึงค่อยให้ AI เลือกเอง (ตัวอย่างจากภาพ ปรับเป็นร้านไทย)

แก่นของภาพคือ **หกรูปแบบเรียงจากคุมง่ายไปอิสระมาก และควรเริ่มจากแบบง่ายที่สุดที่ยังทำงานได้** เหมือนจัดคนในศูนย์บริการ งานซ้ำ ๆ ใช้คู่มือทีละข้อ งานหลายประเภทมีพนักงานคัดแยก งานซับซ้อนมีหัวหน้าแจกงาน งานที่ต้องได้มาตรฐานมีคนตรวจ ส่วนงานที่เดาไม่ได้เลยจึงให้คนเก่งลุยเองโดยมีกฎหยุด

### 3 เรื่องที่ต้องจำ
1. **ขั้นตอนตายตัว ใช้ code คุมลำดับ** — prompt chaining (ต่อขั้นทีละขั้น) ใช้เมื่อขั้นไม่เคยเปลี่ยน routing (คัดแยกแล้วส่งต่อ) ใช้เมื่อเรื่องแบ่งเป็นประเภทชัด parallelisation (แยกทำพร้อมกัน) ใช้เมื่องานย่อยไม่พึ่งกัน · *ในฉากของเรา:* จัดประเภท → ร่างคำตอบ → เช็กน้ำเสียง → ส่ง หรือส่งเรื่องเข้าทางคืนเงิน และเช็กนโยบาย อารมณ์ลูกค้า และการโกงพร้อมกัน
2. **งานย่อยรู้ทีหลัง ให้ LLM เป็นหัวหน้าแจกงาน** — orchestrator-workers ให้โมเดลหลักตัดสินว่าต้องมีงานย่อยอะไรตามเรื่องตรงหน้า ต่างจาก parallel ที่ code กำหนดไว้ก่อน · *ในฉากของเรา:* หัวหน้าสั่งค้นออร์เดอร์ เช็กนโยบาย ร่างคำตอบ แล้วรวมเป็นคำตอบเดียว
3. **มีเกณฑ์ผ่าน/ไม่ผ่าน ให้ตรวจแล้วแก้ ถ้าเดาไม่ได้เลยจึงปล่อยเป็น agent พร้อมกฎหยุด** — evaluator-optimizer ให้ตัวหนึ่งร่าง อีกตัวตรวจจนผ่าน autonomous agent วน วางแผน → ใช้เครื่องมือ → ดูผล จนเสร็จหรือถึงขีดจำกัด · *ในฉากของเรา:* คำตอบที่ลืมบอกยอดเงินคืนถูกตีกลับไปร่างใหม่ ส่วน agent เรียก `orders_api(2048)` เห็นว่าของแตก แล้วหยุดเมื่อเสร็จหรือครบ 10 รอบ

**คำช่วยจำ:** ลำดับตายตัวใช้ code · งานย่อยไม่รู้ล่วงหน้าใช้หัวหน้า · มีเกณฑ์ใช้ตรวจ ไม่มีแผนใช้ agent

### ระวัง
- อิสระมากขึ้นแลกกับต้นทุน ความหน่วง และความเสี่ยง ผู้เขียนย้ำว่าต้องมีขีดจำกัด การติดตาม และการประเมิน
- ตัวอย่าง #2048 และกฎ "ไม่เกิน 10 รอบ" เป็นตัวอย่างในภาพ ไม่ใช่ค่าแนะนำจาก Anthropic

### เล่าต่อใน 1 นาที
> ไม่ใช่ทุกงาน AI ต้องใช้ agent อิสระ ลองนึกถึงข้อความลูกค้าว่าของมาแตก ถ้าขั้นตอนตอบเหมือนกันทุกครั้ง ต่อขั้นด้วย code ก็พอ ถ้าเรื่องแบ่งประเภทได้ ก็คัดแยกแล้วส่งให้ทางที่ถูก ถ้างานย่อยเปลี่ยนตามเรื่อง ให้โมเดลหลักเป็นหัวหน้าแจกงาน ถ้ามีเกณฑ์ผ่านชัด ให้ตัวหนึ่งร่างอีกตัวตรวจ และเมื่อเดาขั้นตอนไม่ได้จริง ๆ จึงปล่อยเป็น agent ที่วนใช้เครื่องมือเอง พร้อมกฎว่าต้องหยุดเมื่อไร หลักคือเลือกแบบที่ง่ายที่สุดที่งานยังผ่าน

### ทำพรุ่งนี้
เจ้าของ use case AI ไล่ดูงานที่ใช้ agent อยู่ ถามทีละงานว่า "ขั้นตอนเดาล่วงหน้าได้ไหม" ถ้าได้ ลองลดลงเป็น chaining หรือ routing

---

## เจาะลึก
### โครงของต้นฉบับ
หัวเรื่อง + ตั๋ว "Order #2048 arrived broken" → หกช่อง 2×3 แต่ละช่องมี ชื่อ · คำอธิบาย · ป้าย "Use when" · แผนภาพไหล → คำอธิบายสัญลักษณ์ → แถบ "Start simple: chain → route → parallel → orchestrate → evaluate → agent" · ป้ายเต็มดูถ้อยคำจากต้นฉบับ

| รูปแบบ | ใครกำหนดขั้นตอน | ใช้เมื่อ |
|---|---|---|
| Prompt chaining | code (ตายตัว) | ขั้นไม่เคยเปลี่ยน |
| Routing | code + ตัวคัดแยก | เรื่องแบ่งเป็นประเภทชัด |
| Parallelisation | code แยกงาน | งานย่อยอิสระต่อกัน |
| Orchestrator-workers | LLM ระหว่างทำ | งานย่อยรู้ล่วงหน้าไม่ได้ |
| Evaluator-optimizer | วนตามเกณฑ์ | มีเกณฑ์ผ่าน/ไม่ผ่านชัด |
| Autonomous agent | LLM ทุกขั้น | ขั้นตอนเดาไม่ได้ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| How predictable are the steps? | ใช้เป็นคำถามคัดกรองแรกใน pilot case ก่อนเลือกสถาปัตยกรรม **(ความเห็น)** |
| Your code splits it vs an LLM decides | เส้นแบ่ง workflow กับ agent อยู่ที่ "ใครกำหนดลำดับ" ไม่ใช่จำนวนโมเดล |
| stop rule: done, or max 10 turns | กฎหยุดคือ guardrail ขั้นต่ำของ agent ทุกตัว |
| Start simple | ตรงกับข้อแนะนำของ Anthropic ที่ให้เพิ่มความซับซ้อนเมื่อจำเป็นเท่านั้น |

### มุมวิพากษ์
- ภาพเรียงรูปแบบเป็นเส้นเดียว แต่ในงานจริงมักผสมกัน เช่น routing แล้วแต่ละทางเป็น chaining
- ไม่มีตัวเลขต้นทุนหรือความหน่วงของแต่ละแบบ การตัดสินต้องวัดเอง
- บทความต้นทางของ Anthropic เป็นของปลายปี 2024 เครื่องมือรอบ ๆ เปลี่ยนไปมาก แต่หลักการเลือกยังใช้ได้ **(ความเห็น)**

### นำไปใช้
- เจ้าของ use case · เลือกรูปแบบจากคำถาม "เดาขั้นตอนได้ไหม" · วัดอัตราตอบถูกเทียบกับต้นทุนต่อเรื่อง (ต้องวัดก่อน)
- ทีมวิศวกร AI · ใส่กฎหยุดและ log ทุก tool call ใน agent · วัดจำนวนรอบเฉลี่ยต่อเรื่อง (baseline = เดือนแรก)
- Risk/QA · เขียนเกณฑ์ผ่าน/ไม่ผ่านให้ evaluator · วัดสัดส่วนคำตอบที่ถูกตีกลับ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"parallel กับ orchestrator-workers ต่างกันยังไง"** — parallel ให้ code แยกงานไว้ก่อน orchestrator ให้โมเดลตัดสินงานย่อยตอนทำ
- **"evaluator ต้องเป็น LLM ไหม"** — ไม่จำเป็น ถ้าเกณฑ์ตรวจด้วยกฎได้ (เช่นต้องมียอดเงินคืน) ใช้ code ตรวจถูกกว่า **(ความเห็น)**
- **"เมื่อไรควรใช้ agent จริง"** — เมื่อขั้นตอนเดาไม่ได้ และมีเครื่องมือ ขีดจำกัด และการติดตามพร้อมแล้ว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Prompt chaining | ต่อการเรียก LLM เป็นลำดับตายตัว ผลขั้นก่อนเป็นข้อมูลขั้นถัดไป | คู่มือทำทีละข้อ | คุมง่าย ตรวจระหว่างขั้นได้ | จัดประเภท → ร่าง → เช็กน้ำเสียง → ส่ง | ใช้กับงานที่ขั้นเปลี่ยนบ่อย |
| Routing (workflow) | คัดประเภทข้อมูลเข้าแล้วส่งไปทางเฉพาะ | พนักงานคัดแยกหน้าเคาน์เตอร์ | prompt แต่ละทางเฉพาะทางขึ้น | คืนเงิน / เทคนิค / บิล | ประเภทไม่ชัดจนคัดผิดบ่อย |
| Parallelisation | แยกงานย่อยอิสระให้รันพร้อมกันแล้วรวมผล | หลายคนตรวจคนละเรื่องพร้อมกัน | เร็วขึ้น หรือได้หลายมุม | นโยบาย · อารมณ์ · การโกง | งานย่อยที่จริง ๆ พึ่งกัน |
| Orchestrator-workers | LLM หลักแตกงานย่อยระหว่างทำ ส่งให้ worker แล้วรวม | หัวหน้าแจกงานตามเรื่อง | รับเรื่องที่ต่างกันมากได้ | ค้นออร์เดอร์ · เช็กนโยบาย · ร่าง | ใช้เมื่องานย่อยรู้ล่วงหน้าอยู่แล้ว |
| Evaluator-optimizer | ตัวหนึ่งร่าง อีกตัวตรวจและวิจารณ์ วนจนผ่าน | คนเขียนกับบรรณาธิการ | คุณภาพสม่ำเสมอตามเกณฑ์ | ตีกลับเพราะลืมยอดเงินคืน | ไม่มีเกณฑ์ชัดจนวนไม่จบ |
| Stop rule | เงื่อนไขให้ agent หยุดวน | เส้นตายของงาน | คุมต้นทุนและความเสี่ยง | เสร็จ หรือครบ 10 รอบ | ไม่มีกฎหยุดเลย |
**คำที่มีอยู่แล้ว:** [[glossary#Agent orchestrator]] — ตัวหัวหน้าในรูปแบบที่ 4 · [[glossary#Evals]] — ฐานของ evaluator · [[glossary#Guardrail]] — กฎหยุดเป็น guardrail แบบหนึ่ง

## ทบทวนความจำ
1. คำถามแรกที่ใช้เลือกรูปแบบคืออะไร → ขั้นตอนของงานเดาล่วงหน้าได้แค่ไหน
2. สามรูปแบบที่ code คุมลำดับคืออะไร → chaining · routing · parallelisation
3. orchestrator-workers ต่างจาก parallel ตรงไหน → โมเดลเลือกงานย่อยระหว่างทำ ไม่ใช่ code กำหนดไว้ก่อน
4. evaluator-optimizer ใช้เมื่อไร → มีเกณฑ์ผ่าน/ไม่ผ่านชัด
5. กับดัก: ใช้ agent อิสระได้เลยไหม → ได้เมื่อขั้นตอนเดาไม่ได้จริง และต้องมีกฎหยุด การติดตาม และการประเมิน

## เชื่อมโยง
- [[2026-12-04-workflow-vs-agent-refund]] — เส้นแบ่ง workflow กับ agent แบบสองขั้ว ภาพนี้แตกช่วงกลางออกเป็นหกขั้น
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — orchestrator-workers ในภาพนี้คือแบบมีหัวหน้า ต่างจาก swarm
- [[2026-11-24-four-agentic-loops]] — รูปแบบที่ 5 และ 6 คือวงรอบตรวจ-แก้ และวงรอบวางแผน-ทำ-ดูผล
- [[2026-12-08-production-agentic-reference-architecture]] — ช่วยตอบว่าเมื่อไรใช้ workflow agent เดียว หรือหลาย agent
- [[2026-12-08-self-verifying-agent-anatomy]] — นี่คือ evaluator-optimizer ที่ให้ code คุมเส้นทาง

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัว "6 agent design patterns" ดำ-น้ำเงิน หกช่อง 2 คอลัมน์ 3 แถว เลขในวงกลมสีน้ำเงิน/ฟ้า/เขียวอมฟ้าสลับ ป้าย Use when แบบเม็ดยา แผนภาพใช้วงรี (เริ่ม/จบ) สี่เหลี่ยม (ขั้น) เพชร (ตรวจ) แท่งดำ (แยก) วงกลม (รวม) ล่างสุดมีคำอธิบายสัญลักษณ์และแถบ Start simple

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| หกรูปแบบมาจาก Anthropic "Building effective agents" (ธ.ค. 2024) | ✅ ยืนยัน | บทความ [Anthropic](https://www.anthropic.com/research/building-effective-agents) |
| orchestrator-workers ต่างจาก parallel ที่งานย่อยกำหนดตอนรัน | ✅ ยืนยัน | บทความเดียวกัน |
| กฎ "max 10 turns" และตั๋ว #2048 | ✅ ภาพระบุเองว่าเป็นตัวอย่าง | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- AI Coach John (ProITBridge), "6 agent design patterns" — ภาพและโพสต์ LinkedIn ที่ผู้ใช้ส่งมา (ไม่มีลิงก์)
- Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents) (ธ.ค. 2024)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: 6 agent design patterns · One support ticket through all six: "Order #2048 arrived broken"
- 1 Prompt chaining: Fixed steps, one after another · Use when: the steps never change · #2048 → Classify ("damaged") → Draft reply ("Sorry…") → tone OK? yes → Send / no → stop
- 2 Routing: Sort it, then send to a specialist · Use when: inputs fall into types · #2048 → which type? → Refund flow · Tech support · Billing
- 3 Parallelisation: Your code splits it; parts run at once · Use when: checks are independent · #2048 → Policy check · Sentiment · Fraud check → Combine
- 4 Orchestrator-workers: An LLM decides the subtasks as it goes · Use when: subtasks can't be known up front · #2048 → Orchestrator LLM → workers: Look up order · Check policy · Draft reply → Merged reply
- 5 Evaluator-optimizer: Draft, critique, redraft until it passes · Use when: there's a clear pass / fail bar · generator Draft reply v1 → evaluator pass? yes → Send / no → critique: "missing refund amount"
- 6 Autonomous agent: The LLM loops: plan → tool → observe · Use when: steps can't be predicted · #2048 → LLM Plan next step → Call a tool orders_api(2048) → Observe item: broken → done? yes → Reply / no → loop · stop rule: done, or max 10 turns
- Legend: start / end · step · check · split · merge · loop back
- Footer: Start simple: chain → route → parallel → orchestrate → evaluate → agent · Source: Anthropic, "Building effective agents" (Dec 2024) · example is illustrative

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Not every AI workflow needs an autonomous agent` — แปล: ไม่ใช่ทุกงาน AI ต้องใช้ agent อิสระ
2. `How predictable are the steps needed to complete the task?` — แปล: ขั้นตอนเดาล่วงหน้าได้แค่ไหน
3. `An orchestrator decides which subtasks are needed` — แปล: หัวหน้าเป็นคนตัดสินงานย่อย
4. `needs clear limits, monitoring, and evaluation` — แปล: ต้องมีขีดจำกัด การติดตาม และการประเมิน

**อ้างตรง:** "Choose the simplest pattern that can handle the task."
**อ้างอิง:** AI Coach John · 6 agent design patterns · โพสต์ LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
