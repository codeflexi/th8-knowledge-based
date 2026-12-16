---
title: จาก SDLC สู่ ADLC — งานส่งต่อกันด้วยไฟล์ ไม่ใช่ด้วยการประชุม
source: From SDLC to ADLC — AI Coach John (ProITBridge) — โพสต์ LinkedIn (ภาพ + ข้อความ)
source_date: unknown
captured: 2026-12-04
type: infographic
tags: [#agentic-SDLC, #AI-agent, #software-engineering, #governance]
related: [[2026-11-16-levi-strauss-17-agents-sdlc]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-23-ai-quality-engineering-lifecycle]], [[2026-12-08-ai-dlc-why-it-matters]]
---

# จาก SDLC สู่ ADLC — งานส่งต่อกันด้วยไฟล์ ไม่ใช่ด้วยการประชุม

**Infographic:** [2026-12-04-sdlc-to-adlc-infographic.html](../assets/2026-12-04-sdlc-to-adlc-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-sdlc-to-adlc-infographic.html)

**Infographic:** [2026-12-04-sdlc-to-adlc-replica.html](../assets/2026-12-04-sdlc-to-adlc-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-sdlc-to-adlc-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ถ้า AI agent ช่วยได้ทุกขั้นของการพัฒนาซอฟต์แวร์ ขั้นตอนเดิมต้องเปลี่ยนตรงไหน และใครยังต้องตัดสิน

## เข้าใจใน 2 นาที
ทีมแอปธนาคารเห็นว่าโอนเงินช้าลง เวลาตอบสนองช่วงที่ช้าที่สุด 5% พุ่งขึ้น แบบเดิมต้องเปิดตั๋ว นัดประชุม ส่งให้ BA เขียนความต้องการ ส่งต่อให้สถาปนิก นักพัฒนา และ QA แต่ละช่วงรอกันเป็นสัปดาห์ แบบใหม่ สัญญาณจาก production เขียนไฟล์ "ต้องการอะไร" ขึ้นมาเอง แล้ว agent ไล่ทำทีละขั้น โดยแต่ละขั้นทิ้งไฟล์ไว้ให้ขั้นถัดไปอ่าน (ตัวอย่างสมมติ)

แก่นของภาพคือ **SDLC ส่งงานผ่านคน ADLC ส่งงานผ่านไฟล์ (artifact) ที่ commit ต่อกันเป็นสาย และสายนั้นกลายเป็นหลักฐานตรวจสอบเอง** เหมือนสายพานโรงงานที่ทุกสถานีแปะใบงานไว้กับชิ้นงาน ใครมาตรวจทีหลังก็เห็นว่าใครทำอะไร ตามสเปกไหน ผ่านการตรวจอะไรมา คนไม่ได้หายไป แต่ย้ายไปเขียนเจตนา ตั้งกติกา และอนุมัติโค้ดที่สำคัญ

### 3 เรื่องที่ต้องจำ
1. **ทุกขั้นต้องทิ้งไฟล์ไว้** — intent.md (จะสร้างอะไร) → spec.md (ออกแบบ) → plan.md (แผนลงมือ) → code + tests → review record (อนุมัติและ deploy) → production signal (เหตุการณ์และตัวชี้วัด) · *ในฉากของเรา:* ผู้ตรวจสอบภายในย้อนดูได้ทันทีว่าการแก้ระบบโอนเงินครั้งนี้เริ่มจากสัญญาณอะไร และใครอนุมัติ
2. **กติกาเป็นโค้ดที่รันได้ ไม่ใช่นิสัยของทีม** — ความรู้ขององค์กรเก็บใน CLAUDE.md (ไฟล์บอกบริบทให้ agent) นโยบายเก็บเป็น skills และ guardrail รันเป็น hooks (คำสั่งที่รันอัตโนมัติเมื่อ agent ทำบางอย่าง) · *ในฉากของเรา:* hook บล็อกการแก้ไฟล์ที่เกี่ยวกับยอดเงินถ้าไม่มีเทสต์ผ่าน
3. **ทดสอบต่อเนื่อง และวงปิดจาก production** — continuous evals (ชุดตรวจที่รันทุกรอบ) แทน QA ที่รอปลายทาง และ production alert เขียน intent.md ใหม่ส่งกลับเข้าสาย · *ในฉากของเรา:* ถ้าโอนเงินช้าอีก ระบบเปิดรอบใหม่เอง แต่คนยังตัดสินก่อน merge โค้ดสำคัญ

**คำช่วยจำ:** ทุกขั้นทิ้งไฟล์ · กติกาเป็นโค้ด · วงปิดจาก production

### ระวัง
- ADLC เป็นกรอบที่โพสต์บน LinkedIn หลายโพสต์ใช้ ยังไม่พบเอกสารทางการหรือมาตรฐานที่นิยามชื่อนี้และชื่อไฟล์ intent/spec/plan
- "No human starts it" ใช้ได้กับการเปิดรอบ ไม่ใช่การปล่อยของ งานที่กระทบเงินหรือข้อมูลลูกค้ายังต้องมีคนอนุมัติ

### เล่าต่อใน 1 นาที
> SDLC แบบเดิมส่งงานผ่านคน ช่วงรอยต่อแต่ละช่วงต้องประชุมและรอ ADLC เปลี่ยนให้ทุกขั้นทิ้งไฟล์ไว้ เริ่มจากไฟล์บอกเจตนา ต่อด้วยสเปก แผน โค้ดกับเทสต์ บันทึกการอนุมัติ และสัญญาณจาก production ลองนึกถึงแอปธนาคารที่โอนเงินช้าลง สัญญาณนั้นเปิดรอบใหม่เอง agent ไล่ทำทีละขั้นภายใต้กติกาที่เขียนเป็นโค้ด ชุดทดสอบรันทุกรอบ คนยังอนุมัติโค้ดสำคัญ และไฟล์ทั้งสายกลายเป็นหลักฐานให้ผู้ตรวจสอบ วิศวกรไม่ได้หายไป แต่ย้ายไปดูแลเจตนา กติกา และการตรวจรับ

### ทำพรุ่งนี้
Tech lead เลือกงานแก้หนึ่งชิ้น เขียน intent.md สั้น ๆ ก่อนเริ่ม แล้วดูว่าทีมยังต้องประชุมส่งต่อกี่ครั้ง

---

## เจาะลึก
### โครงของต้นฉบับ
บน: SDLC (วงล้อ 6 ขั้น มีคนส่งต่อ นาฬิกาทรายกลาง) คู่กับ ADLC (วงเส้นประ 6 ขั้น หุ่นยนต์กลาง "artifact in → agent works → artifact out") → กลาง: The Artifact Chain หกการ์ดวน → ล่าง: หกการ์ด Plan · Design · Build · Test · Deploy · Maintain ว่าแต่ละขั้นเปลี่ยนอย่างไร · ป้ายเต็มดูถ้อยคำจากต้นฉบับ

| ขั้น | SDLC | ADLC ตามภาพ |
|---|---|---|
| Plan | คณะกรรมการ | ผู้เริ่มเขียน intent.md เอง |
| Design | ความต้องการแยกจากการออกแบบ | รวมในเซสชันเดียว ตามนโยบายใน skills |
| Build | ความรู้อยู่ในหัวคน | ความรู้อยู่ใน CLAUDE.md, guardrail เป็น hooks |
| Test | QA ปลายทาง | continuous evals ทุกเซสชันตรวจงานตัวเอง |
| Deploy | อนุมัติตามขั้น | agentic review + คนตัดสินโค้ดสำคัญ |
| Maintain | คนเปิดตั๋ว | alert เขียน intent.md ใหม่ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The chain of commits becomes the audit trail | เหมาะกับธนาคารและองค์กรที่ถูกกำกับ เพราะหลักฐานเกิดระหว่างทำ ไม่ต้องย้อนเขียน **(อนุมาน)** |
| Guardrails run as hooks, not habits | กติกาที่บังคับด้วยระบบเชื่อได้กว่ากติกาในคู่มือ |
| No committees | ลดการประชุมส่งต่อ ไม่ได้แปลว่าไม่ต้องมีคนตัดสินเรื่องสำคัญ **(ความเห็น)** |
| shift focus toward architecture, requirements, validation, governance | บทบาท BA และสถาปนิกสำคัญขึ้น เพราะ intent และ spec คือสิ่งที่ agent อ่าน |

### มุมวิพากษ์
- ภาพเปรียบ SDLC ที่แย่ที่สุด (waterfall มีคณะกรรมการ) ทีม agile หลายทีมไม่ได้ช้าแบบนั้น
- ไม่มีตัวเลขว่าเร็วขึ้นหรือผิดน้อยลงเท่าไร ต้องวัดในทีมเอง
- การให้ alert เปิดรอบเองอาจสร้างงานล้น ต้องมีเกณฑ์คัดว่าสัญญาณไหนควรเปิดรอบ **(ความเห็น)**
- ชื่อไฟล์และเครื่องมือ (CLAUDE.md, hooks, skills) ผูกกับ Claude Code ทีมที่ใช้เครื่องมืออื่นต้องแปลงหลักการเอง

### นำไปใช้
- Tech lead · กำหนดว่างานแบบไหนต้องมี intent/spec ก่อนให้ agent ทำ · วัด lead time จากตั๋วถึง deploy (baseline = 3 เดือนล่าสุด)
- Platform / security · เขียน guardrail เป็น hook และกำหนดโค้ดที่ต้องมีคนอนุมัติ · วัดจำนวนครั้งที่ hook บล็อก (ต้องวัดก่อน)
- Audit / risk · ตรวจว่าทุกการเปลี่ยนแปลงย้อนถึง intent ได้ · วัดสัดส่วน change ที่มีสายครบ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"ADLC เป็นมาตรฐานไหม"** — ยังไม่ใช่ เป็นกรอบที่คนในวงการใช้เล่า ส่วนหลักการเบื้องหลัง (spec ก่อนโค้ด, guardrail เป็นโค้ด, eval ต่อเนื่อง) มีใช้จริง
- **"แล้ว BA ยังมีงานไหม"** — มีมากขึ้น เพราะ intent.md และ spec.md คือสิ่งที่กำหนดว่า agent จะสร้างอะไร
- **"เริ่มยังไงโดยไม่ต้องเปลี่ยนทั้งทีม"** — เริ่มจากให้ทุกงานมี intent.md สั้น ๆ และเทสต์ที่รันอัตโนมัติ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| ADLC (Agentic Development Lifecycle) | วงจรพัฒนาซอฟต์แวร์ที่ agent ทำงานทุกขั้น ส่งต่อกันด้วย artifact | สายพานที่ทุกสถานีแปะใบงาน | ลดเวลารอส่งต่อ ได้หลักฐานในตัว | intent → spec → plan → code → review → signal | คิดว่าไม่ต้องมีคนอนุมัติ |
| Artifact chain | ลำดับไฟล์ที่แต่ละขั้นสร้างและ commit ให้ขั้นถัดไปอ่าน | ใบงานต่อกันเป็นสาย | ย้อนตรวจได้ทุกการเปลี่ยนแปลง | intent.md → spec.md → plan.md | ไฟล์มีแต่ไม่มีใครอ่าน |
| intent.md | ไฟล์ที่ผู้เริ่มงานเขียนด้วยคำของตัวเองว่าต้องการอะไร | ใบสั่งงานที่คนและ agent อ่านได้ | จุดเริ่มของการตรวจสอบย้อนกลับ | "ลดเวลาโอนเงินช่วงช้าสุด" | เขียนกว้างจน agent ตีความเอง |
| Executable guardrail (hook) | กติกาที่รันอัตโนมัติเมื่อ agent ทำบางอย่าง | ประตูที่ล็อกเอง | บังคับนโยบายได้จริง | บล็อกการแก้โค้ดยอดเงินถ้าเทสต์ไม่ผ่าน | ตั้งกติกามากจนทำงานไม่ได้ |
| Continuous evals | ชุดตรวจคุณภาพที่รันทุกรอบการทำงาน | ตรวจรับทุกชิ้น ไม่รอปลายสาย | เจอปัญหาเร็ว ไม่สะสม | ทุกเซสชันรันเทสต์ก่อนส่ง | ชุดตรวจไม่ครอบเรื่องสำคัญ |
| Production signal loop | ให้เหตุการณ์จาก production เปิดรอบงานใหม่ | สัญญาณเตือนเขียนใบสั่งงานเอง | แก้ปัญหาเร็วขึ้น | p95 สูง → intent.md ใหม่ | สัญญาณรบกวนเปิดงานล้น |
**คำที่มีอยู่แล้ว:** [[glossary#Agentic SDLC]] — ชื่อเรียกอีกแบบของแนวคิดเดียวกัน · [[glossary#Spec-driven development]] — spec.md ในสายนี้ · [[glossary#Claude Code skill]] — ที่เก็บนโยบายขั้นออกแบบ · [[glossary#Audit log]] — สาย commit ทำหน้าที่นี้

## ทบทวนความจำ
1. SDLC กับ ADLC ต่างกันที่การส่งต่ออย่างไร → SDLC ส่งผ่านคนและการประชุม ADLC ส่งผ่าน artifact ที่ commit ต่อกัน
2. artifact chain มีอะไรบ้าง → intent · spec · plan · code + tests · review record · production signal
3. กติกาใน ADLC อยู่ที่ไหน → CLAUDE.md, skills และ hooks ที่รันได้ ไม่ใช่นิสัยของทีม
4. วงปิดของ ADLC ทำงานอย่างไร → production alert เขียน intent.md ใหม่ส่งกลับเข้าสาย
5. กับดัก: ADLC ไม่ต้องมีคนเลยใช่ไหม → ไม่ใช่ คนยังเขียนเจตนา ตั้งกติกา และอนุมัติโค้ดสำคัญ

## เชื่อมโยง
- [[2026-11-16-levi-strauss-17-agents-sdlc]] — กรณีจริงที่คนอนุมัติแค่ spec กับ merge ตรงกับขั้น Design และ Deploy ของภาพนี้
- [[2026-11-17-traditional-vs-agentic-development]] — เทียบสองแบบเป็นสิบมิติ ภาพนี้เพิ่มสาย artifact เป็นแกน
- [[2026-11-23-ai-quality-engineering-lifecycle]] — ขยายขั้น Test เป็นวงจรคุณภาพเต็ม
- [[2026-12-08-ai-dlc-why-it-matters]] — ส่งงานผ่าน artifact ตั้งแต่เจตนาถึง spec ตรงกับ "context หายน้อยลง"

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัว "From SDLC to ADLC" ดำ-น้ำเงิน · สองกรอบบนซ้าย/ขวา กรอบน้ำเงินเส้นทึบ (SDLC มีไอคอนคน) และเส้นประ (ADLC มีหุ่นยนต์กลาง) · กรอบกลาง Artifact Chain หกการ์ดวนเป็นเกือกม้ามีเส้นประย้อนกลับ · หกการ์ดเลข 01–06 ด้านล่าง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| คำว่า ADLC และไฟล์ intent.md/spec.md/plan.md เป็นนิยามทางการ | ⚠️ ไม่พบแหล่งทางการ พบแต่โพสต์ LinkedIn ที่คล้ายกันหลายโพสต์ | ผลค้นเว็บ (โพสต์ LinkedIn) |
| CLAUDE.md, hooks, skills เป็นกลไกจริงใน Claude Code | ✅ ยืนยัน (มีในคลังแล้ว) | [[glossary#Claude Code skill]] |
| "Human judgment reserved for critical code" ได้ผลเท่าไร | ⚠️ ไม่มีตัวเลขในภาพ | — |

### แหล่งอ้างอิง
- AI Coach John (ProITBridge), "From SDLC to ADLC" — ภาพและโพสต์ LinkedIn ที่ผู้ใช้ส่งมา (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: From SDLC to ADLC · How agents rebuild the software lifecycle
- SDLC Software Development Lifecycle: Linear. Human hand-offs. Slow by design. · Requirements & planning → Architecture & design → Implementation → QA & testing → Release & rollout → Monitor & fix issues · centre: Humans move work between stages
- ADLC Agentic Development Lifecycle: Continuous. Artifact-driven. Built for agents. · Capture intent → Requirements + design with agent → Agent builds with context & skills → Continuous evals → Agentic review & executable gates → Production signals create new intent · centre: Artifact in → agent works → artifact out
- The Artifact Chain (The Audit Trail) · The chain of commits becomes the audit trail. · intent.md what to build → spec.md design & approach → plan.md implementation plan → code + tests the diff → review record approval & deploy → production signal incident / metrics (p95 ↑) ⇢ back to intent.md
- 01 Plan: No committees. The originator writes intent.md in their own words: human-readable, machine-actionable from commit one.
- 02 Design: Requirements and design collapse into one session, guided by policy encoded as skills.
- 03 Build: Institutional knowledge becomes CLAUDE.md. Guardrails run as hooks, not habits.
- 04 Test: Continuous evals replace stage-gate QA, every session verifies its own work first.
- 05 Deploy: Agentic review with executable governance. Human judgment reserved for critical code.
- 06 Maintain: A production alert writes a new intent.md and flows back through the pipeline. No human starts it.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `what happens when AI agents can participate in every stage?` — แปล: ถ้า agent ร่วมได้ทุกขั้นจะเป็นอย่างไร
2. `each stage produces a traceable artifact` — แปล: ทุกขั้นสร้างไฟล์ที่ตรวจย้อนได้
3. `The goal is not to eliminate engineers` — แปล: เป้าหมายไม่ใช่กำจัดวิศวกร
4. `intent, implementation, evaluation, and production feedback form one continuous loop` — แปล: เจตนา การสร้าง การประเมิน และผลจาก production เป็นวงเดียว

**อ้างตรง:** "ADLC organizes how humans and AI agents collaborate to build software."
**อ้างอิง:** AI Coach John · From SDLC to ADLC · โพสต์ LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
