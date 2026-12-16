---
title: 15 แนวคิด AI SDLC — AI ช่วยทุกขั้น แต่ต้องมีด่าน วัดผล และกติกา (Prashant Rathi)
source: Infographic "15 Must-Know AI SDLC Concepts" — Prashant Rathi (@prashantrathi1) — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#AI-coding, #software-engineering, #evals, #guardrails]
related: [[2026-11-24-spec-driven-development-vs-waterfall]], [[2026-12-04-context-engineering-one-page]], [[2026-12-08-agent-devops-eight-stages]], [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-13-right-ai-for-the-right-problem]], [[2026-12-13-eval-engineering-101]], [[2026-12-14-agile-vs-ai-dlc]]
---

# 15 แนวคิด AI SDLC — AI ช่วยทุกขั้น แต่ต้องมีด่าน วัดผล และกติกา

**Replica TH8 theme:** [2026-12-13-ai-sdlc-th8.html](../assets/2026-12-13-ai-sdlc-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-ai-sdlc-th8.html)

**Infographic:** [2026-12-13-ai-sdlc-infographic.html](../assets/2026-12-13-ai-sdlc-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-ai-sdlc-infographic.html)

## คำถาม
ทีมพัฒนาเริ่มใช้ AI เขียนโค้ดกันทุกคนแล้ว ผู้บริหารต้องวางอะไรบ้าง ให้ส่งงานเร็วขึ้นโดยคุณภาพและความปลอดภัยไม่ลดลง

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ทีมพัฒนาแอปของบริษัทประกันแห่งหนึ่งมี 12 คน หลังให้ทุกคนใช้ AI coding agent ได้สามเดือน จำนวน pull request เพิ่มเกือบสองเท่า แต่หัวหน้าทีมเริ่มเห็นปัญหา: บางคนสั่ง agent โดยไม่มี spec โค้ดที่ได้ไม่ตรงความต้องการ · เคยมี PR หนึ่งพยายามติดตั้ง package ที่ไม่มีอยู่จริง · โค้ดที่ส่งขึ้นไปบางส่วนไม่มีใครในทีมอธิบายได้ ทีมจึงตั้งสี่อย่าง: เขียน spec ก่อนสั่ง agent · ให้ CI ตรวจ secrets, security และ license ทุก PR · คนต้องอนุมัติก่อนขึ้น production · วัด cycle time และงานที่ต้องแก้ซ้ำ (rework) แทนการนับบรรทัดโค้ดที่ AI เขียน

**แก่น:** AI ช่วยได้ทุกขั้นของวงจรพัฒนาซอฟต์แวร์ (วางแผน · เขียน · ทดสอบ · รีวิว · ส่งขึ้นระบบ) แต่ความเร็วที่เพิ่มขึ้นต้องมาพร้อมของสามอย่าง: ข้อมูลเข้าที่ดี (spec และ context) · ด่านตรวจอัตโนมัติและคน · ตัวชี้วัดกับกติกาที่ชัด ไม่อย่างนั้นหนี้ทางเทคนิคจะโตเร็วกว่าที่ทีมเข้าใจโค้ดทัน

### 3 เรื่องที่ต้องจำ
1. **ให้ข้อมูลเข้าที่ดีก่อน** — เขียน spec ก่อน แล้วให้ AI สร้างโค้ด เทสต์ และเอกสารจาก spec (Spec-Driven Development) · ให้ repo เอกสาร และกฎที่เกี่ยวข้อง แทนการพิมพ์ prompt สั้น ๆ (Context Engineering) · รู้ว่ากำลังใช้แบบผู้ช่วย (AI เสนอ คนขับ) หรือแบบ agent (AI วางแผนและลงมือเอง) ในฉาก: งานที่มี spec ได้โค้ดตรงความต้องการตั้งแต่รอบแรกบ่อยกว่า
2. **วางด่านตรวจไว้ในทาง** — AI ช่วยเขียนเทสต์และรีวิว PR ก่อนคนรีวิว · CI กรอง secrets, security, license ก่อน merge · คนอนุมัติก่อนขึ้น production (Human-in-the-loop gate) · ตรวจทุก package ที่ติดตั้ง เพราะ AI อาจแต่งชื่อ package ที่ผู้ไม่หวังดีไปจดชื่อรอไว้ · วัดผลลัพธ์ของ AI บนชุดทดสอบเดิมก่อนและหลังแก้ทุกครั้ง (Eval-Driven Development) ในฉาก: PR ที่ติดตั้ง package ปลอมควรถูกด่าน CI จับได้
3. **วัดให้ถูก และมีกติกา** — ติดตามเวอร์ชันของ prompt และโมเดลแบบเดียวกับโค้ด เพื่อย้อนกลับได้ · วัด cycle time คุณภาพ และ rework ไม่ใช่จำนวนบรรทัดที่ AI เขียน · มีนโยบายเรื่องเครื่องมือ ข้อมูล การรีวิว และทรัพย์สินทางปัญญา · ฝึกนักพัฒนาให้เขียน prompt ให้ context กำกับ agent และรีวิวเป็น ในฉาก: ถ้าวัดแค่จำนวน PR ทีมจะดูดีขึ้นทั้งที่หนี้กำลังสะสม

