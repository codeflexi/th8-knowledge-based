---
title: Agile vs AI-DLC — ใส่ AI ในทุก sprint แล้วยังพลาดโอกาสใหญ่ได้
source: LinkedIn post + infographic "Agile vs AI-DLC" โดย Jason Moccia
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#AI-DLC, #agile, #software-delivery, #AI-coding]
related: [[2026-12-08-ai-dlc-why-it-matters]], [[2026-12-13-ai-sdlc-15-concepts]], [[2026-12-13-nine-agentic-concepts-leaders]]
---

# Agile vs AI-DLC — ใส่ AI ในทุก sprint แล้วยังพลาดโอกาสใหญ่ได้

**Replica TH8 theme:** [2026-12-14-agile-vs-ai-dlc-th8.html](../assets/2026-12-14-agile-vs-ai-dlc-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-agile-vs-ai-dlc-th8.html)

**Infographic:** [2026-12-14-agile-vs-ai-dlc-infographic.html](../assets/2026-12-14-agile-vs-ai-dlc-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-agile-vs-ai-dlc-infographic.html)

## คำถาม
ถ้าทีมใช้ AI ช่วยเขียนโค้ดในทุก sprint แล้ว ทำไมผู้เขียนบอกว่ายังพลาดโอกาสใหญ่ และ AI-DLC เปลี่ยนอะไรที่ Agile ไม่ได้เปลี่ยน

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ทีมพัฒนาแอปของธนาคารแห่งหนึ่งทำ sprint สองสัปดาห์ นักพัฒนาใช้ AI ช่วยเขียนโค้ดเร็วขึ้น แต่ฟีเจอร์ "แจ้งเตือนรายจ่ายเกินงบ" ยังใช้สามเดือนเท่าเดิม เพราะเวลาส่วนใหญ่หมดไปกับรอ requirement รอ security review และอธิบายบริบทซ้ำทุกครั้งที่งานเปลี่ยนมือ

**แก่น:** Agile จัดงานรอบ backlog, user story และ sprint 2–4 สัปดาห์ โดยคนขับเคลื่อน ส่วน AI-DLC (AI-Driven Development Life Cycle) ให้ AI เป็นผู้ร่วมงานตลอดวงจร Inception → Elaboration → Construction → Validate → Operations โดยมีบริบทร่วมใน project repository ผู้เขียนแยกความต่างเป็นห้าข้อ และบอกว่าคำถามที่ควรถามไม่ใช่ "ใช้ AI ใน sprint ตรงไหน" แต่คือ "ส่วนไหนของวงจรพัฒนาที่ควรออกแบบใหม่"

### 3 เรื่องที่ต้องจำ
1. **รอบงานสั้นลงเป็น bolt (ชั่วโมงถึงวัน)** ไม่ใช่แค่ทำ sprint ให้สั้น แต่เปลี่ยนวิธีวางแผน ทำ และตรวจ — ในฉาก: ฟีเจอร์แจ้งเตือนถูกแบ่งเป็นหน่วยงานที่ส่งได้ทีละวัน
2. **requirement และการสร้างทำเป็น "mob"** — Mob Elaboration: AI ถามคำถามและร่าง requirement, story, unit of work แล้ว product, engineering, security, operations ทบทวนพร้อมกัน · Mob Construction: AI เสนอสถาปัตยกรรม โค้ด และ test ทีมตัดสินระหว่างทาง ไม่ใช่ตรวจตอนจบ — ในฉาก: security อยู่ในห้องตั้งแต่ร่าง requirement จึงไม่ต้องรอ review ท้ายงาน
3. **บริบทเดินไปกับงาน และคนยังรับผิดชอบ** แผนและเอกสารเทคนิคอยู่ใน repository ข้ามจาก Inception ถึง Operations · AI ทำงานวางแผนและเขียนโค้ดมากขึ้น คนดูสถาปัตยกรรม trade-off การตรวจ และการตัดสินใจ

