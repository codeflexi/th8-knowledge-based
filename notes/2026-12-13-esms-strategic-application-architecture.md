---
title: ESMS Post 12 — application ของระบบบริหารกลยุทธ์ต้องทำงานด้วยกัน ไม่ใช่แค่อยู่ด้วยกัน
source: Infographic + LinkedIn post "Enterprise Strategy Management Series Post 12 of 20 — What applications does the strategy management system need to function effectively?" — Gaitsewe Lenepa (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#strategy-management, #application-architecture, #esms, #integration]
related: [[2026-12-13-esms-strategic-technology-architecture]], [[2026-11-19-strategic-information-architecture]], [[2026-11-19-strategic-governance-architecture]], [[2026-12-13-esms-what-the-system-looks-like]]
---

# ESMS Post 12 — application ของระบบบริหารกลยุทธ์ต้องทำงานด้วยกัน ไม่ใช่แค่อยู่ด้วยกัน

**Replica TH8 theme:** [2026-12-13-esms-apps-th8.html](../assets/2026-12-13-esms-apps-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-esms-apps-th8.html)

**Infographic:** [2026-12-13-esms-apps-infographic.html](../assets/2026-12-13-esms-apps-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-esms-apps-infographic.html)

## คำถาม
องค์กรมีระบบกลยุทธ์ ระบบโครงการ ระบบ KPI และระบบความเสี่ยงครบ ทำไม dashboard สามชุดยังให้ตัวเลขไม่ตรงกัน

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทค้าปลีกแห่งหนึ่งมีเจ็ดระบบที่เกี่ยวกับกลยุทธ์:
- แผนกลยุทธ์อยู่ใน PowerPoint
- โครงการอยู่ในเครื่องมือของ PMO
- KPI อยู่ใน BI
- ความเสี่ยงอยู่ใน Excel ของฝ่ายบริหารความเสี่ยง
- บทเรียนจากโครงการเก่าอยู่ในอีเมล

ในที่ประชุมผู้บริหาร โครงการ "เปิดสาขาใหม่ 30 แห่ง" ขึ้นสีเขียวในระบบ PMO แต่ KPI ยอดขายสาขาใหม่ใน BI เป็นสีแดง และความเสี่ยงเรื่องทำเลไม่ได้อยู่ในวาระเลย

เมื่อเชื่อมเจ็ดระบบเข้าด้วยกันผ่านสี่อย่าง (นิยามร่วม · API · การคุมสิทธิ์ · workflow) เป้าหมายกลยุทธ์ผูกกับโครงการ KPI และความเสี่ยงชุดเดียวกัน ผู้บริหารจึงเห็นภาพเดียว

**แก่น:** ผู้เขียนบอกว่าองค์กรส่วนใหญ่ไม่ได้ขาดเทคโนโลยี แต่ขาดการเชื่อมต่อ **strategic application architecture** จึงไม่ได้มีหน้าที่แค่ระบุว่าต้องมี application อะไร หน้าที่ของมันคือสร้างระบบนิเวศที่เชื่อมกันเพื่อบริหารกลยุทธ์ต่อเนื่อง ระบบนิเวศนี้ไม่จำเป็นต้องเป็นซอฟต์แวร์ตัวเดียว ส่วนซอฟต์แวร์มีหน้าที่สนับสนุนความสามารถ ไม่ได้แทนผู้นำ governance หรือวิจารณญาณ

### 3 เรื่องที่ต้องจำ
1. **เจ็ด application รอบระบบนิเวศ ESMS**
   - Strategy management: เป้าหมาย strategy map ลำดับความสำคัญ
   - Portfolio management: โครงการ การลงทุน ประโยชน์
   - Performance management: KPI scorecard ผลลัพธ์
   - Risk management: ความเสี่ยง control โอกาส
   - Knowledge management: งานวิจัย บทเรียน บันทึกการตัดสิน
   - Analytics & AI: insight scenario decision support
   - Collaboration & workflow: การทบทวน การอนุมัติ งานที่มีเจ้าของ
2. **สี่ตัวเชื่อม**
   - นิยามร่วม (shared definitions)
   - API และการแลกข้อมูล
   - การคุมสิทธิ์
   - การเชื่อม workflow

   ในฉาก: "ยอดขายสาขาใหม่" มีนิยามเดียวทั้งใน PMO และ BI
3. **เครื่องมือแยกกัน vs application ที่เชื่อมกัน**

   | เครื่องมือแยกกัน | application ที่เชื่อมกัน |
   |---|---|
   | ข้อมูลซ้ำ | ตามรอยจากเป้าหมายถึงโครงการได้ |
   | ทำรายงานด้วยมือ | มุมมองผลงานและความเสี่ยงตรงกัน |
   | dashboard ขัดกัน | workflow การทบทวนประสานกัน |
   | ตัดสินใจแยกส่วน | ได้ insight เชิงกลยุทธ์ทันเวลา |

   ผลงานของสถาปัตยกรรม: application portfolio map · capability-to-application map · integration blueprint · application roadmap

### เล่าต่อใน 1 นาที
"องค์กรส่วนใหญ่ไม่ได้ขาดระบบ แต่ระบบไม่คุยกัน กลยุทธ์อยู่ที่หนึ่ง โครงการอยู่อีกที่ KPI อยู่อีกที่ ความเสี่ยงอยู่อีกที่ ผลคือรายงานทำด้วยมือ dashboard ขัดกัน และตัดสินใจแยกส่วน ผู้เขียนเสนอเจ็ด application รอบระบบนิเวศเดียว ตั้งแต่กลยุทธ์ โครงการ ผลงาน ความเสี่ยง ความรู้ AI ไปจนถึง workflow แล้วเชื่อมด้วยนิยามร่วม API สิทธิ์ และ workflow ไม่ต้องเป็นซอฟต์แวร์ตัวเดียว แต่ต้องทำงานด้วยกัน คำถามคือ application ของเราทำงานด้วยกัน หรือแค่อยู่ด้วยกัน"

### ทำพรุ่งนี้
เลือกเป้าหมายกลยุทธ์หนึ่งข้อ แล้วไล่ว่ามันผูกกับโครงการ KPI และความเสี่ยงในระบบไหนบ้าง และใช้นิยามเดียวกันหรือไม่

## เจาะลึก

### เจ็ด application
| # | Application | ทำอะไร | ในฉาก |
|---|---|---|---|
| 1 | Strategy management | Objectives, strategy maps and priorities | เป้าเปิดสาขาใหม่ |
| 2 | Portfolio management | Initiatives, investments and benefits | โครงการ 30 สาขา |
| 3 | Performance management | KPIs, scorecards and outcomes | ยอดขายสาขาใหม่ |
| 4 | Risk management | Risks, controls and opportunities | ความเสี่ยงทำเล |
| 5 | Knowledge management | Research, lessons and decision records | บทเรียนสาขาที่ปิด |
| 6 | Analytics & AI | Insights, scenarios and decision support | จำลองยอดขายต่อทำเล |
| 7 | Collaboration & workflow | Reviews, approvals and accountable actions | วาระทบทวนรายไตรมาส |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Not necessarily a single software platform | ไม่ต้องซื้อชุดใหญ่ชุดเดียว เริ่มจากนิยามร่วมและ API ได้ (อนุมาน) |
| Strategy Data → Integrated Applications → Strategic Intelligence → Strategic Decisions → Strategic Value | ตรงกับการตามรอยจากข้อมูลถึงคุณค่าใน Post 11 (อนุมาน) |
| Shared definitions | คือ semantic layer ของงานกลยุทธ์ (ความเห็น) |

### มุมวิพากษ์
- ไม่พูดถึงต้นทุนและความซับซ้อนของการเชื่อมเจ็ดระบบ องค์กรเล็กอาจใช้สามระบบก็พอ (ความเห็น)
- ไม่มีตัวอย่างผลิตภัณฑ์หรือรูปแบบ integration ที่แนะนำ
- ข้อดี: คำถามปิดท้าย "ทำงานด้วยกัน หรือแค่อยู่ด้วยกัน" ใช้ประเมินได้ทันที

### นำไปใช้
- **หัวหน้า ESMO / PMO**
  - ตัดสินนิยามร่วมของตัวชี้วัดกลยุทธ์
  - วัดจำนวน dashboard ที่ให้ตัวเลขขัดกันสำหรับเป้าเดียว (ต้องวัดก่อน)
- **Enterprise architect**
  - ตัดสิน integration blueprint
  - วัดสัดส่วนเป้าหมายกลยุทธ์ที่ตามรอยถึงโครงการและ KPI ได้
- **CRO**
  - ตัดสินว่าความเสี่ยงไหนต้องผูกกับโครงการ
  - วัดสัดส่วนโครงการกลยุทธ์ที่มีความเสี่ยงผูกไว้

### คนฟังอาจถาม
1. ต้องซื้อ strategy management platform ไหม → ไม่จำเป็น ภาพบอกว่าระบบนิเวศไม่ต้องเป็นซอฟต์แวร์ตัวเดียว
2. ตัวเชื่อมไหนสำคัญที่สุด → นิยามร่วม เพราะถ้านิยามไม่ตรง API ก็ส่งตัวเลขผิดได้ (ความเห็น)
3. ต่างจาก Post 13 อย่างไร → Post 12 คือระบบที่ทำงาน Post 13 คือฐานที่รองรับ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Strategic application architecture | การออกแบบ application ที่รองรับการบริหารกลยุทธ์ให้เชื่อมกัน | ระบบงานกลยุทธ์ที่คุยกันได้ | ผู้บริหารเห็นภาพเดียว | เจ็ด application + สี่ตัวเชื่อม | นับจำนวนระบบแทนการเชื่อม |
| Capability-to-application map | ตารางจับคู่ความสามารถทางธุรกิจกับ application ที่รองรับ | capability ไหนใช้ระบบไหน | เห็นช่องว่างและระบบซ้ำ | performance → BI | ทำครั้งเดียวไม่อัปเดต |
| Application portfolio map | รายการ application ทั้งหมดพร้อมสถานะและเจ้าของ | ทะเบียนระบบ | ตัดระบบซ้ำ ลดต้นทุน | 7 ระบบกลยุทธ์ | ไม่มีเจ้าของรายระบบ |
| Shared definitions | นิยามข้อมูลและตัวชี้วัดที่ทุกระบบใช้ร่วมกัน | ตัวเลขชื่อเดียวความหมายเดียว | dashboard ไม่ขัดกัน | ยอดขายสาขาใหม่ | นิยามอยู่ในหัวคน |

[[glossary#ESMO (Enterprise Strategy Management Office)]]

## ทบทวนความจำ
1. เจ็ด application → Strategy · Portfolio · Performance · Risk · Knowledge · Analytics & AI · Collaboration & workflow
2. สี่ตัวเชื่อม → Shared definitions · APIs & data exchange · Access controls · Workflow integration
3. ระบบนิเวศต้องเป็นซอฟต์แวร์ตัวเดียวไหม → ไม่จำเป็น
4. ผลงานสี่ชิ้น → Application portfolio map · Capability-to-application map · Integration blueprint · Application roadmap
5. คำถามปิดท้าย → application ทำงานด้วยกัน หรือแค่อยู่ด้วยกัน

## เชื่อมโยง
- [[2026-12-13-esms-strategic-technology-architecture]] — Post 13: ฐานเทคโนโลยีที่รองรับ
- [[2026-11-19-strategic-information-architecture]] — Post 11: ข้อมูลกลยุทธ์
- [[2026-11-19-strategic-governance-architecture]] — Post 10: governance เชิงกลยุทธ์
- [[2026-12-13-esms-what-the-system-looks-like]] — Post 12: application

## ภาคผนวก
### โครงสร้างภาพ
- **หัวภาพ:** แนวตั้ง พื้นขาว แถบบนกรมท่า "Post 12 of 20" หัวเรื่องกรมท่า หัวรองฟ้า
- **แถบเปิด:** แถบฟ้าอ่อนพร้อมไอคอนเป้า
- **ระบบนิเวศ:**
  - กล่องกลางกรมท่า "ESMS Application Ecosystem"
  - เจ็ดการ์ดสีล้อมรอบพร้อมลูกศรสองทาง: น้ำเงินบน เขียวอมฟ้าขวาบน ม่วงขวา ส้มขวาล่าง เหลืองซ้ายล่าง ม่วงซ้าย เขียวซ้ายบน
- **ตัวเชื่อม:** แถบเขียวอ่อน "What connects the applications?" สี่ไอคอน
- **กล่องเปรียบเทียบ:** แดง Disconnected tools กับเขียว Connected applications
- **ผลงาน:** สี่ผลงานของสถาปัตยกรรม
- **ท้ายภาพ:** แถบกรมท่าพร้อมคำพูดและ Food for thought ตามด้วยชื่อผู้เขียน

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| เจ็ด application และสี่ตัวเชื่อม | ⚠️ กรอบของผู้เขียน ไม่มีข้ออ้างเชิงตัวเลข | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "Enterprise Strategy Management Series | Post 12 of 20" · "What applications does the strategy management system need to function effectively?" · "Strategic Application Architecture" · "A domain of the AIEAF–ESMS architecture"
- มุมขวาบน: From insight to impact · Building the strategy management capability for the AI era
- "More tools are not the answer. Connected applications are."
- เจ็ด application:
  1. Strategy Management: Objectives, strategy maps and priorities
  2. Portfolio Management: Initiatives, investments and benefits
  3. Performance Management: KPIs, scorecards and outcomes
  4. Risk Management: Risks, controls and opportunities
  5. Knowledge Management: Research, lessons and decision records
  6. Analytics & AI: Insights, scenarios and decision support
  7. Collaboration & Workflow: Reviews, approvals and accountable actions
- กล่องกลาง: ESMS Application Ecosystem · Shared information • Connected workflows • Decision support
- What connects the applications?: Shared definitions · APIs & data exchange · Access controls · Workflow integration · "An integrated ecosystem—not necessarily a single software platform."
- Disconnected tools: Duplicate data · Manual reporting · Conflicting dashboards · Fragmented decisions
- Connected applications: Traceable objectives and initiatives · Consistent performance and risk views · Coordinated review workflows · Timely strategic insights
- Application architecture outputs: Application portfolio map · Capability-to-application map · Integration blueprint · Application roadmap
- "Software supports strategy management capability. It does not replace leadership, governance or judgement." · Food for thought: "Do your applications work together—or just exist together?"
- ท้าย: Enterprise Strategy Management Systems (ESMS) — Institutionalising strategy management capability. · Gaitsewe Lenepa
- คำพูดเด่น (โพสต์): "Most organisations do not suffer from a shortage of technology. They suffer from a shortage of integration."
