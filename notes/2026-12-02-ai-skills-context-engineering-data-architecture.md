---
title: ทักษะ · บริบท · ข้อมูล — สามชั้นที่ทำให้ AI ทำงานได้จริง (ตัวอย่างผู้ช่วยเลื่อนนัดโรงพยาบาล)
source: ภาพ "9 AI Skills You Should Not Ignore" (Chief AI Leader) · "Context engineering, on one page" (AI Coach John / ProITbridge) · "Top 7 Data Architecture Patterns For Modern Companies" (Sumit Gupta) พร้อมโพสต์ LinkedIn สามโพสต์
source_date: unknown (ราวปลายปี 2026)
captured: 2026-12-02
type: infographic
tags: [#AI-skills, #context-engineering, #AI-agent, #data-architecture, #lakehouse, #streaming]
related: [[2026-11-24-ai-first-culture-skills-structure]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-11-17-enterprise-context-fabric]], [[2026-12-02-end-to-end-data-mesh-architecture]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-04-context-engineering-one-page]]
---

# ทักษะ · บริบท · ข้อมูล — สามชั้นที่ทำให้ AI ทำงานได้จริง

**Infographic:** [ai-skills-context-data-infographic.html](../assets/ai-skills-context-data-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ai-skills-context-data-infographic.html)