### เล่าต่อใน 1 นาที
หลายทีมใช้ AI ช่วยเขียนโค้ดแล้ว แต่ยังทำงานแบบ sprint เดิม เลยเร็วขึ้นแค่ตอนเขียนโค้ด AI-DLC ของ AWS เสนอให้ AI ร่วมตั้งแต่ร่าง requirement จนถึงดูแลระบบ ทุกฝ่ายทบทวนสิ่งที่ AI ร่างพร้อมกัน ทำงานเป็นรอบสั้นเป็นชั่วโมงหรือวัน และเก็บบริบททั้งหมดไว้ใน repository เดียวให้ทุกขั้นใช้ต่อ คนยังเป็นคนตัดสินและรับผิดชอบ ผู้เขียนไม่ได้บอกให้ทิ้ง Agile แต่ให้ถามว่าขั้นไหนควรออกแบบใหม่

### ทำพรุ่งนี้
เอาฟีเจอร์ล่าสุดหนึ่งตัว นับว่าใช้เวลาเท่าไรในแต่ละช่วง: รอ requirement · เขียนโค้ด · รอ review · ส่งต่อทีม ถ้าเวลาเขียนโค้ดน้อยกว่าครึ่ง การใส่ AI แค่ในขั้นเขียนโค้ดจะไม่ช่วยมาก

## เจาะลึก
### ห้าข้อในภาพ
| เรื่อง | Agile | AI-DLC |
|---|---|---|
| Sprints → Bolts | วางแผน sprint · ทำ · ส่งมอบ (2–4 สัปดาห์) | รอบสั้นลง · ส่งเร็ว · deploy หลายครั้ง (ชั่วโมงหรือวัน) |
| Requirement gathering → Mob Elaboration | ทีมรวบรวม จัดลำดับ ขยาย feature | AI ร่าง requirement, story, unit of work · ทีมทบทวน |
| Separate tasks → Mob Construction | แตกงาน พัฒนาในรอบ รวมและส่ง | AI เสนอสถาปัตยกรรม โค้ด test · คนชี้แจง ตรวจ หรือแก้ทับ |
| Handoffs → Continuous context | บริบทหายระหว่างทีมและขั้น | แผนและเอกสารเดินไปตลอดวงจร |
| Human execution → Human-AI collaboration | คนทำงานพัฒนาเกือบทั้งหมด | AI วางแผนและลงมือมากขึ้น · คนดูสถาปัตยกรรม trade-off การตรวจ การตัดสินใจ |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** AI-DLC ไม่จำเป็นต้องแทน Agile หลักการร่วมมือ ทำซ้ำ และฟีดแบ็กยังมีค่า
- **(ความเห็น):** ในองค์กรไทยที่ security และ compliance review เป็นคอขวด Mob Elaboration ช่วยมากที่สุด เพราะดึงคนตรวจเข้ามาตั้งแต่ต้น

### มุมวิพากษ์
- ภาพไม่มีตัวเลขว่าเร็วขึ้นเท่าไร "Ship faster" เป็นคำกล่าว
- mob session ใช้เวลาของหลายฝ่ายพร้อมกัน ถ้าองค์กรนัดประชุมยาก ข้อนี้จะสะดุด
- ต้องมีวินัยเก็บบริบทใน repository ไม่อย่างนั้น "context ต่อเนื่อง" เป็นแค่ชื่อ

### นำไปใช้
- **หัวหน้าทีมพัฒนา** · ตัดสินว่าจะลอง bolt กับฟีเจอร์ไหน · วัด lead time จาก requirement ถึง production (ต้องวัดก่อน)
- **Security / compliance** · ตัดสินว่าจะเข้าร่วม Mob Elaboration · วัดจำนวนประเด็นที่พบหลังส่งมอบ

