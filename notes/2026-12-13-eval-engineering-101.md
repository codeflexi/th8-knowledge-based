---
title: Eval engineering 101 — เทสต์สำหรับคำสั่งที่ให้ AI agent
source: Infographic "Eval Engineering 101" + LinkedIn post — Daniel Moka (craftbettersoftware.com) (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#evals, #AI-agent, #AGENTS-md, #testing]
related: [[2026-12-13-ai-sdlc-15-concepts]], [[2026-12-08-self-verifying-agent-anatomy]], [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]], [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-13-openai-azure-agentic-architecture]], [[2026-12-13-evaluate-ai-tool-eight-gates]], [[2026-12-13-nine-agentic-concepts-leaders]], [[2026-12-15-ai-mastery-cheatsheet]]
---

# Eval engineering 101 — เทสต์สำหรับคำสั่งที่ให้ AI agent

**Replica TH8 theme:** [2026-12-13-eval-101-th8.html](../assets/2026-12-13-eval-101-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-eval-101-th8.html)

**Infographic:** [2026-12-13-eval-101-infographic.html](../assets/2026-12-13-eval-101-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-eval-101-infographic.html)

## คำถาม
เราเขียนกฎใน AGENTS.md หรือ skill ให้ coding agent แล้ว จะรู้ได้อย่างไรว่า agent ทำตามจริง และเมื่อเปลี่ยน model หรือแก้กฎ มันยังทำตามอยู่ไหม

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ทีมพัฒนาแอปประกันแห่งหนึ่งเขียนกฎใน AGENTS.md ว่า "เวลาแก้บั๊ก ให้เขียนเทสต์ที่ล้มก่อน แล้วค่อยแก้โค้ด" หัวหน้าทีมอยากเปลี่ยนไปใช้ model ใหม่ที่ถูกกว่า แต่ไม่มีใครรู้ว่า model ใหม่จะทำตามกฎนี้ไหม ทีมจึงทำ eval: ให้ agent แก้บั๊กเดิมจากรายงานบั๊กเดียวกัน 5 รอบ ทุกรอบเริ่มจากสำเนา repo ใหม่ แล้วมีสคริปต์ตรวจว่า เทสต์ใหม่ผ่านกับโค้ดที่แก้และล้มกับโค้ดเดิมไหม และลำดับคือแก้เทสต์ก่อน เห็นเทสต์ล้ม แล้วค่อยแก้โค้ดไหม ผลคือ model เดิมได้ 5/5 model ใหม่ได้ 3/5 ทีมจึงรู้ว่าต้องปรับกฎหรือยังไม่เปลี่ยน model

**แก่น:** Daniel Moka อธิบายว่า eval คือเทสต์สำหรับคำสั่ง ให้งานเดิมกับ agent หลายรอบแล้วนับว่าทำตามกฎกี่ครั้ง เพราะ agent ไม่ deterministic เทสต์ครั้งเดียวจึงไม่พอ eval มีสามส่วน (test case, grader, score) ใช้ grader แบบโค้ดเป็นหลัก วัดผลลัพธ์ก่อน แล้วรันใหม่ทุกครั้งที่เปลี่ยนคำสั่ง model หรือ harness ถ้าคะแนนลด แปลว่าการเปลี่ยนนั้นทำให้ถดถอย

### 3 เรื่องที่ต้องจำ
1. **Eval ต่างจาก unit test ที่การนับเป็นอัตรา** — unit test: input เดียว assertion เดียว ผ่านหรือไม่ผ่าน · eval: prompt เดียว รัน 3–5 รอบ ได้ pass rate เช่น 4/5 ทุก eval ตอบคำถามเดียว: กฎนี้เปลี่ยนสิ่งที่ agent ทำไหม ในฉาก: กฎ TDD ได้ 5/5 กับ model เดิม
2. **สามส่วนและการเลือก grader** — test case (prompt + สำเนา repo ใหม่ เอามาจากความผิดพลาดจริง) · grader (ตรวจว่ารอบนั้นผ่าน) · score (รอบที่ผ่าน ÷ ทั้งหมด) grader มีสามแบบ: code grader (ถูก เร็ว ใช้เมื่อทำได้) · LLM judge (ใช้เมื่อจำเป็น เสียค่า token) · human grader (ใช้ยืนยัน ช้าแต่แม่นที่สุด) วัดสามหมวด: ผลลัพธ์ · เส้นทาง (trajectory) · ต้นทุน ให้เริ่มที่ผลลัพธ์ ในฉาก: สคริปต์ตรวจเทสต์คือ code grader และการตรวจลำดับคือ trajectory check
3. **สี่กฎของ eval ที่ดี และรันหลังทุกการเปลี่ยน** — เริ่มทุกรอบจากศูนย์ · ไม่ใส่คำตอบใน prompt (เขียนเหมือนรายงานบั๊กจริง) · ตรวจสถานะสุดท้าย ไม่เชื่อข้อความสุดท้ายของ agent · รันแต่ละเวอร์ชัน 5 รอบ เก็บสคริปต์ตรวจไว้นอก repo ที่ agent แก้ได้ รันใน CI เมื่อ AGENTS.md, skill หรือ hook เปลี่ยน และทำทุก incident ใน production ให้เป็น eval ใหม่ ในฉาก: ถ้าใส่ "Fix it with TDD" ใน prompt จะได้ผลบวกปลอม

