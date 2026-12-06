---
title: Enterprise Architecture & Technology Blueprint — จาก 400 แอป สู่เครื่องมือสร้างมูลค่าที่วัดได้
date: 2026-12-01
source: ภาพ "Enterprise Architecture & Technology Blueprint" (Target State 2030) และโพสต์ประกอบ · ผู้เขียนไม่ระบุในข้อความที่ได้รับ · ตัวเลขทั้งหมดผู้เขียนระบุว่าเป็นเป้าเพื่อวางแผน (illustrative) ต้องประเมินจริงก่อน
type: framework
tags: [#enterprise-architecture, #application-rationalization, #technical-debt, #ADR, #value-engineering, #EA-governance]
---

# Enterprise Architecture & Technology Blueprint — จาก 400 แอป สู่เครื่องมือสร้างมูลค่าที่วัดได้

**Infographic:** [ea-technology-blueprint-infographic.html](../assets/ea-technology-blueprint-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ea-technology-blueprint-replica.html](../assets/ea-technology-blueprint-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** องค์กรส่วนใหญ่ไม่ได้ขาดเอกสาร architecture แต่ขาดการผูกการตัดสินใจทาง architecture เข้ากับตัวเลขทางการเงิน blueprint ที่ดีจึงต้องไล่ตั้งแต่สำรวจสิ่งที่มี จนถึงวัดว่าแต่ละการตัดสินใจสร้างหรือเผาเงินเท่าไร

**ภาพเปรียบ:** เหมือนบ้านที่ต่อเติมมา 20 ปี มีพิมพ์เขียวครบทุกห้อง แต่ไม่มีใครรู้ว่าค่าไฟเดือนละหมื่นมาจากห้องไหน แอร์เครื่องไหนซ้ำกัน และท่อไหนจะแตกปีหน้า พิมพ์เขียวจึงมีค่าเมื่อบอกได้ว่ารื้ออะไรแล้วประหยัดเท่าไร

**จำ 3 ข้อ**
1. **รู้ว่ามีอะไร ก่อนจะลดอะไร:** สำรวจแอป ระบบ การเชื่อมต่อ และผูกกับ capability ธุรกิจ จะเห็นทั้งแอปซ้ำและช่องว่าง (หัวข้อ 1–4)
2. **คุมการตัดสินใจ ไม่ใช่แค่คุมเอกสาร:** governance, มาตรฐานเทคโนโลยี, repository และ ADR ทำให้ทุกการเลือกเทคโนโลยีมีเหตุผล ตามรอยได้ และมีข้อยกเว้นที่อนุมัติ (หัวข้อ 5, 6, 8, 9)
3. **ทำให้หนี้และมูลค่าเป็นตัวเงิน:** technical debt คิดเป็นบาท และ value engineering ผูก architecture กับ ROI, NPV และ EBITDA (หัวข้อ 7, 10)

**คำช่วยจำ:** "รู้ของ · คุมเลือก · คิดเป็นเงิน"

**ภาพรวมเป็นขั้นตอน:** Current-state discovery → capability-to-application mapping → target-state → standards + governance + ADR → technical debt plan → value engineering 3 ปี (M1 baseline 3 เดือน → M5 เต็มเป้า 36 เดือน)

**Think on Your Feet (60–90 วินาที)**
> หลายองค์กรมีแอปเป็นร้อย ใช้เงิน IT ปีละหลายร้อยล้าน แต่ถ้าถามว่าเงินก้อนไหนสร้างมูลค่า ก้อนไหนเผาทิ้ง แทบไม่มีใครตอบได้ ปัญหาไม่ใช่ไม่มี architecture แต่ architecture ไม่ได้ผูกกับเงิน **อย่างแรก** ต้องรู้ว่ามีอะไร สำรวจแอปทั้งหมดแล้วผูกกับ capability ธุรกิจ จะเห็นทันทีว่า capability ไหนมีแอปซ้ำกันสามสี่ตัว **อย่างที่สอง** คุมการตัดสินใจ มีมาตรฐานเทคโนโลยี มีบอร์ดที่ตัดสินข้อยกเว้น และบันทึกทุกการตัดสินใจสำคัญเป็น ADR **อย่างที่สาม** ทำทุกอย่างให้เป็นตัวเงิน technical debt เท่าไร ลดได้เท่าไร ปีไหนเห็นผล ถ้าทำครบ architecture จะกลายเป็นเครื่องมือคุมเศรษฐศาสตร์ขององค์กร ไม่ใช่แค่แผนผังระบบ

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เลือก capability หนึ่งตัว เช่น การเงิน แล้วนับว่ามีแอปกี่ตัวที่ทำงานซ้ำกัน ใครเป็นเจ้าของ และค่าใช้จ่ายรวมต่อปีเท่าไร ตัวเลขนี้คือ baseline แรกของ value engineering

**⚠️ ข้อควรระวัง**
- ตัวเลขในภาพเป็นเป้าตัวอย่าง ผู้เขียนเองบอกว่าต้องประเมินจริง และบางตัวไม่สอดคล้องกัน: ลดต้นทุน IT 20–30% จาก 5% ของรายได้ ให้ EBITDA ราว 100–150 bps ไม่ถึง 300–500 bps ที่ภาพอ้าง ส่วนที่เหลือต้องมาจากรายได้หรือผลิตภาพ ซึ่งภาพไม่ได้แสดงกลไก
- ภาพเป็นมุมของที่ปรึกษาที่ขายงาน EA transformation ใช้เป็นแผนที่หัวข้อได้ แต่อย่าใช้ตัวเลขเป็น benchmark

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
EA ขององค์กรบอกได้จริงไหมว่าเงิน IT สร้างมูลค่าตรงไหนและรั่วตรงไหน และ blueprint ที่ทำให้ตอบได้ต้องครอบคลุมเรื่องอะไรบ้าง

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| องค์กรมีเอกสาร EA มาตรฐาน และรายการแอปอยู่แล้ว แต่ต้นทุนยังเพิ่ม | ของที่มีเป็นแค่สมุดรายการ ยังไม่ใช่เครื่องมือตัดสินใจ |
| ปัญหาไม่ใช่ไม่มี architecture แต่ไม่มีมูลค่าที่ขับด้วย architecture | ตรงกับ value realization ในโน้ตแปดเฟือง |
| blueprint ต้องครอบคลุม 10 มิติ | 10 มิตินี้เรียงเป็นวงจร: รู้ → ออกแบบ → คุม → วัด |
| เป้าตัวเลขเป็นเป้าเพื่อวางแผน ต้องประเมินจริง | ผู้เขียนยอมรับเอง ควรใช้ตัวเลขเป็นตัวอย่างโครงสร้าง ไม่ใช่สัญญา |
| EA ไม่ได้ออกแบบเทคโนโลยีอย่างเดียว แต่ออกแบบเศรษฐศาสตร์ขององค์กร | EA ต้องพูดภาษา CFO ได้ (ต้นทุน หนี้ มูลค่า) |

### 10 หัวข้อ จัดเป็น 4 กลุ่ม
| กลุ่ม (ตีความ) | หัวข้อ | ผลลัพธ์ที่ควรได้ |
|---|---|---|
| รู้ว่ามีอะไร | 2 Current-State Discovery · 4 Capability-to-Application Mapping · 8 EA Repository | inventory แอป ระบบ interface ที่เชื่อถือได้ + แอปต่อ capability |
| ออกแบบปลายทาง | 1 EA Transformation · 3 Target-State EA | ภาพ target state ที่ผูกกับเป้าธุรกิจ |
| คุมการตัดสินใจ | 5 EA Governance · 6 Technology Standards · 9 ADR | มาตรฐาน สิทธิ์ตัดสินใจ ข้อยกเว้นที่มีบันทึก |
| คิดเป็นเงิน | 7 Technical Debt Assessment · 10 EA Value Engineering | หนี้เป็นบาท แผน 3 ปี และผลประโยชน์ที่วัดได้ |

### ภาพ target state 9 ชั้น (จากภาพ)
Business (เป้าองค์กร) → Capability (6 กลุ่ม) → Process (Lead-to-Revenue · Procure-to-Pay · Order-to-Cash · Record-to-Report · Hire-to-Retire · Plan-to-Produce) → Application (ERP · CRM · SCM · HCM · legacy ที่ปรับแล้ว · SaaS) → Integration (API management · iPaaS · ESB เท่าที่จำเป็น · EDI/B2B) → Data & AI (lakehouse · MDM · GenAI/agentic · data governance) → Security & resilience (Zero Trust · IAM/PAM · BCP/DR · compliance) → Operations (ITSM · SRE/AIOps · FinOps · SLO)

### ตัวเลขหลักในภาพ (เป้าตัวอย่าง)
| เรื่อง | ปัจจุบัน | เป้า 2030 |
|---|---|---|
| จำนวนแอป | 400 | 240 (−40%) |
| ต้นทุน IT ต่อรายได้ | 5.0% | 3.5% (−1.5 จุด) |
| Technical debt | $42M (42% ของงบ IT $100M) | $25M (−40%) |
| Time to market | 6–9 เดือน | 2–3 เดือน |
| Change failure rate | 18% | <8% |
| MTTR | 6.0 ชม. | 2.5 ชม. |
| Architecture compliance | 68% | ≥95% |
| EA maturity เฉลี่ย 10 มิติ | 2.5 / 5 | 4.6 / 5 |
| ผลประโยชน์ต่อปี | — | $40M |

สัดส่วน technical debt: legacy apps 40% · customisation 25% · integration complexity 15% · infrastructure เก่า 10% · คุณภาพข้อมูลและโค้ด 10%

### ห้าเลนส์
**Business**
- ถามได้ว่าเงิน IT ต่อ capability เท่าไร และ capability ไหนแบกแอปซ้ำ
- การลดแอป 40% คือการลดค่า license, ค่าดูแล และความเสี่ยงพร้อมกัน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: CFO เห็นงบ IT เป็นการลงทุนต่อ capability ไม่ใช่ก้อนเดียว

**Process**
- ทุกการเลือกเทคโนโลยีผ่าน ADR: ปัญหา → ทางเลือก → trade-off → การตัดสิน → ทบทวน
- ข้อยกเว้นจากมาตรฐานต้องมีคนอนุมัติและวันหมดอายุ
- ถ้าทำได้: ข้อยกเว้นที่ไม่ได้อนุมัติต่ำกว่า 10% (ตามเป้าในภาพ)

**People**
- governance 5 ชั้น ตั้งแต่บอร์ดจนถึงทีม delivery แต่ละชั้นมีหน้าที่ชัด
- architect ต้องคุยภาษาการเงินได้
- ถ้าทำได้: ทีม delivery รู้ว่ามาตรฐานไหนบังคับ ไม่ต้องถามทุกครั้ง

**Technology**
- มาตรฐานเทคโนโลยี 8 โดเมน (cloud, container, integration, data & AI, security, DevOps, observability, ITSM) แต่ละโดเมนมีเป้าวัดได้
- repository เป็นแหล่งข้อมูลเดียว ไม่ใช่ Visio กระจาย
- ถ้าทำได้: ตอบได้ในนาทีเดียวว่าแอปไหนใช้ข้อมูลลูกค้า และหยุดแล้วกระทบอะไร

**Life**
- บ้านที่ต่อเติมมาหลายรอบ ไม่ต้องรื้อทั้งหลัง แต่ต้องรู้ว่าท่อไหนจะแตกก่อน
- ถ้าทำได้: ใช้เงินซ่อมกับจุดที่คุ้มที่สุดก่อน

### ศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | เชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Architecture value engineering | การผูกการตัดสินใจทาง architecture กับผลทางการเงิน (ROI, NPV, EBITDA) และวัดผลจริงตามแผน | เหมือนประเมินราคาก่อนรีโนเวตบ้าน ว่ารื้อห้องไหนแล้วค่าไฟลดเท่าไร | ทำให้งบ IT เป็นการลงทุนที่ตามผลได้ | ปลดแอปซ้ำ 3 ตัว ประหยัดค่า license และคนดูแลปีละ X บาท | ใช้เป้าตัวอย่างเป็น baseline |
| EBITDA basis points (bps) | 1 bps = 0.01% ของรายได้ ใช้วัดการเปลี่ยนของ EBITDA margin | ลดต้นทุน 1% ของรายได้ = 100 bps | สื่อสารผลกับ CFO และบอร์ด | IT cost 5% → 3.5% ของรายได้ = 150 bps | อ้าง bps เกินกว่าต้นทุนที่ลดได้จริง |

ศัพท์ที่มีอยู่แล้ว: [[glossary#Technical debt]] (เพิ่ม: คิดเป็นเงินและแยกที่มา 5 กลุ่ม) · [[glossary#Architecture Decision Record (ADR)]] (เพิ่ม: เป้าวัดผล ADR เช่น ตัดสินใจสำคัญถูกบันทึก 100%) · [[glossary#Application portfolio rationalization]] · [[glossary#Architecture repository]] · [[glossary#SLO / FinOps]] · [[glossary#Capability maturity model (CMMI)]]

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| ADR เป็นแนวปฏิบัติที่มีที่มาชัด | ✅ ยืนยัน: Michael Nygard เสนอ ADR ในบทความ "Documenting Architecture Decisions" พ.ย. 2011 | [Cognitect blog](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [Martin Fowler](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html) |
| technical debt 42% ของงบ IT เป็นระดับที่เป็นไปได้ | ℹ️ บริบท: CIO ในการสำรวจของ McKinsey (2020, 50 CIO ธุรกิจการเงินและเทค) ประเมิน tech debt 20–40% ของมูลค่า technology estate ก่อนค่าเสื่อม ไม่ใช่ % ของงบประจำปี จึงเทียบตรงกันไม่ได้ | [McKinsey](https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/tech-debt-reclaiming-tech-equity) |
| ตาราง EA maturity: เฉลี่ย 2.5 → 4.6, gap 2.1, % = current ÷ 5 | ✅ เลขคณิตถูก ทุกแถว (เช่น 2.8 → 4.5 = 56%, gap 1.7) ค่าเฉลี่ย 10 แถว = 2.50 และ 4.57 | คำนวณจากภาพ |
| Technical debt $42M ลด 40% เหลือ ~$25M และสัดส่วน 5 กลุ่มรวม 100% | ✅ เลขคณิตถูก (42 × 0.6 = 25.2) | คำนวณจากภาพ |
| Change failure rate 18% → <8% = −58% | ⚠️ เลขคณิตได้ −56% (MTTR 6.0 → 2.5 ชม. ได้ −58% ถูก) | คำนวณจากภาพ |
| ลดต้นทุน IT 20–30% → EBITDA +300–500 bps | ⚠️ ไม่สอดคล้อง: IT cost 5% ของรายได้ ลด 20–30% ได้ 100–150 bps ส่วนที่เหลือต้องมาจากรายได้หรือผลิตภาพซึ่งภาพไม่แสดงกลไก | คำนวณจากภาพ |
| จำนวนแอป 400 → 240 (−40%) vs ตารางตัวอย่าง 232 → 143 (−38%) | ℹ️ ตารางเป็นตัวอย่างบางส่วน ตัวเลขไม่ต้องตรงกัน แต่ Business Impact บอกลดหนี้ 25–40% ขณะที่ส่วนอื่นบอก 40% และ compliance เป้า ≥95% vs ≥90% ที่แถบล่าง | คำนวณจากภาพ |

### มุมวิพากษ์
- **เป้าตัวเลขสวยเกินกลไก:** revenue +15–25% และ NPS +20 จุด ไม่มีเส้นโยงจาก architecture ไปถึง ภาพแสดงว่าทำอะไร แต่ไม่แสดงว่าทำไมจึงได้ตัวเลขนั้น
- **ภาพหนาแน่นเกินใช้สื่อสาร:** มีกว่า 100 กล่อง เหมาะเป็นแผนที่สำหรับทีม EA ไม่เหมาะเปิดในห้องบอร์ด (ความเห็น)
- **มาตรฐานเทคโนโลยีระบุชื่อผู้ขาย** (Snowflake, MuleSoft, ServiceNow ฯลฯ) ซึ่งเปลี่ยนตามองค์กร ควรอ่านเป็นตัวอย่าง
- **ข้อโต้แย้งที่แรงที่สุด:** โปรแกรม EA 3 ปีขนาดนี้ใช้คนและเงินมาก องค์กรไทยขนาดกลางอาจได้ผลเร็วกว่าถ้าเริ่มจาก capability เดียวที่แพงที่สุด แล้วขยายตามผล (ความเห็น · ตรงกับ capability-to-pilots)
- **ช่องว่างยุค AI:** มี GenAI/agentic ในชั้น data แต่ไม่มี agent เป็นผู้ทำงานในชั้น process, ไม่มี runtime control และ evals (ดู [[2026-12-01-ea-bpm-principles-in-ai-era]])

### AI fit
**สั้น ๆ:** ช่วยได้มากในงาน "รู้ว่ามีอะไร" และ "เขียนเอกสาร" แต่การตัดสินใจและตัวเลขทางการเงินยังต้องเป็นคน (ความเห็น)

| งาน | AI ช่วยได้ไหม | อย่างไร | ระวัง |
|---|---|---|---|
| Discovery และ repository | ช่วยมาก | อ่าน config, log, เอกสาร แล้วร่าง inventory และ dependency | ต้องยืนยันกับเจ้าของระบบ |
| Capability-to-app mapping | ช่วยได้ | จัดแอปเข้า capability ร่างแรก | ชื่อ capability ต้องคงที่ |
| ADR | ช่วยร่าง | สรุปทางเลือกและ trade-off | คนต้องเป็นผู้ตัดสินและลงชื่อ |
| Technical debt เป็นเงิน | ช่วยบางส่วน | วิเคราะห์โค้ดและอายุระบบ | ต้นทุนแก้ต้องประเมินโดยทีมจริง |
| Value engineering | ไม่ควรให้ AI ตัดสิน | ช่วยคำนวณ scenario | baseline ต้องวัดจริง |

**สัญญาณเตือน:** ร่าง inventory จาก AI ถูกใช้ตัดสินปลดระบบโดยไม่มีเจ้าของยืนยัน

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ทำ inventory แอปผูกกับ capability ภายใน 3 เดือน | Head of EA | ถ้าไม่ทำ ลดแอปไม่ได้เพราะไม่รู้ว่าซ้ำอะไร | % แอปที่มีเจ้าของและ capability (ต้องวัด baseline ก่อน) |
| ตั้ง ADR สำหรับการตัดสินใจเทคโนโลยีที่เกินงบหรือข้ามแผนก | CIO + EA Review Board | ถ้าไม่ทำ เลือกเทคโนโลยีตามผู้ขาย vendor lock-in | % การตัดสินใจสำคัญที่มี ADR |
| คิด technical debt เป็นบาท แยก 5 กลุ่ม | EA + Finance | ถ้าไม่ทำ หนี้ไม่เคยถูกจัดงบแก้ | หนี้เป็นบาท และ % ที่มีแผนแก้ |
| ผูกโครงการ IT ทุกตัวกับ capability และ value driver ก่อนอนุมัติ | CFO + CIO | ถ้าไม่ทำ งบ IT โตปีละ 12–15% ตามภาพ | % งบที่ตามรอยถึง capability ได้ |

### คำถามสำหรับประชุมพรุ่งนี้
1. เรามีแอปทั้งหมดกี่ตัว และกี่ตัวที่รู้เจ้าของ
2. capability ไหนมีแอปซ้ำมากที่สุด
3. การตัดสินใจเทคโนโลยีครั้งล่าสุดที่เกิน 10 ล้านบาท มีบันทึกเหตุผลไหม
4. technical debt ของเราคิดเป็นเงินเท่าไร ใครประเมิน
5. งบ IT ต่อรายได้ของเราเท่าไร และเทียบกับปีก่อนอย่างไร

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
บริษัทค้าปลีกไทยมี SAP เป็น ERP หลัก มีระบบ POS 2 ยี่ห้อจากการควบรวม มีแอป loyalty 3 ตัวจากแคมเปญต่างปี และมี Excel macro ที่ฝ่ายบัญชีใช้กระทบยอด
- **รู้ว่ามีอะไร:** inventory พบแอป 180 ตัว ผูกกับ capability ได้ 120 ตัว อีก 60 ตัวไม่มีเจ้าของ
- **คุมการเลือก:** ตั้ง ADR ว่าจะรวม loyalty เหลือ 1 ตัว พร้อมเหตุผลและข้อยกเว้นสำหรับแบรนด์ที่มีสัญญาค้าง
- **คิดเป็นเงิน:** หนี้จาก POS สองยี่ห้อคิดเป็นค่าดูแลซ้ำและค่าต่อเชื่อม แล้วจัดลำดับแก้ตาม capability ที่กำไรต่อสาขาพึ่ง
ทั้งหมดเป็นตัวอย่างสมมติ ไม่ใช่ข้อมูลของบริษัทใด

### เล่าต่อ
- **คนในครอบครัว:** บริษัทมีโปรแกรมเยอะเกิน หลายตัวทำงานเดียวกัน งานนี้คือนับของ เก็บของซ้ำ แล้วบอกว่าประหยัดได้เท่าไร
- **ทีม:** ก่อนขอซื้อระบบใหม่ ให้เช็ก repository ก่อนว่ามีตัวที่ทำได้อยู่แล้วไหม แล้วเขียน ADR สั้น ๆ
- **ผู้บริหาร:** EA ควรรายงานเป็นเงิน: หนี้เทคนิคเท่าไร ลดได้เท่าไร ปีไหน ไม่ใช่รายงานจำนวนแผนผัง

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **ต้องทำครบ 10 หัวข้อไหม** — ไม่ต้องพร้อมกัน เริ่มที่ inventory กับ capability mapping เพราะทุกหัวข้ออื่นใช้ข้อมูลนี้
2. **ตัวเลข 300–500 bps เชื่อได้ไหม** — ผู้เขียนบอกเองว่าเป็นเป้าตัวอย่าง และเลขคณิตจากต้นทุน IT อย่างเดียวได้ราว 100–150 bps ต้องประเมินจากข้อมูลจริง
3. **ADR ต่างจากเอกสารออกแบบอย่างไร** — ADR บันทึกการตัดสินใจหนึ่งเรื่อง สั้น มีทางเลือกที่ไม่เลือกและเหตุผล ใช้ย้อนดูได้ว่าทำไม
4. **องค์กรขนาดกลางควรเริ่มยังไง** — เลือก capability ที่แพงที่สุดหนึ่งตัว ทำ inventory, หนี้เป็นเงิน และ ADR ในตัวนั้นก่อน แล้ววัดผล

## ทบทวนความจำ
1. 10 หัวข้อจัดเป็นกี่กลุ่ม อะไรบ้าง → 4 กลุ่ม: รู้ว่ามีอะไร · ออกแบบปลายทาง · คุมการตัดสินใจ · คิดเป็นเงิน
2. ADR มีห้าขั้นในภาพอะไรบ้าง → ปัญหา → ทางเลือก → trade-off → การตัดสินและเหตุผล → ลงมือและทบทวน
3. technical debt ในภาพมาจากอะไรมากที่สุด → legacy applications 40% ตามด้วย customisation 25%
4. ทำไม 300–500 bps น่าสงสัย → ลด IT cost 20–30% จาก 5% ของรายได้ ได้ราว 100–150 bps เท่านั้น
5. เริ่มพรุ่งนี้ได้อย่างไร → เลือก capability หนึ่งตัว นับแอปซ้ำ เจ้าของ และค่าใช้จ่ายต่อปี

## เชื่อมโยง
- [[2026-11-13-enterprise-app-modernization-blueprint]] — blueprint คล้ายกัน เน้น 7R และฐานกลางร่วม โน้ตนี้เพิ่ม ADR, maturity และ value engineering
- [[2026-11-30-layered-ea-meta-objects-90-day-sprint]] — repository ไม่ต้องครบ 91 วัตถุ เลือกที่ใช้จริง
- [[2026-11-30-ea-team-50-operational-mechanisms]] — กลไกทีม EA ที่ทำให้ governance ห้าชั้นในภาพทำงาน
- [[2026-12-01-strategy-to-pilots-capabilities-value-streams]] — วิธีเริ่มเล็กจาก capability heat map แทนโปรแกรมใหญ่ 3 ปี
- [[2026-11-30-ai-governance-vs-ai-control-plane]] — ADR และมาตรฐานคือ governance ยังขาดชั้นบังคับใช้ตอนระบบทำงาน
- [[2026-12-01-gears-of-business-value]] — value engineering คือเฟืองสุดท้าย value realization
- [[2026-11-17-ea-decision-ready-advice]] — ADR ทำให้คำแนะนำของ EA พร้อมให้ตัดสินใจ
- [[2026-11-23-board-questions-architecture-spectrum]] — คำถามที่บอร์ดใช้ถาม EA
- [[2026-12-01-ea-bpm-principles-in-ai-era]] — กรอบนี้อยู่กลุ่ม "เปลี่ยนวิธีทำ": ต้องเติม agent, runtime control และ evals

---
- [[2026-12-01-five-ways-assess-ea-maturity]] — value engineering คือฝั่งผลลัพธ์ที่ต้องวางคู่กับคะแนน maturity

## ภาคผนวก

### ข้อความจากภาพ
**ชื่อ:** Enterprise Architecture & Technology Blueprint · Designing the Architecture that Powers Business Transformation, Agility and Measurable Value · **Target State (2030):** A Simplified, Scalable, Secure, Integrated, AI-Native & Cost-Optimised Enterprise

**The 10 Core Topics in this Series (Coverage):** 1 EA Transformation (Capability Blueprint) → 2 Current-State EA Discovery (Inventory & Dependencies) → 3 Target-State EA (Scalable & Integrated) → 4 Capability-to-Application Mapping (Gaps & Redundancies) → 5 EA Governance (Standards & Rights) → 6 Technology Standards (Diversity & Fragmentation) → 7 Technical Debt Assessment (Cost & Risk) → 8 EA Repository (Technology Intelligence) → 9 Architecture Decision Records (ADR) → 10 EA Value Engineering (Financial Outcomes)

**Real-Time Business Problems (Typical Enterprise):** Fragmented & Complex IT Landscape (400+ applications, 30–40% functional overlap) · High Technology Cost ($100M annual IT spend, 12–15% YoY increase) · Legacy & Technical Debt (120 mission-critical legacy apps, 40% >10 years old) · Integration & Data Silos (650+ interfaces, 150 undocumented) · Slow Digital Delivery (time to market 6–9 months, change failure rate 18%) · Architecture Inconsistency · Limited Reuse & Duplication · Unclear Technology Decisions (vendor lock-in risk) · Poor Visibility & Control · Low Business Value Realisation

**Solutions:** capability-driven EA · complete discovery · rationalise, standardise, modernise · EA governance, standards, ADR · measure and reduce technical debt · EA repository · connect decisions to ROI/NPV · reusable, secure, cloud-native, AI-ready platforms

**Business Impact (Illustrative Targets):** 20–30% lower IT cost · 50–70% faster time to market · 300–500 bps EBITDA · 40–60% higher productivity · 99.95%+ availability · 25–40% technical debt reduction

**Target State – End-to-End Blueprint:** Business Strategy → Capabilities → Processes → Applications → Data → Platforms → Cloud → AI → Security → Operations (9 ชั้นตามที่สรุปข้างบน) · Corporate objectives: revenue +15–25%, EBITDA +300–500 bps, cost −20–30%, NPS +20 pts, innovation 50–70% faster

**Business Capability to Application Mapping (Sample):** 5–6 แถว รวม 232 → 143 แอป (−38%) · action: consolidate, rationalise, platform, standardise · ตัวเลขบางแถว [อ่านไม่ออก]

**Three-Year Architecture Value Engineering:** Year 1 Foundation & Visibility · Year 2 Modernise & Integrate · Year 3 Optimise & Innovate · 7 workstream (EA governance, app rationalisation 400 → 240, cloud & platform, integration & API, data & AI, technical debt $42M → $25M, value realisation → $40M full run rate) · Milestones M1 EA baseline (3 เดือน) · M2 target EA (6) · M3 1st value (12) · M4 70% modernised (24) · M5 target state & full benefits (36)

**EA Maturity Assessment:** 10 มิติ (Business-IT alignment, application portfolio, data & analytics, integration & APIs, cloud & platforms, security & resilience, architecture governance, standards & reuse, operational excellence, value realisation) · เฉลี่ย 2.5 → 4.6 · 50% · gap 2.1

**Technology Standards:** cloud · containers · integration · data & AI · security · DevOps · observability · ITSM พร้อมเป้า (>90% workloads on cloud ฯลฯ)

**Architecture Decision Records:** Problem → Options → Trade-offs (risk/cost/value) → Decision & rationale → Implementation & review · Benefits: 100% critical decisions recorded · <10% unapproved deviations · >90% traceability · 25–40% faster delivery · >95% audit & compliance

**EA Governance & Decision Model (ปิรามิด 5 ชั้น):** Board/Transformation Committee → Executive Steering (CEO, CIO, CFO, COO) → EA Review Board → Architecture Working Groups → Delivery & Product Teams

**Technical Debt:** $42M (42% of IT spend) · legacy 40% · customisation 25% · integration 15% · infrastructure 10% · data & code quality 10% · เป้าลด 40% (~$25M) ใน 3 ปี

**EA Repository:** application inventory (400+) · business capabilities (50–100) · technology components & standards · integration & API catalogue (650+) · data catalogue & lineage · diagrams & patterns · ADR & governance artefacts · cost, lifecycle & health metrics

**KPI Dashboard:** 10 KPI (ดูตารางตัวเลขหลัก)

**Business Outcomes (2030):** +15–25% revenue · +300–500 bps EBITDA · −20–30% operating cost · 40–60% productivity · 50–70% faster time to market · +20 pts NPS · ≥99.95% availability · −40% technical debt · ≥90% architecture compliance · ~$40M annual benefit

### โครงสร้างภาพ
- **ประเภท:** dashboard หนาแน่นแบบ consulting poster: หัวเรื่อง → แถบ 10 หัวข้อ (chevron) → 4 คอลัมน์ → แถบผลลัพธ์ด้านล่าง
- **เส้นทางการอ่าน:** ปัญหา (ซ้าย แดง) → ทางแก้ (เขียว) → blueprint 9 ชั้น (กลาง) → ประเมินและมาตรฐาน (ขวากลาง) → governance และหนี้ (ขวาสุด) → แผน 3 ปีและ KPI (ล่าง) → ผลลัพธ์ 2030
- **จุดเน้น:** แผน 3 ปีกับ KPI dashboard คือส่วนที่เชื่อมกับเงิน
- **สิ่งที่ภาพเพิ่มจากโพสต์:** ตัวเลขทุกตัว, 9 ชั้น, maturity 10 มิติ, governance 5 ชั้น และ milestones ส่วนโพสต์เพิ่มคำยอมรับว่าเป็นเป้าตัวอย่าง

### โพสต์ประกอบ (เรียบเรียง)
ผู้เขียนถามว่า EA ขององค์กรบอกได้ไหมว่ามูลค่าเกิดหรือรั่วที่ไหน แม้จะมีเอกสารครบ ปัญหาคือไม่มีมูลค่าที่ขับด้วย architecture จึงเสนอ 10 มิติ โอกาสคือลดแอปซ้ำ ตรวจงบ IT หาเงินรั่ว ลดหนี้ รวมแพลตฟอร์ม เร่งการส่งมอบ และคุมการลงทุน เป้าตัวอย่างคือลดต้นทุน IT 20–30% ลด footprint แอป 40% ลดหนี้ 40% เร็วขึ้น 50–70% และ EBITDA +300–500 bps โดยย้ำว่าต้องประเมินจริง ปิดด้วยการชวนผู้บริหารคุย
