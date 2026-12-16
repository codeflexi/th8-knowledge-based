---
title: Agent harness 12 คำ — ทุกอย่างที่สร้างรอบโมเดลให้ agent ทำงานได้จริง
source: Agent Harness: 12 Terms You Need in Production — Shivani Virdi (neosage.io) — โพสต์ + ภาพที่ผู้ใช้แนบ · อ้าง OpenAI "Unrolling the Codex agent loop" (Jan 2026) และ Anthropic "Effective context engineering"
source_date: 2026
captured: 2026-12-15
type: infographic
tags: [#agent-harness, #agentic-AI, #context-engineering]
related: [[2026-12-08-agent-harness-model-brain-body]], [[2026-12-08-agentic-loop-architecture-nine-parts]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-15-ai-mastery-cheatsheet]]
---

# Agent harness 12 คำ — ทุกอย่างที่สร้างรอบโมเดลให้ agent ทำงานได้จริง

**Infographic:** [2026-12-15-agent-harness-twelve-terms-infographic.html](../assets/2026-12-15-agent-harness-twelve-terms-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-agent-harness-twelve-terms-infographic.html)

**Replica TH8 theme:** [2026-12-15-agent-harness-twelve-terms-th8.html](../assets/2026-12-15-agent-harness-twelve-terms-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-agent-harness-twelve-terms-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** นอกจากตัวโมเดล ต้องสร้างอะไรรอบ ๆ บ้าง agent ถึงจะทำงานใน production ได้โดยไม่หลุด

## เข้าใจใน 2 นาที
ทีม IT ของบริษัทประกันให้ agent ช่วยแก้บั๊กในระบบออกกรมธรรม์ agent อ่านโค้ด แก้ไฟล์ รันเทสต์ วนไปสามสิบรอบ พอถึงรอบหลัง ๆ มันลืมกติกาที่บอกไว้ตอนต้น บอกว่า "เสร็จแล้ว" ทั้งที่เทสต์ยังไม่ผ่าน และเกือบรันคำสั่งลบข้อมูลในเครื่องทดสอบ (ตัวอย่างสมมติ)

แก่นคือ harness (ทุกอย่างที่สร้างรอบโมเดล) เป็นตัวทำให้ agent ทำงานจริงได้ ภาพแบ่ง 12 คำเป็นหกกลุ่ม วงหลัก การจัดการ context ความรู้ที่โหลดเข้ามา สิ่งที่อยู่นอกหน้าต่าง การตรวจและรั้ว และการตรวจดู เหมือนพนักงานใหม่ที่เก่ง แต่ต้องมีคู่มือ ระบบสิทธิ์ ผู้ตรวจงาน และสมุดบันทึก ถึงจะไว้ใจให้ทำงานคนเดียวได้

### 3 เรื่องที่ต้องจำ
1. **Context ไม่ใช่ยิ่งเยอะยิ่งดี** — context rot (โมเดลใช้ข้อมูลได้แย่ลงเมื่อหน้าต่างเต็ม) เกิดก่อนถึงขีดจำกัด จึงต้องเลือกใส่ ใช้ compaction (สรุปของเก่า) และ subagent (agent ลูกที่มีหน้าต่างของตัวเอง) · *ในฉากของเรา:* ผลค้นไฟล์สามสิบไฟล์กองในหน้าต่าง agent เลยลืมกติกาตอนต้น
2. **เสร็จหรือยังให้ตัวตรวจตัดสิน** — verification loop ส่งงานที่ไม่ผ่านกลับไปแก้ เทสต์ต้องผ่านก่อนจบงาน · *ในฉากของเรา:* "เสร็จแล้ว" ของ agent ไม่นับ จนกว่า pytest จะผ่าน
3. **รั้วต้องอยู่ที่ harness ไม่ใช่ในคำสั่ง** — permission mode (allow · ask · deny) และ sandbox (พื้นที่แยกที่คำสั่งรัน) ทำงานแม้โมเดลผิดหรือถูกหลอก · *ในฉากของเรา:* คำสั่งลบถูกจัดเป็น ask และรันใน sandbox ที่ไม่เห็นฐานข้อมูลจริง

**คำช่วยจำ:** ใส่ context ให้น้อยแต่ตรง · ตัวตรวจบอกว่าเสร็จ · รั้วอยู่นอกโมเดล

### ระวัง
- Compaction ทำให้รายละเอียดหาย ต้องเก็บ log เต็มไว้ที่อื่น
- Memory ที่ไม่ล้างจะมีข้อมูลเก่าหรือขัดกันมาหลอก agent รอบถัดไป

### เล่าต่อใน 1 นาที
> agent ที่ทำงานนาน ๆ มักลืมกติกาตอนต้น บอกว่าเสร็จทั้งที่ยังไม่เสร็จ และบางทีเกือบทำอะไรอันตราย ปัญหาไม่ได้อยู่ที่โมเดลอย่างเดียว อยู่ที่สิ่งที่สร้างรอบมันด้วย เรียกว่า harness ภาพนี้สรุปไว้ 12 คำ สามเรื่องที่สำคัญคือ ใส่ context ให้น้อยแต่ตรงเพราะยิ่งเยอะยิ่งลืม ให้ตัวตรวจภายนอกเป็นคนบอกว่าเสร็จ และวางรั้วเรื่องสิทธิ์กับ sandbox ไว้นอกโมเดล เพราะโมเดลอาจผิดหรือถูกหลอกได้

### ทำพรุ่งนี้
ทีมที่ใช้ coding agent เขียนรายการคำสั่งที่ต้อง ask และ deny ลงในการตั้งค่า permission ไม่ใช่ใน prompt

---

## เจาะลึก
### โครงของต้นฉบับ
แผนภาพ EVERY TURN: Context window (AGENTS.md · skill names · tool schemas · summary) → Model → tool call → Permission (allow · ask · deny) → Sandbox → Verification (pass → done · fail: back to the model) → Memory (MEMORY.md, read at start) · Subagent (sub-task ↓ summary ↑) · ACROSS THE RUN: Trace · แล้วหกกลุ่ม: The core loop (1–2) · Context management (3–4) · Loaded knowledge (5–6) · Beyond the window (7–8) · Checks & guardrails (9–11) · Observability (12)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Keep tools few and clearly distinct | เครื่องมือที่ชื่อคล้ายกันทำให้โมเดลเลือกผิด ควรรวมหรือแยกหน้าที่ให้ชัด (อนุมาน) |
| Agents often stop before the task is really done | ใช้ตัวตรวจภายนอกเสมอในงานที่มีผล (ความเห็น) |
| The harness enforces it, so it holds even when the model is wrong or injected | ใช้หลักเดียวกับ "AI เสนอ กติกาตัดสิน" (ความเห็น) |
| Trace… the raw material for evals | trace ที่ล้มเหลวควรกลายเป็นข้อสอบชุดใหม่ (อนุมาน) |

### มุมวิพากษ์
- เน้น coding agent (pytest, AGENTS.md) องค์กรที่ใช้ agent งานธุรกิจต้องแปลงเป็นตัวตรวจทางธุรกิจ
- ไม่พูดถึงต้นทุนต่อรอบ ซึ่งโตตามขนาด context
- ไม่มีเรื่องตัวตนและสิทธิ์ของ agent เมื่อเรียกระบบองค์กร

### นำไปใช้
- **หัวหน้าทีมพัฒนา** · ตัดสินคำสั่งที่ allow · ask · deny · วัดจำนวนครั้งที่ agent ถูกบล็อกและถูกต้อง
- **ทีม platform** · ตัดสินขอบเขต sandbox · วัดจำนวน incident ที่เกิดนอก sandbox (เป้า 0)
- **ทีม QA** · ตัดสินเทสต์ที่ต้องผ่านก่อนจบงาน · วัดสัดส่วนงานที่ agent บอกเสร็จแต่เทสต์ไม่ผ่าน (ต้องวัดก่อน)

### คนฟังอาจถาม
1. Harness ต่างจาก framework อย่างไร → framework ช่วยสร้าง harness คือสิ่งที่ประกอบแล้วรอบโมเดล
2. ทำไมไม่ใส่ทุกอย่างลง context → recall ลดลงเมื่อหน้าต่างเต็ม ใส่ตรงจุดดีกว่าใส่เยอะ
3. Skills ต่างจาก instruction file อย่างไร → instruction file โหลดทุกครั้ง skills โหลดเต็มเฉพาะเมื่องานต้องใช้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Context rot | โมเดลใช้ข้อมูลในหน้าต่างได้แย่ลงเมื่อหน้าต่างเต็ม | ยิ่งกองเยอะยิ่งลืม | งานยาวคุณภาพตก | ลืมกติกาตอนต้น | ซื้อหน้าต่างใหญ่แทนการเลือกใส่ |
| Compaction | สรุปบทสนทนาเก่าเพื่อเว้นที่ในหน้าต่าง | ย่อสมุดจด | ทำงานยาวต่อได้ | สรุปเมื่อใกล้เต็ม | รายละเอียดสำคัญหายไปกับการสรุป |
| Instruction file | ไฟล์คำสั่งประจำโปรเจกต์ที่โหลดทุก session | คู่มือติดโต๊ะ | กติกาคงที่ทุกครั้ง | AGENTS.md | เขียนยาวจนกิน context |
| Verification loop | ตัวตรวจอิสระที่ส่งงานไม่ผ่านกลับไปแก้ | ผู้ตรวจงาน | ไม่เชื่อคำว่า "เสร็จ" ของ agent | เทสต์ต้องผ่าน | ให้ agent ตรวจตัวเอง |
| Permission mode | กำหนดว่าการกระทำไหนทำได้เอง ต้องถาม หรือห้าม | allow · ask · deny | คุมความเสี่ยงตามการกระทำ | ลบไฟล์ = ask | เขียนกติกาใน prompt แทน |
| Sandbox | พื้นที่แยกที่คำสั่งของ agent รัน | ห้องทดลองปิด | จำกัดความเสียหายถ้าถูกโจมตี | รัน pytest ในคอนเทนเนอร์ | ให้ sandbox เห็นเครือข่ายทั้งหมด |
**คำที่มีอยู่แล้ว:** [[glossary#Harness (agent harness / model setup)]] — แตกเป็น 12 คำ

## ทบทวนความจำ
1. หกกลุ่มในภาพ → The core loop · Context management · Loaded knowledge · Beyond the window · Checks & guardrails · Observability
2. Context rot คืออะไร → recall ลดลงเมื่อหน้าต่างเต็ม ก่อนถึงขีดจำกัด
3. Subagent ช่วยอะไร → ทำงานย่อยในหน้าต่างของตัวเอง ส่งกลับแค่ผล
4. Permission mode มีสามค่า → allow · ask · deny ต่อเครื่องมือและ path
5. กับดักของ compaction → lossy รายละเอียดที่ตัดทิ้งอาจสำคัญทีหลัง

## เชื่อมโยง
- [[2026-12-08-agent-harness-model-brain-body]] — โมเดลคือสมอง harness คือร่างกาย และสิทธิ์ Allow/Ask/Deny/Sandbox
- [[2026-12-08-agentic-loop-architecture-nine-parts]] — ตัวตรวจภายนอกตัดสินว่าจบ
- [[2026-12-02-agentic-memory-short-long-term]] — context กับ memory, compaction และ subagent ละเอียดขึ้น
- [[2026-12-15-ai-mastery-cheatsheet]] — กิ่ง Agents ในแผนที่ความรู้ AI

## ภาคผนวก
### โครงสร้างภาพ
หัวดำ "AGENT HARNESS: 12 TERMS…" · กล่องบนพื้นม่วงอ่อน: แผนภาพวง EVERY TURN มีเลขกลมสี 1–12 กำกับแต่ละชิ้น เส้นส้มประ result → new turn และเส้นแดงประ fail: back to the model · ล่าง: สองคอลัมน์ การ์ดสีตามกลุ่ม (ม่วง ฟ้า ชมพู ส้ม เขียว เขียวน้ำทะเล) · ท้าย: ชื่อผู้เขียนพร้อมรูป แหล่งอ้างอิง และโลโก้ neosage.io
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| OpenAI เผยแพร่ "Unrolling the Codex agent loop" ม.ค. 2026 (Michael Bolin) พูดถึงการจัดการ context window ใน agent loop | ✅ ยืนยัน (23 ม.ค. 2026) | OpenAI https://openai.com/index/unrolling-the-codex-agent-loop |
| Anthropic อธิบาย context rot: recall ลดลงเมื่อจำนวน token ในหน้าต่างเพิ่ม | ✅ ยืนยัน | Anthropic https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |
| คำอธิบาย compaction และ subagent ตามภาพ | ⚠️ ตรงกับบทสรุปรอง ยังไม่ได้อ่านหน้าเต็ม | Anthropic (ผลค้นหา) |
### แหล่งอ้างอิง
- โพสต์และภาพของ Shivani Virdi (neosage.io) ที่ผู้ใช้แนบ

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: AGENT HARNESS: 12 TERMS YOU NEED IN PRODUCTION · Everything built around the model to make an agent work in production
- Diagram: EVERY TURN · AGENTS.md (5) · skill names (6) · tool schemas (2) · summary (4) · Context window (3) · Model (1) · result → new turn · run_tests() tool call · Permission allow · ask · deny (10) · Sandbox $ pytest (11) · Verification pass → done (9) · fail: back to the model · write → Memory MEMORY.md (8) · read at start · Subagent own context window (7) · sub-task ↓ summary ↑ · ACROSS THE RUN · Trace · one record per step (12)
- THE CORE LOOP: 1 Agent loop ↳ Reason, act, observe, repeat until done ↳ Each lap grows the context and the cost · 2 Tool definition ↳ Name, description and input schema ↳ Keep tools few and clearly distinct
- CONTEXT MANAGEMENT: 3 Context rot ↳ Recall drops as the context fills ↳ Targeted context beats more context · 4 Compaction ↳ Summarises old turns to free the window ↳ Lossy: dropped details can matter later
- LOADED KNOWLEDGE: 5 Instruction file ↳ AGENTS.md, loaded into every session ↳ Keep it a short map into your docs · 6 Skills ↳ Task-specific instructions and scripts ↳ Loaded in full only when a task needs it
- BEYOND THE WINDOW: 7 Subagent ↳ A child agent with its own context ↳ Runs a sub-task, returns only the result · 8 Agent memory ↳ What the agent keeps between sessions ↳ Design what's saved, read and dropped
- CHECKS & GUARDRAILS: 9 Verification loop ↳ Checks the work, sends failures back ↳ Tests must pass before a task finishes · 10 Permission mode ↳ Sets what the agent can do on its own ↳ Allow, ask or deny, per tool and path · 11 Sandbox ↳ Isolated space where commands run ↳ Contains the blast radius of an attack
- OBSERVABILITY: 12 Trace ↳ The record of every step in a run ↳ How you find why a run went wrong
- Footer: Shivani Virdi · Sources: OpenAI, Unrolling the Codex agent loop (Jan 2026); Anthropic, Effective context engineering · neosage.io

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Each lap adds to the context, so cost and focus need managing on long tasks.` — แปล: ทุกรอบเพิ่ม context ต้องคุมต้นทุนและโฟกัส
2. `well before the limit` — แปล: แย่ลงก่อนถึงขีดจำกัด
3. `completion is judged by tests or a separate reviewer` — แปล: ตัวตรวจตัดสินว่าเสร็จ
4. `it holds even when the model is wrong or injected` — แปล: รั้วยังทำงานแม้โมเดลผิดหรือถูกหลอก

**อ้างตรง:** "Targeted context beats more context."
**อ้างอิง:** Shivani Virdi · Agent Harness: 12 Terms You Need in Production · neosage.io / LinkedIn (ไม่มีลิงก์) · 2026