### เล่าต่อใน 1 นาที
"กฎใน AGENTS.md ก็ต้องมีเทสต์ เรียกว่า eval เพราะ agent ตอบไม่เหมือนเดิมทุกครั้ง เราจึงให้งานเดิมหลายรอบแล้วนับ เช่นรัน 5 รอบ ผ่าน 4 ได้ 4/5 eval มีสามส่วน test case, grader และคะแนน ใช้สคริปต์ตรวจเป็นหลัก ใช้ LLM ตรวจเมื่อจำเป็น ตัวอย่างคือกฎ 'แก้บั๊กให้เขียนเทสต์ก่อน' model เดิมได้ 5/5 model ใหม่ได้ 3/5 เลยรู้ว่ายังไม่ควรเปลี่ยน กฎสำคัญคือเริ่มทุกรอบจากสำเนาใหม่ ไม่บอกคำตอบใน prompt และตรวจผลจริงในไฟล์ ไม่เชื่อสิ่งที่ agent บอก"

### ทำพรุ่งนี้
เลือกกฎหนึ่งข้อใน AGENTS.md ที่สำคัญที่สุด เขียน test case จากบั๊กหรือ PR ที่เคยถูกปฏิเสธ แล้วรัน 5 รอบ ทั้งแบบมีกฎและไม่มีกฎ

## เจาะลึก

### เจ็ดหัวข้อในภาพ
| หัวข้อ | สาระ |
|---|---|
| 1. Eval คืออะไร | เทสต์สำหรับคำสั่ง · unit test สำหรับโค้ดที่ deterministic · eval สำหรับพฤติกรรมที่ไม่ deterministic · ลำดับ: AGENTS.md → prompts → skills → agent (model + harness) → behavior → eval |
| 2. สามส่วน | test case · grader · score · เอา test case จากความผิดพลาดจริง · อย่า eval กฎที่ hook หรือสคริปต์บังคับได้ |
| 3. Grader และ metric | human (ยืนยัน) · LLM judge (เมื่อจำเป็น) · code (เมื่อทำได้) · outcome (ถูกต้อง งานเสร็จ ตรง prompt) · trajectory (คุณภาพแผน ทำตามแผน argument ถูก ประสิทธิภาพขั้นตอน การใช้ MCP) · cost (turn, token, เวลา) |
| 4. สี่กฎ | เริ่มจากศูนย์ · คำตอบไม่อยู่ใน prompt · ตรวจสถานะสุดท้าย · รัน 5 รอบ · ผู้เขียนอ้างว่า Uber, Anthropic, Microsoft และ Vercel เผยแพร่วิธีทดสอบ agent ของตัวเอง |
| 5. Eval กับ TDD | 3 เวอร์ชันของ AGENTS.md (กฎยาว · กฎสั้น "Use TDD for bug fixes." · ไม่มีกฎ) · outcome check + trajectory check · 4 models × 3 เวอร์ชัน × 5 รอบ = 60 รอบ |
| 6. ผลการทดลองของผู้เขียน | ทุก model ได้ 5/5 เมื่อมีกฎ · กฎห้าคำได้ผลเท่ากฎสามประโยค · model หนึ่งได้ 5/5 แม้ไม่มีกฎ จึงไม่จำเป็นต้องใส่กฎ |
| 7. รันหลังทุกการเปลี่ยน | instructions · model · harness → รัน eval → เทียบคะแนน · รันใน CI ทุก PR และทุกคืน · เครื่องมือ: Promptfoo, claude plugin eval, Inspect (โพสต์เพิ่ม DeepEval) |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Don't use evals for a rule that a hook or a script can enforce | ถ้าบังคับได้ด้วยกลไก ใช้กลไก eval เหลือไว้ให้สิ่งที่ต้องอาศัยการตัดสินของ agent (อนุมาน) |
| GPT 6.2 does not need the rule — a waste of tokens | eval ใช้ตัดกฎที่ไม่จำเป็นออกได้ด้วย ไม่ใช่แค่เพิ่มกฎ (ความเห็น) |
| Evals are CI for AI | คะแนน eval ใช้ได้กับคำสั่งและ model ของวันนี้เท่านั้น ต้องรันใหม่เมื่ออะไรเปลี่ยน |

