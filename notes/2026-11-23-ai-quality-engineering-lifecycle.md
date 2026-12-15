---
title: AI ใน Quality Engineering — ใช้ทั้งวงจร QA ไม่ใช่แค่เขียนเทสต์
source: "AI Should Engineer the QA Lifecycle — Not Just Write Tests." (infographic) และโพสต์ LinkedIn เรื่อง AI ใน Quality Engineering (ผู้เขียนไม่ระบุในข้อความที่วางมา)
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#quality-engineering, #AI-agent, #SDLC]
related: [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-16-levi-strauss-17-agents-sdlc]], [[2026-11-23-ai-red-teaming-quick-guide]], [[2026-11-23-governance-stack-reliable-ai-agents]], [[2026-12-04-sdlc-to-adlc-artifact-chain]], [[2026-12-08-agent-devops-eight-stages]]
---

# AI ใน Quality Engineering — ใช้ทั้งวงจร QA ไม่ใช่แค่เขียนเทสต์

**Infographic:** [ai-quality-engineering-lifecycle.html](../assets/ai-quality-engineering-lifecycle.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-quality-engineering-lifecycle-replica.html](../assets/ai-quality-engineering-lifecycle-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** อย่าใช้ AI แค่ผลิตเทสต์เพิ่ม ให้ใช้ช่วยทั้งวงจร QA ตั้งแต่อ่าน requirement ไปจนถึงวิเคราะห์ความล้มเหลวจากหลักฐาน โดยแบ่งหน้าที่ไว้ชัดเจน: AI เสนอ เครื่องมือรัน assertion ที่ให้ผลแน่นอนเป็นตัวตัดสิน และคนเป็นผู้ตัดสินใจปล่อยงาน

**ภาพเปรียบ:** โรงงานผลิตชิ้นส่วนรถยนต์ไม่ได้ทำ QC ด้วยการจ้างคนตรวจเพิ่มจนล้นสายพาน แต่วางระบบทั้งสาย
- อ่านแบบก่อนผลิต ว่าค่าเผื่อไหนไม่ชัด
- เลือกจุดตรวจที่คุ้ม เช่น วัดขนาดที่เครื่อง ส่วนทดสอบการชนทำเฉพาะรุ่นสำคัญ
- เมื่อของเสียหลุด ดูหลักฐานว่าเสียเพราะแบบ เครื่อง วัตถุดิบ หรือคน
- หัวหน้า QC เป็นคนเซ็นปล่อยล็อต

AI ใน QA ควรทำหน้าที่แบบเดียวกัน

**จำ 3 ข้อ**
1. **6 ขั้นของวงจร:** Context → Requirement intelligence → Test design → Execution → Evidence analysis → Feedback แล้วผลจากการรันจะย้อนกลับไปปรับ test design
2. **เลือกชั้นทดสอบให้ถูก ไม่ใช่ทำทุกอย่างเป็น E2E:**
   - UI สำหรับเส้นทางผู้ใช้สำคัญ
   - API สำหรับ contract และกฎธุรกิจ
   - DB สำหรับความถูกต้องของข้อมูล
   - Integration สำหรับการคุยกันระหว่างบริการ
   - E2E สำหรับเส้นทางธุรกิจที่สำคัญที่สุด

   เป้าหมายคือลดเทสต์ที่ซ้ำซ้อน ไม่ใช่เพิ่มจำนวนเทสต์
3. **วิเคราะห์จากหลักฐาน แล้วให้คนตัดสิน:**
   - ให้ AI ดู trace, log, screenshot และ API response
   - จัดประเภทความล้มเหลวเป็น product / test / data / environment / dependency
   - โค้ดเทสต์ที่ AI เขียนต้องผ่าน review ก่อน merge
   - คนเป็นผู้ตัดสินใจ release

**คำช่วยจำ:** "AI เสนอ · เครื่องมือรัน · assertion ตัดสิน · คนปล่อย"

**ภาพรวมเป็นขั้นตอน:** user story, AC, API spec, โค้ดที่เปลี่ยน → หา AC ที่คลุมเครือหรือขาด → เลือกชั้นทดสอบ → รันผ่าน CI → จัดประเภทความล้มเหลวจากหลักฐาน → ปรับ coverage และเทสต์ → คนตรวจที่ quality gate

**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future
> เมื่อก่อนเราใช้ AI ใน QA แบบง่าย ๆ คือขอให้เขียน Playwright script ทีละไฟล์ ผลคือได้เทสต์เยอะขึ้น แต่ทีมต้องดูแลมากขึ้นด้วย
>
> ตอนนี้วิธีที่ได้ผลกว่าคือให้ AI ช่วยทั้งวงจร อ่าน requirement หา AC ที่ขาด เลือกว่าเรื่องนี้ควรเทสต์ที่ API หรือ UI และเมื่อเทสต์พัง ให้มันดู trace กับ log แล้วบอกว่าพังเพราะโค้ดจริง เพราะเทสต์ หรือเพราะ environment
>
> ต่อไปหลักที่ต้องยึดคือแบ่งหน้าที่ให้ชัด AI เสนอ เครื่องมือรัน assertion ตัดสิน และคนเป็นคนปล่อยงาน
>
> สรุปคือคุณค่าของ AI ใน QA ไม่ได้อยู่ที่จำนวนเทสต์ แต่อยู่ที่ความมั่นใจตอนปล่อยงาน ทีมคุณใช้ AI ใน QA ถึงขั้นไหนแล้วครับ

**ทำพรุ่งนี้ได้เลย:** เอาเทสต์ที่พังใน CI สัปดาห์ที่แล้วมา 20 รายการ แล้วจัดประเภทด้วยมือเป็น product / test / data / environment / dependency
- ถ้าเกินครึ่งไม่ใช่ product bug แปลว่าจุดที่ควรลงทุนก่อนคือ flaky test และ environment
- ไม่ใช่การให้ AI เขียนเทสต์เพิ่ม

**⚠️ ข้อควรระวัง**
- การจัดประเภทความล้มเหลวด้วย AI ก็ผิดได้ ถ้ามันบอกว่า "ไม่ใช่ bug" แล้วไม่มีใครตรวจ bug จริงจะหลุดไป ต้องวัด false negative ของตัวจัดประเภทด้วย
- ภาพใส่ตัวชี้วัดไว้ 6 ตัว แต่ไม่มีค่า baseline ต้องวัดของตัวเองก่อนจะอ้างว่า AI ช่วยได้

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ควรใช้ AI ตรงไหนในงาน Quality Engineering จึงจะได้ความมั่นใจมากขึ้น ไม่ใช่ได้แค่เทสต์มากขึ้น
**ทำไมตอนนี้:** AI coding agent และ MCP ทำให้ AI สั่งรันเครื่องมือทดสอบ อ่าน trace และแก้โค้ดเทสต์ได้เอง

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ให้ AI วิเคราะห์ user story, AC, API spec และสถาปัตยกรรม หา requirement คลุมเครือและ AC ที่ขาด | คุณค่าที่ใหญ่ที่สุดอาจอยู่ก่อนเขียนเทสต์ เพราะ bug ที่ถูกที่สุดคือ bug ที่ไม่เคยถูกเขียน (ความเห็น) |
| AI ควรแนะนำชั้นทดสอบที่ถูก ไม่ใช่ทำทุกอย่างเป็น E2E | ตรงกับหลัก test pyramid คือทำเทสต์ชั้นล่างที่เร็วและถูกให้มาก ส่วน E2E ทำเฉพาะเส้นทางสำคัญ |
| AI coding agent ทำงานกับ Playwright, Pytest, MCP และ Git เพื่อสร้างและ refactor เทสต์ ทบทวน locator และ assertion | โค้ดเทสต์ที่ AI เขียนเป็นโค้ดที่ต้องดูแลเหมือนโค้ดอื่น ต้องผ่าน review |
| agent วิเคราะห์โค้ดที่เปลี่ยน หาเทสต์ที่ได้รับผลกระทบ และสั่งรันผ่าน CI/CD | เป็น test impact analysis แบบใช้ AI ช่วยลดเวลารัน regression |
| ให้ AI ดูหลักฐานจริงแล้วจัดประเภทความล้มเหลว | ลดเวลาที่คนใช้ไล่ดูว่าเทสต์ไหนพังเพราะอะไร |
| AI เสนอ เครื่องมือรัน assertion ที่ให้ผลแน่นอนตัดสิน คนกำกับคุณภาพและการปล่อยงาน | หลักเดียวกับ governance ของ agent: โมเดลไม่ใช่ผู้ตัดสินสุดท้าย |

## หลักการสำคัญ
1. **ลดงาน ไม่ใช่เพิ่มงาน:** ถ้า AI ผลิตเทสต์ที่ทีมต้องดูแลเพิ่ม ก็เป็นหนี้ ไม่ใช่สินทรัพย์
2. **assertion ต้องให้ผลแน่นอน:** ผ่านหรือไม่ผ่านต้องตัดสินด้วยโค้ด ไม่ใช่ด้วย LLM ที่ตอบไม่เหมือนเดิมทุกครั้ง
3. **ใช้หลักฐานจริงเป็นบริบท:** trace, log และ API response ทำให้ AI วิเคราะห์จากข้อเท็จจริง ไม่ใช่จากการเดา
4. **ทุกความล้มเหลวมีประเภท:** product, test, data, environment และ dependency แต่ละประเภทแก้ด้วยวิธีต่างกัน และมีเจ้าของต่างกัน
5. **ผลจากการรันต้องย้อนกลับไปปรับการออกแบบ:** coverage gap, flaky pattern และ regression ที่ควรเพิ่มหรือตัดออก

## เฟรมเวิร์ก
**6 ขั้น (ตามภาพ)**

| ขั้น | ข้อมูลหรืองาน | ผลลัพธ์ |
|---|---|---|
| Context ingestion | user story · AC · API spec · architecture · code changes | บริบทที่ครบ |
| Requirement intelligence | หาความคลุมเครือ · วิเคราะห์ความเสี่ยง (ธุรกิจ เทคนิค ผลกระทบจากการเปลี่ยน) · แตก AC เป็นสถานการณ์ที่ทดสอบได้ | scenario ที่ทดสอบได้ |
| Test design | แมป coverage ข้ามชั้น: UI · API · Database · Integration · E2E | แผนว่าเรื่องไหนทดสอบที่ชั้นไหน |
| Execution orchestration | Playwright / Pytest · CI pipeline (Azure DevOps / Jenkins / GitHub Actions) · เครื่องมือผ่าน MCP | ผลการรัน |
| Evidence-based analysis | trace · log · screenshot · API response → จัดประเภทความล้มเหลว (product, test, data, environment, dependency) | สาเหตุและเจ้าของ |
| Feedback & improvement | coverage gap · flaky pattern · คำแนะนำ regression (เพิ่ม แก้ หรือเลิกใช้) · อัปเดต prompt, กฎ และ test asset | วงจรถัดไปดีขึ้น |

**ส่วนล่างของภาพ**
- **Human quality gate:** วิศวกรตรวจ requirement, assertion, ความเสี่ยง, หลักฐาน และการตัดสินใจปล่อยงาน
- **Guardrail 4 ข้อ:**
  - AI เสนอ / เทสต์ที่ให้ผลแน่นอนเป็นตัวยืนยัน
  - ห้าม merge การเปลี่ยนเทสต์ที่ยังไม่ได้ review
  - ปกป้อง secrets และข้อมูล production
  - ประเมิน false positive, false negative และความง่ายในการดูแล
- **ตัวชี้วัด 6 ตัว:**
  - traceability
  - defect detection
  - flaky rate
  - review effort
  - runtime
  - cost

## มองผ่าน 5 เลนส์
**Business**
- ต้นทุนของ QA ที่แท้จริงคือเวลารอ release และ bug ที่หลุดถึงลูกค้า ไม่ใช่จำนวนเทสต์
- ถ้า AI ทำให้รู้ได้เร็วว่าความล้มเหลวเป็น bug จริงหรือไม่ จะช่วยลดเวลาก่อน release

ถ้าทำได้ จะเห็นว่าปล่อยงานได้บ่อยขึ้นโดยมั่นใจเท่าเดิมหรือมากขึ้น

**Process**
- ย้าย QA ไปเริ่มที่ requirement (shift left)
- มีขั้นจัดประเภทความล้มเหลวที่ชัดเจน
- ทบทวนชุด regression ทุกรอบ

ถ้าทำได้ จะเห็นว่าชุด regression เล็กลงแต่จับ bug ได้มากขึ้น

**People**
- บทบาท QA เปลี่ยนจากคนเขียนสคริปต์เป็นคนออกแบบกลยุทธ์ ตรวจ assertion และตัดสินใจปล่อยงาน
- ต้องมีทักษะอ่านหลักฐาน และกำกับ AI ได้

ถ้าทำได้ จะเห็นว่า QA เป็นผู้ให้ความมั่นใจ ไม่ใช่คอขวด

**Technology**
- Playwright (trace viewer และ MCP)
- Pytest
- CI ที่เก็บ artifact ครบ
- AI coding agent ที่เข้าถึง Git ได้แบบจำกัดสิทธิ์
- ข้อมูลทดสอบที่ไม่ใช่ข้อมูล production

ถ้าทำได้ จะเห็นว่าทุกความล้มเหลวมีหลักฐานพร้อมให้วิเคราะห์

**Life**
- เวลาอะไรพัง ให้แยกก่อนว่าพังเพราะอะไร แล้วค่อยแก้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Flaky test | เทสต์ที่บางครั้งผ่าน บางครั้งพัง ทั้งที่โค้ดไม่ได้เปลี่ยน | สัญญาณกันขโมยที่ดังเองเป็นบางคืน | ทีมเลิกเชื่อผลเทสต์ และ bug จริงถูกมองข้าม | เทสต์ UI พังเพราะหน้าเว็บโหลดช้ากว่าปกติ | กดรันซ้ำจนผ่านแล้วถือว่าไม่มีปัญหา |
| Test pyramid | หลักที่ให้มีเทสต์ชั้นล่าง (unit, API) มาก และเทสต์ชั้นบน (UI, E2E) น้อย เพราะชั้นล่างเร็วและเสถียรกว่า | ตรวจชิ้นส่วนทีละชิ้นให้มาก ทดลองขับทั้งคันเฉพาะรุ่นสำคัญ | ลดเวลาและต้นทุนการรันเทสต์ | ตรวจกฎคำนวณดอกเบี้ยที่ API แทนการคลิกผ่านหน้าจอ | ทำทุกอย่างเป็น E2E เพราะดูครอบคลุม |
| Test impact analysis | การเลือกรันเฉพาะเทสต์ที่ได้รับผลกระทบจากโค้ดที่เปลี่ยน | ซ่อมเบรกแล้วตรวจเบรก ไม่ต้องตรวจแอร์ | ลดเวลารอผล CI | แก้ service ชำระเงิน ก็รันเฉพาะเทสต์ที่แตะ payment | เลือกน้อยเกินจนพลาดผลกระทบทางอ้อม |
| Failure classification | การจัดประเภทเทสต์ที่พังตามสาเหตุ: product, test, data, environment, dependency | แยกว่ารถเสียเพราะเครื่อง ยาง น้ำมัน ถนน หรืออู่ | ส่งงานให้เจ้าของที่ถูกต้อง | API คืน 503 จัดเป็น environment ไม่ใช่ product bug | เชื่อ AI ที่บอกว่า "ไม่ใช่ bug" โดยไม่มีคนตรวจ |
| Acceptance criteria (AC) | เงื่อนไขที่ต้องเป็นจริงจึงจะถือว่า user story เสร็จ | รายการที่ต้องติ๊กก่อนรับบ้าน | ธุรกิจกับทีมพัฒนาตกลงความหมายของ "เสร็จ" ร่วมกัน | โอนเงินเกิน 50,000 บาทต้องยืนยัน OTP (ตัวอย่าง) | เขียน AC กว้างจนทดสอบไม่ได้ |

**คำที่มีอยู่แล้ว:**
- [[glossary#Quality gate]]: ตรงกับ human quality gate
- [[glossary#MCP (Model Context Protocol)]]: ช่องที่ AI ใช้สั่งเครื่องมือทดสอบ
- [[glossary#Deterministic execution]]: หลักของ "deterministic tests verify"
- [[glossary#Shift left / Policy as code]]: requirement intelligence คือการย้าย QA ไปทางซ้าย
- [[glossary#Decision traceability]]: ตัวชี้วัด traceability

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** ช่วยได้มาก แต่ต้องอยู่ในบทบาทผู้เสนอ ไม่ใช่ผู้ตัดสิน (ความเห็น)

| ใช้ AI ช่วยได้ | ไม่ควรให้ AI ทำเอง |
|---|---|
| หา AC ที่ขาดหรือคลุมเครือ | ตัดสินว่า requirement ถูกต้องตามธุรกิจ |
| ร่างและ refactor โค้ดเทสต์ แนะนำ locator | merge โค้ดเทสต์โดยไม่มีคน review |
| อ่าน trace และ log แล้วเสนอประเภทความล้มเหลว | ปิด ticket ว่า "ไม่ใช่ bug" เอง |
| เลือก regression ตามโค้ดที่เปลี่ยน | ตัดสินใจ release |

**สัญญาณเตือน:**
- ใช้ LLM เป็น assertion เช่น ถามว่า "หน้านี้ดูถูกไหม" แทนการตรวจค่าที่แน่นอน
- ให้ agent เข้าถึงข้อมูล production เพื่อรันเทสต์

## มุมวิพากษ์
- **ภาพเป็นวิสัยทัศน์ ยังไม่มีหลักฐาน:** ไม่มีตัวเลขก่อน-หลังว่าลด flaky rate หรือเวลารันได้จริงเท่าไร ผู้เขียนเล่าจากมุมมองของตัวเอง
- **การจัดประเภทความล้มเหลวด้วย AI มีความเสี่ยงสองทาง:**
  - บอกว่าเป็น bug ทั้งที่ไม่ใช่ ทำให้ทีมเสียเวลา
  - บอกว่าไม่ใช่ bug ทั้งที่ใช่ ทำให้ bug หลุดไปถึงลูกค้า
  - guardrail ข้อ "ประเมิน false positive / false negative" จึงสำคัญที่สุดในภาพ แต่ถูกวางเป็นแค่ข้อย่อย
- **MCP เพิ่มพื้นผิวการโจมตี:** agent ที่สั่งรัน CI, อ่าน log และแตะ environment ได้ ต้องคุมสิทธิ์แบบเดียวกับ agent อื่น และ log อาจมี secrets ปนอยู่ ([[2026-11-23-governance-stack-reliable-ai-agents]])
- **ต้นทุนถูกวางไว้เป็นตัวชี้วัดสุดท้าย:** ค่าโมเดลที่ใช้อ่าน trace ทุกครั้งที่เทสต์พังอาจแพงกว่าเวลาคนสำหรับทีมเล็ก ควรคำนวณก่อน (ความเห็น)
- **ภาพมีคำพิมพ์ผิด** ("Regresshon" และ "Every AI Agents" ในภาพอื่น) ไม่กระทบสาระ แต่บอกว่าภาพน่าจะสร้างด้วย AI image generator (อนุมาน)
- **บริบทไทย:** หลายองค์กรยังไม่มี AC ที่เขียนเป็นระบบ หรือยังไม่มี CI ที่เก็บ trace ขั้น requirement intelligence และ evidence analysis จึงต้องรอพื้นฐานนี้ก่อน (ความเห็น)

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. เทสต์ที่พังใน CI เดือนที่แล้ว กี่ % เป็น product bug จริง
2. user story ของเรามี AC ที่ทดสอบได้กี่ %
3. เทสต์ E2E ตัวไหนที่ควรย้ายไปทดสอบที่ชั้น API
4. ใครอนุมัติโค้ดเทสต์ที่ AI เขียน
5. agent ที่เราใช้เข้าถึงข้อมูล production ได้ไหม

| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ให้ AI ตรวจ user story หา AC ที่ขาดหรือคลุมเครือก่อน sprint planning | QA lead + PO | ไม่ทำ: bug จาก requirement ไปโผล่ตอน UAT | % story ที่มี AC ทดสอบได้ (ต้องวัด baseline ก่อน) |
| ทบทวนชุด E2E แล้วย้ายเรื่องที่เป็นกฎธุรกิจไปทดสอบที่ API | Test architect | ย้ายแล้วพลาดเส้นทางผู้ใช้สำคัญ | เวลารัน regression และ flaky rate |
| ใช้ AI จัดประเภทความล้มเหลวจาก trace และ log โดยให้คนตรวจตัวอย่างทุกสัปดาห์ | SDET lead | AI จัดผิดจน bug จริงหลุด | ความแม่นของการจัดประเภทเทียบกับคน และเวลาตั้งแต่เทสต์พังจนรู้สาเหตุ |
| บังคับ review ทุกการเปลี่ยนเทสต์ที่ AI สร้าง และห้ามใช้ข้อมูล production | Engineering manager | review กลายเป็นคอขวด | review effort ต่อ PR |

**ตัวอย่างในบริบทไทย (สมมติ):** แอปธนาคารบนมือถือ release ทุก 2 สัปดาห์ ทีมพบว่าเทสต์ E2E 600 ตัวรันนาน 3 ชั่วโมง และพังเฉลี่ยวันละ 40 ตัว (ตัวอย่าง)
1. **จัดประเภทให้เห็นภาพ:** ให้ AI อ่าน trace และ log จัดประเภทความล้มเหลว พบว่าส่วนใหญ่เป็น environment และ flaky ไม่ใช่ bug
2. **ย้ายชั้นทดสอบ:** ย้ายเทสต์กฎค่าธรรมเนียมโอนเงินไปไว้ที่ชั้น API คงไว้เฉพาะ E2E ของเส้นทางเปิดบัญชีและโอนเงิน
3. **ตรวจ AC ตั้งแต่ต้นทาง:** ให้ AI ตรวจ AC ของ story ใหม่ก่อน sprint
4. **คนตัดสินปล่อยงาน:** QA lead เป็นคนเซ็น release ทุกรอบ โดยดูจากหลักฐานที่รวบรวมแล้ว

## เล่าต่อ
**ปรับตามคนฟัง**
- **คนใกล้ตัว:** เหมือนอู่ที่ไม่ได้เปลี่ยนอะไหล่ทุกชิ้น แต่ดูอาการแล้วบอกได้ว่าเสียตรงไหน
- **ทีม:** AI เสนอ เครื่องมือรัน assertion ตัดสิน คนปล่อยงาน ห้าม merge เทสต์ที่ไม่ผ่าน review
- **ผู้บริหาร:** จะวัดว่า AI ช่วย QA ได้ไหม ให้ดูเวลาก่อน release, bug ที่หลุดถึงลูกค้า และ flaky rate ไม่ใช่ดูจำนวนเทสต์

**คำถามที่คนฟังอาจถาม**
- **ถาม (เข้าใจ):** ต่างจากให้ AI เขียน Playwright script ยังไง → **ตอบ:** การเขียนสคริปต์เป็นแค่ขั้นเดียว ส่วนวงจรเต็มรวมการตรวจ requirement การเลือกชั้นทดสอบ การวิเคราะห์ความล้มเหลว และการปรับชุดเทสต์ ซึ่งคุ้มกว่า
- **ถาม (ท้าทาย):** ให้ AI ตัดสินว่าเทสต์ผ่านเลยไม่ได้หรือ → **ตอบ:** ไม่ควร เพราะ LLM ตอบไม่เหมือนเดิมทุกครั้ง ผ่านหรือไม่ผ่านต้องมาจาก assertion ที่ให้ผลแน่นอน AI ช่วยได้ตอนเสนอและวิเคราะห์
- **ถาม (ท้าทาย):** QA จะตกงานไหม → **ตอบ:** งานเขียนสคริปต์ซ้ำ ๆ จะลดลง แต่งานออกแบบกลยุทธ์ ตรวจ assertion และตัดสินใจปล่อยงานยังต้องใช้คน และสำคัญขึ้น
- **ถาม (เริ่มยังไง):** เริ่มตรงไหน → **ตอบ:** เริ่มจากจัดประเภทเทสต์ที่พังใน CI ด้วยมือก่อน จะเห็นว่าปัญหาจริงอยู่ที่ไหน แล้วค่อยให้ AI ช่วยในขั้นนั้น

## ทบทวนความจำ
1. 6 ขั้นของวงจร QA ที่ใช้ AI ช่วย → Context → Requirement intelligence → Test design → Execution → Evidence analysis → Feedback & improvement
2. หลักแบ่งหน้าที่ → AI เสนอ · เครื่องมือรัน · assertion ที่ให้ผลแน่นอนตัดสิน · คนตัดสินใจปล่อยงาน
3. ประเภทความล้มเหลว 5 แบบ → product · test · data · environment · dependency
4. ชั้นทดสอบ 5 ชั้นและใช้กับอะไร → UI: เส้นทางผู้ใช้ · API: contract และกฎธุรกิจ · DB: ความถูกต้องของข้อมูล · Integration: การคุยกันระหว่างบริการ · E2E: เส้นทางธุรกิจสำคัญ
5. ตัวชี้วัด 6 ตัวในภาพ → traceability · defect detection · flaky rate · review effort · runtime · cost

## เชื่อมโยง
- [[2026-11-17-traditional-vs-agentic-development]]: QA เป็นหนึ่งในมิติที่เปลี่ยนเมื่อใช้ agent ในการพัฒนา
- [[2026-11-16-levi-strauss-17-agents-sdlc]]: กรณีจริงของการใช้ agent ทั่ว SDLC
- [[2026-11-23-ai-red-teaming-quick-guide]]: red teaming คือการทดสอบด้านความปลอดภัยของ AI ส่วนโน้ตนี้คือการใช้ AI ช่วยทดสอบซอฟต์แวร์ ทั้งสองใช้หลักเดียวกันว่าการทดสอบที่เคยจับปัญหาได้ต้องกลายเป็น regression ใน CI
- [[2026-11-23-governance-stack-reliable-ai-agents]]: agent ที่สั่ง CI และอ่าน log ได้ ต้องอยู่ใต้ governance เดียวกัน
- [[2026-12-04-sdlc-to-adlc-artifact-chain]] — ขยายขั้น Test เป็นวงจรคุณภาพเต็ม
- [[2026-12-08-agent-devops-eight-stages]] — วงจรคุณภาพ AI ที่ eval เป็นแกน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** ไม่ระบุผู้เขียนในภาพ
**หัวเรื่อง:** AI SHOULD ENGINEER THE QA LIFECYCLE — NOT JUST WRITE TESTS. (บรรทัดที่สองอยู่บนแถบสีเหลือง)
**รอง:** A human-governed, evidence-driven Quality Engineering architecture.

**แถว 6 กล่อง (มีลูกศรต่อกันจากซ้ายไปขวา)**
1. **CONTEXT INGESTION:**
   - User stories
   - Acceptance criteria
   - API specs
   - Architecture
   - Code changes
2. **REQUIREMENT INTELLIGENCE:**
   - Ambiguity detection
   - Risk analysis (business, technical, change impact)
   - Acceptance-criteria decomposition (testable scenarios)
3. **TEST DESIGN (พื้นสีส้มอ่อน):** Coverage mapping across test layers
   - UI (key user flows)
   - API (contracts & behavior)
   - Database (data integrity)
   - Integration (service flows)
   - E2E (critical business paths)
4. **EXECUTION ORCHESTRATION:**
   - Playwright / Pytest (automated execution)
   - CI pipelines (Azure DevOps / Jenkins / GitHub Actions)
   - MCP-connected tools (context, data, environments, reporting, issue tracking)
5. **EVIDENCE-BASED ANALYSIS:**
   - Traces (action timeline)
   - Logs (application & test)
   - Screenshots (and video, if needed)
   - API responses (status, payload, contract)
   - Failure classification (product, test, data, environment, dependency)
6. **FEEDBACK & IMPROVEMENT:**
   - Coverage gaps (uncovered ACs and risks)
   - Flaky-test patterns (root cause and stabilization)
   - Regresshon recommendations (ภาพสะกดแบบนี้; what to add, update or retire)
   - Knowledge update (refine prompts, rules and test assets)

**ลูกศรย้อนกลับ:** Evidence Feedback Loop จากขั้น 6 กลับไปขั้น 3 ใช้ผลการรันและข้อมูลความล้มเหลวปรับ test design (เรียบเรียง)

**แถบ HUMAN QUALITY GATE:** วิศวกรตรวจ requirement, assertion, ความเสี่ยง, หลักฐาน และการตัดสินใจปล่อยงาน (เรียบเรียง)

**กล่อง NON-NEGOTIABLE GUARDRAILS (พื้นกรมท่า):**
- AI proposes; deterministic tests verify
- No unreviewed test changes merged
- Protect secrets and production data
- Evaluate false positives, false negatives and maintainability

**KEY METRICS TO TRACK:**
- Traceability
- Defect detection
- Flaky rate
- Review effort
- Runtime
- Cost

**แถบท้าย Takeaway:** โมเดลสร้างงานได้ แต่วินัยทางวิศวกรรมเป็นตัวกำหนดว่าเราไว้ใจงานนั้นได้หรือไม่ (เรียบเรียง)

**โครงสร้างภาพ:**
- **รูปแบบ:** ขั้นตอนแนวนอน 6 ขั้น มีวงย้อนกลับ ด้านล่างเป็นแถบกำกับ (คน) และกล่องคู่ (guardrail กับตัวชี้วัด)
- **การอ่าน:** ซ้าย → ขวา → วงย้อนกลับ → ลงล่าง
- **สารหลัก:** อยู่ที่แถบ takeaway และแถบ human gate

**สิ่งที่ภาพเพิ่มจากข้อความ:**
- guardrail 4 ข้อ
- ตัวชี้วัด 6 ตัว
- รายละเอียดหลักฐาน

ส่วนโพสต์เพิ่มงานของ AI coding agent (fixture, locator) และ test impact analysis

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| Playwright trace ใช้ดูการทำงานย้อนหลังเมื่อเทสต์พังใน CI | ✅ Trace Viewer เป็น GUI สำหรับดู trace ที่บันทึกไว้ ใช้ debug เทสต์ที่พังบน CI | [playwright.dev Trace viewer](https://playwright.dev/docs/trace-viewer) (primary) |
| Playwright, Pytest และ Playwright MCP ยังใช้งานได้ | ✅ active ทั้งหมด: playwright v1.65.1 (13 พ.ย. 2026) · playwright-mcp v0.0.86 (18 พ.ย. 2026) · pytest 9.2.0 (27 ต.ค. 2026) | GitHub API (primary) |
| เลือกชั้นทดสอบ ไม่ทำทุกอย่างเป็น E2E | ✅ ตรงกับแนวคิด test pyramid ของ Mike Cohn (Succeeding with Agile) ที่ Martin Fowler อธิบาย | [martinfowler.com Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) |
| flaky test เป็นปัญหาจริง (บริบทของตัวชี้วัด flaky rate) | ✅ Google รายงานว่าเกือบ 16% ของเทสต์มีความ flaky ระดับหนึ่ง (2016 ข้อมูลเก่า ใช้เป็นภาพประกอบเท่านั้น) | [Google Testing Blog 2016](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) (primary) |
| AI จัดประเภทความล้มเหลวได้แม่น | ⚠️ ยังไม่ได้ตรวจ ภาพและโพสต์ไม่มีตัวเลข | — |

### แหล่งอ้างอิง
- โพสต์ LinkedIn และ infographic (ข้อความที่ผู้ใช้วางมา ผู้เขียนและวันที่ไม่ระบุ)
- Playwright docs: Trace viewer · GitHub: microsoft/playwright, microsoft/playwright-mcp, pytest-dev/pytest (ตรวจ 2026-11-23)
- Martin Fowler / Ham Vocke: The Practical Test Pyramid
- Google Testing Blog: Flaky Tests at Google and How We Mitigate Them (2016)
