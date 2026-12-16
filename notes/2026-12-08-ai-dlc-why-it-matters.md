---
title: AI-DLC คืออะไร ทำไมสำคัญ — ออกแบบวงจรพัฒนาซอฟต์แวร์ใหม่รอบ AI ไม่ใช่เอา AI มาเร่งวงจรเดิม
source: What is AI-DLC and why it matters — Jason Moccia — LinkedIn post + infographic (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-08
type: infographic
tags: [#AI-DLC, #SDLC, #software-delivery, #AWS]
related: [[2026-12-04-sdlc-to-adlc-artifact-chain]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-16-levi-strauss-17-agents-sdlc]], [[2026-11-24-spec-driven-development-vs-waterfall]], [[2026-12-14-agile-vs-ai-dlc]]
---

# AI-DLC คืออะไร ทำไมสำคัญ — ออกแบบวงจรพัฒนาซอฟต์แวร์ใหม่รอบ AI ไม่ใช่เอา AI มาเร่งวงจรเดิม

**Replica TH8 theme:** [2026-12-08-ai-dlc-why-it-matters-th8.html](../assets/2026-12-08-ai-dlc-why-it-matters-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ai-dlc-why-it-matters-th8.html)

**Replica รวม 4 ภาพ:** [2026-12-08-ai-agent-demo-to-production-th8.html](../assets/2026-12-08-ai-agent-demo-to-production-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ai-agent-demo-to-production-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทีมพัฒนาที่ใช้ AI เขียนโค้ดแล้ว แต่ส่งงานไม่เร็วขึ้น ติดอยู่ตรงไหน และ AI-DLC ของ AWS เสนอให้เปลี่ยนอะไร

## เข้าใจใน 2 นาที
ทีมพัฒนาแอปของธนาคารแห่งหนึ่งให้นักพัฒนาใช้ AI เขียนโค้ด โค้ดเสร็จเร็วขึ้นมาก แต่ฟีเจอร์ใหม่ยังใช้เวลาเท่าเดิม เพราะ requirement ยังรอ BA เขียน 2 สัปดาห์ รอรีวิว 1 สัปดาห์ และส่งต่อระหว่างทีมสี่รอบ แต่ละรอบรายละเอียดหายไปบางส่วน (ตัวอย่างสมมติ)

แก่นคือ AI-DLC (AI-Driven Development Life Cycle) จาก AWS บอกว่า **อย่าเอา AI ไปเร่งวงจรเดิม ให้ออกแบบวงจรใหม่รอบสิ่งที่ AI ทำได้** มีสามช่วง Inception (เปลี่ยนเจตนาเป็นแผน) → Construction (ออกแบบ เขียนโค้ด ทดสอบ) → Operations (ขึ้นระบบ รัน ปรับปรุง) ทำงานเป็นรอบสั้นเรียกว่า bolt (เป็นชั่วโมงถึงวัน แทน sprint เป็นสัปดาห์) และคนกับ AI ทำงานร่วมกันบน context เดียว AI รับงานทำซ้ำ เขียนโค้ด ช่วยทดสอบ ส่วนคนถือ architecture การตรวจ และการตัดสินใจสำคัญ

### 3 เรื่องที่ต้องจำ
1. **ส่งต่อน้อยลง context หายน้อยลง** — requirement การตัดสินใจ แผน และ artifact ไหลต่อเนื่องทั้งวงจร ไม่ต้องเขียนใหม่ทุกครั้งที่ส่งต่อ · *ในฉากของเรา:* ทีมขาย ทีมพัฒนา และ AI ทำ Mob Elaboration ด้วยกันครั้งเดียว ได้ requirement และ unit of work ในห้องเดียว
2. **รอบสั้นลง feedback เร็วขึ้น** — bolt เป็นชั่วโมงถึงวัน AI ช่วยสร้าง ทดสอบ และตรวจต่อเนื่อง ไม่รอจบรอบ · *ในฉากของเรา:* ฟีเจอร์แบ่งเป็น bolt ละ 1–2 วัน ทดสอบทุก bolt
3. **คนทำงานที่ต้องใช้วิจารณญาณ** — AI ทำงานซ้ำ เขียนโค้ด ช่วยทดสอบ คนถือ architecture การตรวจ และการตัดสินใจสำคัญ · *ในฉากของเรา:* สถาปนิกตัดสินเรื่องความปลอดภัยของการโอนเงิน AI เขียนโค้ดตามที่ตัดสิน

**คำช่วยจำ:** ส่งต่อน้อย · รอบสั้น · คนตัดสิน

### ระวัง
- ผู้เขียนย้ำว่า AI-DLC ไม่ได้มาแทนทีมวิศวกรด้วย agent แต่เปลี่ยนวิธีที่ product, engineering และ AI ทำงานร่วมกัน
- สิ่งที่ได้จริงคือระยะห่างระหว่างไอเดีย การตัดสินใจ และของที่ใช้งานได้สั้นลง ไม่ใช่แค่เขียนโค้ดเร็วขึ้น ถ้าขั้นอนุมัติยังช้าเหมือนเดิม จะไม่เห็นผล

### เล่าต่อใน 1 นาที
> ทีมที่ใช้ AI เขียนโค้ดแล้วแต่ส่งงานไม่เร็วขึ้น เพราะเวลาส่วนใหญ่อยู่ที่การรอและการส่งต่อครับ AWS เสนอ AI-DLC คือออกแบบวงจรใหม่ สามช่วง Inception Construction Operations ทำงานเป็นรอบสั้นเรียกว่า bolt ไม่กี่ชั่วโมงถึงไม่กี่วัน ทุกคนกับ AI ทำงานบน context เดียว backlog grooming กลายเป็น Mob Elaboration และรีวิว PR กลายเป็น Mob Construction AI รับงานทำซ้ำกับเขียนโค้ด คนถือ architecture การตรวจ และการตัดสินใจ

### ทำพรุ่งนี้
หัวหน้าทีมพัฒนาวัดเวลาของฟีเจอร์ล่าสุดหนึ่งตัว แยกเป็นเวลาทำงานกับเวลารอ ถ้าเวลารอมากกว่า ให้เริ่มที่การลดการส่งต่อก่อนเพิ่มเครื่องมือ AI

---

## เจาะลึก
### โครงของต้นฉบับ
หัว: WHAT IS AI-DLC AND WHY IT MATTERS · คำโปรย · กล่อง THE LIFECYCLE AT A GLANCE: Inception (Turn intent into a plan) → Construction (Design, code, and test) → Operations (Deploy, run, and improve) · กล่อง THE KEY SHIFT: Traditional SDLC (Sequential handoffs · Human-led execution · Long development cycles) ⇒ AI-DLC (Connected workflows · Human + AI collaboration · Shorter development cycles) · กล่อง 5 REASONS AI-DLC MATTERS: 01 Fewer handoffs (Product · AI Agent · Engineering) · 02 Shorter development cycles (Sprints: Weeks ≫ Bolts: Hours or days) · 03 Less context loss (Requirements → Decisions + Plans → Shared Context) · 04 Faster feedback (Build → Test → Validate วนกลับ) · 05 Better use of human expertise (AI HANDLES: Repetitive execution · Code generation · Testing support / HUMANS OWN: Architecture · Validation · Critical decisions) · แถบท้าย: Follow Jason Moccia … @jasonmoccia

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Sprints become bolts · Epics become units of work | หน่วยวางแผนเล็กลง ต้องมีการตรวจและอนุมัติที่เร็วพอกับรอบ (อนุมาน) |
| Backlog grooming becomes Mob Elaboration · PR reviews become Mob Construction | ย้ายการตรวจจากทีละคนตอนท้าย เป็นทั้งทีมพร้อมกันตอนต้น (เรียบเรียง) |
| reducing the distance between an idea, a decision, and a working product | วัดผลด้วย lead time จากไอเดียถึงใช้งาน ไม่ใช่จำนวนบรรทัดโค้ด (ความเห็น) |

### มุมวิพากษ์
- เป็นแนวทางของผู้ขายคลาวด์ (AWS) และผูกกับเครื่องมือของ AWS ในการใช้งานจริง ควรแยกหลักการออกจากเครื่องมือ
- ภาพไม่ได้พูดถึงองค์กรที่มีข้อกำหนดตรวจสอบเข้ม (ธนาคาร) ซึ่งขั้นอนุมัติอาจเป็นคอขวดแม้รอบสั้นลง
- ไม่มีตัวเลขผลลัพธ์ในภาพหรือโพสต์

### นำไปใช้
- **หัวหน้าทีมพัฒนา** · ตัดสินขนาด bolt และจุดตรวจ · วัด lead time จากไอเดียถึงใช้งาน (baseline จากฟีเจอร์ล่าสุด)
- **Product owner** · ตัดสินว่าจะทำ Mob Elaboration กับฟีเจอร์ไหนก่อน · วัดจำนวนรอบที่ requirement ถูกแก้หลังเริ่มเขียนโค้ด
- **สถาปนิก** · ตัดสินเรื่องที่คนต้องถือ · วัดจำนวนการตัดสินใจ architecture ที่มีบันทึก

### คนฟังอาจถาม
- *bolt ต่างจาก sprint ยังไง* — สั้นกว่า เป็นชั่วโมงถึงวัน และมี AI ช่วยสร้างกับทดสอบในรอบ
- *Mob Elaboration คืออะไร* — ทั้งทีมนั่งด้วยกัน ให้ AI เปลี่ยนเจตนาธุรกิจเป็น requirement และ unit of work แล้วทีมตรวจคำถามและข้อเสนอของ AI
- *ต้องใช้เครื่องมือ AWS ไหม* — หลักการใช้ได้กับเครื่องมือใดก็ได้ AWS เปิด workflow เป็น open source

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AI-DLC | วงจรพัฒนาซอฟต์แวร์ที่ AI มีบทบาทในทุกช่วง เสนอโดย AWS | วงจรใหม่ที่ออกแบบรอบ AI | ส่งของเร็วขึ้นโดยคนยังถือการตัดสินใจ | Inception → Construction → Operations | ใส่ AI ในวงจรเดิมแล้วเรียกว่า AI-DLC |
| Bolt | รอบทำงานสั้นระดับชั่วโมงถึงวัน แทน sprint | sprint ขนาดเล็ก | feedback เร็ว ความเสี่ยงต่อรอบต่ำ | ฟีเจอร์ย่อย 1–2 วัน | รอบสั้นแต่อนุมัติยังช้า |
| Mob Elaboration | พิธีที่ทั้งทีมตรวจคำถามและข้อเสนอของ AI เพื่อทำ requirement | ทั้งทีมช่วยกันขยายโจทย์ | requirement ครบตั้งแต่ต้น | ได้ user story และ unit of work ในห้องเดียว | ปล่อย AI เขียนโดยไม่มีใครตรวจ |
| Mob Construction | ทั้งทีมตรวจสถาปัตยกรรม โมเดลโดเมน โค้ด และ test ที่ AI เสนอ | รีวิวร่วมกันระหว่างสร้าง | ลดการรีวิวซ้ำตอนท้าย | ตกลงการออกแบบก่อน AI เขียนโค้ด | กลายเป็นประชุมยาวทุกวัน |

**คำที่มีอยู่แล้ว:** —

## ทบทวนความจำ
1. AI-DLC มีสามช่วงอะไร → Inception · Construction · Operations
2. bolt คืออะไร → รอบงานสั้นระดับชั่วโมงถึงวัน แทน sprint
3. ห้าเหตุผลที่ AI-DLC สำคัญ → ส่งต่อน้อยลง · รอบสั้นลง · context หายน้อยลง · feedback เร็วขึ้น · ใช้ความเชี่ยวชาญของคนดีขึ้น
4. AI ทำอะไร คนถืออะไร → AI: งานทำซ้ำ เขียนโค้ด ช่วยทดสอบ · คน: architecture การตรวจ การตัดสินใจสำคัญ
5. ข้อได้เปรียบจริงคืออะไร → ระยะห่างระหว่างไอเดีย การตัดสินใจ และของที่ใช้งานได้สั้นลง

## เชื่อมโยง
- [[2026-12-04-sdlc-to-adlc-artifact-chain]] — ส่งงานผ่าน artifact ตั้งแต่เจตนาถึง spec ตรงกับ "context หายน้อยลง"
- [[2026-11-17-traditional-vs-agentic-development]] — เทียบการพัฒนาแบบเดิมกับแบบ agentic 10 มิติ
- [[2026-11-16-levi-strauss-17-agents-sdlc]] — กรณีวาด SDLC ใหม่ก่อนใส่ agent
- [[2026-11-24-spec-driven-development-vs-waterfall]] — spec สั้นวนเร็ว ไม่ใช่ waterfall
- [[2026-12-14-agile-vs-ai-dlc]] — AI-DLC ของ AWS ฉบับละเอียด

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| AI-DLC เป็นแนวทางจาก AWS มีสามช่วง Inception · Construction · Operations | ✅ ยืนยัน | AWS DevOps Blog (ทางการ) https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle |
| Sprint → bolt (ชั่วโมงหรือวัน) · Epic → Unit of Work · Mob Elaboration และ Mob Construction | ✅ ยืนยัน | AWS DevOps Blog (ทางการ) ลิงก์เดียวกัน |
| AWS เปิด workflow AI-DLC เป็น open source | ✅ ยืนยัน | AWS DevOps Blog (ทางการ) https://aws.amazon.com/jp/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/ |

### แหล่งอ้างอิง
- Jason Moccia — What is AI-DLC and why it matters (โพสต์ LinkedIn + ภาพ)
- AWS — AI-Driven Development Life Cycle (AWS DevOps Blog)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:** ดูโครงของต้นฉบับด้านบน

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Don't just add AI to existing workflows. Redesign the lifecycle around what AI can actually do.`
2. `Sprints become bolts. Epics become units of work.`
3. `AI-DLC isn't about replacing your engineering team with agents.`
4. `reducing the distance between an idea, a decision, and a working product`

**อ้างตรง:** "Redesign the lifecycle around what AI can actually do."
**อ้างอิง:** Jason Moccia · What is AI-DLC and why it matters · LinkedIn · ไม่ระบุวันที่
