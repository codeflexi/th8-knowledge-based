---
title: สร้าง AI ตามลำดับไหน — Pilot · Production · Scale บน 15 ชั้น
date: 2026-11-24
source: ภาพ "In what order do you build AI?" + โพสต์ "Semantic layer first is good advice that almost nobody can follow" (แบรนด์บนภาพ stop token · COMMON SENSE AI ไม่ระบุชื่อผู้เขียน)
type: framework
tags: [#ai-adoption, #AI-platform, #semantic-layer, #evals, #AI-cost]
---

# สร้าง AI ตามลำดับไหน — Pilot · Production · Scale บน 15 ชั้น

**Infographic:** [ai-build-order-infographic.html](../assets/ai-build-order-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-build-order-replica.html](../assets/ai-build-order-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** อย่ารอให้ semantic layer เสร็จก่อน ให้เริ่มจากของที่มี วัดทุกคำตอบตั้งแต่วันแรก แล้วค่อยเติมฐานตรงจุดที่ pilot แสดงว่าคำตอบพัง

**ภาพเปรียบ:** เหมือนเปิดร้านอาหาร เริ่มจากรถเข็นที่มีสูตรไม่กี่อย่างและจดทุกจานว่าลูกค้าชอบไหม พอขายดีค่อยเช่าตึก จ้างคนเพิ่ม แล้วทำครัวกลาง ถ้าสร้างครัวกลางก่อนรู้ว่าลูกค้าชอบเมนูอะไร ก็เสี่ยงลงเงินผิดที่

**จำ 3 ข้อ**
1. **วัดตั้งแต่วันแรก:** pilot ทำแค่ 4 ชั้นเต็ม และหนึ่งในนั้นคือ traces และ evals ทุกคำตอบต้องมี log และมีคะแนน
2. **ขยายตามจุดที่พัง:** production เพิ่มสิทธิ์ ความจำ และคลังความรู้ราย domain ส่วน scale ค่อยเพิ่ม semantic layer, data quality และ routing
3. **งบที่หมดก่อนคือเวลาของคนใน domain:** ต้องมีคนดูแล metric, mart, golden set และ context ราวครึ่ง FTE ต่อ domain ซึ่งงบ AI ไม่ได้นับไว้

**คำช่วยจำ:** "วัดก่อน · เติมตรงที่พัง · คนคือต้นทุนซ่อน"

**ภาพรวมเป็นขั้นตอน:** Pilot (ทีมเดียว งานจริง ทุกคำตอบ trace และ test ได้) → Production (ผู้ใช้ทุกคน มีสิทธิ์และความจำ) → Scale (ตัวเลขตรงกับรายงาน ต้นทุนคุมได้)

**Think on Your Feet (60–90 วินาที)**
> คำแนะนำว่า "ทำ semantic layer ก่อน" นั้นถูก แต่แทบไม่มีใครทำได้จริง เพราะ semantic layer ที่ agent ใช้ได้ต้องมีเจ้าของ metric ในทุก domain และคนเหล่านั้นก็มีงานประจำอยู่แล้ว ภาพนี้จึงเสนอให้ทำเป็นสามจังหวะ **จังหวะแรก pilot:** ทีมเดียว ใช้เอกสารที่มีใน git กับ mart ที่เชื่อได้ไม่กี่ตัว และเก็บ trace กับ eval ทุกคำตอบตั้งแต่วันแรก **จังหวะสอง production:** เปิดให้ทุกคนใช้ จึงต้องเพิ่มสิทธิ์ ความจำ การปิดข้อมูลส่วนบุคคล และการส่งต่อให้คน **จังหวะสาม scale:** ทำ semantic layer และ data quality กับเจ้าของ domain ทำ routing ให้เลือกแหล่งข้อมูลที่ถูก และทำ eval ทุกสัปดาห์ ผู้เขียนประเมินว่าบริษัท 500 คนใช้เงินสร้างราว 80k ดอลลาร์ และค่าดูแลปีละหลายแสนดอลลาร์ แต่ตัวเลขนี้ยังไม่รวมเวลาของคนใน domain ซึ่งมักเป็นงบที่หมดก่อน สรุปคือให้วัดก่อน แล้วค่อยเติมฐานตรงจุดที่พัง

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** ถ้ามี AI pilot อยู่ ให้เช็กว่าทุกคำตอบมี log และมี eval set อย่างน้อย 30 คำถามพร้อมคำตอบที่ถูกหรือยัง ถ้ายังไม่มี ให้ทำสิ่งนี้ก่อนเพิ่มฟีเจอร์

**⚠️ ข้อควรระวัง**
- ตัวเลขในโพสต์กับในภาพไม่ตรงกัน ค่าดูแลในโพสต์คือ "$250–600k" แต่ในภาพคือ "$215–630k" และงบสร้าง "about $80k" ตรงกับปลายบนของช่วง $42–82k เท่านั้น ทั้งหมดคิดจากวิศวกรใน EU และผู้เขียนบอกเองว่าเป็น "rough estimates" จึงไม่ควรนำไปใช้เป็นงบขององค์กรไทยโดยตรง
- ภาพไม่ได้บอกว่าแต่ละชั้นใช้เครื่องมืออะไร และคำว่า "lite" แปลว่าทำได้แค่ไหน รายละเอียดอยู่ในโพสต์ก่อนหน้าของผู้เขียน ซึ่งเรายังไม่ได้อ่าน

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
ควรสร้างระบบ AI ในองค์กรตามลำดับไหน ถ้าทำฐาน (semantic layer, data quality) ให้ครบก่อนไม่ได้

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| "Semantic layer ก่อน" เป็นคำแนะนำที่ดีแต่ทำตามได้ยาก เพราะต้องมีเจ้าของ metric ในทุก domain | ปัญหาไม่ได้อยู่ที่เทคนิค แต่อยู่ที่ operating model ตรงกับข้อ A3 ใน [[2026-11-24-data-governance-14-topics-ai-era]] |
| อีกเรื่องที่ยากคือ context search และ routing คือการเลือกว่าจะตอบจาก semantic layer, mart หรือเอกสาร | ยิ่งมีหลายแหล่ง ยิ่งต้องมีตัวเลือกแหล่ง ตรงกับ context governance (B4) |
| เริ่มจากของที่มี แล้วเติมฐานตรงที่ pilot แสดงว่าคำตอบพัง | traces และ evals คือเครื่องมือที่บอกว่าต้องเติมฐานตรงไหน จึงต้องมีตั้งแต่ pilot |
| SaaS ค่าใช้จ่ายโตตามการใช้ ส่วน open source เริ่มแพงกว่าแต่คงที่ | ควรตัดสินจากปริมาณการใช้ที่คาดในปีที่ 2–3 ไม่ใช่จากราคาปีแรก |
| เวลาของคนใน domain ราวครึ่ง FTE ต่อ domain ไม่มีงบ AI ไหนนับ | business case ต้องมีบรรทัดนี้ ไม่งั้นโครงการจะหยุดเพราะคนไม่ใช่เพราะเงิน |

### หลักการ
1. **ทำชั้นไม่ครบได้ แต่ต้องวัด:** ทำชั้นแบบ lite ได้ แต่ห้ามข้ามการวัด เพราะถ้าไม่วัดก็ไม่รู้ว่าต้องเติมชั้นไหน
2. **ให้ข้อมูลจริงบอกลำดับ:** ลำดับการเติมฐานมาจากคำตอบที่พังจริง ไม่ใช่จากรายการตามตำรา
3. **แต่ละ stage มีเป้าหมายเดียว:**
   - pilot: เชื่อคำตอบได้
   - production: ปลอดภัยเมื่อทุกคนใช้
   - scale: ตัวเลขตรงกับรายงานและต้นทุนคุมได้
4. **ชั้นที่ทำแล้วไม่หายไปไหน:** ชั้นที่ทำแบบ lite ใน pilot จะถูกทำให้เต็มใน stage ถัดไป ส่วนชั้นที่ทำเต็มแล้วยังอยู่แม้ภาพจะเลือนไว้
5. **ต้นทุนจริงมี 3 ก้อน:** ค่าสร้าง ค่าดูแล และเวลาของคนใน domain
6. **Gateway ทำซ้ำเมื่อค่าใช้จ่ายสูงขึ้น:** ใน pilot ทำ gateway แค่ key และ log ส่วนใน scale เพิ่ม cache และ routing เมื่อค่าใช้จ่ายเกินราว $3k ต่อเดือน

### กรอบ 15 ชั้น × 3 stage (จากภาพ)
| ชั้น (ล่าง → บน) | Pilot | Production | Scale |
|---|---|---|---|
| Model | เต็ม | (มีแล้ว) | (มีแล้ว) |
| System prompt | เต็ม | (มีแล้ว) | (มีแล้ว) |
| Knowledge base | lite | **เต็ม** (ราย domain/ทีม) | **routing** |
| Semantic layer | — | — | **เต็ม** |
| Data quality | — | — | **เต็ม** |
| Harness | lite | **เต็ม** | (มีแล้ว) |
| Memory | — | **เต็ม** | (มีแล้ว) |
| MCP & skills hub | lite | **เต็ม** | (มีแล้ว) |
| Channel + handoff | lite | **เต็ม** | (มีแล้ว) |
| Identity + access | — | **เต็ม** | (มีแล้ว) |
| Filter | lite | **เต็ม** | (มีแล้ว) |
| Gateway | lite | **เต็ม** | **เพิ่ม cache/routing** |
| Traces | เต็ม | (มีแล้ว) | (มีแล้ว) |
| Evals | เต็ม | (มีแล้ว) | (มีแล้ว) |
| Feedback | — | — | **เต็ม** (eval loop รายสัปดาห์) |

(มีแล้ว) = ในภาพเป็นสีจาง ตีความว่าทำแล้วใน stage ก่อน **(อนุมาน)**
นับได้ว่า pilot ทำเต็ม 4 ชั้น และ lite 6 ชั้น ตรงกับที่โพสต์บอก

### ต้นทุนตามภาพ (ประมาณการของผู้เขียน · บริษัท marketplace 500 คน · hybrid · วิศวกร EU)
| Stage | สร้าง | ค่าดูแล/ปี |
|---|---|---|
| Pilot | $10–20k | $40–99k |
| Production | $18–34k | +$142–465k |
| Scale | $14–28k | +$32–66k |
| รวม | $42–82k | $215–630k |

ตรวจเลข: รวมงบสร้างได้ 42–82 ✅ ส่วนรวมค่าดูแลได้ 214–630 แต่ภาพเขียน 215 ซึ่งต่างกัน 1 น่าจะเกิดจากการปัดเศษ (อนุมาน) ช่วงที่ค่าใช้จ่ายกระโดดมากที่สุดคือ production เพราะเป็นช่วงที่ผู้ใช้ทุกคนเข้ามาใช้

### ห้าเลนส์
- **Business**
  - ตั้งงบ 3 ก้อนแยกกัน (สร้าง · ดูแล · เวลาของคนใน domain)
  - production คือจุดที่ค่าใช้จ่ายกระโดด จึงต้องมีตัวชี้วัดคุณค่าก่อนเปิดให้ทุกคนใช้
  - ถ้าทำได้: ผู้บริหารเห็นต้นทุนจริงตั้งแต่ก่อนอนุมัติ
- **Process**
  - คำตอบที่พังใน trace คือสิ่งที่ใช้กำหนดว่าเดือนหน้าทำอะไร
  - golden set ต้องมีเจ้าของและรอบทบทวน
  - ถ้าทำได้: backlog ของทีม AI มาจากหลักฐาน ไม่ใช่จากความเห็น
- **People**
  - ราวครึ่ง FTE ต่อ domain ต้องตัดออกจากงานอื่นจริง ๆ
  - ทีมต่าง ๆ ต้องเขียน eval เองเป็น (eval skills)
  - ถ้าทำได้: domain รู้สึกว่าเป็นเจ้าของคำตอบ AI
- **Technology**
  - gateway, traces และ evals ต้องมีตั้งแต่ pilot
  - MCP ใช้เป็นช่องทางกลางให้ทุก agent อ่าน LLM wiki ได้
  - routing ระหว่าง semantic layer, mart และเอกสารคือเรื่องยากที่สุดใน stage scale
  - ถ้าทำได้: เพิ่ม agent ใหม่โดยไม่ต้องต่อระบบใหม่ทุกครั้ง
- **Life**
  - เหมือนหัดทำอาหาร เริ่มจากเมนูเดียวที่ทำบ่อย ชิมและจดทุกครั้ง แล้วค่อยซื้ออุปกรณ์เพิ่มตามที่ขาดจริง

### ศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายทางธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Lite layer | ทำชั้นนั้นแค่ส่วนขั้นต่ำที่ทำให้ pilot ปลอดภัยและวัดได้ | ล็อกประตูหน้าบ้านก่อน ยังไม่ติดกล้องทุกห้อง | ลดค่าสร้าง pilot โดยไม่ข้ามความเสี่ยงหลัก | gateway lite = key + call log + injection rules | ปล่อย lite ขึ้น production โดยไม่ทำให้เต็ม |
| Knowledge routing | การเลือกแหล่งที่ถูกต่อคำถาม (semantic layer, mart หรือเอกสาร) แล้วดึงข้อมูลที่ตรง | พนักงานรับสายที่รู้ว่าเรื่องนี้ต้องโอนไปแผนกไหน | ถ้าเลือกแหล่งผิด คำตอบจะผิดแม้ข้อมูลในแหล่งนั้นถูก | "ยอดขายเดือนนี้" → semantic layer · "นโยบายคืนสินค้า" → เอกสาร | ให้โมเดลเดาแหล่งเอง โดยไม่มี eval วัดว่าเลือกถูกไหม |
| LLM wiki | คลังความรู้ของทีมในรูปแบบที่ agent อ่านได้ เปิดผ่าน MCP ให้ทุก agent ใช้ | สมุดคู่มือกลางที่ทุกคนเปิดอ่านได้ | ไม่ต้องทำ knowledge base แยกให้แต่ละ agent | wiki ฝ่ายขายใช้ร่วมกันระหว่าง agent ตอบลูกค้าและ agent ร่าง SO | ไม่มีเจ้าของ จึงเก่าเร็ว |
| Eval loop | รอบวัดผลประจำ (เช่น รายสัปดาห์) ด้วย golden set และ trace จริง | ตรวจสุขภาพประจำปี แต่ถี่กว่า | เห็นคุณภาพตกก่อนผู้ใช้บ่น | pass rate รายสัปดาห์ของ golden set 200 ข้อ | วัดแต่ไม่มีใครรับผิดชอบเมื่อคะแนนตก |

ศัพท์ที่มีในคลังแล้ว
- [[glossary#Semantic layer]]: ใหม่ในต้นฉบับนี้คือการบอกว่าควรทำใน stage scale ไม่ใช่ stage แรก
- [[glossary#Evals]] · [[glossary#Golden evaluation dataset]]
- [[glossary#Harness (agent harness / model setup)]] · [[glossary#AI gateway]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Handoff]] · [[glossary#Execution trace]] · [[glossary#Model routing]]

### ตรวจข้อเท็จจริง (สรุป · ตารางเต็มอยู่ในภาคผนวก)
- ✅ ตัวเลขในภาพสอดคล้องกันเอง เช่นงบสร้างรวม 42–82 และ pilot มี 4 ชั้นเต็มกับ 6 ชั้น lite
- ⚠️ ตัวเลขในโพสต์ไม่ตรงกับในภาพ ($250–600k เทียบกับ $215–630k)
- ⚠️ ต้นทุนทั้งหมดเป็นประมาณการของผู้เขียน ยังไม่มีแหล่งภายนอกยืนยัน

### มุมวิพากษ์
- **ใช้ไม่ได้เมื่อ**
  - งานที่ผิดไม่ได้แม้ครั้งเดียว เช่นตัวเลขที่ส่งหน่วยงานกำกับหรือการโอนเงิน กรณีนี้ต้องมี certified data และ semantic metric ก่อน pilot ใช้จริง
  - องค์กรที่ไม่มี git หรือ DWH เลย ทำให้ "ของที่มี" ยังไม่พอจะเริ่ม pilot
- **ข้อโต้แย้งที่แรงที่สุด:** ถ้าข้ามฐานไป ข้อมูลที่ไม่ตรงกันจะทำให้คนเลิกเชื่อ AI ตั้งแต่ pilot และกู้ความเชื่อคืนได้ยาก คำตอบของผู้เขียนคือให้ใช้ mart ที่เชื่อได้ไม่กี่ตัวและวัดทุกคำตอบ ซึ่งลดความเสี่ยงได้บางส่วน แต่ไม่ทั้งหมด
- **ความเห็นกับหลักฐาน:** ต้นทุนและครึ่ง FTE เป็นประสบการณ์ของผู้เขียน ไม่ใช่ผลสำรวจ
- **ผลประโยชน์ทับซ้อน:** แบรนด์บนภาพน่าจะเป็นที่ปรึกษาหรือผู้ขายบริการด้านนี้ (อนุมาน)

### AI ช่วยได้ไหม (ความเห็น)
ต้นฉบับนี้พูดถึงการสร้าง AI โดยตรง ส่วนที่ AI ช่วยงานสร้างได้มีดังนี้
- ร่าง golden set จาก trace จริง แล้วให้เจ้าของ domain ตรวจ
- จัดกลุ่มคำตอบที่พังตามสาเหตุ (เลือกแหล่งผิด · ข้อมูลเก่า · สูตรผิด)
- เสนอ DQ rule

ส่วนที่ต้องให้คนตัดสิน
- certify metric
- อนุมัติสิทธิ์

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| เก็บ trace และ eval ตั้งแต่ pilot | หัวหน้าทีม AI | ถ้าไม่ทำ จะไม่รู้ว่าต้องเติมชั้นไหน | % คำตอบที่มี trace และคะแนน (เป้า 100%) |
| เงื่อนไขก่อนขึ้น production | AI owner + security | ถ้าไม่ทำ ข้อมูลอาจรั่วเพราะยังไม่มี identity และ access | ผ่าน checklist สิทธิ์ · PII · budget · handoff |
| ใส่เวลาของคนใน domain ลงงบ | สปอนเซอร์ธุรกิจ | ถ้าไม่ทำ golden set และ metric จะเก่า แล้วคุณภาพตกเงียบ ๆ | ชั่วโมงต่อ domain ต่อเดือน (ต้องวัด baseline ก่อน) |
| SaaS หรือ open source | CIO + FinOps | SaaS ค่าใช้จ่ายโตตามการใช้ · open source มีค่าเริ่มสูงและต้องมีคนดูแล | ต้นทุนต่อคำถามในปีที่ 1–3 |

### คำถามสำหรับประชุมพรุ่งนี้
1. AI pilot ที่ทำอยู่ มีกี่ % ของคำตอบที่มี log และคะแนน
2. ถ้าเปิดให้ทุกคนใช้พรุ่งนี้ ชั้นไหนที่ยังไม่มี (สิทธิ์ · PII · ความจำ · การส่งต่อให้คน)
3. ใครในแต่ละ domain ดูแล golden set และ metric และได้ตัดภาระงานอื่นออกไปแล้วหรือยัง
4. ค่าใช้จ่ายต่อเดือนที่คาดใน production คือเท่าไร และถึงจุดไหนจึงควรทำ gateway cache

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
บริษัทจัดจำหน่ายสินค้าอุปโภค พนักงาน 800 คน
- **Pilot (ทีมขาย 20 คน):** assistant ตอบคำถามยอดขายจาก mart 3 ตัวที่ฝ่ายการเงินกระทบยอดแล้ว และเอกสารนโยบายใน git ทุกคำตอบมี trace และมี golden set 50 ข้อ
- **Production (ผู้ใช้ทุกคน):** ฝ่ายบัญชีและคลังได้ knowledge base ของตัวเองบน wiki กลางผ่าน MCP มีสิทธิ์ตามแผนก ปิดข้อมูลลูกค้าก่อนส่งให้โมเดล และส่งต่อให้คนเมื่อคำถามเกินขอบเขต
- **Scale:** ทำ semantic layer สำหรับ metric 20 ตัวที่มีเจ้าของ domain มี routing แยกคำถามเชิงตัวเลขไป semantic layer และคำถามเชิงนโยบายไปเอกสาร และรายงาน pass rate ทุกวันจันทร์

### เชื่อมโยง
- [[2026-11-30-fde-decision-making-framework]] — กรอบตัดสินใจ 8 ขั้นของ FDE พร้อมด่านก่อนสร้างและก่อนขึ้นจริง
- [[2026-11-24-data-governance-14-topics-ai-era]] — semantic layer (B2) และ certified core (B1) ต้องมี owner (A3) ภาพนี้เลื่อนไปทำใน stage scale ด้วยเหตุผลเดียวกัน
- [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — ชั้นของ agent อีกแบบหนึ่ง
- [[2026-11-20-enterprise-ai-gateway-architecture]] — gateway lite ถึงเต็ม
- [[2026-11-23-nine-ai-concepts-before-buying]] — harness · evals · MCP
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — ทำไม pilot ไม่ถึง production
- [[2026-11-12-context-ontology-semantic-layer]] — สามชั้นความหมาย
- [[2026-11-24-fifteen-ai-layers-what-breaks]] — รายละเอียด 15 ชั้น: ทำอะไร ขาดแล้วพัง เสร็จเมื่อ และต้นทุนรายชั้น

## ทบทวนความจำ
1. Pilot ทำกี่ชั้นเต็ม กี่ชั้น lite → 4 เต็ม (Model, System prompt, Traces, Evals) และ 6 lite
2. ทำไมไม่ทำ semantic layer ก่อน → ต้องมีเจ้าของ metric ในทุก domain ซึ่งช้า
3. Stage ไหนค่าดูแลกระโดดมากที่สุด → Production (+$142–465k/ปี)
4. ต้นทุนที่งบ AI ไม่ได้นับคืออะไร → เวลาของคนใน domain ราวครึ่ง FTE ต่อ domain
5. Gateway ใน stage scale เพิ่มอะไร → cache และ routing เมื่อค่าใช้จ่ายเกินราว $3k ต่อเดือน

---
- [[2026-12-01-nine-ai-pilot-debts-fde]] — ลำดับสร้างจาก pilot ถึง scale ตรงกับหนี้กลุ่ม Integration
- [[2026-12-03-internal-fde-team-six-layers]] — จาก pilot ถึง production
- [[2026-12-07-ai-first-architecture-five-layers]] — ตอบสิ่งที่ภาพนี้ไม่บอก: สร้างชั้นไหนก่อนตาม pilot → production → scale
- [[2026-12-08-ten-ai-product-decision-frameworks]] — หลังตัดสินว่าจะสร้าง ลำดับจาก pilot ไป production
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — ต้นทุนซ่อนคือเวลาคนใน domain
- [[2026-12-13-eight-key-roles-ai-transformation]] — ลำดับการสร้าง AI
- [[2026-12-14-rip-saas-agentic-as-a-service]] — ลำดับจาก pilot ถึง scale
- [[2026-12-14-ai-pilot-vs-actual-implementation]] — ลำดับการสร้างจาก pilot สู่ production และ scale (ตอบช่องว่างเรื่องลำดับของภาพนี้)
- [[2026-12-16-industrial-ai-four-levels-build-from-bottom]] — ลำดับการสร้าง AI จาก pilot สู่ production
- [[2026-12-16-ai-adoption-strategy-framework-six-columns]] — ลำดับสร้าง AI จาก pilot ถึง scale

## ภาคผนวก

### ข้อความจากภาพ
**หัวเรื่อง:** In what order do you build AI?
**รอง:** Ship small, test and learn, add the next layers
**มุมขวาบน:** Hybrid: open source + SaaS for a 500-person marketplace, in-house EU engineers. Rough estimates.

**STAGE 1 · Pilot** — one team on real tasks, every answer traced and tested
- ชั้น (บน → ล่าง)
  - Feedback (จาง เส้นประ)
  - **Evals**, **Traces**
  - Gateway lite, Filter lite (เส้นประ)
  - Identity + access (จาง)
  - Channel lite, MCP & skills hub lite (เส้นประ)
  - Memory (จาง)
  - Harness lite (เส้นประ)
  - Data quality, Semantic layer (จาง)
  - Knowledge base lite (เส้นประ)
  - **System prompt**, **Model**
- รายการ
  - Answers come from the team's docs in git
  - Traces and evals: every answer logged and scored
  - Team chat assistant with DWH and BI access
  - Gateway lite: keys, call log, injection rules
- build this stage $10–20k · support $40–99k/yr

**STAGE 2 · Production** — all users, with access rights and memory
- ชั้นเน้น: Gateway, Filter, Identity + access, Channel + handoff, MCP & skills hub, Memory, Harness, Knowledge base (ที่เหลือจาง)
- รายการ
  - Domain and team knowledge bases, LLM wiki via MCP
  - Full agent loop, tool catalog with access rights
  - Memory, PII masking, budgets, handoff to a person
  - Eval skills: teams test their own agents
- build this stage $18–34k · support +$142–465k/yr

**STAGE 3 · Scale** — numbers match the reports, costs under control
- ชั้นเน้น: Feedback (บนสุด เขียวเข้ม), Gateway, Data quality, Semantic layer, Knowledge base (ที่เหลือจาง)
- รายการ
  - Knowledge routing: the right source for each session
  - Semantic layer and data quality: trusted numbers
  - Gateway: cache and routing past ~$3k/mo
  - Eval loop: weekly pass rate on golden sets and traces
- build this stage $14–28k · support +$32–66k/yr

**ท้ายภาพ:** All 3 stages: build $42–82k · support at full scale $215–630k/yr
**footer:** stop token · COMMON SENSE AI · โลโก้สี่เหลี่ยมดำมีจุดเขียว

### โครงสร้างภาพ
- **รูปแบบ:** ภาพเป็นแบบ 3 คอลัมน์ เรียงตามเวลา แต่ละคอลัมน์มีกองชั้น isometric ที่มี 15 ชั้นเท่ากัน
- **ความหมายของรูปทรง**
  - สีเข้มทึบ = ทำเต็มใน stage นั้น
  - เส้นประ = lite
  - จาง = ยังไม่ทำ หรือทำแล้วใน stage ก่อน
- **ความหมายของสี**
  - เขียวเข้ม = ข้อมูลและความรู้
  - เขียวอ่อนหรือเหลือง = ชั้นควบคุม (gateway, filter, identity)
  - เทา = model
- **ทางอ่าน:** อ่านจากซ้ายไปขวา ข้อความสำคัญอยู่ในบรรทัดต้นทุนรวมด้านล่าง
- **สิ่งที่ภาพให้เพิ่มจากโพสต์:** ภาพบอกได้ว่าแต่ละ stage ทำชั้นไหนบ้าง และราคาของแต่ละ stage ซึ่งโพสต์บอกแค่ยอดรวม

### ตรวจข้อเท็จจริง (24 พ.ย. 2026)
| ข้อความ | ผล | หมายเหตุ |
|---|---|---|
| Pilot: 4 ชั้นเต็ม 6 ชั้น lite | ✅ นับจากภาพตรงกัน | — |
| รวมงบสร้าง $42–82k | ✅ 10+18+14 = 42 · 20+34+28 = 82 | — |
| รวมค่าดูแล $215–630k | ⚠️ คำนวณได้ 214–630 | ต่าง 1 น่าจะเกิดจากการปัดเศษ |
| โพสต์: "about $80k to build, $250–600k a year" | ⚠️ ไม่ตรงกับภาพ | $80k เป็นปลายบน ส่วน $250–600k เป็นช่วงที่แคบกว่าในภาพ |
| ครึ่ง FTE ต่อ domain | ⚠️ ยังไม่ได้ตรวจ | เป็นความเห็นของผู้เขียน |
| SaaS โตตามการใช้ / open source เริ่มสูงแต่คงที่ | ⚠️ เป็นหลักทั่วไป | ไม่มีตัวเลขยืนยัน |
| ตัวเลขทั้งหมดเป็น "Rough estimates" ของวิศวกร EU | ✅ ระบุไว้บนภาพ | ไม่ควรนำไปใช้กับค่าแรงในไทยโดยตรง |