**Replica:** [ai-skills-context-data-replica.html](../assets/ai-skills-context-data-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/ai-skills-context-data-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** เครื่องมือ AI เปลี่ยนทุกเดือน ทีมควรเรียนอะไรก่อน และทำไม agent ที่ prompt ดีแล้วยังตอบพลาด ถ้าปัญหาอยู่ที่ข้อมูลข้างใต้ด้วย

## เข้าใจใน 2 นาที
ลองนึกถึงโรงพยาบาลเอกชนแห่งหนึ่งที่อยากให้ AI ช่วยคนไข้เลื่อนนัดผ่าน LINE คนไข้พิมพ์ว่า "ขอเลื่อนนัดทันตกรรมเป็นวันศุกร์" ทีมไอทีเขียน prompt ดีมาก แต่ agent ยังจองช่วงบ่ายทั้งที่คนไข้ชอบช่วงเช้า และไม่รู้ว่าต้องแจ้งก่อน 24 ชั่วโมง เพราะข้อมูลนัดอยู่ในระบบหนึ่ง นโยบายอยู่ในไฟล์ PDF และประวัติคนไข้อยู่อีกระบบ (ตัวอย่างสมมติ)

แก่นของเรื่องคือ AI ที่ทำงานได้จริงต้องดีพร้อมกันสามชั้น ชั้นบนคือ **ทักษะของคน** ว่าสั่งงานและตรวจงานเป็นไหม ชั้นกลางคือ **บริบท** (context = ทุกอย่างที่โมเดลอ่านก่อนตอบ) ว่าใส่ข้อมูลถูกช่อง ถูกขนาดไหม ชั้นล่างคือ **สถาปัตยกรรมข้อมูล** ว่าข้อมูลถูกเก็บแบบที่งานนั้นหยิบใช้ได้ไหม ภาพเปรียบคือพนักงานรับนัดคนใหม่: ต้องรู้วิธีทำงาน (ทักษะ) · ต้องได้แฟ้มที่ถูกต้องวางบนโต๊ะ ไม่ใช่ทั้งตู้ (บริบท) · และตู้เอกสารต้องจัดให้หยิบได้ (ข้อมูล)

### 3 เรื่องที่ต้องจำ
1. **เรียนฐานก่อนเครื่องมือ** — ภาพแรกเรียงเก้าทักษะเป็นสามขั้น: ฐาน (เขียนคำสั่งให้ชัด · ตรวจข้อมูลก่อนเชื่อ · คนตรวจและตัดสินสุดท้าย) → ระบบ (automation · agent · RAG) → เติบโตและความไว้ใจ (เล่าข้อมูล · เนื้อหาที่ AI search หาเจอ · จริยธรรมและความเป็นส่วนตัว) · *ในฉากของเรา:* ก่อนสร้าง agent ทีมต้องเขียนได้ว่าผู้ช่วยมีบทบาทอะไร ห้ามทำอะไร และใครตรวจกรณีพิเศษ
2. **บริบทมีหกช่อง และต้องจัดสี่ท่า** — หกช่องคือ คำสั่งระบบ · ความจำเรื่องผู้ใช้ · เอกสารที่ค้นมา (RAG) · เครื่องมือและผล · ประวัติสนทนา · คำขอของผู้ใช้ (วางท้ายสุด) ใส่ทุกอย่างไม่ได้ เพราะแพง ช้า และของสำคัญจมหาย จึงต้องใช้สี่ท่า: **Write** จดไว้นอกหน้าต่าง · **Select** หยิบเฉพาะที่เกี่ยว · **Compress** ย่อบทสนทนาเก่าแต่เก็บสิ่งที่ตัดสินแล้ว · **Isolate** แยกงานย่อยให้ sub-agent · *ในฉากของเรา:* จากนโยบาย 12 ส่วน หยิบเฉพาะข้อ "แจ้งก่อน 24 ชั่วโมง" และส่งเฉพาะสามช่องว่างวันศุกร์
3. **ไม่มีสถาปัตยกรรมข้อมูลแบบเดียวที่ดีที่สุด** — เจ็ดแบบตอบงานต่างกัน: warehouse สำหรับรายงาน · lake เก็บข้อมูลดิบทุกชนิด · lakehouse รวมสองอย่างด้วย open table format · mesh ให้แต่ละฝ่ายเป็นเจ้าของข้อมูล · fabric เชื่อมหลายแหล่งด้วย metadata · Lambda แยกทาง batch กับ real-time · Kappa ใช้ stream ทางเดียว · *ในฉากของเรา:* ช่องว่างนัดต้องสดแบบ real-time ส่วนรายงานผู้บริหารเรื่องอัตราเลื่อนนัดใช้ warehouse ได้

**คำช่วยจำ:** ฐานก่อนเครื่องมือ · ข้อมูลพอดีช่อง · เลือกสถาปัตยกรรมตามงาน

### ระวัง
- ภาพแรกเป็นโฆษณาหลักสูตรรับรอง ลำดับเก้าทักษะเป็นความเห็นของผู้ทำ ไม่ใช่ผลวิจัย
- ตัวเลข token ในภาพสอง (6.2K จาก 128K) ผู้ทำระบุเองว่าเป็นตัวอย่าง อย่าใช้เป็นงบจริง

### เล่าต่อใน 1 นาที
> โรงพยาบาลอยากให้ AI ช่วยคนไข้เลื่อนนัด prompt เขียนดีแล้วแต่ยังจองผิด ปัญหาอยู่สามชั้น ชั้นแรกคือคน ทีมต้องรู้จักสั่งงาน ตรวจข้อมูล และกำหนดว่าคนตัดสินตรงไหน ก่อนจะไปสร้าง agent ชั้นที่สองคือสิ่งที่โมเดลเห็น ต้องวางกฎ ความชอบของคนไข้ นโยบายข้อที่เกี่ยว และช่องว่างวันศุกร์ให้พอดี ไม่ใช่โยนทั้งระบบเข้าไป ชั้นที่สามคือข้อมูลข้างใต้ ช่องว่างนัดต้องสด ส่วนรายงานรายเดือนรอได้ เลือกแบบเก็บข้อมูลตามงาน ลองถามทีมคุณว่า AI ตัวล่าสุดที่พลาด พลาดที่ชั้นไหน

### ทำพรุ่งนี้
เลือก agent หรือ chatbot หนึ่งตัว แล้วเขียนหกบรรทัดตามหกช่องบริบทว่าแต่ละช่องดึงมาจากระบบไหน ช่องไหนตอบไม่ได้ คือจุดที่ต้องแก้ก่อนแก้ prompt

## เจาะลึก

### โครงของต้นฉบับ
**ภาพ 1 — ภูเขาเก้าทักษะ:** Foundation (01 Prompt → 02 Research & Qualification → 03 Human-AI Judgment) → Systems (04 Workflow Automation → 05 Agents → 06 RAG) → Growth + Trust (07 Data Storytelling → 08 Content & AEO → 09 Ethics, Privacy & Risk) · ทางเดินเส้นประจากเชิงเขาถึงธงบนยอด

**ภาพ 2 — หน้าต่างบริบท:**
| ช่อง | ในตัวอย่างหมอฟัน | token (ตัวอย่าง) |
|---|---|---|
| 1 System prompt | role: scheduler · rule: ask first | 1.1K |
| 2 Memory | prefers mornings | 0.2K |
| 3 Retrieved docs | policy §2: 24h notice (1 จาก 12 chunk) | 1.4K |
| 4 Tools + results | calendar.find_slots → Fri 9:30 / 11:00 / 14:00 | 2.1K |
| 5 History | 18 turns → 1 summary | 1.3K |
| 6 User question | move it to Friday | 0.1K |
รวม 6.2K / 128K → LLM → Booked Fri 9:30 · ท่า Compress ในภาพ: 9.6K → 1.3K

**ภาพ 3 — เจ็ดภูเขาข้อมูล:**
| แบบ | เหมาะกับ | จุดเด่นตามภาพ |
|---|---|---|
| Warehouse · Lake · Lakehouse | รายงาน · ข้อมูลดิบ/ML · รวมสองอย่าง | schema+SQL · เก็บรูปแบบเดิม · Delta/Iceberg |
| Mesh · Fabric | องค์กรหลายทีม · ข้อมูลกระจายหลายที่ | data as a product · metadata + automation |
| Lambda · Kappa | ต้องทั้งประวัติและความเร็ว · event-driven | batch + speed layer · stream เดียว replay ได้ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| ทักษะเบื้องหลังเครื่องมืออยู่นานกว่าเครื่องมือ | งบอบรมควรเน้นทักษะฐานก่อนคอร์สเครื่องมือ (ความเห็น) |
| prompt ดีอย่างเดียวแก้ agent ที่ขาดบริบทไม่ได้ | เวลา agent พลาด ให้ตรวจหกช่องก่อนแก้ถ้อยคำ |
| ต้องเข้าใจข้อดีข้อจำกัดก่อนเลือกสถาปัตยกรรม | ช่อง 3 และ 4 ของบริบทดีได้เท่าที่ชั้นข้อมูลส่งให้ (อนุมาน) |

### มุมวิพากษ์
- ภาพแรกเรียงทักษะเป็นเส้นตรง แต่ในงานจริงทักษะ 09 (ความเป็นส่วนตัว) ต้องเริ่มพร้อมข้อ 01 โดยเฉพาะข้อมูลคนไข้ภายใต้ PDPA (ความเห็น)
- ภาพสองแสดงหน้าต่างที่ใช้แค่ 5% ของ 128K ซึ่งทำให้ดูเหมือนไม่ต้องจัดการ ปัญหาจริงเกิดเมื่อ agent ทำงานหลายสิบรอบ (ดู [[2026-12-02-agentic-memory-short-long-term]])
- ภาพสามวางเจ็ดแบบเป็นทางเลือกเท่ากัน แต่หลายแบบใช้ร่วมกันได้ เช่น mesh บน lakehouse หรือ Kappa ป้อน lakehouse

### นำไปใช้
- **หัวหน้าฝ่ายบุคคล + CDO** ตัดสินลำดับหลักสูตร AI · วัดสัดส่วนพนักงานที่ผ่านทักษะฐานก่อนเข้าคอร์ส agent (ต้องวัด baseline ก่อน)
- **เจ้าของ agent** ตัดสินว่าหกช่องดึงจากระบบไหน · วัดอัตราตอบผิดเพราะขาดข้อมูล เทียบกับตอบผิดเพราะคำสั่ง
- **สถาปนิกข้อมูล** ตัดสินว่างานไหนต้องสด (stream) งานไหนรอได้ (batch) · วัดความสดของข้อมูลที่ agent ใช้

### คนฟังอาจถาม
- **"ทีมเราเก่ง prompt แล้ว ข้ามไป agent ได้เลยไหม"** — ได้ถ้าตรวจข้อมูลและกำหนดจุดที่คนตัดสินไว้แล้ว ถ้ายัง agent จะทำผิดเร็วขึ้น
- **"ใส่บริบทเยอะไว้ก่อนปลอดภัยกว่าไหม"** — ไม่ เพราะแพงขึ้น ช้าลง และของสำคัญหาเจอยากขึ้น ([[glossary#Context rot]])
- **"ต้องเปลี่ยนเป็น lakehouse ไหม"** — ดูงานก่อน ถ้ามีแต่รายงานรายเดือน warehouse เดิมอาจพอ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AEO (Answer Engine Optimization) | การเขียนเนื้อหาให้ระบบตอบคำถามด้วย AI หยิบไปอ้างได้ | เขียนป้ายร้านให้คนบอกทางจำชื่อร้านได้ถูก | คนถาม AI แทนการค้นเว็บ ร้านที่ AI ไม่อ้างถึงก็หายไป | หน้า FAQ วิธีเลื่อนนัดที่ตอบสั้นชัด | เขียนให้ AI อย่างเดียวจนคนอ่านไม่รู้เรื่อง |
| Context moves (Write · Select · Compress · Isolate) | สี่วิธีจัดการสิ่งที่ใส่ในหน้าต่างบริบท ตามการจัดกลุ่มของ LangChain | จดลงสมุด · หยิบแฟ้มที่ใช้ · สรุปบันทึกประชุม · แบ่งงานให้ผู้ช่วย | คุมต้นทุน token และความแม่นของ agent | ย่อ 18 รอบสนทนาเหลือสรุปเดียว | ย่อแล้วทำข้อตกลงสำคัญหาย |
| ACID transaction | การเขียนข้อมูลที่สำเร็จทั้งก้อนหรือไม่เกิดเลย และคนอ่านไม่เห็นข้อมูลครึ่ง ๆ กลาง ๆ | โอนเงินที่ไม่มีวันหักแล้วไม่เข้า | ตัวเลขรายงานเชื่อได้แม้มีคนเขียนพร้อมกัน | lakehouse ที่ใช้ Delta หรือ Iceberg | คิดว่า data lake ธรรมดามีให้อยู่แล้ว |
| Lambda architecture | การประมวลผลสองทาง: batch ให้ผลแม่นย้อนหลัง และ stream ให้ผลเร็ว แล้วรวมกันตอนอ่าน | ร้านนับสต็อกทุกคืน และนับยอดขายสดระหว่างวัน | ได้ทั้งความแม่นและความเร็ว | ระบบตรวจทุจริตบัตร | ต้องเขียนตรรกะเดียวกันสองที่ ดูแลยาก |
| Kappa architecture | ใช้ stream ทางเดียว ถ้าต้องคำนวณใหม่ให้เล่น event เก่าซ้ำ | สมุดบันทึกเหตุการณ์ที่อ่านย้อนจากหน้าแรกได้ | ระบบเดียว ดูแลง่ายกว่า Lambda | dashboard สถานะคิวแบบสด | ต้องเก็บ event นานพอจะเล่นซ้ำ |

**คำที่มีอยู่แล้ว:** [[glossary#Context engineering]] · [[glossary#Context window]] · [[glossary#Context rot]] · [[glossary#Context compression]] · [[glossary#RAG (retrieval-augmented generation)]] · [[glossary#Subagent]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#Data warehouse]] · [[glossary#Data lake]] · [[glossary#Lakehouse]] · [[glossary#Open table format (Apache Iceberg)]] · [[glossary#Data mesh]] · [[glossary#Data fabric]]

## ทบทวนความจำ
1. เก้าทักษะแบ่งเป็นสามขั้นอะไร → ฐาน · ระบบ · เติบโตและความไว้ใจ
2. หกช่องของบริบทคืออะไร และช่องไหนวางท้ายสุด → คำสั่งระบบ · ความจำ · เอกสารที่ค้น · เครื่องมือและผล · ประวัติ · คำขอผู้ใช้ (ท้ายสุด)
3. สี่ท่าจัดบริบท → Write · Select · Compress · Isolate
4. Lambda ต่างจาก Kappa อย่างไร → Lambda มีทาง batch และ stream แยกกัน · Kappa มี stream ทางเดียวแล้วเล่นซ้ำ
5. Lakehouse ได้ความน่าเชื่อถือแบบ warehouse มาจากอะไร → open table format เช่น Delta Lake, Apache Iceberg ที่ให้ ACID

## เชื่อมโยง
- [[2026-11-24-ai-first-culture-skills-structure]] — ทักษะและโครงสร้างคนก่อนลงทุนเครื่องมือ
- [[2026-12-02-agentic-memory-short-long-term]] — ช่อง Memory และท่า Write/Compress เมื่อ agent ทำงานยาว
- [[2026-11-17-visualizing-rag-pipeline]] — ช่อง Retrieved docs และท่า Select แบบละเอียด
- [[2026-11-17-enterprise-context-fabric]] — บริบทระดับองค์กร เชื่อมชั้นบริบทกับชั้นข้อมูล
- [[2026-12-02-end-to-end-data-mesh-architecture]] · [[2026-11-17-gcp-lakehouse-reference-architecture]] · [[2026-11-23-data-modelling-architecture-wheel]] — ภูเขา mesh และ lakehouse แบบลงรายละเอียด
- [[2026-12-04-context-engineering-one-page]] — ที่มาของสี่วิธี Write · Select · Compress · Isolate ในคลัง

## ภาคผนวก
### โครงสร้างภาพ
- ภาพ 1: ภูเขาสามชั้นสี (ส้มอ่อน ฐาน · ฟ้า ระบบ · ชมพู ยอด) ทางเดินเส้นประผ่านจุดเลข 01–09 สลับซ้ายขวา ธงน้ำเงินบนยอด อ่านจากล่างขึ้นบน
- ภาพ 2: หน้าต่างบริบทกลางภาพมีหกแถบ แต่ละแถบมีเส้นประโยงไปกล่องอธิบายซ้ายขวา ด้านล่างเป็นสี่ท่าเรียงแนวนอน ข้อความหลักอยู่ประโยคปิด
- ภาพ 3: เจ็ดภูเขาซ้อนกัน แต่ละลูกมีป้ายชื่อ Features และ Use Cases ไม่มีลำดับบังคับ เป็นแผนที่ให้เลือก
- สิ่งที่ภาพเพิ่มจากโพสต์: ภาพสองให้ตัวเลข token และรูปของแต่ละท่า ภาพสามให้ use case ที่โพสต์ไม่มี

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| สี่ท่า Write/Select/Compress/Isolate มาจาก LangChain 2025 | ✅ ยืนยัน (จากผลค้นและสรุปรอง ไม่ได้เปิดบทความเต็ม) | [LangChain blog](https://langchain.com/blog/context-engineering-for-agents) · [Lance Martin](https://rlancemartin.github.io/2025/06/23/context_engineering) |
| Anthropic "Effective context engineering for AI agents" (2025) | ✅ ยืนยัน ราวปลาย ก.ย.–ต้น ต.ค. 2025 | [Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) · [HN](https://news.ycombinator.com/item?id=45418251) |
| ตัวเลข token ในภาพสองรวมได้ 6.2K | ✅ ยืนยัน 1.1+0.2+1.4+2.1+1.3+0.1 = 6.2 | คำนวณจากภาพ · ผู้ทำระบุว่าเป็นตัวอย่าง |
| Kappa เสนอแทน Lambda ด้วย stream ทางเดียว | ✅ ยืนยัน Jay Kreps 2014 · Lambda มาจาก Nathan Marz | [O'Reilly](https://www.oreilly.com/radar/questioning-the-lambda-architecture/) · [Wikipedia](https://www.Wikipedia.org/wiki/Lambda_architecture) |
| ลำดับเก้าทักษะ | ℹ️ ความเห็นผู้ทำ ภาพเป็นโฆษณาหลักสูตร | — |

### แหล่งอ้างอิง
ดูบรรทัดอ้างอิงในส่วนถ้อยคำจากต้นฉบับ และลิงก์ในตารางตรวจข้อเท็จจริง

## ถ้อยคำจากต้นฉบับ
**ภาพ 1 (Chief AI Leader):** 9 AI Skills You Should Not Ignore · Learn them in this order. The tools will change.
- **FOUNDATION:** 01 Advanced Prompt Engineering · 02 AI-Powered Research & Qualification · 03 Human-AI Collaboration & Judgment
- **SYSTEMS:** 04 AI Workflow Automation · 05 AI Agents · 06 RAG & Private Knowledge Bases
- **GROWTH + TRUST:** 07 Data Analysis & Storytelling · 08 AI Content Creation & AEO · 09 Ethics, Privacy & Risk Awareness

**ภาพ 2 (AI Coach John / ProITbridge):** Context engineering, on one page · Everything your LLM reads before it answers · ONE ASK: Reschedule my dentist appointment to Friday · CONTEXT WINDOW 6.2K / 128K tokens
- 1 System prompt · 2 Memory · 3 Retrieved docs (RAG) · 4 Tools + results · 5 Conversation history · 6 The user's question
- 4 moves that manage the window: Write → Select → Compress → Isolate

**ภาพ 3 (Sumit Gupta):** Top 7 Data Architecture Patterns For Modern Companies · Kappa · Lambda · Data Mesh · Data Fabric · Data Lakehouse · Data Warehouse · Data Lake

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `The skills behind these tools remain useful.` — แปล: ทักษะเบื้องหลังเครื่องมือยังใช้ได้แม้เครื่องมือเปลี่ยน
2. `Check your prompt instructions, information checks and human review before automating` — แปล: ตรวจคำสั่ง การตรวจข้อมูล และการให้คนทบทวน ก่อนทำ automation
3. `What information should the model see before it decides what to do?` — แปล: โมเดลควรเห็นข้อมูลอะไรก่อนตัดสินใจ
4. `Too much context can increase cost, slow responses` — แปล: บริบทมากไปทำให้แพงและช้า
5. `Different workloads demand different ways of storing, processing` — แปล: งานต่างกันต้องการวิธีเก็บและประมวลผลต่างกัน

**อ้างตรง:** "The right info, in the right slot, at the right size." (ภาพ 2)

**อ้างอิง:** Chief AI Leader · "9 AI Skills You Should Not Ignore" · AI Coach John / ProITbridge · "Context engineering, on one page" (อ้าง LangChain 2025, Anthropic 2025) · Sumit Gupta · "Top 7 Data Architecture Patterns For Modern Companies" · โพสต์ LinkedIn ที่ผู้ใช้วางมา ไม่มีลิงก์โพสต์ · บันทึก 2 ธ.ค. 2026