### เล่าต่อใน 1 นาที
"AI ช่วยได้ตั้งแต่วางแผนจนส่งขึ้นระบบ แต่ทีมที่ได้ผลจริงทำสามอย่าง หนึ่ง ให้ข้อมูลเข้าดี เขียน spec และให้ context ก่อนสั่ง สอง วางด่านตรวจ ให้ CI กรอง secrets, security, license และให้คนอนุมัติก่อนขึ้น production รวมถึงตรวจ package ที่ AI แนะนำ เพราะบางตัวไม่มีอยู่จริง สาม วัด cycle time และงานแก้ซ้ำ แทนการนับบรรทัดโค้ด ไม่อย่างนั้นโค้ดจะออกเร็วกว่าที่ทีมเข้าใจ แล้วหนี้ก็โต"

### ทำพรุ่งนี้
ดู PR ที่ AI ช่วยเขียนในสัปดาห์ที่ผ่านมา 5 ตัว ถามเจ้าของว่าอธิบายโค้ดนั้นได้ไหม และมี spec หรือเทสต์รองรับไหม

## เจาะลึก

### 15 แนวคิดในภาพ (จัดเป็นสามกลุ่มตามที่เราตีความ)
| กลุ่ม | แนวคิด | ภาพบอกว่า |
|---|---|---|
| ข้อมูลเข้า | AI SDLC · Spec-Driven Development · Context Engineering · Pair Programming vs Agentic Coding | AI ช่วยทุกขั้น · เขียน spec ก่อน · ให้ repo, docs, rules · ผู้ช่วยเสนอคนขับ / agent วางแผนและทำ |
| ด่านตรวจ | AI Test Generation · AI Code Review · Human-in-the-Loop Gate · Eval-Driven Development · Guardrails in CI · Hallucinated Code Risk | เทสต์ unit + edge case · แจ้งบั๊กและความเสี่ยงก่อนคนรีวิว · คนอนุมัติก่อนถึง production · วัดบนชุดทดสอบเดิม · secrets → security → license → merge · ตรวจทุกการติดตั้ง |
| วัดผลและกติกา | Prompt & Model Versioning · AI Tech Debt · Productivity Metrics · AI Coding Policy · Upskilling Developers | ย้อนเวอร์ชันได้ · โค้ดออกเร็วกว่าทีมเข้าใจ · วัด cycle time, quality, rework · กติกาเครื่องมือ ข้อมูล รีวิว IP · ฝึกทีม |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Code ships faster than teams understand it, so debt grows | หนี้แบบใหม่คือ "โค้ดที่ไม่มีใครเข้าใจ" ต่างจากหนี้แบบเดิมที่รู้ว่าทางลัดอยู่ตรงไหน (ความเห็น) |
| Track cycle time, quality and rework, not lines of AI code | ตัวชี้วัดที่นับปริมาณจะให้รางวัลกับการสร้างหนี้ (อนุมาน) |
| AI can invent packages that attackers then register | supply chain เป็นความเสี่ยงที่ทีมมักไม่คิดถึงเมื่อเริ่มใช้ AI |