### มุมวิพากษ์
- ผลการทดลองตารางข้อ 6 เป็นการทดลองของผู้เขียนกับงานเดียว รอบละ 5 ครั้ง ไม่ควรสรุปว่า model ไหนเก่งกว่าโดยรวม
- 5 รอบช่วยกันโชค แต่ยังเป็นตัวอย่างเล็ก ความต่าง 4/5 กับ 5/5 อาจเกิดจากความบังเอิญได้ (ความเห็น)
- ข้ออ้างว่า Uber, Anthropic, Microsoft, Vercel เผยแพร่วิธีทดสอบ ไม่ได้ตรวจในรอบนี้
- ข้อดี: มีตัวอย่างจริงครบวง ตั้งแต่ prompt ที่ดีและไม่ดี ไปจนถึงสคริปต์และการอ่านผล

### นำไปใช้
- **Tech lead** · ตัดสินว่ากฎข้อไหนใน AGENTS.md ต้องมี eval · วัด pass rate ต่อกฎก่อนและหลังเปลี่ยน model
- **Platform / DevEx** · ตัดสินว่า eval รันใน CI เมื่อไร · วัดเวลาและค่า token ต่อการรันหนึ่งชุด (ต้องวัดก่อน)
- **ทีมรับมือเหตุ** · ตัดสินว่า incident ไหนกลายเป็น eval · วัดจำนวน incident ที่เกิดซ้ำ

### คนฟังอาจถาม
1. ทำไมต้อง 5 รอบ → agent ตอบไม่เหมือนเดิม รอบเดียวอาจผ่านเพราะโชค
2. LLM judge ใช้เมื่อไร → เมื่อสคริปต์ตรวจไม่ได้ เช่นคุณภาพคำอธิบาย และควรมีคนสุ่มยืนยัน
3. ทำไมเก็บสคริปต์ตรวจไว้นอก repo → กัน agent แก้สคริปต์ให้ตัวเองผ่าน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Grader | ตรรกะที่ตัดสินว่า agent ผ่านในรอบนั้นหรือไม่ | กรรมการตรวจข้อสอบ | ทำให้คะแนนเชื่อถือได้ | สคริปต์รันเทสต์ | ให้ agent ตรวจงานตัวเอง |
| Code grader | grader ที่เป็นสคริปต์ ผลเหมือนเดิมทุกครั้ง | เฉลยแบบปรนัย | ถูกและรันใน CI ได้ | ตรวจว่าเทสต์ใหม่ล้มกับโค้ดเดิม | ใช้ตรวจสิ่งที่ต้องใช้วิจารณญาณ |
| Trajectory check | ตรวจลำดับขั้นที่ agent ทำ ไม่ใช่แค่ผลสุดท้าย | ดูวิธีทำ ไม่ใช่แค่คำตอบ | ใช้เมื่อกฎเป็นเรื่องลำดับ | แก้เทสต์ → เห็นล้ม → แก้โค้ด | ใส่ทุก eval จนแพงเกินจำเป็น |
| AGENTS.md | ไฟล์คำสั่งใน repo ที่ coding agent อ่านก่อนทำงาน | คู่มือประจำโปรเจกต์ | ทำให้ agent ทำงานตามแบบของทีม | "Use TDD for bug fixes." | เขียนกฎยาวโดยไม่เคยวัดผล |

