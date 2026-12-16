---
title: FinOps & Economics — กรอบการรับรู้มูลค่าทางการเงินจากการลงทุนเทคโนโลยี
source: FinOps & Economics – Financial Value Realization Framework (infographic + LinkedIn post) — ผู้เขียนไม่ระบุในภาพ (ซีรีส์เดียวกับ modernization blueprint) — ไม่มีลิงก์
source_date: unknown
captured: 2026-11-13
type: infographic
tags: [#FinOps, #governance, #investment, #enterprise-architecture, #AI-adoption]
related: [[2026-11-13-enterprise-app-modernization-blueprint]], [[2026-11-13-cio-10-questions-before-transformation]], [[2026-11-13-strategy-to-capability-map]], [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]], [[2026-11-12-architecture-lifecycle-management]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-13-target-enterprise-architecture-layers]], [[2026-11-13-application-portfolio-assessment-7r]], [[2026-11-17-ea-investments-to-ebitda]], [[2026-11-18-field-cto-operating-model]], [[2026-11-18-finance-systems-modernization]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-11-23-why-ea-fails-to-influence-decisions]], [[2026-12-03-ea-value-realization-governance]], [[2026-12-14-rip-saas-agentic-as-a-service]], [[2026-12-16-ai-value-operating-scorecard]]
---

# FinOps & Economics — กรอบการรับรู้มูลค่าทางการเงินจากการลงทุนเทคโนโลยี