### คนฟังอาจถาม
1. bolt ต่างจาก sprint สั้นอย่างไร → เปลี่ยนวิธีวางแผนและตรวจ ไม่ใช่แค่ย่อเวลา
2. ใครรับผิดชอบโค้ดที่ AI เขียน → คนในทีม ผู้เขียนเน้นว่า "AI executes, humans remain accountable"

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Bolt | รอบทำงานสั้นใน AI-DLC วัดเป็นชั่วโมงหรือวัน |
| Mob Elaboration | ช่วงที่ AI ร่าง requirement และทุกฝ่ายทบทวนพร้อมกันในครั้งเดียว |
| Mob Construction | ช่วงที่ AI เสนอสถาปัตยกรรม โค้ด และ test แล้วทีมตัดสินระหว่างทาง |

## ทบทวนความจำ
1. ห้าขั้นของ AI-DLC ในภาพ → Inception · Elaboration · Construction · Validate · Operations
2. bolt ยาวเท่าไร → ชั่วโมงถึงวัน
3. Mob Elaboration ใครทำอะไร → AI ร่าง · product, engineering, security, operations ทบทวน
4. บริบทเก็บที่ไหน → project repository
5. คำถามที่ผู้เขียนให้ผู้นำถาม → ส่วนไหนของวงจรพัฒนาที่ควรออกแบบใหม่

## เชื่อมโยง
- [[2026-12-08-ai-dlc-why-it-matters]] — AI-DLC ของ AWS ฉบับละเอียด
- [[2026-12-13-ai-sdlc-15-concepts]] — 15 แนวคิด AI SDLC
- [[2026-12-13-nine-agentic-concepts-leaders]] — ผู้เขียนคนเดียวกัน

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| AI-DLC เป็นแนวทางของ AWS · bolt แทน sprint (ชั่วโมงถึงวัน) · Mob Elaboration / Mob Construction | ✅ ยืนยัน | [AWS DevOps Blog](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle) |
| ภาพมีห้าขั้น (Inception · Elaboration · Construction · Validate · Operations) แต่ AWS นิยามสามเฟส (Inception · Construction · Operations) | ⚠️ ภาพแตกย่อยเอง ไม่ผิดหลัก | AWS DevOps Blog |

## ถ้อยคำจากต้นฉบับ
- ชื่อ: "AGILE VS AI-DLC" · ซับ: "You can add AI to every sprint and still miss the bigger opportunity."
- AGILE: "An iterative, people-led workflow" · Backlog → Sprint (2–4 weeks) → Test → Release · "Iterate and improve"
- AI-DLC: "An AI-driven, context-continuous lifecycle" · Inception → Elaboration (Mob) → Construction (Mob) → Validate → Operations · "Shared context (project repository)"
- From Sprints to Bolts: Plan sprints → Run sprints → Deliver Value · "Work organized into sprints. Sprint duration: 2–4 weeks." | Shorten Execution Cycles → Ship Faster → Multiple Deployments · "Shorter execution cycles called bolts (hours or days). Multiple rapid execution cycles."
- From Requirement Gathering to Mob Elaboration: Gather Requirements → Plan & Prioritize → Elaborate Features · "Teams define and refine requirements." | Collect Needs → Refine Ideas → Build Solutions · "AI drafts requirements, stories, and units of work. Teams review and refine."
- From Separate Development Tasks to Mob Construction: Break Tasks → Develop in Iteration → Integrate and Deliver · "Teams collaborate across development stages." | Automate Tasks → Build Modules → Assemble Mob · "AI proposes architecture, code, and tests. People clarify, validate, or override."
- From Handoffs to Continuous Context: Handover Work → Maintain Context → Deliver Together · "Context can get lost between teams and stages." | Share Context → Keep AI Informed → Act Continuously · "Plans and technical artifacts carry forward across the lifecycle."
- From Human Execution to Human-AI Collaboration: Human Develops → Collaborate in Sprints → Deliver Together · "People drive most development activities." | Human + AI Collaborate → Achieve · "AI takes on more planning and execution. People focus on architecture, trade-offs, validation, and decisions."
- โพสต์: "AI executes. Humans remain accountable for what moves forward." · "Which parts of our development lifecycle should we redesign now that AI can do more of the work?"
