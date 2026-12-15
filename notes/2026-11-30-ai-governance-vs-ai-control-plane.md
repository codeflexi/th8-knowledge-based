---
title: AI Governance vs AI Control Plane — กติกาบนกระดาษ กับกลไกที่บังคับใช้ตอนระบบทำงาน
date: 2026-11-30
source: ภาพและโพสต์ "AI Governance vs. AI Control Plane" (AI Governance Series #11) โดย Hema Chepuri (วันที่ไม่ระบุ)
type: framework
tags: [#AI-governance, #agentic-AI, #control-plane, #enterprise-architecture, #responsible-AI]
---

# AI Governance vs AI Control Plane — กติกาบนกระดาษ กับกลไกที่บังคับใช้ตอนระบบทำงาน

**Infographic:** [ai-governance-control-plane-infographic.html](../assets/ai-governance-control-plane-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-governance-control-plane-replica.html](../assets/ai-governance-control-plane-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** Governance กำหนดว่าอะไรทำได้ ทำไม และใครรับผิดชอบ ส่วน Control Plane ทำให้กติกาที่บังคับใช้ได้กลายเป็นการตัดสินใจตอนระบบทำงานจริง เช่น ให้ทำ รอคนอนุมัติ บล็อก หรือส่งต่อ องค์กรต้องมีทั้งสองอย่าง และต้องเชื่อมกันเป็นวงเดียว

**ภาพเปรียบ:** เหมือนกฎจราจรกับสัญญาณไฟและกล้องที่สี่แยก กฎจราจรเขียนโดยรัฐสภาและตำรวจว่าอะไรผิด ส่วนไฟแดงและกล้องทำงานทุกวินาทีตอนรถวิ่ง ถ้ามีกฎแต่ไม่มีไฟ ก็ไม่มีใครหยุด ถ้ามีไฟแต่ไม่มีกฎ ก็ไม่รู้ว่าไฟควรเปลี่ยนตอนไหน

**จำ 3 ข้อ**
1. **สองชั้น สองคำถาม:** Governance ตอบ "อะไร ทำไม ใคร" (นโยบาย ความเสี่ยง ความรับผิดชอบ) ส่วน Control Plane ตอบ "อย่างไร ตอนนี้" (ใครขอ ทำได้ไหม ใช้ข้อมูลอะไร ให้ทำหรือบล็อก พิสูจน์ได้ไหม)
2. **คนอยู่ทั้งสองชั้น แต่บทบาทต่างกัน:** ในชั้นกติกา คนตั้งขอบเขต (ผู้บริหาร ความเสี่ยง กฎหมาย เจ้าของธุรกิจ) ในชั้นบังคับใช้ คนใช้อำนาจภายในขอบเขต (อนุมัติ ปฏิเสธ แทรกแซง หยุด ส่งต่อ)
3. **ความเป็นอิสระตามความเสี่ยง:** ต่ำ = ทำแล้วบันทึก · กลาง = เฝ้าดูและจัดการข้อยกเว้น · สูง = คนอนุมัติก่อน · วิกฤต = บล็อกและส่งต่อ Governance ตั้งระดับ Control Plane เป็นคนใช้

**คำช่วยจำ:** "กติกาเขียนโดยคน · ไฟแดงทำงานทุกวินาที · หลักฐานส่งกลับให้คนแก้กติกา"

**ภาพรวมเป็นขั้นตอน:** Govern → Enforce → Observe → Intervene → Evidence → Improve → (คนอนุมัติการเปลี่ยนกติกา) → Govern

**Think on Your Feet (60–90 วินาที)**
> องค์กรส่วนใหญ่มีนโยบาย AI แล้ว คำถามคือถ้า agent ทำผิดนโยบายตอนตีสอง จะเกิดอะไรขึ้น ผมแยกเป็นสองชั้น **ข้อแรก Governance** คือชั้นที่คนกำหนดว่าใช้ AI ทำอะไรได้ ยอมรับความเสี่ยงแค่ไหน และใครรับผิดชอบ **ข้อสอง Control Plane** คือชั้นที่ทำงานตอนระบบวิ่งจริง ตรวจว่าใครขอ มีสิทธิ์ไหม ใช้ข้อมูลอะไร แล้วตัดสินว่าให้ทำ รออนุมัติ หรือบล็อก พร้อมเก็บหลักฐาน เช่นกติกาว่าคืนเงินเกินสองหมื่นบาทต้องให้หัวหน้าอนุมัติ ถ้าอยู่แค่ในเอกสาร agent ก็คืนเงินได้ แต่ถ้าอยู่ใน Control Plane ระบบจะหยุดรอคนเอง **ข้อสาม** สองชั้นนี้ต้องเป็นวงเดียว หลักฐานจากระบบส่งกลับไปให้คนปรับกติกา แต่ระบบห้ามแก้กติกาเอง ทดสอบง่าย ๆ ได้ใน 60 วินาที หยิบนโยบาย AI มาหนึ่งข้อ บอกได้ไหมว่าใครเป็นเจ้าของ บังคับใช้ที่ไหน และมีหลักฐานว่ามันทำงานจริงไหม

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** ทำ "ทดสอบ 60 วินาที" กับนโยบาย AI หนึ่งข้อ: ชื่อเจ้าของ · จุดที่บังคับใช้ในระบบ · หลักฐานว่าได้ผล ข้อที่ตอบไม่ได้คือช่องว่างที่ต้องปิด

**⚠️ ข้อควรระวัง**
- เป็นกรอบคิดจากซีรีส์โพสต์ของผู้เขียนคนเดียว ตัวอย่าง $500 เป็นตัวอย่างประกอบ ไม่มีกรณีศึกษาหรือตัวเลขจริง
- ไม่ใช่ทุกนโยบายแปลงเป็นโค้ดได้ ความรับผิดชอบ การประเมินผลกระทบ และการตัดสินเชิงจริยธรรมยังต้องเป็นของคน (ผู้เขียนเตือนเอง)

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
Governance กับ Control Plane ต่างกันอย่างไร และทำไมองค์กรต้องมีทั้งสองอย่าง

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| Governance กำหนด อะไร ทำไม และใครรับผิดชอบ | ชั้นนโยบายและการตัดสินใจของคน |
| Control Plane ทำให้กฎที่บังคับใช้ได้ทำงานตอน runtime | policy decision ที่ทำงานทุกคำขอ |
| Control Plane ตัดสินและประสานงาน ส่วน gateway, agent runtime, tool proxy และชั้นข้อมูลเป็นตัวบังคับใช้ | แยกจุดตัดสิน (decision) ออกจากจุดบังคับ (enforcement) |
| ไม่ใช่ทุกนโยบายกลายเป็นโค้ด | ต้องมีคนในจุดที่ต้องใช้วิจารณญาณ |
| Governance ไม่ใช่การออกแบบครั้งเดียว ทำงานต่อเนื่องขณะ AI ทำงาน | governance เป็นกระบวนการที่วิ่งอยู่ ไม่ใช่เอกสาร |
| หลักฐานควรป้อนกลับไปปรับนโยบาย แต่ Control Plane ไม่ควรแก้กฎของตัวเอง คนเป็นผู้อนุมัติ | แยกอำนาจออกกติกากับอำนาจบังคับใช้ |
| Governance ที่ไม่มีการบังคับใช้ อยู่แค่บนกระดาษ การบังคับใช้ที่ไม่มี governance ไม่มีอำนาจรองรับ | ต้องมีทั้งสอง |

### สองชั้นเทียบกัน (จากภาพ)
| | AI Governance Layer | AI Control Plane |
|---|---|---|
| หน้าที่ | กำหนด WHAT และ WHY | ทำให้เกิดจริง HOW |
| คำถามหลัก | ใช้ AI ทำอะไรได้ · ยอมรับความเสี่ยงแค่ไหน · ใครรับผิดชอบ · เมื่อไรคนต้องอนุมัติ · ข้อบังคับไหนใช้ | ใครหรืออะไรกำลังขอ · การกระทำนี้ได้รับอนุญาตไหม · ใช้โมเดลและข้อมูลอะไรได้ · ทำ อนุมัติ บล็อก หรือส่งต่อ · พิสูจน์ได้ไหมว่าเกิดอะไรขึ้น |
| ความสามารถหลัก | นโยบายและมาตรฐาน · บริหารความเสี่ยง · Responsible AI และจริยธรรม · นโยบายความเป็นส่วนตัวและความปลอดภัย · กำกับดูแลโมเดลและ agent · compliance · ความรับผิดชอบและการรับรอง · สอดคล้องกับธุรกิจ | identity & access · policy & guardrails · model & AI gateway · ควบคุม agent และ tool · ปกป้องข้อมูลและบริบท · การแทรกแซงของคน · observability & audit · ความเสี่ยงและการตอบสนอง runtime · ต้นทุนและประสิทธิภาพ |
| บทบาทคน | ตั้งขอบเขต: อนุมัติ use case ระดับความเสี่ยง และการเปลี่ยนนโยบาย | ใช้อำนาจ: อนุมัติ ปฏิเสธ override หยุด ส่งต่อ |
| นำโดย | ผู้บริหาร ความเสี่ยง กฎหมาย เจ้าของธุรกิจ | platform security architecture operations |

### ความเป็นอิสระตามความเสี่ยง
| ระดับ | Control Plane ทำอะไร | ตัวอย่าง (ความเห็น) |
|---|---|---|
| ต่ำ | ทำแล้วบันทึก | ตอบคำถามสถานะคำสั่งซื้อ |
| กลาง | เฝ้าดูและจัดการข้อยกเว้น | คืนเงินจำนวนน้อยตามนโยบาย |
| สูง | คนอนุมัติก่อน | คืนเงินเกินเพดาน เปลี่ยนวงเงินเครดิต |
| วิกฤต | บล็อกและส่งต่อ | ลบข้อมูลลูกค้า โอนเงินออกไปบัญชีใหม่ |

### ห้าเลนส์
- **Business**
  - นโยบายที่บังคับใช้ได้จริง ลดความเสียหายจากเหตุตอนตีสอง
  - ถ้าทำได้: ตอบบอร์ดและผู้ตรวจได้ว่ากติกาทำงานจริง
- **Process**
  - วงต่อเนื่อง หกขั้น และการเปลี่ยนกติกาต้องผ่านคน
  - ถ้าทำได้: กติกาปรับตามหลักฐาน ไม่ใช่ตามความรู้สึก
- **People**
  - แยกคนตั้งกติกากับคนใช้อำนาจตอน runtime ชัดเจน
  - ถ้าทำได้: ไม่มีใครทั้งเขียนกติกาและอนุมัติข้อยกเว้นของตัวเอง
- **Technology**
  - gateway, agent runtime, tool proxy และชั้นข้อมูลต้องเรียกจุดตัดสินกลางเดียวกัน
  - ถ้าทำได้: ไม่มี agent ตัวไหนหลุดกติกาเพราะต่อระบบเอง
- **Life**
  - กฎจราจรกับไฟแดง ต้องมีทั้งคู่ถึงจะปลอดภัย

### ศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายทางธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| AI control plane | ชั้นที่รับกติกาที่บังคับใช้ได้จาก governance แล้วตัดสินทุกคำขอของ AI ตอนระบบทำงาน: ให้ทำ รออนุมัติ บล็อก หรือส่งต่อ พร้อมเก็บหลักฐาน | สัญญาณไฟและกล้องที่สี่แยก | นโยบายมีผลจริง และพิสูจน์ได้ | คืนเงินเกิน 20,000 บาท หยุดรอหัวหน้าอนุมัติ | ให้ control plane แก้กฎของตัวเอง |

ศัพท์ที่มีในคลังแล้ว
- [[glossary#Autonomy by risk]] · [[glossary#Policy-as-code]] · [[glossary#Tool gateway / Policy enforcement point]] · [[glossary#Guardrail]]
- [[glossary#Tamper-proof audit trail]] · [[glossary#Kill switch]] · [[glossary#Human-in-the-loop / Approval gate]]

### ตรวจข้อเท็จจริง
ℹ️ ภาพและโพสต์ไม่มีตัวเลขหรือกรณีศึกษา ตัวอย่างคืนเงิน $500 ผู้เขียนระบุว่าเป็นตัวอย่างประกอบ (illustrative)

### มุมวิพากษ์
- **ข้อจำกัด:** คำว่า "AI Control Plane" ยังไม่ใช่มาตรฐานกลาง ผู้ขายแต่ละรายใช้ความหมายต่างกัน ควรถามว่าครอบคลุมความสามารถไหนบ้าง ไม่ใช่ดูแค่ชื่อ (ความเห็น)
- **ข้อโต้แย้งที่แรงที่สุด:** องค์กรเล็กไม่จำเป็นต้องมี control plane แยกเป็นผลิตภัณฑ์ อาจเริ่มจาก gateway เดียวที่ทุก agent ต้องผ่าน และตารางระดับความเสี่ยง
- **จุดที่เห็นด้วยมาก:** แยกอำนาจออกกติกากับอำนาจบังคับใช้ และไม่ให้ระบบแก้กฎตัวเอง ตรงกับหลัก "agent เสนอ กติกาตัดสิน" ในโน้ต ERP แกนกลาง

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ทุกนโยบาย AI ต้องมีเจ้าของ จุดบังคับใช้ และหลักฐาน | คณะกรรมการ AI | ถ้าไม่ทำ นโยบายอยู่แค่บนกระดาษ | % นโยบายที่ผ่านทดสอบ 60 วินาที |
| ทุก agent ต้องผ่าน gateway หรือจุดตัดสินกลาง | หัวหน้า platform | ถ้าไม่ทำ agent ต่อระบบเองแล้วหลุดกติกา | % การเรียกเครื่องมือที่ผ่าน gateway |
| ตั้งระดับความเสี่ยงสี่ระดับพร้อมการกระทำ | risk + เจ้าของธุรกิจ | ถ้าไม่ทำ ทุกอย่างรอคนจนช้า หรือปล่อยหมดจนเสี่ยง | สัดส่วนงานแต่ละระดับ · เวลารออนุมัติ |
| การเปลี่ยนกติกาต้องผ่านคนอนุมัติพร้อมหลักฐาน | AI governance lead | ถ้าไม่ทำ กติกาเปลี่ยนโดยไม่มีใครรู้ | จำนวนการเปลี่ยนที่มีหลักฐานประกอบ |

### คำถามสำหรับประชุมพรุ่งนี้
1. นโยบาย AI ข้อไหนของเราที่บังคับใช้ในระบบจริง และข้อไหนอยู่แค่ในเอกสาร
2. ถ้า agent ทำผิดกติกาตอนตีสอง ใครรู้ และหยุดมันได้อย่างไร
3. งานที่ agent ทำแบ่งระดับความเสี่ยงหรือยัง
4. ใครมีอำนาจเปลี่ยนกติกา และระบบแก้กติกาเองได้ไหม

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
ร้านค้าปลีกออนไลน์ใช้ agent ตอบลูกค้าและคืนเงิน
- **Governance:** คณะกรรมการ AI กำหนดว่าคืนเงินเกิน 20,000 บาท ต้องให้หัวหน้าฝ่ายบริการลูกค้าอนุมัติ และห้าม agent คืนเงินเข้าบัญชีที่ไม่ใช่บัญชีเดิมของลูกค้า
- **Control Plane:** agent ขอคืนเงิน → ตรวจว่าเป็น agent ตัวไหน มีสิทธิ์อะไร → ตรวจนโยบายและความเสี่ยง → ถ้าเกิน 20,000 บาท หยุดรอหัวหน้าใน LINE ของทีม → ทำหรือปฏิเสธ → บันทึกทุกครั้ง
- **ระดับความเสี่ยง:** ตอบสถานะ (ต่ำ) · คืนเงินไม่เกิน 2,000 บาทตามนโยบาย (กลาง) · คืนเงินเกิน 20,000 บาท (สูง) · คืนเข้าบัญชีใหม่ (วิกฤต บล็อก)
- **วงย้อนกลับ:** ทุกเดือนทีมดูว่ามีกี่เคสที่หัวหน้าอนุมัติแทบทุกครั้ง แล้วเสนอคณะกรรมการปรับเพดาน ระบบไม่ปรับเอง

### เล่าต่อ
- **คนในบ้าน:** กฎจราจรกับไฟแดง ต้องมีทั้งคู่
- **ทีม:** ทุกนโยบายต้องตอบได้ว่าใครเป็นเจ้าของ บังคับใช้ที่ไหน และมีหลักฐานไหม
- **ผู้บริหาร:** เรามีนโยบาย AI แล้ว แต่ต้องถามว่ามันทำงานตอนตีสองหรือเปล่า

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **"Control Plane ต้องซื้อผลิตภัณฑ์ไหม?"** ไม่จำเป็น เริ่มจาก gateway เดียวที่ทุก agent ต้องผ่าน และตารางระดับความเสี่ยง
2. **"ใครควรเป็นเจ้าของ Control Plane?"** ทีม platform และ security ดูแลระบบ แต่กติกามาจาก governance
3. **"ทำไมไม่ให้ระบบปรับกติกาเองจากข้อมูล?"** เพราะต้องมีคนรับผิดชอบกติกา ระบบเสนอได้ แต่คนอนุมัติ
4. **"นโยบายไหนแปลงเป็นโค้ดไม่ได้?"** ความรับผิดชอบ การประเมินผลกระทบ และการตัดสินเชิงจริยธรรม

## ทบทวนความจำ
1. Governance กับ Control Plane ต่างกันอย่างไร → Governance กำหนดอะไร ทำไม ใคร · Control Plane บังคับใช้อย่างไรตอน runtime
2. บทบาทคนในสองชั้น → ชั้นกติกาคนตั้งขอบเขต · ชั้นบังคับใช้คนใช้อำนาจภายในขอบเขต
3. ความเป็นอิสระสี่ระดับ → ต่ำ ทำแล้วบันทึก · กลาง เฝ้าดู · สูง คนอนุมัติก่อน · วิกฤต บล็อกและส่งต่อ
4. วงต่อเนื่องหกขั้น → Govern · Enforce · Observe · Intervene · Evidence · Improve
5. ทดสอบ 60 วินาที → นโยบายหนึ่งข้อ: ใครเป็นเจ้าของ · บังคับใช้ที่ไหน · มีหลักฐานว่าได้ผลไหม

## เชื่อมโยง
- [[2026-12-01-ai-guardrails-working-layers]] — ด่าน guardrail ที่ control plane ควรรวมไว้ตรงกลาง
- [[2026-12-01-ai-theater-10-20-70-ai-native]] — สไลด์คุณกระทิง: Control System (supervisor) และ Bounded Authority
- [[2026-12-01-supply-chain-agentic-architecture]] — ตัวอย่าง control plane เฉพาะซัพพลายเชน: tie-out, กักข้อมูลขาด, เพดาน PO
- [[2026-12-01-ea-bpm-principles-in-ai-era]] — สังเคราะห์: หลักการนี้ในยุค AI ยังใช้ได้แค่ไหน
- [[2026-11-23-ai-governance-vs-ai-security-agents]] — governance กับ security ของ agent
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — observability และการดำเนินงาน agent
- [[2026-11-18-six-layers-ai-governance]] — ชั้นของ AI governance
- [[2026-11-16-ai-agent-reference-architecture]] — สถาปัตยกรรมอ้างอิงของ agent
- [[2026-11-30-ledger-core-erp-thought-machine]] — agent เสนอ กติกาตัดสิน
- [[2026-11-30-fde-decision-making-framework]] — ห้าด่านก่อนขึ้นจริง
- [[2026-11-30-board-5-questions-ai-budget]] — ระดับความเสี่ยงของแอป

---
- [[2026-12-01-agentic-sandbox-pattern]] — sandbox คือส่วน runtime control ของ control plane
- [[2026-12-01-accountability-without-authority-ai-handoff]] — governance อยู่ส่วนกลาง การดำเนินงานกระจายได้
- [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] — governance กำหนด control plane บังคับใช้ ส่วน assurance พิสูจน์ว่าได้ผล
- [[2026-12-13-agent-control-plane-seven-capabilities]] — governance กับ control plane
- [[2026-12-13-agent-instructions-protocol-aip]] — governance กับ control plane
- [[2026-12-14-enterprise-agent-workspaces]] — governance กำหนด control plane บังคับใช้

## ภาคผนวก

### ข้อความจากภาพ
**AI GOVERNANCE SERIES | POST #11**
**AI GOVERNANCE vs. AI CONTROL PLANE** — Governance Defines the Rules. The Control Plane Makes Them Real. · One sets intent and accountability. The other turns enforceable rules into runtime decisions.

**ซ้าย (น้ำเงิน) AI GOVERNANCE LAYER — Defines WHAT and WHY**
- KEY QUESTIONS: What AI uses are acceptable? · What risk will we accept? · Who is accountable? · When must a human approve? · Which obligations apply?
- CORE CAPABILITIES: Policies & Standards · Risk Management · Responsible AI & Ethics · Privacy & Security Policy · Model & Agent Oversight · Compliance & Regulation · Accountability & Assurance · Business Alignment
- แถบเหลือง: HUMANS SET THE BOUNDARIES — Approve use cases, risk tiers and policy changes · Led by: executives, risk, legal, business owners

**กลาง:** วงกลมเหลือง "VS"

**ขวา (ส้ม) AI CONTROL PLANE — Operationalizes HOW**
- KEY QUESTIONS: Who or what is asking? · Is this action permitted? · Which model and data may it use? · Execute, approve, block or escalate? · Can we prove what happened?
- CORE CAPABILITIES: Identity & Access · Policy & Guardrails · Model & AI Gateway · Agent & Tool Control · Data & Context Protection · Human Intervention · Observability & Audit · Risk & Runtime Response · Cost & Performance
- แถบเหลือง: HUMANS EXERCISE AUTHORITY — Approve, reject, override, pause and escalate · Led by: platform, security, architecture, operations

**ONE CONTINUOUS LOOP:** Intent flows to controls ▶ · GOVERN (น้ำเงิน) → ENFORCE → OBSERVE → INTERVENE (ส้ม) → EVIDENCE (เขียว) → IMPROVE (น้ำเงิน) · ◀ Evidence flows back (เส้นประย้อนจาก IMPROVE กลับ GOVERN) · Blue: governance • Orange: control plane • Green: shared evidence • People decide what changes

**FROM PAPER TO PRACTICE: AN AI AGENT ISSUING A REFUND (ILLUSTRATIVE)** — Governance rule: "Refunds above $500 require human approval." · Agent requests refund → Verify identity → Check policy and risk → Over $500? Human approves → Execute or reject → Log every outcome

**RISK-ADAPTIVE AUTONOMY | Governance sets the tiers. The control plane applies them.** LOW RISK (เขียว) Execute + log · MEDIUM RISK (น้ำเงิน) Monitor + exceptions · HIGH RISK (ส้ม) Human approval first · CRITICAL (แดง) Block + escalate

**ล่าง:** รูปผู้เขียน · Hema Chepuri · คำพูด "Governance defines the rules. The AI Control Plane makes them real." · AI & Data: Architecture • Transformation • Governance

**โครงสร้างภาพ:** พื้นกรมท่าเข้ม สองแผงคู่ขนาน ซ้ายกรอบน้ำเงิน ขวากรอบส้ม มีวงกลม VS ตรงกลาง แต่ละแผงมีคำถาม ตารางความสามารถ และแถบเหลืองบทบาทคน ใต้ลงมาเป็นวงหกขั้นเรียงแนวนอนพร้อมเส้นประย้อนกลับ ตัวอย่างคืนเงินหกกล่อง และแถบระดับความเสี่ยงสี่สี อ่านจากบนลงล่าง จุดเด่นคือการเทียบสองแผง สิ่งที่ภาพเพิ่มจากโพสต์คือรายการความสามารถครบและสีที่บอกว่าขั้นไหนเป็นของชั้นไหน

### โพสต์ประกอบ (เรียบเรียง)
- เปิด: องค์กรมีนโยบาย AI แล้ว ถ้า agent ทำผิดตอนตีสองจะเกิดอะไรขึ้น
- เชื่อมโพสต์ #9 (governance layer) และ #10 (control plane)
- Control plane ตัดสินและประสานงาน ส่วน gateway, agent runtime, tool proxy และชั้นข้อมูลเป็นตัวบังคับใช้
- สามข้อที่ผู้นำควรรู้: ไม่ใช่ทุกนโยบายเป็นโค้ด · governance ทำงานต่อเนื่อง · หลักฐานป้อนกลับ แต่ control plane ไม่แก้กฎตัวเอง
- ทดสอบ 60 วินาที: นโยบายหนึ่งข้อ ใครเป็นเจ้าของ บังคับใช้ที่ไหน มีหลักฐานไหม
- ปิด: ช่องว่างใหญ่กว่าอยู่ที่การกำหนดกติกา หรือการบังคับใช้
