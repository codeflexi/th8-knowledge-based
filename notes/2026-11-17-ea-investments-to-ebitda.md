---
title: เชื่อมการลงทุน EA เข้ากับ EBITDA — โมเดลที่ดี แต่ตัวเลขตัวอย่างขัดกันเอง
source: "Connecting Enterprise Architecture Investments Directly to EBITDA" (infographic) + โพสต์ LinkedIn "Your Enterprise Is Investing $100M+ in Technology…" — ผู้เขียนไม่ระบุในภาพ (โพสต์จากที่ปรึกษาด้าน EA และ technology P&L) — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#enterprise-architecture, #EBITDA, #value-realization, #FinOps, #CFO, #business-case, #application-rationalization]
related: [[2026-11-13-finops-financial-value-realization]], [[2026-11-13-cio-10-questions-before-transformation]], [[2026-11-13-application-portfolio-assessment-7r]], [[2026-11-16-transition-to-ea-executive-operating-tools]], [[2026-11-11-ea-15-second-pitch-boardroom]], [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]], [[2026-11-13-ea-enterprise-operating-system]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-13-business-capability-value-stream-architecture]], [[2026-11-17-ea-operating-model-transformation]], [[2026-11-18-supply-chain-platform-integration]], [[2026-11-18-finance-systems-modernization]], [[2026-11-23-board-questions-architecture-spectrum]]
---

# เชื่อมการลงทุน EA เข้ากับ EBITDA — โมเดลที่ดี แต่ตัวเลขตัวอย่างขัดกันเอง

