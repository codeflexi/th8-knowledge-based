---
title: Claude ในฐานะระบบทำงาน — จากถามตอบทีละแชต ไปสู่บริบทที่สะสม งานที่ทำซ้ำได้ และงานที่วิ่งเอง
source: infographic "Claude: The Complete AI Operating System for Creators, Agencies & Modern Businesses" (ไม่ระบุผู้เขียน ไม่มีลายน้ำ ตัวอักษรบางส่วนเพี้ยนแบบภาพที่ AI สร้าง)
source_date: unknown
captured: 2026-11-18
type: infographic
tags: [#claude, #AI-adoption, #productivity, #context-engineering, #automation]
related: [[2026-11-16-claude-code-data-engineer]], [[2026-11-12-ai-agent-context-types]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]], [[2026-12-03-systematic-ai-backend-solo-work]], [[2026-12-03-second-brain-para-code-ai-era]], [[2026-12-08-agents-and-skills-desk-shelf]]
---

# Claude ในฐานะระบบทำงาน — จากถามตอบทีละแชต ไปสู่บริบทที่สะสม งานที่ทำซ้ำได้ และงานที่วิ่งเอง

**Infographic:** [claude-ai-operating-system.html](../assets/claude-ai-operating-system.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [claude-ai-operating-system-replica.html](../assets/claude-ai-operating-system-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** คนส่วนใหญ่ใช้ Claude ถามตอบทีละแชตแล้วเริ่มจากศูนย์ทุกครั้ง ภาพเสนอให้ไต่ขึ้นทีละขั้น คือสอนบริบทไว้ครั้งเดียว (instructions, ME.md, Projects) เก็บวิธีทำงานเป็น Skills ต่อเครื่องมือด้วย Connectors/MCP แล้วตั้งเวลาให้งานวิ่งเอง
**ภาพเปรียบ:** พนักงานใหม่ที่เก่งแต่ความจำสั้น ถ้าทุกเช้าคุณต้องเล่าเรื่องบริษัทใหม่หมด เขาก็ช่วยได้นิดเดียว ถ้ามีคู่มือ onboarding แฟ้มลูกค้าแยกราย account ขั้นตอนงานที่เขียนไว้ และสิทธิ์เข้าระบบที่ต้องใช้ เขาจะทำงานแทนได้จริง
**จำ 3 ข้อ**
1. **บริบทสะสม** — เขียนเรื่องธุรกิจ ลูกค้า สไตล์ ไว้ครั้งเดียว (global instructions, ME.md, Projects) แทนการเล่าใหม่ทุกแชต
2. **วิธีทำงานที่ทำซ้ำได้** — งานที่ทำบ่อยเก็บเป็น Skill: งานเดียวชัด + ตัวอย่าง + กฎ + สิ่งที่ห้ามออกมา
3. **ต่อและตั้งเวลา** — Connectors/MCP ให้ Claude เห็นข้อมูลจริง scheduled tasks ทำงานซ้ำโดยไม่ต้องสั่ง
**คำช่วยจำ:** "สอนครั้งเดียว · เก็บเป็นสูตร · ปล่อยให้วิ่ง"
**ภาพรวมเป็นขั้นตอน:** Chat + output → Projects + workflows → Skills + automations → ระบบทำงานทั้งชุด
**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future
> หลายคนบอกว่าใช้ AI แล้วไม่ได้ช่วยมาก… อดีต เราใช้ AI แบบ Google ถามทีละคำถาม ทุกแชตเริ่มจากศูนย์ ต้องเล่าใหม่ว่าบริษัททำอะไร ลูกค้าเป็นใคร… ปัจจุบัน เครื่องมือเปลี่ยนแล้ว เราสอนบริบทไว้ครั้งเดียวใน Project เก็บวิธีทำงานเป็น Skill และให้มันอ่าน Drive, Slack ได้เอง เหมือนพนักงานใหม่ที่ได้คู่มือและสิทธิ์เข้าระบบครบ… อนาคต งานที่ทำซ้ำทุกสัปดาห์ เช่น สรุปความเคลื่อนไหวคู่แข่ง จะตั้งเวลาให้วิ่งเอง คนที่ได้เปรียบคือคนที่ออกแบบระบบนี้เป็น ไม่ใช่คนที่เขียน prompt เก่งที่สุด… งานไหนของคุณที่ทุกสัปดาห์ต้องเล่าบริบทให้ AI ฟังใหม่
**ทำพรุ่งนี้ได้เลย:** เลือกงานหนึ่งที่ทำทุกสัปดาห์ สร้าง Project ใส่ไฟล์บริบทหนึ่งไฟล์ (เราเป็นใคร ลูกค้าคือใคร มาตรฐานงาน) กับตัวอย่างงานดี 2–3 ชิ้น แล้วลองทำงานนั้นในนั้นแทนแชตเปล่า
**⚠️ ข้อควรระวัง:** ภาพบอกว่า Connectors "ฟรี" ซึ่งยืนยันได้ไม่ครบ และ scheduled tasks กับ RAG ใน Projects ใช้ได้เฉพาะแผนเสียเงิน · ในองค์กร การอัปโหลดข้อมูลลูกค้าเข้าบัญชีส่วนตัว และการให้ AI อ่านอีเมลกับแชต คือจุดรั่วของข้อมูล

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ใช้ Claude อย่างไรให้เป็นระบบทำงาน ไม่ใช่เครื่องตอบคำถาม · **ทำไมตอนนี้:** Claude มีครบทั้ง Projects, Skills, Connectors, Cowork และ scheduled tasks แล้ว ช่องว่างจึงอยู่ที่วิธีใช้ ไม่ใช่ความสามารถของโมเดล
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| คนส่วนใหญ่ใช้ Claude หาคำตอบ คนเก่งใช้สร้างระบบ | ผลต่างมาจากบริบทและขั้นตอนที่เตรียมไว้ ไม่ใช่ prompt เดี่ยว ๆ |
| ไม่มี global instructions Claude ก็เริ่มจากศูนย์ทุกแชต | บริบทคือทรัพย์สินที่ต้องเขียนและดูแล เหมือนคู่มือพนักงาน |
| Projects ฉลาดขึ้นเพราะบริบทสะสม แต่ต้องคัดอย่างหนัก | ใส่มากไม่ได้ดีเสมอ ไฟล์เก่าหรือขัดกันทำให้ตอบผิด (ภาพเองก็นับ "uploading everything" เป็นความผิดพลาด) |
| Skill ที่ดี = งานเดียวชัด + ตัวอย่าง + กฎ + ความล้มเหลว | เป็นวิธีเขียน SOP สำหรับ AI: บอกทั้งสิ่งที่ต้องได้และสิ่งที่ไม่เอา |
| วิธี prompt ที่ดีคือ "Analyze → Plan → Build step-by-step" ไม่ใช่ "Build my app" | ให้ AI คิดและวางแผนก่อนลงมือ แล้วตรวจที่แผน |
| คนที่ชนะด้วย AI ไม่ได้เขียน prompt เก่งกว่า แต่สร้างระบบดีกว่า | ความเห็นของผู้เขียน ฟังขึ้น แต่ไม่มีหลักฐานในภาพ |

## หลักการสำคัญ
1. **บริบทเขียนครั้งเดียว ใช้ซ้ำ** — เพราะการเล่าใหม่ทุกแชตทั้งเสียเวลาและได้ผลไม่สม่ำเสมอ
2. **แยกไฟล์ตามเรื่อง ไม่ใช่ไฟล์ยักษ์ไฟล์เดียว** — voice.md, offer.md, audience.md ทำให้ดูแลและหยิบใช้เฉพาะส่วนได้
3. **คัดก่อนใส่** — ไฟล์ที่ไม่เกี่ยว เก่า หรือขัดกัน ลดคุณภาพคำตอบ
4. **วางแผนก่อนลงมือ** — วิเคราะห์ → วางแผน → ทำทีละขั้น และถามเรื่อง edge case, ความปลอดภัย, จุดที่จะพัง
5. **ส่งหลักฐานจริง** — error, log, screenshot, code แทนการเล่า
6. **ใช้ AI ขยายความคิด ไม่ใช่แทน** — ภาพนับ "replacing thinking" เป็นความผิดพลาด

## เฟรมเวิร์ก
**4 ระดับ (Final framework ในภาพ):**
| ระดับ | ใช้อะไร | หน้าตา |
|---|---|---|
| Beginner | Chat → output | ถามตอบทีละแชต |
| Intermediate | Projects + workflows | บริบทสะสมราย project |
| Advanced | Skills + automations | วิธีทำงานที่เรียกซ้ำได้ งานที่วิ่งตามเวลา |
| Elite | AI operating system | ทุกส่วนต่อกันเป็นระบบ |
**ชิ้นส่วนของระบบ (ตามภาพ):** Cowork (พื้นที่ลงมือทำ) · Projects (บริบทสะสม) · Skills (workflow ที่ใช้ซ้ำ) · Claude Code (สร้างเครื่องมือ dashboard automation) · Connectors (Slack, Gmail, Drive, Notion, Figma) · MCP (มาตรฐานให้ Claude คุยกับระบบ) · Scheduled tasks (ติดตามและทำซ้ำอัตโนมัติ) · Power stack (Chrome extension, prompt manager, text expander, web browser)
**โครง Project ที่ภาพแนะนำ:** /brand · /offers · /content · /research · /systems · /clients + START_HERE.md (ภาพรวมธุรกิจ เป้าหมาย workflow ผลลัพธ์หลัก มาตรฐานคุณภาพ)
**สูตรสร้าง Skill 4 ขั้น:** งานเดียวชัด → ใส่ตัวอย่าง (input + output คุณภาพ) → ใส่กฎ (โทน ห้ามเยิ่นเย้อ ความยาว) → ใส่ความล้มเหลว ("ถ้าออกมาทั่วไปเกินไป ให้เขียนใหม่")

## วิเคราะห์ 5 มุม
- **Business:** ทีมเล็กทำงานได้ปริมาณมากขึ้น ภาพเน้น creator, agency และธุรกิจขนาดเล็ก (support, marketing, sales, operations)
- **Process:** ต้องรู้ก่อนว่างานไหนซ้ำ มีขั้นตอน มีตัวอย่างดี จึงเก็บเป็น Skill หรือตั้งเวลาได้ งานที่ไม่เคยเขียนขั้นตอนจะเก็บเป็น Skill ไม่ได้
- **People:** ทักษะที่สำคัญขึ้นคือเขียนบริบท เขียน SOP และตรวจงาน มากกว่าการเขียน prompt
- **Technology:** ฟีเจอร์เปลี่ยนเร็ว Cowork ถูกรวมเข้ากับ Claude แล้ว ชื่อปุ่มและแผนที่ใช้ได้ต่างกัน
- **Life:** ลดงานซ้ำซาก แต่ต้องตั้งใจไม่ให้ AI คิดแทนเรื่องที่เราควรคิดเอง
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** งานแบบเดิมได้คุณภาพสม่ำเสมอขึ้น และเวลาที่เคยใช้อธิบายบริบทซ้ำหายไป

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Global instructions | คำสั่งถาวรที่ Claude อ่านทุกแชต: เราเป็นใคร ทำธุรกิจอะไร มาตรฐานงาน | ป้ายข้อมูลที่ติดหน้าโต๊ะให้คนช่วยงานอ่านทุกเช้า | คำตอบตรงบริบทตั้งแต่ประโยคแรก | "ตอบภาษาไทย ลูกค้าเราคือ SME ค้าปลีก" | ยาวเกินจนขัดกับคำสั่งใน Project |
| Context file (ME.md) | ไฟล์ markdown สรุปตัวเรา ข้อเสนอ กลุ่มเป้าหมาย สไตล์ ที่แนบหรือวางใน Project | คู่มือ onboarding หนึ่งหน้า | สอนบริบทครั้งเดียว ใช้ได้ทุกงาน | ME.md, voice.md, offer.md | เขียนแล้วไม่อัปเดต ข้อมูลเก่าพาไปผิด · ไม่ใช่ฟีเจอร์ของ Claude แต่เป็นธรรมเนียมการใช้ |
| Project knowledge | ไฟล์และคำสั่งที่ผูกกับ Project หนึ่ง ทุกแชตใน Project เห็นร่วมกัน | แฟ้มลูกค้ารายบัญชีที่ทุกคนในทีมเปิดดูได้ | แยกบริบทตามลูกค้าหรือสายงาน ไม่ปนกัน | Project ต่อลูกค้า มี brand docs, SOP, FAQ | ใส่ทุกอย่างโดยไม่คัด · บนแผนเสียเงินจะสลับเป็นโหมดค้นหา (RAG) เมื่อไฟล์เยอะ |
| Scheduled task | งานที่ตั้งให้ Claude ทำตามรอบเวลาโดยไม่ต้องสั่ง | ตั้งเตือนรายสัปดาห์ แต่คนทำคือ AI | งานติดตามและรายงานประจำไม่หลุด | ทุกจันทร์สรุปข่าวคู่แข่งส่งเข้า Slack | ปล่อยวิ่งแล้วไม่มีใครอ่านผล หรือส่งต่อโดยไม่ตรวจ |
**คำที่มีอยู่แล้ว:** [[glossary#MCP (Model Context Protocol)]] — ภาพอธิบายแบบเดียวกัน: ให้ Claude คุยกับ app, database, API, ไฟล์ · [[glossary#Claude Code skill]] — ภาพเพิ่มสูตร 4 ขั้นในการเขียน Skill · [[glossary#Agent memory (historical context)]] — ME.md คือ memory แบบที่เราเขียนเอง

## ต้องใช้ AI ร่วมด้วยไหม
ทั้งหัวข้อคือการใช้ AI จึงถามกลับว่า **งานไหนไม่ควรให้ AI ทำ** (ความเห็น): งานที่ต้องตัดสินใจเรื่องคนหรือเงินโดยไม่มีคนตรวจ · งานที่ใช้ข้อมูลที่สัญญาห้ามส่งออกนอกองค์กร · งานที่ยังไม่มีขั้นตอนหรือตัวอย่างงานดี ซึ่งควรทำเองก่อนจนรู้ว่าดีเป็นอย่างไร

## มุมวิพากษ์
- ภาพเขียนว่า Connectors "IT'S FREE" แหล่งบุคคลที่สามส่วนใหญ่บอกว่า connector ในไดเรกทอรีใช้ได้ทุกแผนรวมฟรี แต่บางแหล่งบอกว่า Gmail, Calendar แบบในตัวต้องใช้แผนเสียเงิน และไม่พบหน้าทางการยืนยันในรอบนี้
- "Golden rule: upload context, more context = better results" ขัดกับคำแนะนำในภาพเองว่า "curate aggressively" และกับรายการผิดพลาด "uploading everything" เมื่อไฟล์เยอะ Project จะสลับไปใช้การค้นหา (RAG) ซึ่งหยิบผิดชิ้นได้ (ดู [[2026-11-17-visualizing-rag-pipeline]])
- เขียนจากมุม creator และ agency ฝั่งองค์กรขาดเรื่องสิทธิ์ ความเป็นส่วนตัว และการกำกับดูแล: ใช้ Connectors อ่านอีเมลและแชต = ให้ AI เห็นข้อมูลที่อาจรั่ว (ดู [[2026-11-17-enterprise-ai-data-leak-points]])
- เลขหัวข้อซ้ำ (06 สองครั้ง) ตัวอักษรเพี้ยนหลายจุด และข้อความบางส่วนอ่านไม่ออก เป็นสัญญาณว่าภาพสร้างด้วย AI รายละเอียดเล็กจึงไม่ควรอ้างต่อโดยไม่ตรวจ
- "AI-native agencies will massively outperform traditional agencies" เป็นคำทำนาย ไม่มีหลักฐาน
- ฟีเจอร์เปลี่ยนเร็ว: หน้า help center ล่าสุดบอกว่า Cowork ถูกรวมเข้ากับ Claude แล้ว ภาพจึงอาจเก่าเร็ว

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้:** งานไหนที่ทีมทำทุกสัปดาห์และต้องเล่าบริบทให้ AI ใหม่ทุกครั้ง · มีตัวอย่างงานดีให้ AI ดูไหม · ข้อมูลอะไรห้ามเข้า AI ส่วนตัว · ใครดูแลไฟล์บริบทให้ทันสมัย
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำ Project ต่อลูกค้าหรือต่อสายงาน พร้อม START_HERE.md | หัวหน้าทีมของงานนั้น | ไฟล์ล้าสมัย · ไม่ทำ = ทุกคนเล่าบริบทเองคนละแบบ | เวลาตั้งต้นงานต่อชิ้น (ต้องวัด baseline ก่อน) |
| เก็บงานที่ทำซ้ำ 3 อันดับแรกเป็น Skill | เจ้าของงานนั้น | Skill เขียนกว้างเกิน ผลไม่สม่ำเสมอ | % งานที่ใช้ได้โดยแก้น้อย |
| กำหนดว่าข้อมูลระดับไหนเข้า AI ได้ และผ่านบัญชีแบบไหน | IT/Security + เจ้าของข้อมูล | ไม่ทำ = พนักงานอัปโหลดข้อมูลลูกค้าเข้าบัญชีส่วนตัว | จำนวนผู้ใช้บนบัญชีองค์กร vs ส่วนตัว |
| ตั้ง scheduled task ให้รายงานประจำ พร้อมคนรับผิดชอบอ่าน | เจ้าของรายงาน | รายงานวิ่งแต่ไม่มีใครอ่าน | % รายงานที่มีการตอบหรือใช้ตัดสินใจ |
**ตัวอย่างในบริบทไทย (สมมติ):** ที่ปรึกษาด้าน data platform ดูแลลูกค้า 4 ราย สร้าง Project ต่อลูกค้า ใส่ START_HERE.md (เป้าหมายโครงการ ผู้มีส่วนได้เสีย มาตรฐานเอกสาร), data dictionary และตัวอย่างรายงานที่ลูกค้าชอบ เก็บ Skill "เขียนสรุปผู้บริหารจากบันทึกประชุม" ไว้ใช้ทุกลูกค้า และตั้งงานทุกเช้าวันจันทร์สรุปสถานะ pipeline ข้อมูลจาก log ข้อมูลส่วนบุคคลของลูกค้าไม่เข้า Project ใช้แต่ metadata และข้อมูลตัวอย่าง

## เล่าต่อ
- **ถาม (เข้าใจ):** Project กับ Skill ต่างกันยังไง → **ตอบ:** Project คือ "รู้อะไร" ของงานหนึ่ง (ไฟล์และบริบทของลูกค้า) Skill คือ "ทำยังไง" ที่ใช้ได้ข้ามงาน (ขั้นตอน ตัวอย่าง กฎ)
- **ถาม (ท้าทาย):** ใส่ไฟล์เยอะ ๆ ไม่ดีกว่าเหรอ → **ตอบ:** ไม่เสมอ ไฟล์เก่าหรือขัดกันทำให้ตอบผิด และเมื่อไฟล์เยอะระบบจะค้นหาแทนการอ่านทั้งหมด ซึ่งหยิบผิดได้ คัดให้เหลือแต่ที่ใช้จริง
- **ถาม (เริ่มยังไง):** ไม่มีเวลาทำทั้งระบบ เริ่มตรงไหน → **ตอบ:** งานเดียวที่ทำทุกสัปดาห์ หนึ่ง Project หนึ่งไฟล์บริบท ตัวอย่างงานดีสองชิ้น ใช้สองสัปดาห์แล้วค่อยเก็บเป็น Skill

## ทบทวนความจำ
1. 4 ระดับการใช้ Claude ตามภาพคืออะไร → Chat + output · Projects + workflows · Skills + automations · ระบบทำงานทั้งชุด
2. สูตรเขียน Skill 4 ขั้น → งานเดียวชัด · ตัวอย่าง · กฎ · ความล้มเหลว
3. Project กับ Skill ต่างกันอย่างไร → Project = รู้อะไร (บริบทของงานหนึ่ง) · Skill = ทำยังไง (ใช้ข้ามงาน)
4. ข้อใดในภาพที่ขัดกันเอง → "more context = better" vs "curate aggressively" และ "uploading everything" เป็นความผิดพลาด
5. ฟีเจอร์ไหนต้องใช้แผนเสียเงิน (ตาม help center) → scheduled tasks และ RAG ใน Projects

## เชื่อมโยง
- [[2026-11-16-claude-code-data-engineer]] — ตัวอย่างใช้ Claude Code, skill และงานตั้งเวลาในงาน data engineering จริง
- [[2026-11-12-ai-agent-context-types]] — ME.md, Projects, Skills คือบริบทคนละชนิด (ตัวตน ความรู้ วิธีทำ)
- [[2026-11-17-visualizing-rag-pipeline]] — Project ที่ไฟล์เยอะสลับเป็น RAG จึงมีจุดพังแบบเดียวกัน
- [[2026-11-17-enterprise-ai-data-leak-points]] — Connectors และการอัปโหลดไฟล์คือจุดรั่วที่ภาพไม่พูดถึง
- [[2026-11-17-enterprise-context-fabric]] — ระดับองค์กรของความคิดเดียวกัน: บริบทที่ดูแลเป็นระบบ
- [[2026-11-16-ai-agent-reference-architecture]] — ฝั่งองค์กรต้องมี policy และสิทธิ์รอบ agent ที่ภาพนี้ข้ามไป
- [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]] — skills ในการใช้งานจริง
- [[2026-12-03-systematic-ai-backend-solo-work]] — ภาพรวม "AI เป็นระบบทำงาน" ส่วนโน้ตนี้คือตัวอย่างที่คนหนึ่งสร้างใช้จริง
- [[2026-12-03-second-brain-para-code-ai-era]] — บริบทที่สะสม คือ Second Brain ที่ AI อ่านได้
- [[2026-12-08-agents-and-skills-desk-shelf]] — ระดับ Skills + automation ในโน้ตนั้นคือขั้นแรกของคลิปนี้

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวตั้ง พื้นขาว กรอบฟ้า เลขหัวข้อในกล่องส้ม ไม่มีชื่อผู้เขียน ตัวอักษรเพี้ยนหลายจุด (อนุมาน: ภาพสร้างด้วย AI)
**หัวเรื่อง:** Claude · THE COMPLETE AI OPERATING SYSTEM · FOR CREATORS, AGENCIES & MODERN BUSINESSES · กล่องมุมขวา: คนส่วนใหญ่ใช้ Claude หาคำตอบ คนเก่งใช้สร้างระบบ (เรียบเรียง)
**01 Claude Cowork — Your AI execution workspace**
- Power setup: Use Desktop App · Turn On Extended Thinking · Add Global Instructions · Create Med and memory file [อ่านไม่ออก: น่าจะเป็น ME.md] · Upload examples/reference files · Use role-based prompting · Build repeatable workflows
- Add this to global instructions — teach Claude: your business · audience · offers · brand voice · standards · workflows · decision frameworks · คำเตือน: ถ้าไม่มี Claude เริ่มจากศูนย์ทุกแชต (เรียบเรียง)
- Create ME.md — include: positioning · offer · audience psychology · writing style · content frameworks · CTA style · workflow · best performing content · "This becomes your AI memory layer"
- Pro move: แทนไฟล์ยักษ์ไฟล์เดียว ให้สร้าง voice.md · [อ่านไม่ออก] · audience.md · offer.md · sales.md · content-system.md
- Best use cases: strategy · content · research · ideation · planning · audits · decision-making
- Biggest mistakes: vague prompts · random chats · texting Claude like Google · expecting one-shot perfection
**02 Claude Projects — Persistent AI context systems** · Projects คือที่ที่ Claude ฉลาดขึ้นแบบทวีคูณ เพราะบริบทสะสม (เรียบเรียง)
| Project | Upload | Claude becomes |
|---|---|---|
| Content engine | podcasts, hooks, audience pain points, newsletters, swipe files | strategist, writer, editor, analyst |
| Client delivery | brand docs, SOPs, FAQs, references, revisions | operations assistant, strategist, project brain |
| AI agency OS | workflows, automations, prompts, APIs, systems | automation architect, workflow optimizer, AI operator |
- Elite project structure: /brand (voice, positioning, messaging) · /offers (pricing, deliverables, sales docs) · /content (posts, scripts, hooks, newsletters) · /research (competitors, trends, insights) · /systems (SOPs, automations, workflows) · /clients (assets, feedback, revisions)
- Golden rule: upload context → more context = better results · "Uploading a 300 + :00m [อ่านไม่ออก] is good input quality" · Curate aggressively
- Add START_HERE.md: business overview · goals · workflow · key outcomes · quality standards
**03 Claude Skills — Reusable AI workflows**
- Content: hook generator · carousel writer · SEO optimizer · CTA generator · Agency: proposal builder · audit generator · onboarding assistant · strategy creator · Research: trend analysis · competitor insights · audience insights · offer gap analysis · Operations: SOP generator · workflow planner · meeting summarizer
- How to build powerful skills: 1 One clear job (เช่น บทบาท marketing เป้าหมาย "เปลี่ยน long-form เป็น short-form scripts") → 2 Add examples (outputs, transformations; ดีสุดคือ input + quality) → 3 Add rules (tone friendly, no fluff, hook + value, 100 words, advice only) → 4 Add failures ("ถ้าออกมาทั่วไปเกินไป ให้เขียนใหม่อัตโนมัติ")
- แถบไอคอน: Research · Hooks · Scripts · Carousels · Reels · CTA · CTA · Newsletter · Repurposing
**04 Claude Code — Automations, tools & AI infrastructure**
- Use Claude Code for: dashboards · CRMs · lead trackers · AI assistants · Automations: Notion workflows · AirTable views · email systems · API connections · database workflows
- Best prompting method: ✗ "Build my app" · ✓ "Analyze → Plan → Build step-by-step" · Always ask for: edge cases · scalability · security risks · failure points · Paste: error · logs · screenshots · code
**06 Claude Connectors (IT'S FREE)** [เลขหัวข้อซ้ำกับ 06 Scheduled tasks]
- Slack, Gmail, Drive, Notion, Figma · Claude อ่านข้อความและบทสนทนาของคุณ (เรียบเรียง) · → Zero copy-paste · → Zero context-switching · Pro move: [อ่านไม่ออก บางส่วน: "Use Claude for blogging faster than building"]
**05 MCP — The biggest AI advantage most people don't understand** · MCP = Model Context Protocol ให้ Claude คุยกับ apps · databases · APIs · local files · external systems · กล่อง: Content (RAG/URL) · Operations (file access) · Development (code executors) · "That changes everything"
**06 Claude Scheduled tasks — Your AI follow-up & monitoring system** · คนส่วนใหญ่ยังจำทุกอย่างเอง (เรียบเรียง)
- Use scheduled tasks for: Content (social media ideas, email reminders, newsletter schedule) · Business (client follow-ups, team check-ins, competitor tracking, project updates) · Learning (new skills, research, read articles digest)
- High-leverage use cases: monthly content calendar · email follow-ups · meeting notes · tracking competitors · product development
**07 Claude for small businesses — The all-in-one AI biz co-pilot** · AI ไม่ได้มีไว้แค่ creator ธุรกิจเล็กทำงานอัตโนมัติได้มาก (เรียบเรียง)
- Customer support: FAQs, ticket responses, help docs · Marketing: content ideas, social posts, campaigns · Operations: scheduling, internal docs · Sales: lead outreach, deal updates · Big advantage: ธุรกิจเล็กเข้าถึงความสามารถ AI ระดับองค์กรได้ (เรียบเรียง)
**08 Claude power stack — Best extensions & tools** · Claude Chrome extensions (summarize pages, automate, work across platforms) · Claude connectors (Google Drive, Notion, Slack, GitHub, Gmail, markdown) · Prompt managers (save & organize, reuse, shortcuts, team workflows, best practices) · Text expanders (abbreviate text, templates, snippets, custom templates, markdown) · Web browsers (web dev, competitor research, summarizing, market analysis, user research)
**09 The elite creator stack** · Input layer (ideas, goals, audience insights, content plans, research notes) · MCP layer [อ่านไม่ออก บางส่วน] · Output layer · Community (engage, grow, convert) · Build → Automate → Scale
**10 The elite agency stack** · Sales (outreach, proposals, closing) · Delivery (execution, tracking, reporting) · Operations (SOPs, automation, team workflows) · "AI-native agencies will massively outperform traditional agencies"
**Biggest AI mistakes:** check-only prompting · weak context · no workflows · uploading everything · using AI carelessly · replacing thinking instead of amplifying
**Final framework:** Beginner = chat + output · Intermediate = projects + workflows · Advanced = skills + automations · Elite = AI operating system
**Final truth:** คนที่ชนะด้วย AI ไม่ได้เขียน prompt เก่งกว่า แต่สร้างระบบดีกว่า (เรียบเรียง)
**โครงสร้างภาพ:** กริด 3–4 คอลัมน์ของกล่องหัวข้อ 01–10 เรียงจากซ้ายบนลงขวาล่าง แต่ละกล่องเป็นรายการ bullet · ไม่มีลูกศรเชื่อมระหว่างกล่อง ความสัมพันธ์อยู่ที่ "Final framework" มุมล่างที่เรียงฟีเจอร์เป็น 4 ระดับ · ข้อความหลักอยู่มุมขวาบน (answers vs systems) และมุมขวาล่าง (final truth)
**สิ่งที่ภาพเพิ่มจากข้อความ:** รายการแบบ checklist จำนวนมาก แต่ภาพไม่ได้แสดงว่าชิ้นส่วนต่อกันอย่างไร โน้ตนี้จึงจัดเป็นบันได 4 ระดับ

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Claude มี scheduled tasks ใน Cowork | ✅ มีจริง ใช้ได้ทุกแผนเสียเงิน (Pro, Max, Team, Enterprise) วิ่งฝั่ง Anthropic แม้คอมปิด · หน้าใหม่ระบุว่า Cowork ถูกรวมเข้ากับ Claude แล้ว | ทางการ: https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork |
| Projects "ฉลาดขึ้นเมื่อบริบทสะสม" / ใส่บริบทมาก = ดี | ⚠️ บางส่วน: เมื่อไฟล์ใกล้เต็ม context window Projects สลับเป็นโหมด RAG อัตโนมัติ ขยายความจุได้ถึง 10 เท่า บนแผนเสียเงิน แปลว่าไม่ได้อ่านทั้งหมดทุกครั้ง | ทางการ: https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects |
| Connectors "IT'S FREE" (Slack, Gmail, Drive, Notion, Figma) | ⚠️ ยังไม่ยืนยัน: แหล่งบุคคลที่สามส่วนใหญ่บอกว่า connector ในไดเรกทอรีใช้ได้ทุกแผนรวมฟรี บางแหล่งบอกว่า Google แบบในตัวต้องใช้แผนเสียเงิน ไม่พบหน้าทางการในรอบนี้ | บุคคลที่สาม: https://zapier.com/blog/claude-connectors/ · https://www.digitalcitizen.life/what-are-claude-connectors-and-how-they-connect-claude-to-your-work-tools/ |
| MCP = Model Context Protocol ให้ Claude ต่อ app, database, API, ไฟล์ | ✅ ตรงกับคำในคลัง | [[glossary#MCP (Model Context Protocol)]] |
| ME.md เป็น "AI memory layer" | ⚠️ เป็นธรรมเนียมของผู้ใช้ ไม่ใช่ฟีเจอร์: Claude อ่านเมื่อแนบหรือใส่ใน Project เท่านั้น (อนุมาน) | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับ (ไม่ระบุผู้เขียน)
- Anthropic Help Center: Schedule recurring tasks in Claude Cowork; RAG for Projects (ตามลิงก์ในตาราง)