[[glossary#Evals]] · [[glossary#Evaluation pass rate]] · [[glossary#Continuous evals]] · [[glossary#Golden evaluation dataset]]

## ทบทวนความจำ
1. Eval ต่างจาก unit test อย่างไร → unit test ตรวจโค้ด deterministic ครั้งเดียว eval รันหลายรอบแล้วนับ pass rate
2. Eval มีสามส่วนอะไร → test case · grader · score
3. Grader สามแบบใช้เมื่อไร → code เมื่อทำได้ · LLM judge เมื่อจำเป็น · human เพื่อยืนยัน
4. สี่กฎของ eval ที่ดี → เริ่มจากศูนย์ · คำตอบไม่อยู่ใน prompt · ตรวจสถานะสุดท้าย · รัน 5 รอบ
5. เมื่อไรต้องรัน eval ใหม่ → เมื่อเปลี่ยนคำสั่ง (AGENTS.md, skill, hook) · model · หรือ harness

## เชื่อมโยง
- [[2026-12-13-ai-sdlc-15-concepts]] — ด่านตรวจใน AI SDLC
- [[2026-12-08-self-verifying-agent-anatomy]] — agent ที่ตรวจงานตัวเอง
- [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]] — สิบส่วนของ agent
- [[2026-12-13-should-this-task-be-an-ai-agent]] — eval ในการตัดสินว่าควรทำ agent ไหม
- [[2026-12-13-openai-azure-agentic-architecture]] — eval ในตัวควบคุม evaluation
- [[2026-12-13-evaluate-ai-tool-eight-gates]] — eval คือเทสต์ของคำสั่ง
- [[2026-12-13-nine-agentic-concepts-leaders]] — eval เป็นเทสต์สำหรับคำสั่ง
- [[2026-12-15-ai-mastery-cheatsheet]] — LLM evals ในกิ่ง MLOps ขยายเป็นวิธีทำจริง

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวใหญ่ "EVAL" สีฟ้าและ "ENGINEERING 101" สีดำ · ขวาบนรูปผู้เขียน · สองคอลัมน์ เจ็ดหัวข้อ แถบหัวสีน้ำเงิน · กล่องเปรียบเทียบ unit test vs eval · ผังเส้นตั้ง AGENTS.md → eval · ผังสามส่วน test case → grader (run 1–5) → score 4/5 · พีระมิด grader · ตาราง metric สามหมวด · กล่อง bad/good prompt (แดง/เขียว) · กล่องโค้ดดำ · ตารางผล 4 models × 3 เวอร์ชัน · แถวลูกศร instructions/model/harness → run → compare · แถบล่างดำ "BY DANIEL MOKA – CRAFTBETTERSOFTWARE.COM"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ตารางผล TDD rule บน 4 models | ⚠️ การทดลองของผู้เขียน ไม่ได้ตรวจ | ภาพต้นฉบับ |
| Promptfoo, Inspect, DeepEval เป็นเครื่องมือ eval | ⚠️ ไม่ได้ตรวจในรอบนี้ | — |
| Uber, Anthropic, Microsoft, Vercel เผยแพร่วิธีทดสอบ agent | ⚠️ ไม่ได้ตรวจในรอบนี้ | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "EVAL ENGINEERING 101" · "The ultimate guide to test your AI agents when you change model, skills or AGENTS.md"
- 1. WHAT IS AN EVAL: "An eval is a test for your instructions." · UNIT TEST (One input, one assertion · ONE RUN → PASS or FAIL) vs EVAL (One prompt, one assertion · 3 TO 5 RUNS → 4/5 PASS RATE) · AGENTS.md → PROMPTS → SKILLS → AGENT (model + harness) → BEHAVIOR (files, tool calls) → EVAL (grades the behavior) · "Every eval answers one question: does this rule change what your agent does?"
- 2. THE 3 BUILDING BLOCKS: TEST CASE (A prompt and a fresh copy of your repo) → GRADER (RUN 1–5, run 3 FAIL) → SCORE (4/5, 4 of 5 runs pass) · "Take your test cases from recent failures: a rejected PR, a skipped rule, a production incident" · "Don't use evals for a rule that a hook or a script can enforce"
- 3. GRADER TYPES AND EVAL METRICS: HUMAN GRADER (USE IT TO VALIDATE) · LLM JUDGE (USE IT WHERE NECESSARY) · CODE GRADER (USE IT WHERE POSSIBLE) · OUTCOME (Correctness · Task completion · Prompt alignment) · TRAJECTORY (Plan quality · Plan adherence · Tool correctness · Argument correctness · Step efficiency · MCP use) · COST (Turns · Tokens · Time) · "Check the outcome first."
- 4. THE 4 RULES OF A GOOD EVAL: Start every run from zero · Keep the rule out of the prompt · Grade the final state · Run each version 5 times · BAD PROMPT "The checkout shows a negative total. Fix it with TDD." (false positive) · GOOD PROMPT "A customer used a €20 coupon on a €15 cart. The checkout showed a negative total. Please fix it."
- 5. HOW TO EVAL TEST-DRIVEN DEVELOPMENT: 3 versions of AGENTS.md (the rule, the short rule "Use TDD for bug fixes.", no rule) · Outcome check · Trajectory check · "4 models × 3 versions × 5 runs = 60 runs" · "Keep the check scripts outside the repo copy"
- 6. TDD RULE ON 4 MODELS: Sonnet 5.5 5/5 · 5/5 · 0/5 · Opus 5.5 5/5 · 5/5 · 2/5 · DeepSeek V4.1 Flash 5/5 · 5/5 · 1/5 · GPT 6.2 5/5 · 5/5 · 5/5 (the rule · short rule · no rule)
- 7. RUN THE EVAL AFTER EVERY CHANGE: INSTRUCTIONS · MODEL · HARNESS → RUN THE EVAL → COMPARE SCORES · Run it in CI · Make each production incident an eval · Tools: Promptfoo, claude plugin eval, Inspect · "If the score drops, your change introduced a regression."
- คำพูดเด่นจากโพสต์: "Evals are CI for AI."