**Infographic:** [ea-to-ebitda-infographic.html](../assets/ea-to-ebitda-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica (โครงและสีตามภาพต้นฉบับ):** [ea-to-ebitda-replica.html](../assets/ea-to-ebitda-replica.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

**ตัวอย่างสมมติ CJ Express (โครงเดียวกัน):** [ea-to-ebitda-cj-example.html](../assets/ea-to-ebitda-cj-example.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** ทุกงานสถาปัตยกรรมควรเล่าได้ว่าเงินที่ลงไปเปลี่ยนการทำงานตรงไหน ทำให้ธุรกิจได้อะไร และสุดท้ายเพิ่มรายได้หรือลดต้นทุนเท่าไร โดยมี baseline เจ้าของผลประโยชน์ และการเซ็นรับรองจากฝ่ายการเงิน — โครงคิดของภาพนี้ดี แต่ตัวเลขตัวอย่างในภาพบวกกันไม่ตรงหลายจุด จึงห้ามยกตัวเลขไปใช้

**ภาพเปรียบ:** เหมือนเจ้าของร้านอาหารที่ลงทุนซื้อเตาใหม่ ไม่ได้ถามว่า "เตาติดตั้งเสร็จไหม" แต่ถามว่า "แก๊สลดเดือนละเท่าไร ทำอาหารเร็วขึ้นกี่จาน ขายได้เพิ่มเท่าไร" และให้คนทำบัญชีเป็นคนยืนยันตัวเลข ไม่ใช่คนขายเตา (อนุมาน)

**จำ 3 ข้อ**
1. **โซ่คุณค่า 5 ข้อ** — EA investment → operational impact → business outcome → financial impact → EBITDA · ทุกข้อต้องวัดได้
2. **EBITDA มีสองขา** — เพิ่ม (รายได้, gross margin, asset utilization, productivity, time-to-market) และลด (run cost, technology TCO, process cost, risk/penalty, technical debt)
3. **ไม่มี baseline ไม่มีเจ้าของ ไม่มี Finance เซ็น = ยังไม่ใช่ผลประโยชน์** — ต้องมี baseline การเงิน, business owner, investment case, KPI และการยืนยันผลจากฝ่ายการเงิน

**คำช่วยจำ:** "ลงทุน → ทำงานดีขึ้น → ธุรกิจได้ → เงินเข้า/เงินออกน้อยลง → EBITDA" + "Finance เป็นคนนับ"

**ภาพรวมเป็นขั้นตอน:** Mobilize (กำหนดเป้า EBITDA, control tower) → Assess & baseline (application, cost, capability) → Design & build (target architecture, business case) → Execute & realize (rationalize, automate, ติดตามผล) → Scale & sustain (ขยายผล ติดตามมูลค่าต่อเนื่อง)

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> บอร์ดและ CFO อยากรู้เรื่องเดียวเกี่ยวกับงบเทคโนโลยี คือกำไรดีขึ้นไหม มีสามเรื่อง… **ปัญหา:** ทีม IT และ EA รายงานว่าโครงการเสร็จ ระบบไม่ล่ม แต่ตอบไม่ได้ว่าเงินร้อยล้านที่ลงไปเพิ่ม EBITDA เท่าไร **สาเหตุ:** ไม่มี baseline ก่อนเริ่ม ไม่มีเจ้าของผลประโยชน์ฝั่งธุรกิจ และฝ่ายการเงินไม่ได้ร่วมนับ **ทางแก้:** ผูกทุกงานสถาปัตยกรรมเป็นโซ่ห้าข้อ ตั้งแต่เงินที่ลงไปจนถึง EBITDA และให้ Finance เป็นคนยืนยัน ยกตัวอย่างการลดแอปที่ซ้ำซ้อน ต้องบอกได้ว่า license และค่าดูแลลดกี่บาท ไม่ใช่แค่ว่าปิดไปกี่แอป — โครงการ IT ตัวไหนของคุณที่ตอบคำถามนี้ได้แล้วบ้าง?

**ทำพรุ่งนี้ได้เลย:** เลือกโครงการเทคโนโลยีหนึ่งตัว แล้วเขียนโซ่ห้าข้อลงกระดาษ พร้อม baseline ตัวเลขปัจจุบันและชื่อเจ้าของผลประโยชน์ฝั่งธุรกิจ ช่องไหนเขียนไม่ได้คือสิ่งที่ต้องทำก่อนขออนุมัติ

**⚠️ ข้อควรระวัง:** ตัวเลขทั้งหมดเป็นสถานการณ์สมมติ (ภาพและโพสต์บอกเอง) และ **ขัดกันเอง** — ผลประโยชน์รวม $65–115M คิดเป็น EBITDA เพิ่มแค่ 1.7–3.0 จุด ไม่ใช่ 3–6 จุดตามที่เขียน · คอลัมน์ "EBITDA impact" ในตารางสูงเกินราว 2 เท่าทุกแถว · "value leakage" รวมกันได้ 8–18% ของรายได้ ($304–684M) มากกว่างบ IT ทั้งหมด ($300M)

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- จะทำให้งาน EA และการลงทุนเทคโนโลยีพิสูจน์ผลเป็นกำไรได้อย่างไร
- ต้องมีอะไรบ้างก่อนจะบอกบอร์ดว่า "โครงการนี้เพิ่ม EBITDA"

**ทำไมตอนนี้:** งบ AI และ cloud สูงขึ้น ขณะที่บอร์ดเริ่มถามหาผลตอบแทน · EA ที่พูดได้แค่เรื่อง standard และไดอะแกรมจะถูกมองเป็นต้นทุน ([[2026-11-11-ea-15-second-pitch-boardroom]], [[2026-11-16-transition-to-ea-executive-operating-tools]])

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| องค์กรวัดความสำเร็จของเทคโนโลยีด้วยการส่งมอบโครงการและความพร้อมใช้ของระบบ แต่บอร์ดและ CFO อยากรู้ผลต่อกำไร (เรียบเรียง) | EA ต้องพูดภาษาเดียวกับ CFO: EBITDA, cost-to-serve, working capital |
| EA ต้องไปไกลกว่าไดอะแกรม standard และ governance และเป็นเครื่องมือสร้างมูลค่าทางการเงิน (เรียบเรียง) | ยังต้องมี governance แต่ต้องผูกกับผลทางการเงินที่วัดได้ |
| ทุก initiative ต้องมี financial baseline, business owner, investment case, KPI และการยืนยันผลจาก Finance (เรียบเรียง) | ส่วนที่มีค่าที่สุดของภาพ — ห้าเงื่อนไขนี้ใช้ได้ทันที |
| 7 แหล่งที่ EA ปลดล็อก EBITDA: app rationalization, cloud, integration, data & AI, process, security & risk, operating model (เรียบเรียง) | ครอบคลุมทั้งลดต้นทุนและเพิ่มรายได้ แต่ส่วนเพิ่มรายได้พิสูจน์ยากกว่า |
| ตัวเลขทั้งหมดเป็นสมมติฐาน ไม่ใช่ผลที่ตรวจแล้ว (disclaimer) | ใช้โครงได้ ห้ามใช้ตัวเลข — และตัวเลขสมมติก็ยังควรบวกกันให้ตรง |

## หลักการสำคัญ
1. **เริ่มจากเป้าการเงินแล้วทำย้อนกลับ** — กำหนด EBITDA target ตั้งแต่ Phase 0
2. **ทุกงานต้องมีโซ่คุณค่าห้าข้อ** — ข้ามข้อไหนไม่ได้ เพราะโซ่ขาดตรงนั้น
3. **แยกเงินจริงออกจากเงินที่หลีกเลี่ยงได้** — ลดต้นทุนจริง ≠ cost avoidance ≠ risk avoided (ภาพรวมทั้งสามไว้ในก้อนเดียว)
4. **Finance เป็นคนนับ** — ผลประโยชน์ที่ฝ่าย IT นับเองไม่น่าเชื่อถือในสายตาบอร์ด
5. **ตัวเลขต้องบวกกันได้** — ถ้าตัวเลขตัวอย่างไม่สอดคล้องกัน CFO จะไม่เชื่อทั้งชุด
6. **ติดตามผลหลังจบโครงการ** — benefit realization ต้องวัดต่อ 12–24 เดือน

## เฟรมเวิร์ก

**โซ่คุณค่า EA → EBITDA (ตัวอย่างในภาพ — ตัวเลขสมมติ)**
| EA investment | Operational impact | Business outcome | Financial impact |
|---|---|---|---|
| Application rationalization (400 → 280 แอป) | run cost ลด defect ลด | ต้นทุนแอป ↓25–40% · support ↓30% | ลดต้นทุน $15–25M |
| Platform consolidation & cloud | utilization สูงขึ้น TCO ลด | infra ↓20–30% · availability ↑99.95% | ลดต้นทุน $12–18M |
| Process & automation (BPM, RPA, GenAI) | cycle time เร็วขึ้น งานมือน้อยลง | process cost ↓30–50% · cycle time ↓40–60% | ลดต้นทุนปฏิบัติการ $8–15M |
| Data & analytics (MDM, lakehouse, AI) | ตัดสินใจเรื่องลูกค้า ราคา ความต้องการดีขึ้น | รายได้ ↑5–10% · margin ↑1–2 จุด | gross profit ↑$20–35M |
| Security, risk & compliance (Zero Trust, GRC) | incident และค่าปรับลดลง | risk cost ↓40% · compliance ↑95% | หลีกเลี่ยงความเสี่ยง/ค่าปรับ $5–10M |
| Operating model & org | ส่งมอบเร็วขึ้น ใช้คนคุ้มขึ้น | productivity ↑30–50% · time-to-market ↓30–50% | ประสิทธิภาพ $5–12M |

**EBITDA driver model:** EBITDA = รายได้ − ต้นทุนดำเนินงาน
- **ฝั่งเพิ่ม:** revenue growth · gross margin · asset utilization · productivity · time-to-market
- **ฝั่งลด:** run & support cost · technology TCO · process cost · risk & penalty · technical debt

**Roadmap 12–24 เดือน:** Phase 0 Mobilize (0–1 เดือน) → Phase 1 Assess & baseline (1–3) → Phase 2 Design & build (3–9) → Phase 3 Execute & realize (9–18) → Phase 4 Scale & sustain (18–24)

**ตรวจเลขของภาพ (บริษัทสมมติรายได้ $3.8B, EBITDA 12% = $456M)**
| สิ่งที่ภาพบอก | คำนวณจริง | สถานะ |
|---|---|---|
| ลงทุนรวม $60–103M | ผลรวมแถว = 60–103 | ✅ ตรง |
| ผลประโยชน์ต่อปี $65–115M | ผลรวมแถว = 65–115 | ✅ ตรง |
| EBITDA เพิ่ม +3–6 จุด (12% → 15–18%) | $65–115M ÷ $3.8B = **1.7–3.0 จุด** · ถ้าจะได้ +3–6 จุดต้องเพิ่ม $114–228M | ❌ ขัดกันเอง |
| EBITDA impact รายแถว (เช่น app modernization +0.8–1.3 จุด) | $15–25M ÷ $3.8B = 0.39–0.66 จุด · ทุกแถวสูงเกินราว 2 เท่า | ❌ |
| ROI รายแถว 2.0–4.0x | ผลประโยชน์ต่อปี ÷ เงินลงทุน = 0.5–2.9x · จะได้ 2.5–4x ต้องนับผลหลายปีโดยไม่บอก | ⚠️ ไม่บอกช่วงเวลา |
| value leakage 6 ข้อ (% ของรายได้) | รวม 8–18% ของรายได้ = $304–684M มากกว่างบ IT ทั้งปี ($300M) | ❌ ไม่สมเหตุผล |
| tech cost/revenue 7.9% → 5.5–6.5% | $300M ÷ $3.8B = 7.9% · ลด 20–30% → 5.5–6.3% | ✅ ตรง |
| แอป 1,240 → ≤870 (−30%) | 1,240 × 0.7 = 868 | ✅ ตรง |
| time-to-market | ภาพ: 12 → 6–8 สัปดาห์ (−33–50%) · โพสต์: เร็วขึ้น 40–60% | ⚠️ สองตัวเลขไม่ตรงกัน |

## วิเคราะห์ 5 มุม
### Business
- EA กลายเป็นคนเล่าเรื่องการลงทุนเทคโนโลยีด้วยภาษากำไร ทำให้ได้ที่นั่งในวงตัดสินใจงบ
- ผลด้านรายได้ (data & AI) พิสูจน์ยากกว่าด้านต้นทุน ต้องออกแบบการวัด (A/B, กลุ่มควบคุม) ตั้งแต่ต้น
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** บอร์ดอนุมัติงบเทคโนโลยีด้วยหลักฐาน ไม่ใช่ความเชื่อ

### Process
- ต้องมี "EA control tower" หรือ value office ที่ติดตามผลประโยชน์ร่วมกับ Finance
- business case เดียวกันใช้ตั้งแต่ขออนุมัติจนถึงวัดผลหลังเสร็จ
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ทุกโครงการมีตัวเลข "สัญญา" กับ "ได้จริง" เทียบกัน

### People
- ต้องมีเจ้าของผลประโยชน์ฝั่งธุรกิจที่ยอมรับเป้าตัวเลข ไม่ใช่ IT รับเป้าแทน
- สถาปนิกต้องอ่านงบการเงินและคุยกับ FP&A ได้
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** EA กับ Finance ทำงานด้วยกัน ไม่ใช่ส่งรายงานผ่านกัน

### Technology
- ต้องมีข้อมูล cost allocation (FinOps, showback) และ application inventory ที่เชื่อถือได้ก่อนจะคำนวณอะไรได้
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ผูกต้นทุนเทคโนโลยีกับ capability และ product ได้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| EA-to-EBITDA value chain | โซ่ห้าข้อ: การลงทุน → ผลด้านปฏิบัติการ → ผลทางธุรกิจ → ผลทางการเงิน → EBITDA | ใบเสร็จที่ไล่ได้ว่าเงินแต่ละบาทไปเป็นผลอะไร | ทำให้บอร์ดเห็นว่า EA สร้างกำไรอย่างไร | ปิดแอปซ้ำ → license ลด → ต้นทุน IT ลด → EBITDA ↑ | ข้ามจากการลงทุนไป EBITDA เลยโดยไม่มีข้อกลาง |
| Value leakage | มูลค่าที่รั่วไหลจากความซ้ำซ้อน งานมือ หนี้เทคนิค หรือทรัพยากรที่เกินจำเป็น | น้ำรั่วจากท่อในบ้านที่ไม่มีใครเห็น | จุดเริ่มหาโอกาสลดต้นทุน | แอปสองตัวทำงานเดียวกัน | ประเมินรวมกันเกินจริง (ในภาพรวมได้ 8–18% ของรายได้) |
| Percentage point (จุด) vs percent | จุด = ผลต่างของสองอัตรา (12% → 15% = +3 จุด) · percent = เปลี่ยนเทียบกับค่าเดิม (+25%) | margin จาก 12 เป็น 15 คือเพิ่ม 3 จุด หรือ 25% | ใช้ผิดทำให้ตัวเลขดูใหญ่หรือเล็กผิดจริง | +3 จุดบนรายได้ $3.8B = $114M | ใช้ "%" กับ "จุด" สลับกัน |
| Finance-validated benefit | ผลประโยชน์ที่ฝ่ายการเงินยืนยันว่าเกิดขึ้นจริงในบัญชี | ให้คนทำบัญชีเป็นคนนับเงินที่ประหยัดได้ | เงื่อนไขที่บอร์ดเชื่อ | license ที่ไม่ต่อสัญญาแล้ว ปรากฏในงบจริง | นับ cost avoidance เป็นเงินที่ลดได้ |

**คำที่มีอยู่แล้ว:**
- [[glossary#EBITDA margin]] — เป้าหลักของภาพ: 12% → 15–18% (ซึ่งตัวเลขในภาพเองไม่รองรับ)
- [[glossary#Value realization]] — ห้าเงื่อนไข: baseline, owner, investment case, KPI, Finance validation
- [[glossary#Application portfolio rationalization]] — แหล่งลดต้นทุนอันดับแรกในภาพ (1,240 → 870 แอป)
- [[glossary#Run-the-business (RTB) vs Change/Grow]] — ฝั่ง "ลด" ของ EBITDA ส่วนใหญ่คือ RTB
- [[glossary#Unit economics]] · [[glossary#Showback / Chargeback]] — ต้องมีก่อนจะผูกต้นทุนเทคโนโลยีกับผลธุรกิจ
- [[glossary#ROIC]] — ROI ในภาพไม่บอกช่วงเวลา ต่างจาก ROIC ที่วัดต่อปีบนทุนที่ใช้

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** ช่วยได้ในการรวบรวมข้อมูลและตรวจเลข แต่คนต้องเป็นผู้ยืนยันตัวเลขทางการเงิน (ความเห็น)
| งาน | AI ช่วยได้ | ต้องเป็นคน |
|---|---|---|
| รวม inventory แอปและต้นทุนจากหลายแหล่ง | ✅ | ยืนยันกับเจ้าของระบบ |
| ตรวจว่าตัวเลขใน business case บวกกันได้ | ✅ (แบบที่ตรวจภาพนี้) | — |
| ประเมินผลด้านรายได้จาก data & AI | ⚠️ ช่วยออกแบบการวัด | Finance และเจ้าของธุรกิจยืนยัน |
| อนุมัติเป้า EBITDA | ❌ | CFO และผู้บริหาร |
- **สัญญาณว่าใช้ผิดทาง:** ให้ AI สร้าง business case ที่ตัวเลขดูดีโดยไม่มี baseline จริง

## มุมวิพากษ์
- **ตัวเลขขัดกันเองหลายจุด** (ดูตารางตรวจเลข) — ผลประโยชน์ $65–115M ให้ EBITDA เพิ่ม 1.7–3.0 จุด ไม่ใช่ 3–6 จุด · คอลัมน์ "EBITDA impact" สูงเกินราว 2 เท่า · leakage รวมเกินงบ IT
- **นับผลหลายประเภทรวมกัน** — ลดต้นทุนจริง, หลีกเลี่ยงความเสี่ยง และ productivity ที่ไม่แปลงเป็นเงินถ้าไม่ลดคนหรือไม่ได้งานเพิ่ม ถูกรวมเป็น "EBITDA" ก้อนเดียว
- **ผลด้านรายได้ยกให้ EA ได้ยาก** — รายได้ ↑5–10% จาก data & AI มีปัจจัยอื่นมาก
- **งบ IT 7.9% ของรายได้** สูงกว่าค่ากลางข้ามอุตสาหกรรมที่แหล่งรองรายงานราว 3–4% แต่ใกล้เคียงกลุ่มการเงิน ภาพไม่บอกว่าเป็นอุตสาหกรรมอะไร
- **Conflict of interest** — โพสต์ปิดท้ายด้วยการเสนอบริการที่ปรึกษา ("Let's identify hidden value leakage…")

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทุกโครงการเทคโนโลยีเกินวงเงินที่กำหนดต้องมีโซ่คุณค่าห้าข้อ | CIO + CFO | ทีมเขียนตัวเลขดูดีเกินจริง · ถ้าไม่ทำ: อธิบายผลต่อบอร์ดไม่ได้ | % โครงการที่มี baseline และเจ้าของผลประโยชน์ |
| ตั้ง value office ร่วม EA กับ FP&A | Chief Architect + FP&A lead | เพิ่มงานรายงาน · ถ้าไม่ทำ: ผลประโยชน์ไม่มีใครนับ | ผลประโยชน์ที่ Finance ยืนยัน เทียบกับที่สัญญาไว้ |
| แยกผลประโยชน์เป็น 3 ประเภท: ลดต้นทุนจริง / หลีกเลี่ยงต้นทุน / เพิ่มรายได้ | Finance | ตัวเลขรวมดูเล็กลง · ถ้าไม่ทำ: บอร์ดหมดความเชื่อถือเมื่อเงินไม่ปรากฏในงบ | สัดส่วนผลประโยชน์ที่เห็นในงบจริง |
| เริ่มจาก application rationalization ที่วัดง่ายที่สุด | Enterprise architect | ผู้ใช้ต้านการปิดระบบ · ถ้าไม่ทำ: license และค่าดูแลซ้ำซ้อน | ต้นทุนแอปต่อปี (ต้องวัด baseline ก่อน) |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** องค์กรไทยรายได้ 5 พันล้านบาท ([[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]]) — ถ้า EBITDA margin 10% (500 ล้านบาท) การเพิ่ม 1 จุดเท่ากับ 50 ล้านบาท · เริ่มจากรวม ERP ซ้ำซ้อนสองระบบ: license และ outsource ดูแลลด 8 ล้านบาทต่อปี = +0.16 จุด · ให้ฝ่ายบัญชียืนยันว่าเงินลดลงจริงในงบปีถัดไป

**คำถามสำหรับที่ประชุม**
1. โครงการเทคโนโลยีตัวไหนที่เรามี baseline ก่อนเริ่มจริง
2. ผลประโยชน์ที่เคยสัญญาไว้ ใครเป็นคนนับว่าได้จริงแล้ว
3. ตัวเลขใน business case ของเราบวกกันได้ไหม และแยก "ลดจริง" กับ "หลีกเลี่ยง" หรือยัง

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: ซื้อของแพงให้บริษัท ต้องบอกได้ว่าคืนทุนเท่าไร และให้คนทำบัญชียืนยัน
- ทีม: ทุกงานสถาปัตยกรรมต้องเขียนโซ่ห้าข้อ และใช้ตัวเลขที่บวกกันได้
- ผู้บริหาร: เราจะรายงานผลเทคโนโลยีเป็นผลต่อ EBITDA ที่ฝ่ายการเงินยืนยัน แยกเงินที่ลดจริงกับเงินที่หลีกเลี่ยงได้

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): ทำไม EA ต้องพูดเรื่อง EBITDA → ตอบ: บอร์ดตัดสินงบด้วยผลต่อกำไร ถ้า EA พูดภาษานี้ไม่ได้ จะถูกมองเป็นต้นทุน
- ถาม (ท้าทาย): ตัวเลข 3–6 จุดเชื่อได้ไหม → ตอบ: ในภาพเองยังบวกไม่ตรง ผลประโยชน์ที่ระบุให้ได้แค่ 1.7–3.0 จุด ใช้โครงคิดได้ ส่วนตัวเลขต้องคำนวณจากองค์กรเราเอง
- ถาม (ท้าทาย): productivity ↑30% คือเงินเท่าไร → ตอบ: เป็นเงินก็ต่อเมื่อลดค่าใช้จ่ายหรือได้งานที่สร้างรายได้เพิ่ม ถ้าไม่เปลี่ยนทั้งสองอย่างก็ยังไม่ใช่ EBITDA
- ถาม (เริ่มยังไง): ไม่มีข้อมูลต้นทุนรายแอปจะเริ่มยังไง → ตอบ: เริ่มจาก license และสัญญา outsource ที่มีในบัญชีอยู่แล้ว แล้วค่อยแยกต้นทุนโครงสร้างพื้นฐานทีหลัง

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: โซ่คุณค่า EA → EBITDA มีอะไร → ตอบ: investment → operational impact → business outcome → financial impact → EBITDA
2. ถาม: ห้าเงื่อนไขที่ทุก initiative ต้องมี → ตอบ: financial baseline, business owner, investment case, KPI, Finance-validated benefit
3. ถาม: ทำไม +3–6 จุดในภาพไม่ตรง → ตอบ: ผลประโยชน์ $65–115M บนรายได้ $3.8B = 1.7–3.0 จุด ต้องได้ $114–228M ถึงจะเป็น 3–6 จุด
4. ถาม: "จุด" กับ "%" ต่างกันอย่างไร → ตอบ: 12% → 15% = +3 จุด หรือ +25% เทียบค่าเดิม
5. ถาม: ผลประโยชน์สามประเภทที่ควรแยก → ตอบ: ลดต้นทุนจริง · หลีกเลี่ยงต้นทุน/ความเสี่ยง · เพิ่มรายได้

## เชื่อมโยง
- [[2026-11-13-finops-financial-value-realization]] — ภาพนั้นมีตัวเลขขัดกันเหมือนกัน และเป็นเรื่อง value realization ฝั่ง cloud
- [[2026-11-13-cio-10-questions-before-transformation]] — คำถามเรื่อง baseline และเจ้าของผลประโยชน์ก่อนเริ่ม
- [[2026-11-13-application-portfolio-assessment-7r]] — app rationalization แหล่ง EBITDA ที่วัดง่ายที่สุด
- [[2026-11-16-transition-to-ea-executive-operating-tools]] — kill criteria และ investment review ใช้คู่กับโซ่คุณค่า
- [[2026-11-11-ea-15-second-pitch-boardroom]] — พูดคุณค่าของ EA ด้วยภาษาผู้บริหาร
- [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] — ตัวอย่างคำนวณ 1 จุด EBITDA สำหรับองค์กรไทย
- [[2026-11-13-ea-enterprise-operating-system]] — EA control tower / value office
- [[2026-11-13-target-enterprise-architecture-layers]] — Target EA 7 ชั้นอ้างตัวเลข executive value (ลดต้นทุน 20–40%, ROI 3–5×) โดยไม่มีแหล่ง — ใช้โซ่ห้าข้อของโน้ตนี้ตรวจก่อนนำไปใช้
- [[2026-11-13-business-capability-value-stream-architecture]] — ภาพ capability & value stream ตั้งเป้า business outcomes (+10–20% รายได้, NPS +20–40) โดยไม่มีที่มา ใช้โซ่ห้าข้อของโน้ตนี้ตรวจก่อนนำไปใช้
- [[2026-11-17-ea-operating-model-transformation]] — measured outcomes ต้องผูกกับตัวเลขการเงินผ่านโซ่ห้าข้อ
- [[2026-11-18-supply-chain-platform-integration]] — วิธีแปลง KPI เช่น inventory days เป็นตัวเลขการเงิน
- [[2026-11-18-finance-systems-modernization]] — วิธีให้ตัวเลขประโยชน์ผ่านการรับรองของฝ่ายการเงิน
- [[2026-11-23-board-questions-architecture-spectrum]] — วิธีแปลงหนี้เทคนิคและการลงทุนเป็น EBITDA

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอนแบบ dashboard 11 แผง ไม่มีชื่อผู้เขียนในภาพ มี disclaimer ด้านล่าง

**หัวเรื่อง:** Connecting Enterprise Architecture Investments Directly to EBITDA · **หัวรอง:** A Value-Driven EA Operating Model to Convert Architecture Decisions into Measurable EBITDA Impact · มุมขวา: Strategy → EA Investments → Business Outcomes → EBITDA

1. **Enterprise context (illustrative):** $3.8B annual revenue · 52,000 employees · 1,240 applications · $300M annual IT spend · 18 countries · 12% EBITDA (current)
2. **Business objectives:** Increase EBITDA by 3–6 pp · Reduce total cost of operations by 20–30% · Improve revenue and margin by 5–10% · Increase productivity by 30–50% · Simplify and modernize technology landscape · Make EA investments financially accountable
3. **Common value leakages (EBITDA impact):** application redundancy (1–3% of revenue) · high run and support costs (3–6%) · technical debt and inefficiency (1–2%) · manual and fragmented processes (1–2%) · cloud and infrastructure overprovisioning (1–3%) · slow time-to-market and change cycle loss (1–2%)
4. **EA investment themes:** application rationalization & modernization · platform consolidation & standardization · data, AI and analytics architecture · process & value stream reengineering · cloud & infrastructure optimization · security, risk & compliance architecture
5. **Target financial outcomes (12–24 months):** EBITDA improvement +3–6 pp · technology spend reduction 20–30% · cost-to-serve reduction 15–25% · revenue uplift 5–10% · working capital improvement 10–20% · architecture investment ROI 2.5–4.0x
6. **EA value creation framework:** business value alignment (strategy, EBITDA drivers, OKRs) · capability & process optimization (value streams, cost & revenue levers) · application & platform rationalization · data & AI enablement · technology cost optimization (cloud, infra, licensing, operations) · risk, security & compliance · investment & value realization (business case, benefits tracking, EBITDA)
7. **EA-to-EBITDA value flow:** ดูตารางในส่วนเฟรมเวิร์ก · EBITDA outcome (illustrative): +3–6 percentage points · $65M–$115M EBITDA improvement (12–24 months) · from 12% → 15–18% EBITDA margin · 2.5x–4.0x EA investment ROI
8. **EBITDA driver model:** EBITDA = revenue − operating cost · ↑ revenue growth (+5–10%), gross margin (+1–2 pp), asset utilization (+20–40%), productivity (+30–50%), time-to-market (−30–50%) · ↓ run & support cost (−20–30%), technology TCO (−20–30%), process cost (−30–50%), risk & penalty (−40%), technical debt (−30–50%)
9. **12–24 month execution roadmap:** Phase 0 Mobilize (0–1M): align stakeholders, define EBITDA targets, set up EA control tower · Phase 1 Assess & baseline (1–3M): application, cost & capability baseline, identify value levers, prioritize EA investments · Phase 2 Design & build (3–9M): target architecture, modernization plan, platform & data design, business case & ROI · Phase 3 Execute & realize (9–18M): rationalize & modernize, automate & optimize, migrate & consolidate, track EBITDA benefits · Phase 4 Scale & sustain (18–24M): expand to enterprise, institutionalize EA, continuous value tracking, realize 3–6 pp EBITDA gain
10. **EA investment & financial summary (illustrative):**
| Area | Investment (12–24M) | Annual benefit | EBITDA impact | ROI |
|---|---|---|---|---|
| Application modernization | $20–30M | $15–25M | +0.8–1.3 pp | 2.5–3.0x |
| Platform & cloud optimization | $10–18M | $12–18M | +0.6–1.0 pp | 2.2–3.6x |
| Process & automation (AI/GenAI) | $8–15M | $8–15M | +0.4–0.8 pp | 2.0–3.5x |
| Data & analytics | $12–20M | $20–35M | +1.0–1.8 pp | 2.5–4.0x |
| Security & compliance | $5–10M | $5–10M | +0.2–0.5 pp | 2.0–3.0x |
| Operating model & enablers | $5–10M | $5–12M | +0.3–0.6 pp | 2.0–3.5x |
| **Total** | **$60–103M** | **$65–115M** | **+3.0–6.0 pp** | **2.5–4.0x** |
11. **Key KPI dashboard (baseline → target):** EBITDA margin 12% → 15–18% (+3–6 pp) · tech cost/revenue 7.9% → 5.5–6.5% (−20–30%) · apps in portfolio 1,240 → ≤870 (−30–50%) · time-to-market 12 wks → 6–8 wks (−30–50%) · process automation 20% → 50–70% (+30–50 pp) · compliance coverage 82% → ≥95% (+13 pp) · investment ROI 1.0x → 2.5–4.0x (≥150–300%) · benefit realization 0% → ≥90% (12–24 months)

**Disclaimer (ในภาพ):** ตัวเลข เปอร์เซ็นต์ ROI และ EBITDA ทั้งหมดเป็นสมมติฐานจาก benchmark ทั่วไป ผลจริงขึ้นกับอุตสาหกรรม โมเดลธุรกิจ ตลาด เทคโนโลยี และขอบเขต (เรียบเรียง)

**การจัดกลุ่มในภาพ:** น้ำเงิน = EA investments · ม่วง = operational impact · เขียว = business outcomes · ส้ม = financial impact · เขียวเข้ม = EBITDA outcome · แดง = leakage / ฝั่งลด EBITDA

### โครงสร้างภาพ
- **ประเภทโครง:** dashboard 11 แผง อ่านซ้าย → ขวา บน → ล่าง · แกนกลางคือ value flow 5 คอลัมน์ (แผง 7)
- **ความสัมพันธ์:** บริบท → เป้า → จุดรั่ว → ธีมการลงทุน → ผลการเงิน → กรอบ → โซ่คุณค่า → driver → roadmap → สรุปเงิน → KPI
- **ข้อความสำคัญ:** โซ่ "Strategy → EA investments → business outcomes → EBITDA"
**สิ่งที่ภาพเพิ่มจากข้อความ:** ตารางการลงทุนรายด้าน roadmap 5 phase และ KPI dashboard · โพสต์เพิ่ม "integration modernization" และ "ห้าเงื่อนไขของ initiative" ที่ภาพไม่มี

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ผลรวมการลงทุน $60–103M และผลประโยชน์ $65–115M | ✅ บวกตรง | คำนวณจากภาพ |
| EBITDA +3–6 จุด จากผลประโยชน์ $65–115M | ❌ ขัดกันเอง — ได้ 1.7–3.0 จุด | คำนวณ: 65 ÷ 3,800 = 1.7% · 115 ÷ 3,800 = 3.0% |
| EBITDA impact รายแถว | ❌ สูงเกินราว 2 เท่าทุกแถว | คำนวณจากภาพ |
| value leakage รวม | ❌ 8–18% ของรายได้ = $304–684M > งบ IT $300M | คำนวณจากภาพ |
| ROI 2.5–4.0x | ⚠️ ไม่บอกช่วงเวลา · ผลต่อปีหารเงินลงทุนได้ 0.5–2.9x | คำนวณจากภาพ |
| งบ IT 7.9% ของรายได้ | ⚠️ สูงกว่าค่ากลางข้ามอุตสาหกรรมที่แหล่งรองอ้าง Gartner ราว 3.1–3.6% · กลุ่มการเงินสูงกว่านี้ · ไม่ได้ตรวจกับรายงาน Gartner ต้นฉบับ (ต้องเสียเงิน) | รอง: [IT spending economics primer](https://leifulstrup.github.io/enterprise-it-primer/governance/it-spending-economics) · [Avasant IT spending study](https://avasant.com/research/it-spending-staffing-study/) |
| ลดแอปได้ ~30% และลดต้นทุน 20–30% | ⚠️ อยู่ในช่วงที่แหล่งรองอ้าง (ลดแอป ~30%, ค่าดูแลลด ~20% ปีแรก, TCO ~30%) แต่เป็นตัวเลขที่ vendor อ้าง Gartner โดยไม่ได้เห็นรายงานต้นฉบับ | รอง: [N-iX](https://www.n-ix.com/application-rationalization/) · [Orbus](https://www.orbussoftware.com/resources/blog/article/application-rationalization) · [Computerworld](https://www.computerworld.com/article/1611593/whittle-down-application-sprawl.html) |

### แหล่งอ้างอิง
- Infographic "Connecting Enterprise Architecture Investments Directly to EBITDA" และโพสต์ LinkedIn (ผู้เขียนไม่ระบุในภาพ)
- Avasant (Computer Economics) IT Spending and Staffing Benchmarks 2025/2026
- แหล่งรองด้าน application rationalization (N-iX, Orbus, Computerworld)
