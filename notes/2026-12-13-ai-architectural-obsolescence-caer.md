---
title: AI Architectural Obsolescence — เมื่อแนวปฏิบัติที่ดีเมื่อวานกลายเป็นภาระต้นทุนวันนี้ (CAER)
source: Infographic "AI Architectural Obsolescence" + LinkedIn post (ผู้เขียนไม่ระบุในภาพ) อ้างบทความ Anthropic "Unhobbling Agent Harnesses" (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#ai-architecture, #agent-harness, #finops, #ai-governance]
related: [[2026-12-08-agent-harness-model-brain-body]], [[2026-12-02-agentic-harness-case-study]], [[2026-12-13-agent-control-plane-seven-capabilities]], [[2026-12-13-evaluate-ai-tool-eight-gates]]
---

# AI Architectural Obsolescence — เมื่อแนวปฏิบัติที่ดีเมื่อวานกลายเป็นภาระต้นทุนวันนี้ (CAER)

**Replica TH8 theme:** [2026-12-13-caer-th8.html](../assets/2026-12-13-caer-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/KwS7GXCFnZxw3d841sbWEC) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Infographic:** [2026-12-13-caer-infographic.html](../assets/2026-12-13-caer-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/MULW9TmnAix4YZ65aNbuya) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## คำถาม
ระบบ AI ที่สร้างไว้ปีที่แล้วยังทำงานได้ดี แต่ส่วนประกอบที่ใส่ไว้เพื่ออุดจุดอ่อนของโมเดลรุ่นเก่า ยังคุ้มเงินอยู่ไหม

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ธนาคารแห่งหนึ่งสร้าง agent ตอบคำขอคืนเงินเมื่อปีที่แล้ว ตอนนั้นโมเดลยังพลาดบ่อย ทีมจึงใส่สามชั้นกันพลาด: reviewer agent ตรวจทุก tool call · บังคับส่งงานหาข้อมูลให้ specialist agent · system prompt ยาวหลายหน้า วันนี้เปลี่ยนเป็นโมเดลรุ่นใหม่แล้ว ระบบยังตอบถูก ยังเสถียร แต่ค่าใช้จ่ายต่อเรื่องสูงกว่าที่ควร เพราะชั้นกันพลาดยังทำงานทุกครั้งแม้โมเดลไม่ต้องการแล้ว ทีมจึงทบทวนทีละส่วน: ชั้นปกปิดข้อมูลส่วนบุคคล **คงไว้** · prompt **ปรับให้สั้นลง** · reviewer **ทำแบบมีเงื่อนไข** เฉพาะคืนเงินเกิน 10,000 บาท · specialist **แทนที่** ด้วยการให้โมเดลเรียก tool เอง · ขั้นตรวจซ้ำหลังทุกการคืนเงิน **เลิกใช้**

**แก่น:** ผู้เขียนเรียกปัญหานี้ว่า AI Architectural Obsolescence: ความสามารถของโมเดลโตเร็วกว่าสถาปัตยกรรม นโยบาย และวิธีทำงานที่สร้างรอบมัน เกิด "ช่องว่างการปรับตัว" (adaptation gap) ระบบอาจยังทำงานได้และเชื่อถือได้ แต่ไม่คุ้มทางเศรษฐศาสตร์ เขาเสนอ CAER (Continuous AI Economic Reassessment) วงจรหกขั้นที่ถามซ้ำเป็นระยะว่า "สถาปัตยกรรมนี้ยังจำเป็นทางเศรษฐศาสตร์อยู่ไหม"

### 3 เรื่องที่ต้องจำ
1. **ช่องว่างการปรับตัวเกิดเอง** — โมเดลดีขึ้นแบบเส้นโค้ง สถาปัตยกรรมองค์กรขยับเป็นขั้นบันได ช่องว่างระหว่างสองเส้นคือเงินที่จ่ายให้ส่วนที่ไม่จำเป็น ในฉาก: reviewer ทุก tool call
2. **ทบทวนเป็นวงจร หกขั้น** — Detect change (โมเดล ราคา ความสามารถ ความต้องการใหม่) → Baseline (วัดต้นทุน คุณภาพ latency ผลลัพธ์ปัจจุบัน) → Experiment (ลองโมเดลและสถาปัตยกรรมทางเลือก) → Evaluate (คุณค่าส่วนเพิ่ม ความเสี่ยง ค่าย้าย) → Decide → Monitor (ยืนยันผล หาจุดกระตุ้นรอบถัดไป) ในฉาก: วัดต้นทุนต่อเรื่องก่อน แล้วลองปิด reviewer ในชุดทดสอบ
3. **ตัดสินทีละส่วนประกอบ ห้าทางเลือก** — Retain (ยังจำเป็นด้านประสิทธิภาพ compliance ความปลอดภัย การเงิน) · Optimize (ยังมีค่าแต่ใช้ทรัพยากรเกิน) · Make conditional (มีค่าเฉพาะบางกรณี เช่นงานเสี่ยงสูง) · Replace (ของใหม่ได้ผลเท่าหรือดีกว่าในต้นทุนรวมต่ำกว่า) · Retire (ไม่เพิ่มคุณค่าพอและเอาออกได้อย่างปลอดภัย)

### เล่าต่อใน 1 นาที
"ระบบ AI แก่เร็วกว่าที่คิด ไม่ใช่เพราะพัง แต่เพราะโมเดลเก่งขึ้นจนชั้นกันพลาดที่เราใส่ไว้กลายเป็นต้นทุนเปล่า ตัวอย่างคือ agent คืนเงินที่มี reviewer ตรวจทุก tool call พอเปลี่ยนโมเดล ระบบยังตอบถูก แต่จ่ายแพงเกิน วิธีแก้คือทบทวนเป็นรอบ: เห็นการเปลี่ยนแปลง วัดฐาน ทดลอง ประเมิน ตัดสิน เฝ้าดู แล้วตัดสินทีละส่วนว่าจะคงไว้ ปรับ ทำแบบมีเงื่อนไข แทนที่ หรือเลิกใช้ คำถามจึงเปลี่ยนจาก 'รันให้ถูกลงได้ไหม' เป็น 'ส่วนนี้ยังจำเป็นอยู่ไหม'"

### ทำพรุ่งนี้
เลือกระบบ AI หนึ่งตัว ทำรายการส่วนประกอบที่ใส่ไว้เพราะโมเดลรุ่นก่อนพลาด แล้วติดป้ายห้าทางเลือกให้แต่ละส่วน

## เจาะลึก

### ตัวอย่างที่โพสต์อ้าง (จากบทความ Anthropic ผ่านรายงาน InfoQ)
| การทดลอง | ผล |
|---|---|
| บังคับ review ทุก tool call | ต้นทุนเพิ่ม 89% ความแม่นยำไม่ดีขึ้น |
| บังคับส่งงานให้ specialist agent | ต้นทุนเพิ่ม 55% |
| ตัด system prompt ของ Claude Code ออกกว่า 80% | ไม่พบการลดลงของผล coding eval |

ข้อควรรู้: สองตัวเลขแรกมาจาก benchmark ศูนย์บริการลูกค้าขนาดเล็ก (toy benchmark) ไม่ใช่ผลระบบจริงขององค์กร

### สองคำถาม
| Continuous Economic Optimization | CAER |
|---|---|
| รันระบบนี้ให้มีประสิทธิภาพขึ้นได้อย่างไร | สถาปัตยกรรมนี้ยังจำเป็นทางเศรษฐศาสตร์อยู่ไหม |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| economic useful life of an AI architectural decision | ส่วนประกอบควรมี "วันทบทวน" เหมือนสินทรัพย์มีอายุการใช้งาน (ความเห็น) |
| without compromising essential governance controls | ชั้นที่ตอบกฎหมายหรือ audit อยู่ในกลุ่ม Retain เสมอ แม้โมเดลเก่งขึ้น (ความเห็น) |
| I propose CAER | เป็นกรอบที่ผู้เขียนเสนอเอง ยังไม่ใช่มาตรฐาน |

### มุมวิพากษ์
- การตัดชั้นกันพลาดต้องมี eval ของตัวเองยืนยันก่อน ตัวเลขจาก benchmark ของผู้ผลิตโมเดลไม่ใช่หลักฐานของระบบเรา
- เปลี่ยนสถาปัตยกรรมบ่อยมีต้นทุนการย้ายและความเสี่ยง ภาพใส่ไว้ในขั้น Evaluate แล้ว แต่ไม่ได้บอกความถี่ที่เหมาะ
- ข้อดี: แยก "ทำให้ถูกลง" ออกจาก "ยังต้องมีไหม" ชัด

### นำไปใช้
- **AI platform lead** · ตัดสินว่าส่วนไหนอยู่กลุ่มไหนในห้าทางเลือก · วัดต้นทุนต่อเรื่องที่สำเร็จก่อนและหลัง (ต้องวัดก่อน)
- **Risk / compliance** · ตัดสินว่าส่วนไหนห้ามแตะ (Retain) · วัดจำนวนส่วนประกอบที่มีเหตุผลด้านกฎระเบียบเขียนกำกับไว้
- **Product owner** · ตัดสินจุดกระตุ้นรอบทบทวน (โมเดลใหม่ ราคาเปลี่ยน) · วัดเวลาจากโมเดลใหม่ออกถึงทบทวนเสร็จ

### คนฟังอาจถาม
1. ต่างจาก FinOps ทั่วไปอย่างไร → FinOps ถามว่ารันให้ถูกลงได้ไหม CAER ถามว่าส่วนนี้ควรมีอยู่ไหม
2. ตัด guardrail แล้วเสี่ยงไหม → ชั้นที่ตอบ compliance และความปลอดภัยอยู่ใน Retain ตัดได้เฉพาะส่วนที่ eval พิสูจน์ว่าไม่เพิ่มคุณค่า
3. ทบทวนบ่อยแค่ไหน → ภาพใช้จุดกระตุ้น (โมเดล ราคา ความต้องการใหม่) แทนรอบเวลาตายตัว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Adaptation gap | ช่องว่างระหว่างความสามารถของโมเดลกับสถาปัตยกรรมที่องค์กรใช้อยู่ | โมเดลไปถึงแล้ว ระบบยังไม่ตาม | จ่ายเงินให้ส่วนที่ไม่จำเป็น และพลาดโอกาส | reviewer ทุก tool call | คิดว่าระบบที่ไม่พังคือระบบที่ดี |
| CAER (Continuous AI Economic Reassessment) | วงจรทบทวนว่าสถาปัตยกรรม AI ยังคุ้มทางเศรษฐศาสตร์ (กรอบที่ผู้เขียนเสนอ) | ตรวจสุขภาพความคุ้มเป็นรอบ | ลดต้นทุนและความซับซ้อนโดยไม่ทิ้ง governance | หกขั้น Detect → Monitor | ใช้เป็นข้ออ้างตัดชั้นความปลอดภัย |
| Make conditional | เปิดใช้ส่วนประกอบเฉพาะกรณีที่มีค่า | ใช้เมื่อจำเป็น | ได้ความปลอดภัยในงานเสี่ยงโดยไม่จ่ายทุกเรื่อง | review เฉพาะคืนเงินเกิน 10,000 บาท | เงื่อนไขกว้างจนกลายเป็นทุกกรณี |

[[glossary#Harness (agent harness / model setup)]]

## ทบทวนความจำ
1. AI Architectural Obsolescence คืออะไร → เทคโนโลยีโตเร็วกว่าสถาปัตยกรรม นโยบาย และวิธีทำงานรอบมัน จนระบบไม่คุ้มแม้ยังทำงานได้
2. CAER มีกี่ขั้น อะไรบ้าง → หก: Detect change · Baseline · Experiment · Evaluate · Decide · Monitor
3. ห้าทางเลือกต่อส่วนประกอบ → Retain · Optimize · Make conditional · Replace · Retire
4. review ทุก tool call ใน benchmark ผลเป็นอย่างไร → ต้นทุนเพิ่ม 89% ความแม่นยำไม่ดีขึ้น
5. ประโยชน์ที่คาด → ลดค่าใช้จ่าย AI · ตัดความซับซ้อน · ROI ดีขึ้น · คง governance ที่จำเป็น · สถาปัตยกรรมตามทันความสามารถ

## เชื่อมโยง
- [[2026-12-08-agent-harness-model-brain-body]] — harness คือร่างกายของโมเดล
- [[2026-12-02-agentic-harness-case-study]] — ชั้นคุมระหว่างแอปกับ LLM
- [[2026-12-13-agent-control-plane-seven-capabilities]] — control plane ที่ควรอยู่ในกลุ่ม Retain
- [[2026-12-13-evaluate-ai-tool-eight-gates]] — หลังซื้อแล้ว ทบทวนความคุ้มเป็นรอบ

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวเรื่องกรมท่าใหญ่ + คำโปรย · ซ้าย: กล่อง The Challenge มีกราฟเส้นเขียว Model capabilities โค้งขึ้น เทียบขั้นบันไดน้ำตาล Enterprise architecture ช่องว่างแรเงา Adaptation gap และกล่องครีมผลกระทบ · กลาง: วงจรหกกล่องสีต่างกันล้อมวงกลม CAER · ขวา: Architectural Component Decisions ห้าแถว (เขียว Retain · ฟ้า Optimize · ม่วง Make Conditional · ส้ม Replace · แดง Retire) · ล่าง: A Broader Economic Perspective (Continuous Economic Optimization vs. CAER) และแถบ Expected Benefits ห้าข้อพร้อมไอคอนทอง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| review ทุก tool call +89% ไม่แม่นขึ้น · บังคับ specialist +55% · ตัด prompt Claude Code >80% ไม่ลดผล | ✅ ตรงกับรายงานบทความ "Unhobbling Agent Harnesses" (ตัวเลขจาก toy support-desk benchmark) ยังไม่ได้อ่านต้นฉบับ Anthropic | [InfoQ](https://infoq.com/news/2026/12/anthropic-agent-harnesses) (สื่อเทคโนโลยี) |
| CAER เป็นวิธีที่ใช้แพร่หลาย | ⚠️ ผู้เขียนเสนอเอง ไม่ใช่มาตรฐาน | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "AI Architectural Obsolescence" · "When Yesterday's Best Practices Become Today's Economic Liabilities"
- The Challenge: "AI capabilities can evolve faster than the architecture, policies and operating practices built around them." · กราฟ: Model capabilities · Enterprise architecture · Adaptation gap · แกน Capability and adaptation / Time → · "The result can be economic inefficiencies, missed opportunities and unnecessary operational complexity."
- วงจร: Continuous AI Economic Reassessment (CAER) "A structured, evidence-based approach to determine whether AI architectures remain economically justified as technology evolves." · 1. Detect Change: New models, pricing, capabilities or requirements · 2. Baseline: Measure current cost, quality, latency and outcomes · 3. Experiment: Test alternative models and architectures · 4. Evaluate: Quantify incremental value, risk and migration cost · 5. Decide: Retain, optimize, make conditional, replace or retire · 6. Monitor: Validate benefits and identify the next reassessment trigger
- Architectural Component Decisions "Based on comparative evidence, business value and risk.": Retain: Still necessary for performance, compliance, security or financial governance. · Optimize: Still valuable but consumes more resources than necessary. · Make Conditional: Adds value only in specific situations (e.g., high-risk or complex tasks). · Replace: A newer capability delivers equivalent or better results at a lower total cost. · Retire: No longer provides sufficient incremental value and can be safely removed.
- A Broader Economic Perspective: Continuous Economic Optimization "How can we operate this system more efficiently?" vs. CAER "Is this system's architecture still economically necessary?"
- Expected Benefits: Lower AI expenditure · Eliminate unnecessary complexity · Improve ROI on AI investments · Maintain essential governance · Keep AI architecture aligned with evolving capabilities
- คำพูดเด่น: "An AI system can remain technically functional, operationally reliable and yet economically inefficient."