### มุมวิพากษ์
- ภาพเป็นรายการคำศัพท์ ไม่ได้บอกลำดับว่าควรเริ่มอะไรก่อน (การจัดสามกลุ่มข้างบนเป็นของเรา)
- "92% pass" ในการ์ด Eval-Driven Development เป็นตัวเลขประกอบภาพ
- ตัวอย่าง `fastjsonx` ในภาพเป็นชื่อสมมติ ไม่ควรอ้างว่าเป็นเหตุการณ์จริง
- ข้อดี: การ์ด Productivity Metrics กับ AI Tech Debt ตรงกับปัญหาที่ผู้บริหารมักมองไม่เห็น

### นำไปใช้
- **หัวหน้าทีมพัฒนา** · ตัดสินว่างานไหนต้องมี spec ก่อนให้ agent ทำ · วัดสัดส่วน PR ที่มี spec และเทสต์ (ต้องวัดก่อน)
- **ทีม platform / DevSecOps** · ตัดสินด่านใน CI · วัดจำนวน PR ที่ถูกบล็อกและสาเหตุ
- **ผู้บริหารฝ่าย IT** · ตัดสินนโยบายเครื่องมือและข้อมูล · วัด cycle time และ rework rate เทียบก่อนใช้ AI (ต้องวัดก่อน)