**Infographic:** [finops-value-realization-infographic.html](../assets/finops-value-realization-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Infographic v2 (ดีไซน์ใหม่):** [finops-value-realization-v2.html](../assets/finops-value-realization-v2.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** FinOps ไม่ได้หยุดที่การลดบิล cloud แต่ทำให้ทุกบาทที่จ่ายให้เทคโนโลยีมีเจ้าของ วัดเป็นต้นทุนต่อหน่วยธุรกิจได้ และตามได้ว่าสร้างผลอะไรกลับมา

**ภาพเปรียบ:** เหมือนห้างที่ติดมิเตอร์ไฟแยกทุกร้าน: ก่อนติด ทุกร้านหารค่าไฟรวมเท่ากัน ไม่มีใครปิดแอร์ หลังติด แต่ละร้านเห็นบิลตัวเอง (showback) หรือจ่ายตามจริง (chargeback) ห้างเห็นค่าไฟต่อตารางเมตรต่อยอดขาย และรู้ว่าร้านไหนคุ้มที่จะต่อสัญญา (อนุมาน)

**จำ 3 ข้อ**
1. **มองเห็นก่อน แล้วค่อยลด** — แยกค่าใช้จ่ายให้มีเจ้าของ (allocation, showback/chargeback) ก่อน rightsizing หรือซื้อ commitment
2. **วัดเป็นต่อหน่วย ไม่ใช่ยอดรวม** — ต้นทุนต่อธุรกรรม ต่อผู้ใช้ ต่อ AI inference บอกได้ว่าโตแบบคุ้มไหม
3. **ผูกกับพอร์ตลงทุน** — ROI, payback, value realization ของแต่ละโครงการ ตามด้วยงบเทียบจริงและพยากรณ์

**คำช่วยจำ:** "เห็น · ต่อหน่วย · ผูกพอร์ต"

**ภาพรวมเป็นขั้นตอน:** Inform (เห็นและแบ่งค่าใช้จ่าย) → Optimize (ตัดของเสีย ปรับขนาด ซื้อ commitment) → Operate (งบ พยากรณ์ นโยบาย) → ผูก portfolio (ROI, payback) → value realization (กำหนด → วัด → รับรู้ → ปรับ)

**Think on Your Feet (60–90 วินาที)** — โครง: Past → Present → Future
> FinOps วันนี้คือการบริหารมูลค่าเทคโนโลยี ไม่ใช่แค่ลดบิล cloud มีสามช่วง… **อดีต:** ฝ่ายการเงินเห็นบิล cloud ก้อนเดียว ไม่รู้ว่าใครใช้ ใช้ไปทำอะไร **ปัจจุบัน:** FinOps Foundation ขยายขอบเขตไปถึง SaaS, data center, license และ AI และผู้ปฏิบัติงานราว 63% ถูกขอให้ดูแลค่า AI ด้วย **อนาคต:** คำถามเปลี่ยนจาก "จ่ายไปเท่าไร" เป็น "ต้นทุนต่อธุรกรรมหรือต่อ AI inference เท่าไร และการลงทุนไหนให้ผลมากที่สุด" ยกตัวอย่าง: ถ้าค่า cloud ขึ้น 10% แต่ธุรกรรมขึ้น 30% ต้นทุนต่อธุรกรรมลดลง นั่นคือโตอย่างคุ้ม — องค์กรคุณบอกได้ไหมว่าต้นทุนต่อหนึ่งคำสั่งซื้อเท่าไร?

**ทำพรุ่งนี้ได้เลย:** เลือกบริการดิจิทัลหนึ่งตัว หารค่าใช้จ่ายเทคโนโลยีรายเดือนด้วยจำนวนธุรกรรม ได้ต้นทุนต่อหน่วยตัวแรกเป็น baseline

**⚠️ ข้อควรระวัง:** ตัวเลขในภาพเป็นตัวอย่าง และ **ไม่สอดคล้องกันเองหลายจุด** (ค่า cloud $112M vs ตาราง $121.9M; cloud/revenue กับ IT/revenue ให้รายได้คนละค่า ~$3.5B vs ~$6.1B) · ช่วงผลลัพธ์ในโพสต์ (ลดต้นทุน 20–40%, ROI 3–5x) ไม่มีแหล่ง · "Evolve" และ maturity 5 ระดับเป็นของผู้เขียน ไม่ใช่ของ FinOps Foundation

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- จะรู้ได้ยังไงว่าเงินเทคโนโลยีทุกบาทสร้างมูลค่าทางธุรกิจ
- FinOps ขยายจากลดค่า cloud ไปเป็นระบบบริหารการเงินเทคโนโลยีทั้งหมดได้อย่างไร

**ทำไมตอนนี้:** ค่า AI (token, GPU, inference) โตเร็วและคาดเดายาก FinOps Foundation ขยายขอบเขตจาก public cloud ไปถึง SaaS, data center, licensing และ AI ในปี 2025 และเป็นโดเมน 7 ของ blueprint ([[2026-11-13-enterprise-app-modernization-blueprint]]) ที่ตอบคำถามข้อ 2 และ 8 ก่อนอนุมัติโครงการ ([[2026-11-13-cio-10-questions-before-transformation]])

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| เทคโนโลยีไม่ได้สร้างมูลค่า วินัยทางการเงินสร้าง (เรียบเรียง) | ต้องมีเจ้าของค่าใช้จ่ายและเจ้าของผลลัพธ์ ไม่ใช่แค่ทีม IT คุมงบ |
| FinOps เป็น capability เชิงกลยุทธ์ ไม่ใช่แค่งานคุมต้นทุน (เรียบเรียง) | ควรอยู่ใน capability map ชั้น "บริหารผลการดำเนินงาน" และ "การเงิน" ([[2026-11-13-strategy-to-capability-map]]) |
| เปลี่ยนคำถามจาก "จ่ายไปเท่าไร" เป็น "ต้นทุนต่อธุรกรรมหรือต่อ AI inference เท่าไร" | unit economics คือตัวชี้วัดหลัก ยอดรวมขึ้นได้ถ้าต่อหน่วยลง |
| ผูก strategy, portfolio, budget, cloud, AI, license, TCO, ROI เป็นโมเดลการเงินเดียว | FinOps (ต้นทุนใช้งาน) + การบริหาร portfolio (ลงทุน) + value realization (ผล) ต้องคุยกันด้วยตัวเลขชุดเดียว |
| ผู้นำยุค AI ไม่ได้ใช้เงินมากที่สุด แต่จัดสรรเงินได้ฉลาดกว่า (เรียบเรียง) | ตรงกับ 10 คำถามก่อนอนุมัติ: วัดด้วยมูลค่า ไม่ใช่ขนาดงบ |

## หลักการสำคัญ
1. **มองเห็นก่อนลด** — แยกค่าใช้จ่ายด้วย tag และ allocation ก่อน ไม่งั้นลดผิดที่
2. **ทุกคนเป็นเจ้าของการใช้ของตัวเอง** — engineering เห็นต้นทุนของสิ่งที่ตัวเองสร้าง
3. **ต่อหน่วยสำคัญกว่ายอดรวม** — ใช้ต้นทุนต่อธุรกรรม/ผู้ใช้/inference เป็น KPI
4. **มูลค่าธุรกิจนำการตัดสินใจ** — บางครั้งจ่ายเพิ่มเพื่อความเร็วหรือรายได้คุ้มกว่าลด
5. **ปรับต่อเนื่อง ไม่ใช่โครงการครั้งเดียว** — Inform → Optimize → Operate วนซ้ำ
6. **การเงินกำกับ ธุรกิจขับ วิศวกรรมลงมือ** — ตามท้ายภาพ: Powered by FinOps · Governed by Finance · Driven by Business · Executed by Engineering

## เฟรมเวิร์ก

### วงจร FinOps (ตาม FinOps Foundation) + ส่วนที่ภาพเพิ่ม
```
Inform ─────► Optimize ─────► Operate ─────► (Evolve: ภาพเพิ่มเอง)
เห็น · แบ่ง     ตัดของเสีย        งบ · พยากรณ์      ปรับ process
benchmark       rightsizing       anomaly          automation
showback/       commitment/       นโยบาย/          KPI
chargeback      savings plan      governance
```
FinOps Foundation ใช้ 3 ช่วง Inform → Optimize → Operate วนซ้ำ; ช่วง "Evolve" เป็นการเพิ่มของผู้เขียนภาพ

### 6 ตัวขับมูลค่าทางการเงิน (จากภาพ)
| ตัวขับ | ทำอะไร |
|---|---|
| Optimize spend | ตัดของเสีย ปรับขนาดทรัพยากร |
| Increase efficiency | อัตโนมัติและมาตรฐานเพื่อลดต้นทุน |
| Invest for growth | ให้เงินกับโครงการเชิงกลยุทธ์และสร้างรายได้ |
| Improve utilization | ใช้สินทรัพย์และทรัพยากรให้เต็ม |
| Drive outcomes | วัดมูลค่าจากผลลัพธ์ |
| Govern financials | มองเห็น ควบคุม และมีผู้รับผิดชอบ |

### Value realization 6 ขั้น (จากภาพ)
กำหนดมูลค่า (business outcome, success metric, baseline, value hypothesis) → วางแผนลงทุน (business case, cost & benefit, risk, funding approval) → ดำเนินการ (plan, milestone, budget tracking, risk monitoring) → วัดมูลค่า (outcome tracking, KPI, benefit validation, financial tracking) → รับรู้มูลค่า (adoption & usage, process change, benefit realization, value optimization) → ปรับต่อเนื่อง (performance tuning, cost optimization, process improvement, re-invest savings)

### Cost allocation & chargeback (จากภาพ)
| วิธีแบ่ง | โมเดลเก็บเงิน | หลักการ | ตัวช่วย |
|---|---|---|---|
| ตามการใช้ · ตามทรัพยากร · ตามกิจกรรม · ตามมูลค่าธุรกิจ · ผสม | showback · fixed · variable · subscription · market-based | เป็นธรรมและโปร่งใส · สม่ำเสมอ · เข้าใจได้ · ลงมือได้ · ตรวจสอบได้ | automation · ข้อมูลถูกต้อง · เครื่องมือ · governance · ทบทวนต่อเนื่อง |

### Unit economics ตัวอย่าง (จากภาพ — ข้อมูลตัวอย่าง)
| ตัวชี้วัด | ปัจจุบัน | เป้า |
|---|---|---|
| ต่อ vCPU (compute) | $0.045 | $0.030 |
| ต่อ GB (storage) | $0.023 | $0.015 |
| ต่อ DB instance | $0.480 | $0.300 |
| ต่อ API call (1M) | $0.65 | $0.40 |
| ต่อ AI inference (1K) | $0.012 | $0.006 |
| ต่อผู้ใช้/เดือน | $2.48 | $1.75 |

### วิธีลดที่เห็นผลเร็ว (จากภาพ เรียงตามเงินที่ประหยัด — ข้อมูลตัวอย่าง)
rightsizing compute $9.8M · savings plans & reservations $7.6M · ล้างทรัพยากรว่าง $5.2M · storage tiering $4.3M · license optimization $3.9M · ปิด environment อัตโนมัติ $2.8M · network & data transfer $2.6M (รวม $36.2M = projected savings ในภาพ)

## วิเคราะห์ 5 มุม
### Business
- งบเทคโนโลยีถูกพูดเป็นต้นทุนต่อหน่วยธุรกิจ ทำให้ CFO และเจ้าของธุรกิจคุยกับ CIO ได้
- เงินที่ประหยัดได้ถูกนำไปลงทุนต่อ (re-invest savings) แทนหายไปในงบรวม
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: แผนลงทุนปีหน้าใช้ ROI และ payback จริงของปีนี้

### Process
- งบ → พยากรณ์ → เทียบจริง → แจ้ง anomaly เป็นรอบเดือน
- approval workflow และ spend controls ก่อนเปิดทรัพยากรใหม่
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ไม่มีบิลช็อกปลายเดือน

### People
- ทีม FinOps เล็ก ๆ เป็นตัวกลาง; finance, engineering, procurement, business leaders เป็นผู้มีส่วน
- engineer เห็นต้นทุนของ service ตัวเองใน dashboard
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ทีมพัฒนาเลือกสถาปัตยกรรมโดยคิดถึงต้นทุนตั้งแต่แรก

### Technology
- tagging และ cost allocation อัตโนมัติ (เช่น ตามสเปก FOCUS — ⚠️ ยังไม่ได้ตรวจในรอบนี้)
- ติดตามค่า AI ต่อ inference/token แยกจาก compute ทั่วไป
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เห็นต้นทุนต่อ feature หรือต่อ AI use case

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Showback / Chargeback | showback = แสดงให้แต่ละหน่วยงานเห็นค่าใช้จ่ายของตัวเอง; chargeback = เรียกเก็บจริงเข้างบหน่วยงาน | showback = ส่งบิลค่าไฟให้ดูแต่ห้างจ่ายให้; chargeback = หักจากรายได้ร้าน | สร้างความเป็นเจ้าของการใช้จ่าย | ฝ่ายการตลาดเห็นค่า cloud ของแคมเปญตัวเอง | เริ่ม chargeback ก่อนข้อมูลแบ่งถูก ทำให้เถียงกันแทนที่จะลด |
| Unit economics | ต้นทุน (หรือกำไร) ต่อหนึ่งหน่วยธุรกิจ เช่น ต่อธุรกรรม ต่อผู้ใช้ ต่อ AI inference | ต้นทุนต่อชามก๋วยเตี๋ยว ไม่ใช่ค่าแก๊สทั้งเดือน | บอกได้ว่าโตแบบคุ้มหรือไม่ | ค่า cloud +10% ธุรกรรม +30% = ต่อหน่วยลด | เลือกหน่วยที่ธุรกิจไม่สนใจ (ต่อ vCPU) แทนหน่วยธุรกิจ (ต่อคำสั่งซื้อ) |
| Run-the-business (RTB) vs Change/Grow | RTB = เงินเพื่อรักษาระบบเดิมให้ทำงาน; Change/Grow = เงินเพื่อสร้างสิ่งใหม่ | ค่าซ่อมบำรุงบ้าน กับค่าต่อเติมห้องใหม่ | สัดส่วน RTB สูง = เหลือเงินน้อยสำหรับนวัตกรรม | RTB 62% ของงบ IT (ภาพบอก best practice < 65%) | ลด RTB ด้วยการเลื่อนบำรุงรักษา จนเป็นหนี้เทคนิค |
| Rightsizing / Commitment discounts | rightsizing = ปรับขนาดทรัพยากรให้พอดีกับการใช้จริง; commitment (reserved, savings plan) = สัญญาใช้ล่วงหน้าแลกส่วนลด | เปลี่ยนรถ 7 ที่นั่งที่นั่งคนเดียวเป็นรถเล็ก / ซื้อตั๋วรายเดือนแทนรายเที่ยว | สองวิธีที่ประหยัดเร็วที่สุด | ลดเครื่องที่ใช้ CPU 10% ลงครึ่งหนึ่ง | ซื้อ commitment ก่อน rightsizing = ผูกสัญญากับขนาดที่ใหญ่เกิน |

ศัพท์ที่มีแล้ว: [[glossary#SLO / FinOps]] (โน้ตนี้ขยายจาก "ค่า cloud" เป็น "การเงินเทคโนโลยีทั้งหมด") · [[glossary#Value realization]] · [[glossary#ROIC]] · [[glossary#Baseline]] · [[glossary#Leading vs lagging KPI]] · [[glossary#Technical debt]]

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** จำเป็นมากขึ้นทั้งสองทาง — AI ช่วยทำ FinOps และค่า AI เองต้องถูกทำ FinOps (ความเห็น)
| งาน | AI ช่วยได้ | คนต้องทำ |
|---|---|---|
| ตรวจ anomaly ค่าใช้จ่าย | ✓ แจ้งเตือนอัตโนมัติ | ตัดสินว่าผิดปกติจริงไหม |
| แนะนำ rightsizing / commitment | ✓ วิเคราะห์การใช้ | อนุมัติสัญญาผูกพัน |
| พยากรณ์ค่าใช้จ่าย | ✓ | ตั้งสมมติฐานธุรกิจ (ยอดขาย แคมเปญ) |
| ติดตามต้นทุนต่อ AI inference | — (ต้องวัด) | ตั้งเป้าต่อ use case และหยุดตัวที่ไม่คุ้ม |

**สัญญาณว่าใช้ผิดทาง:** ใช้ AI ลดค่า cloud แต่ไม่วัดค่า AI เอง · ตั้งเป้า "ลด 30%" โดยไม่ดูต่อหน่วย

## มุมวิพากษ์
- **ตัวเลขดูเหมือน dashboard จริง แต่ไม่ตรงกันเอง:** ค่า cloud $112M (หัวภาพ, donut, งบเทียบจริง) vs ตารางต้นทุนรวม $121.9M; สัดส่วน donut ตรงกับ $121.9M ไม่ใช่ $112M; cloud/revenue 3.2% (→ รายได้ ~$3.5B) vs IT/revenue 4.7% (→ ~$6.1B)
- **สถานะสีไม่ตรงกับตัวเลข:** unit cost ทั้ง 6 ตัวยังสูงกว่าเป้า แต่ 5 ตัวติดเขียว
- **ช่วงผลลัพธ์ในโพสต์ไม่มีแหล่ง:** ลดต้นทุน 20–40%, cloud 25–35%, ROI 3–5x, payback 12–24 เดือน, tech spend/revenue < 5% — ใช้เป็นสมมติฐานได้เท่านั้น และ tech spend/revenue ต่างกันมากตามอุตสาหกรรม (ธนาคาร vs ค้าปลีก) (ความเห็น)
- **ไม่ตรงกับ FinOps Foundation ทุกจุด:** "Evolve" และ maturity 5 ระดับเป็นของผู้เขียน; Foundation ใช้ Crawl/Walk/Run ราย capability และบอกว่าไม่ควรตั้งเป้า Run ทุก capability
- **ข้อดีที่ควรเก็บ:** ภาพนี้ผูก FinOps กับพอร์ตลงทุนและ value realization ซึ่งเป็นช่องว่างจริงของหลายองค์กร
- **บริบทไทย:** หลายองค์กรไทยยังใช้ on-premise + license เป็นหลัก ขอบเขต SaaS/license/data center ของ FinOps จึงสำคัญไม่น้อยกว่า cloud (อนุมาน)

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| บังคับ tag และแบ่งค่าใช้จ่ายให้มีเจ้าของ | CIO + CFO | tag ไม่ครบ ข้อมูลผิด · ไม่ทำ = ไม่รู้ว่าลดตรงไหน | % ค่าใช้จ่ายที่แบ่งเจ้าของได้ (ต้องวัด baseline ก่อน) |
| เริ่ม showback รายเดือน (ยังไม่ chargeback) | FinOps lead | หน่วยงานไม่สนใจ · ไม่ทำ = ไม่มีใครรู้สึกเป็นเจ้าของ | จำนวนหน่วยงานที่ทบทวน showback |
| ตั้ง unit cost 1–3 ตัวต่อบริการหลัก | เจ้าของผลิตภัณฑ์ + FinOps | เลือกหน่วยผิด · ไม่ทำ = วัดแต่ยอดรวม | ต้นทุนต่อคำสั่งซื้อ/ผู้ใช้/inference |
| rightsizing ก่อนซื้อ commitment | วิศวกรรม + จัดซื้อ | ผูกสัญญาเกินจำเป็น · ไม่ทำ = จ่ายราคาเต็ม | % ทรัพยากรที่ใช้ < 20% |
| ติดตามค่า AI ต่อ use case | CAIO / เจ้าของ use case | ค่า AI พุ่งโดยไม่รู้ตัว | ต้นทุนต่อ 1K inference ต่อ use case |
| ทบทวน ROI และ payback ของพอร์ตทุกไตรมาส | CFO | กลายเป็นพิธีกรรม | ผลจริง vs business case |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** สยามฟู้ดส์ ([[2026-11-13-strategy-to-capability-map]]) จ่ายค่าเทคโนโลยีรวม 150 ล้านบาท/ปี ส่วน cloud 25 ล้านบาท ไม่มี tag ครึ่งหนึ่ง เริ่มจากแบ่งค่าใช้จ่ายตาม capability (ช่องทาง e-commerce, พยากรณ์, ERP) → showback รายเดือน → พบ environment ทดสอบเปิดทิ้ง 24 ชม. → ปิดอัตโนมัติ; ตั้ง unit cost "ต้นทุนเทคโนโลยีต่อคำสั่งซื้อออนไลน์" เป็นตัวชี้วัดของ O1 (ตัวเลขทั้งหมดเป็นตัวอย่าง)

**คำถามสำหรับที่ประชุม**
1. ค่าใช้จ่ายเทคโนโลยีกี่เปอร์เซ็นต์ที่บอกได้ว่าเป็นของหน่วยงานหรือบริการไหน
2. ต้นทุนต่อหนึ่งธุรกรรมหลักของเราเท่าไร และเดือนนี้ขึ้นหรือลง
3. เงินที่ประหยัดได้ปีนี้ไปอยู่ไหน — กลับเข้างบรวม หรือนำไปลงทุนต่อ
4. ค่า AI ของเราแยกดูต่อ use case ได้หรือยัง

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: เหมือนแยกบิลมือถือของแต่ละคนในบ้าน ทุกคนจะเริ่มดูแพ็กเกจตัวเอง
- ทีม: ทุก service ต้องรู้ต้นทุนต่อหน่วยของตัวเอง และ rightsizing ก่อนขอซื้อเพิ่ม
- ผู้บริหาร: ดูต้นทุนต่อธุรกรรมและ ROI ของพอร์ต ไม่ใช่แค่ยอดบิลรวม

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): FinOps ต่างจากการตัดงบ IT ยังไง → ตอบ: ตัดงบดูยอดรวม FinOps ดูว่าใครใช้ ใช้ไปทำอะไร และต้นทุนต่อหน่วยคุ้มไหม บางครั้งคำตอบคือจ่ายเพิ่ม
- ถาม (ท้าทาย): ลด cloud 25–35% เป็นไปได้จริงไหม → ตอบ: ภาพไม่ได้ระบุแหล่ง ตัวเลขขึ้นกับว่าเริ่มจากของเสียเท่าไร ต้องวัด baseline ของเราเอง
- ถาม (ท้าทาย): องค์กรเราใช้ on-premise เป็นหลัก FinOps ใช้ได้ไหม → ตอบ: ได้ FinOps Foundation ขยายขอบเขตไป data center, SaaS และ license แล้ว หลักการแบ่งเจ้าของและต้นทุนต่อหน่วยใช้ได้เหมือนกัน
- ถาม (เริ่มยังไง): ไม่มีทีม FinOps → ตอบ: เริ่มจากคนการเงินหนึ่งคนกับวิศวกรหนึ่งคน ทำ tag + showback รายเดือนของบริการเดียว แล้วหา unit cost ตัวแรก

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: วงจร FinOps ของ FinOps Foundation มีกี่ช่วงอะไรบ้าง → ตอบ: 3 ช่วง: Inform → Optimize → Operate (ภาพเพิ่ม Evolve เอง)
2. ถาม: showback ต่างจาก chargeback อย่างไร → ตอบ: showback แสดงให้เห็น; chargeback เรียกเก็บเข้างบหน่วยงานจริง
3. ถาม: ทำไมต้องดู unit economics → ตอบ: ยอดรวมขึ้นได้ถ้าธุรกิจโต แต่ต้นทุนต่อหน่วยบอกว่าโตแบบคุ้มไหม
4. ถาม: ทำ rightsizing กับ commitment อันไหนก่อน → ตอบ: rightsizing ก่อน ไม่งั้นผูกสัญญากับขนาดที่ใหญ่เกิน
5. ถาม: ตัวเลขในภาพผิดตรงไหน → ตอบ: ค่า cloud $112M vs ตาราง $121.9M และ cloud/revenue กับ IT/revenue ให้รายได้คนละค่า

## เชื่อมโยง
- [[2026-11-13-enterprise-app-modernization-blueprint]] — ภาพนี้ขยายโดเมน 7 (FinOps & technology economics) ของ blueprint ผู้เขียนเดียวกัน และมีปัญหาตัวเลขไม่ลงกันแบบเดียวกัน
- [[2026-11-13-cio-10-questions-before-transformation]] — ตอบคำถามข้อ 2 (ผลการเงิน) และข้อ 8 (value realization) ด้วยตัวเลขที่วัดได้
- [[2026-11-13-strategy-to-capability-map]] — แบ่งค่าใช้จ่ายตาม capability ทำให้เห็นต้นทุนของแต่ละความสามารถ
- [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]] — ระบบน้อยลง = ค่า license และค่าดูแลลดลง เป็นจุดเริ่ม FinOps ขององค์กรขนาดกลาง
- [[2026-11-12-architecture-lifecycle-management]] — ปลดระบบที่ไม่คุ้มต้องมีข้อมูลต้นทุนต่อระบบ
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — AI ติด pilot ส่วนหนึ่งเพราะไม่มีใครวัดต้นทุนและผลต่อ use case
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — ใครเป็น A ของค่า AI ต่อ use case
- **[[2026-11-13-target-enterprise-architecture-layers]]:** FinOps อยู่ใน foundation layer ของ target architecture
- **[[2026-11-13-application-portfolio-assessment-7r]]:** TCO 3 ปีและ value realization ของการ rationalize พอร์ตแอป
- [[2026-11-17-ea-investments-to-ebitda]] — value realization ระดับทั้งพอร์ต EA และวิธีตรวจตัวเลขที่ขัดกันเอง
- [[2026-11-18-field-cto-operating-model]] — commercial engineering และ benefits realization ใช้หลัก FinOps เดียวกัน
- [[2026-11-18-finance-systems-modernization]] — value realization แบบเดียวกัน ฝั่งค่าใช้จ่าย cloud
- [[2026-11-20-ai-agent-cost-context-engineering]] — หลักต้นทุนต่อหน่วย ตรงกับ cost per successful task
- [[2026-11-23-ea-function-influences-ceo-cio-cfo]] — ฝั่ง EA ที่ต้องผูกกับ value realization ที่ฝ่ายการเงินรับรอง
- [[2026-11-23-why-ea-fails-to-influence-decisions]] — ฝั่ง FinOps/TBM ที่ภาพบอกให้ผูก
- [[2026-12-03-ea-value-realization-governance]] — วิธีวัดเงินต่อหน่วยและผูกพอร์ต ใช้เติม KPI ฝั่งผลลัพธ์
- [[2026-12-14-rip-saas-agentic-as-a-service]] — วัดมูลค่าทางการเงินของเทคโนโลยี
- [[2026-12-16-ai-value-operating-scorecard]] — FinOps และการวัดคุณค่าทางการเงิน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอนแบบ dashboard พื้นครีม แถบหัวน้ำเงินเข้ม ไม่มีชื่อผู้เขียน (ความละเอียดต่ำ ตัวเล็กบางส่วนอ่านไม่ชัด)

**หัวเรื่อง:** FINOPS & ECONOMICS – FINANCIAL VALUE REALIZATION FRAMEWORK
**หัวรอง:** Maximize Business Value | Optimize Spend | Govern Financials | Accelerate Outcomes

#### แถบ KPI หัวภาพ
Total Annual Tech Spend $285M · Cloud Annual Spend $112M · Cost Savings (YTD) $28.7M · ROI (Portfolio) 3.6x · Investment Efficiency 68% · Value Realization 82% · Payback Achievement 92%

#### Financial outcomes (ซ้าย)
Total Cost Optimization 20–40% vs prior year · Cloud Cost Optimization 25–35% vs prior year · Run-the-Business Cost 15–25% reduction · Automation Savings $18.6M YTD achieved · Productivity Gains 30–50% improvement · Revenue Impact $45.2M YTD attributed · EBITDA Impact $22.4M YTD attributed · Cost Avoidance $31.7M YTD realized

#### Financial value drivers
Optimize Spend (eliminate waste & right-size resources) · Increase Efficiency (automate & standardize to reduce cost) · Invest for Growth (fund strategic & revenue initiatives) · Improve Utilization (maximize asset & resource utilization) · Drive Outcomes (outcome-based value realization) · Govern Financials (visibility, control & accountability)

#### FinOps operating model
- **Principles:** Business Value First · Transparency · Accountability · Collaboration · Timely Decisions · Continuous Improvement
- **FinOps domains:** Inform (data visibility, benchmarking, reporting, allocation, chargeback/showback) · Optimize (waste detection, rightsizing, discounts & commitments, savings plans, optimization) · Operate (budgeting, forecasting, anomaly mgmt, governance, policy enforcement) · Evolve (process maturity, automation, tooling, KPIs & metrics, innovation)
- **Stakeholders:** Business Leaders · Finance · Engineering · Procurement · IT Operations · FinOps Team

#### Cost optimization summary
| Category | Annual spend | Savings | Savings % |
|---|---|---|---|
| Compute | $45.3M | $12.8M | 28% |
| Storage | $18.7M | $5.6M | 30% |
| Database | $15.2M | $4.1M | 27% |
| Network | $9.8M | $2.4M | 24% |
| Licenses & SaaS | $14.6M | $4.3M | 29% |
| Data Services | $6.4M | $2.0M | 31% |
| Dev / Test | $11.9M | $3.6M | 30% |
| **Total** | **$121.9M** | **$34.8M** | **28.6%** |

#### Spend breakdown (by category) — donut "$112M Total Cloud Spend"
Compute 37% · Storage 15% · Database 12% · Network 8% · Licenses & SaaS 11% · Data Services 5% · Dev/Test 7% · Others 5%

#### Cost optimization trends
กราฟแท่ง Jan–Dec: Actual Spend ($M) vs Optimized Spend ($M) + เส้น Savings (%) (ค่ารายเดือน [อ่านไม่ออก])

#### Investment portfolio financial overview
Total Investments $186.5M · Active Initiatives 48 · Strategic Initiatives 62% · Average ROI 3.6x · Payback Period (avg) 14.2 Months · Value Realization 82%
- **Investment by category:** Digital Transformation $56.3M (30%) · Cloud Modernization $41.7M (22%) · Data & AI $28.9M (15%) · Security & Compliance $21.4M (11%) · Process Automation $18.6M (10%) · Customer Experience $12.6M (7%) · Other Initiatives $7.0M (5%)
- **ROI distribution (48 initiatives):** > 5x ROI 29% · 3x–5x 35% · 1x–3x 22% · < 1x 10% · To be determined 4%
- **Payback period distribution:** < 6 months 19% · 6–12 months 28% · 12–18 months 25% · 18–24 months 15% · > 24 months 13%

#### Unit economics (cloud)
ดูตารางในส่วนเฟรมเวิร์ก; สถานะ: เขียว 5 ตัว, เหลือง 1 ตัว (DB instance)

#### Budget vs actual (YTD)
Budget Utilization 78% ($87.4M / $112M) · On Track (≤ 80%) 78% · At Risk (80%–95%) 14% · Over Budget (> 95%) 8%

#### Forecast (next 12 months)
Projected Spend $118.7M (+8.6% vs prior year) · Projected Savings $36.2M (+22.4%) · Forecasted ROI 3.9x (+0.3x) · Cost Avoidance $43.5M (+19.8%)

#### Value realization framework
1. Define Value — business outcomes, success metrics, baseline metrics, value hypothesis
2. Plan Investment — business case, cost & benefit, risk assessment, funding approval
3. Execute Initiative — project delivery, milestones, budget tracking, risk monitoring
4. Measure Value — outcome tracking, KPI measurement, benefit validation, financial tracking
5. Realize Value — adoption & usage, process change, benefit realization, value optimization
6. Optimize Continuously — performance tuning, cost optimization, process improvement, re-invest savings

#### Cost allocation & chargeback model
ดูตารางในส่วนเฟรมเวิร์ก

#### Top cost savings initiatives
| Initiative | Annual savings | Status |
|---|---|---|
| Rightsizing Compute Instances | $9.8M | Completed |
| Savings Plans & Reservations | $7.6M | Completed |
| Idle Resource Cleanup | $5.2M | Completed |
| Storage Tiering Optimization | $4.3M | In Progress |
| License Optimization | $3.9M | In Progress |
| Environment Auto Shutdown | $2.8M | In Progress |
| Network & Data Transfer Optimization | $2.6M | Planned |

#### Financial governance
Policy Management · Approval Workflows · Budget Management · Spend Controls · Compliance & Audit

#### Financial KPIs & benchmarks
Cloud Spend / Revenue 3.2% (industry avg 3–5%) · IT Spend / Revenue 4.7% (industry avg 4–6%) · Run-the-Business % 62% (best practice < 65%) · Automation Rate 41% (industry avg 30–50%) · Unit Cost Reduction 25% (industry avg 20–30%) · Working Capital Impact $18.6M (YTD impact)

#### FinOps maturity assessment
Awareness 20% (limited visibility & ad-hoc) · Defined 45% (basic processes & visibility) · Managed 68% (standardized & controlled) · Optimized 82% (advanced optimization) · Transformational 96% (FinOps as competitive advantage) → Overall FinOps Score 68/100 Managed

#### FinOps principles (แถบล่าง)
Business Value First · Decisions Based on Data · Everyone Takes Ownership · Transparency Always · Optimize Continuously · Align to Business Outcomes
ท้ายภาพ: Powered by FinOps | Governed by Finance | Driven by Business | Executed by Engineering

**การจัดกลุ่มในภาพ**
| ตำแหน่ง | กลุ่ม | ความหมาย |
|---|---|---|
| ซ้าย | Financial outcomes | ผลที่อยากเห็น |
| บนกลาง | Value drivers + operating model | วิธีสร้างผล |
| บนขวา | Cost summary, spend breakdown, trend | ต้นทุน cloud |
| กลาง | Portfolio, unit economics, budget, forecast | การลงทุนและการคุมงบ |
| ล่าง | Value realization, allocation, savings initiatives, governance, KPI, maturity | วงจรผลและการกำกับ |

### โครงสร้างภาพ
- **ประเภทโครง:** dashboard หลายแผง (executive scorecard) + กรอบกระบวนการ 6 ขั้น
- **ความสัมพันธ์:** value drivers → operating model → ต้นทุนและพอร์ต → value realization → governance และ maturity
- **ลำดับการอ่าน:** แถบ KPI หัว → financial outcomes → value drivers → operating model → ตารางต้นทุน → พอร์ต → unit economics → budget/forecast → value realization → governance/KPI/maturity
- **ข้อความสำคัญ:** หัวรอง "Maximize Business Value" และท้ายภาพ "Governed by Finance · Executed by Engineering"

**สิ่งที่ภาพเพิ่มจากข้อความ:** ตัวอย่าง dashboard ครบชุด (unit economics, chargeback, savings initiatives, maturity) ที่โพสต์ไม่มี — แต่ตัวเลขเป็นตัวอย่างที่ไม่สอดคล้องกันเองหลายจุด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| วงจร FinOps: Inform → Optimize → Operate | ✅ ยืนยัน · "Evolve" ในภาพไม่ใช่ของ Foundation | [Microsoft Learn — FinOps Framework](https://learn.microsoft.com/en-us/cloud-computing/finops/framework/finops-framework) · [FinOps Foundation](https://www.finops.org/?p=163) |
| FinOps ขยายเกิน cloud ไปถึง SaaS, data center, licensing, AI | ✅ ยืนยัน (2025: Public Cloud, SaaS, Data Center เป็นขอบเขตเริ่มต้น; Licensing, AI อยู่ใน poster) · ผู้ปฏิบัติงาน 63% ถูกขอให้ดูแลค่า AI (State of FinOps 2025) | ปฐมภูมิ: [FinOps Foundation — 2025 Framework](https://finops.org/insights/2025-finops-framework) · [Framework Poster 2025](https://finops.org/wp-content/uploads/2025/03/FinOps-Framework-Poster-2025.pdf) |
| Maturity: Foundation ใช้ Crawl/Walk/Run ราย scope และราย capability ไม่ควรตั้งเป้า Run ทุกตัว | ✅ ยืนยัน · maturity 5 ระดับ % ในภาพเป็นของผู้เขียน | [Microsoft Learn — FinOps Framework](https://learn.microsoft.com/en-us/cloud-computing/finops/framework/finops-framework) |
| ช่วงผลลัพธ์ในโพสต์ (ลดต้นทุน 20–40%, cloud 25–35%, RTB 15–25%, ROI 3–5x, payback 12–24 เดือน, tech spend/revenue < 5%) | ⚠️ ไม่มีแหล่ง | — |
| ค่า cloud: หัวภาพ/donut/งบ $112M vs ตารางต้นทุน $121.9M; สัดส่วน compute 37% ตรงกับ $121.9M (≈$45.1M) ไม่ใช่ $112M (≈$41.4M) | ❌ ไม่สอดคล้องภายใน | ตรวจเลขในภาพเอง |
| Cloud/revenue 3.2% (→ รายได้ ≈ $3.5B) vs IT/revenue 4.7% (→ ≈ $6.1B) | ❌ ไม่สอดคล้องภายใน | ตรวจเลขในภาพเอง |
| Unit cost ทั้ง 6 ตัวสูงกว่าเป้า แต่ 5 ตัวติดสถานะเขียว | ⚠️ สถานะไม่ตรงกับตัวเลข | ตรวจเลขในภาพเอง |
| ผลรวมที่ตรงกัน: ตารางต้นทุน (121.9 / 34.8 = 28.6%), พอร์ตลงทุน (รวม $186.5M), budget 87.4/112 = 78%, savings initiatives รวม $36.2M = projected savings | ✅ ลงกันภายใน | ตรวจเลขในภาพเอง |

### แหล่งอ้างอิง
- Infographic + โพสต์ LinkedIn ที่ผู้ใช้ส่ง (ไม่ทราบผู้เขียน)
- FinOps Foundation — 2025 FinOps Framework, Framework Poster 2025
- Microsoft Learn — FinOps Framework