### คนฟังอาจถาม
1. Pair programming กับ agentic coding ต่างกันอย่างไร → แบบแรก AI เสนอ คนตัดสินทุกบรรทัด แบบหลัง AI วางแผน แก้ไฟล์ รันเทสต์ และเปิด PR เอง คนรีวิวผล
2. Slopsquatting คืออะไร → ผู้ไม่หวังดีจดชื่อ package ที่ AI ชอบแต่งขึ้น รอให้มีคนติดตั้งตามคำแนะนำ
3. ต้องทำครบ 15 ข้อไหม → ไม่จำเป็น เริ่มจาก spec, ด่าน CI, คนอนุมัติ และตัวชี้วัดที่ถูกก่อน (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AI SDLC | วงจรพัฒนาซอฟต์แวร์ที่มี AI ช่วยทุกขั้น | AI อยู่ในทุกขั้นของงาน dev | ส่งงานเร็วขึ้นถ้ามีด่าน | AI ช่วยวางแผน เขียน ทดสอบ รีวิว | ใช้เฉพาะขั้นเขียนโค้ด |
| Agentic coding | AI วางแผนและลงมือแก้โค้ด รันเทสต์ เปิด PR เอง | ให้ AI ทำงานเป็นชิ้น | ปริมาณงานเพิ่ม ต้องรีวิวมากขึ้น | agent แก้บั๊กแล้วเปิด PR | ไม่มีคนตรวจก่อน merge |
| Guardrails in CI | ด่านตรวจอัตโนมัติใน pipeline ก่อน merge | ประตูตรวจของ | กันโค้ดเสี่ยงหลุดถึง production | secrets scan → security → license | ปิดด่านเพราะช้า |
| Slopsquatting | การจดชื่อ package ที่ AI ชอบแต่งขึ้น เพื่อหลอกให้ติดตั้ง | ดักรอชื่อที่ AI เดา | ความเสี่ยง supply chain | `pip install` ชื่อที่ไม่มีจริง | เชื่อชื่อ package จาก AI ทันที |
| AI tech debt | โค้ดที่ส่งเร็วกว่าที่ทีมเข้าใจ | หนี้จากโค้ดที่ไม่มีใครอธิบายได้ | ต้นทุนดูแลระยะยาว | PR ที่เจ้าของอธิบายไม่ได้ | วัดแต่ความเร็ว |

[[glossary#Spec-driven development]] · [[glossary#Context engineering]] · [[glossary#Evals]]

## ทบทวนความจำ
1. ข้อมูลเข้าที่ดีสำหรับ AI coding มีอะไรบ้าง → spec ที่เขียนก่อน และ context (repo, เอกสาร, กฎ)
2. ด่านใน CI ตามภาพมีอะไร → secrets scan → security → license → merge (ไม่ผ่านถูกบล็อก)
3. Hallucinated code risk คืออะไร → AI แต่งชื่อ package ที่ไม่มีจริง ผู้ไม่หวังดีจดชื่อนั้นไว้ ต้องตรวจทุกการติดตั้ง
4. ควรวัด productivity ด้วยอะไร → cycle time, คุณภาพ และ rework ไม่ใช่จำนวนบรรทัดที่ AI เขียน
5. ทำไมต้องทำ version ให้ prompt และโมเดล → เพื่อรู้ว่าผลเปลี่ยนเพราะอะไร และย้อนกลับได้

## เชื่อมโยง
- [[2026-11-24-spec-driven-development-vs-waterfall]] — spec ที่มีชีวิต
- [[2026-12-04-context-engineering-one-page]] — context engineering หน้าเดียว
- [[2026-12-08-agent-devops-eight-stages]] — eval และ release ของ agent
- [[2026-12-13-should-this-task-be-an-ai-agent]] — ตกลงเกณฑ์ก่อน แล้วไต่คะแนนเป็นวง
- [[2026-12-13-right-ai-for-the-right-problem]] — AI ในงานพัฒนาซอฟต์แวร์
- [[2026-12-13-eval-engineering-101]] — ด่านตรวจใน AI SDLC
- [[2026-12-14-agile-vs-ai-dlc]] — 15 แนวคิด AI SDLC

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวดำ "15 Must-Know" + "AI SDLC Concepts" สีน้ำเงิน · ป้ายชื่อผู้ทำพร้อมรูป (ไม่ทำซ้ำรูป) · ตาราง 5×3 การ์ด หัวการ์ดสีเขียว ม่วง น้ำเงินสลับ · ภาพประกอบเล็กกลางการ์ด · คำอธิบายในกล่องเขียวอ่อนด้านล่าง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| AI แต่งชื่อ package ที่ไม่มีจริง และผู้โจมตีจดชื่อได้ | ✅ ยืนยัน: งานวิจัย USENIX Security 2025 พบอัตราเฉลี่ยอย่างน้อย 5.2% (โมเดลเชิงพาณิชย์) และ 21.7% (โมเดลโอเพนซอร์ส) | [USENIX Security 2025 (Spracklen et al.)](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen) · [arXiv](https://arxiv.org/abs/2406.10279v3) |
| ตัวเลขในงานวิจัยมาจากการถามโมเดลตรง ๆ ว่าควรติดตั้งอะไร | ✅ ข้อจำกัดของงานวิจัย ไม่ได้วัดการใช้งานจริงของนักพัฒนา | [Socket](https://socket.dev/blog/slopsquatting-targets-across-frontier-llms) |
| "92% pass" ในการ์ด Eval-Driven | ⚠️ ตัวเลขประกอบภาพ | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "15 Must-Know AI SDLC Concepts" · Prashant Rathi @prashantrathi1
- แถว 1: AI SDLC (Plan → Code → Test → Review → Ship, "AI supports every stage: plan, code, test, review and ship") · Spec-Driven Development (SPEC → Code / Test / Docs, "Write the spec first; AI builds code, tests and docs from it") · Context Engineering (Repo / Docs / Rules → Context, "Give AI the right repo, docs and rules, not just a prompt") · Pair Programming vs Agentic Coding (Assist: suggests, you drive · Agent: Goal → plans & acts → edit files, run tests, open PR) · AI Test Generation (Unit ✓ edge ✓ null ✗, "AI writes unit and edge-case tests and finds gaps")
- แถว 2: AI Code Review (PR #42, bug risk, insecure) · Human-in-the-Loop Gate (Agent → Human → approve → Prod, reject → rework) · Eval-Driven Development (Change → Eval set → Score → Improve, 92% pass) · Guardrails in CI (Secrets scan → Security → Licence → Merge, Blocked) · Hallucinated Code Risk (pip install fastjsonx — doesn't exist → Registry ← Attacker registers the name, "Verify every install")
- แถว 3: Prompt & Model Versioning (V1 A·X → V2 B·X → V3 B·Y ✗, v2.1 test) · AI Tech Debt (AI code shipped vs Understood, DEBT) · Productivity Metrics (Cycle time ↓, Lines of AI code ✗) · AI Coding Policy (Tools · Data · Review · IP) · Upskilling Developers ("Train devs to prompt, give context, guide agents and review")
- คำพูดเด่น: "Code ships faster than teams understand it, so debt grows"
