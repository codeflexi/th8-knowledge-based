---
title: ทำไม agent ต้องมี ontology — กติกาตรรกะรอบวง tool use
source: Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley — AI Engineer (YouTube) — https://www.youtube.com/watch?v=Sir59K8ZDPU
source_date: 2026-07-23
captured: 2026-12-08
type: video
tags: [#ontology, #agentic-AI, #guardrails, #neurosymbolic]
related: [[2026-12-08-ontology-modeling-anti-patterns]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-01-ai-guardrails-working-layers]], [[2026-12-03-ontology-connective-tissue-agentic-ai]], [[2026-12-01-controlling-hallucinations-agentic-ai]], [[2026-12-08-own-your-ontology]], [[2026-12-13-nvidia-auto-ontology-hands-on]], [[2026-12-14-ontologies-graphs-semantic-spine]], [[2026-12-15-ontology-evolution-meaning-to-action]], [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]]
---

# ทำไม agent ต้องมี ontology — กติกาตรรกะรอบวง tool use

**Infographic:** [2026-12-08-ontology-guardrails-agent-loop-infographic.html](../assets/2026-12-08-ontology-guardrails-agent-loop-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-ontology-guardrails-agent-loop-infographic.html)

> **คำถามที่เรื่องนี้ตอบ:** เขียน prompt ห้ามไว้แล้ว ทำไม agent ยังคืนเงินซ้ำ หรือโอนเงินผิดคน และจะกันอย่างไรให้ได้จริง

## เข้าใจใน 2 นาที
ลองนึกถึงร้านค้าออนไลน์ที่ให้ agent ช่วยทีมบริการลูกค้าจัดการคำขอคืนเงิน ใน prompt เขียนไว้ชัดว่า "คืนเงินได้ครั้งเดียวต่อคำสั่งซื้อ" แต่ลูกค้าทักมาซ้ำในอีกแชตหนึ่ง agent ก็คืนเงินให้อีกรอบ บางครั้งเงินคืนไปเข้าบัญชีของพนักงานซัพพอร์ตแทนผู้ซื้อ หรือเขียนสถานะว่า "น่าจะส่งแล้ว" (ตัวอย่างสมมติ อ้างจากรายการความผิดในคลิป)

แก่นคือ LLM คิดแบบคาดเดา ซึ่งเป็นธรรมชาติของมัน ไม่ใช่ข้อบกพร่อง คำสั่งภาษาอังกฤษหนึ่งย่อหน้าจึงกันความผิดแบบนี้ได้ไม่แน่นอน ทางออกคือวางกติกาที่เป็นตรรกะไว้ "นอก" โมเดล ให้โมเดลเสนอ แล้วให้กติกาตัดสินก่อนลงมือทำจริง เหมือนพนักงานใหม่ที่คีย์ใบคืนเงินได้ แต่ระบบบัญชีไม่ยอมบันทึกถ้าใบนั้นผิดกฎ แนวคิดนี้เรียกว่า neurosymbolic AI (โมเดลคาดเดาทำงานคู่กับกฎตรรกะ)

### 3 เรื่องที่ต้องจำ
1. **คาดเดาอยู่ข้างใน กติกาอยู่ข้างนอก** — prompt engineering ปิดช่องว่างนี้ไม่ได้ ต้องมีชั้นกติกาแยกจากโมเดล · *ในฉากของเรา:* กฎ "คืนเงินครั้งเดียว" ย้ายจาก prompt ไปอยู่ในตัวตรวจ ซึ่งทุกการคืนเงินต้องผ่าน
2. **ontology คือชนิด ความสัมพันธ์ และข้อจำกัด** — ontology (แผนว่ามีของชนิดอะไร เชื่อมกันอย่างไร และห้ามอะไร) เขียนด้วยมาตรฐานเก่าที่นิ่งแล้วคือ RDFS และ OWL ใช้ได้ทั้งอนุมานข้อเท็จจริงเพิ่ม และจับข้อที่ขัดกฎ · *ในฉากของเรา:* "ลูกค้า" กับ "พนักงานซัพพอร์ต" เป็นคนละชนิดกันเด็ดขาด และสถานะการชำระเงินมีได้แค่สามค่า
3. **Pydantic ที่ประตู ontology ที่บัญชี** — ในวง tool use เมื่อโมเดลเสนอการเรียก tool ให้ Pydantic (ไลบรารี Python ที่ตรวจชนิดข้อมูล) ตรวจรูปแบบก่อน แล้วให้ ontology ตรวจความหมายของผลลัพธ์ ก่อนจะยอมให้แก้ข้อมูลจริง ถ้าไม่ผ่าน ส่งกลับให้โมเดลแก้ หรือส่งให้คนตัดสิน · *ในฉากของเรา:* ยอดเงินต้องเป็นตัวเลข (ประตู) และผู้รับเงินต้องเป็นผู้ซื้อของคำสั่งซื้อนั้น (บัญชี)

**คำช่วยจำ:** คาดในกฎนอก · ชนิด–สัมพันธ์–ข้อห้าม · ประตูแล้วบัญชี

### ระวัง
- OWL ใช้หลักโลกเปิด ถ้าใช้ functional property (ค่ามีได้ค่าเดียว) แล้วมีสองค่า มันจะสรุปว่าสองค่านั้นเป็นของสิ่งเดียวกัน แทนที่จะแจ้งว่าผิด คลิปเองก็ยกตัวอย่างนี้ (Bob กับ BB) ดังนั้นถ้าต้องการ "ห้าม" จริง ต้องประกาศว่าเป็นคนละตัวกัน หรือใช้ตัวตรวจแบบปิด เช่น SHACL (ความเห็น)
- คลิปเป็น talk 20 นาที มีโค้ดแค่โครง ไม่มีตัวเลขว่าวิธีนี้กันความผิดได้มากแค่ไหน

### เล่าต่อใน 1 นาที
> agent ไม่ได้ดื้อ มันแค่คาดเดา ลองนึกถึง agent คืนเงินของร้านออนไลน์ ที่เขียน prompt ห้ามคืนซ้ำแล้วก็ยังคืนซ้ำ เรื่องแรก กฎที่ห้ามพลาดต้องอยู่นอกโมเดล ไม่ใช่อยู่ใน prompt เรื่องที่สอง เขียนกฎเป็น ontology คือบอกว่ามีของชนิดอะไร เชื่อมกันอย่างไร และห้ามอะไร เช่น ลูกค้ากับพนักงานเป็นคนละชนิด เรื่องสุดท้าย วางตัวตรวจในวง ให้ตรวจชนิดข้อมูลที่ประตู ตรวจความหมายที่บัญชี ก่อนเงินจะออกจริง กฎข้อไหนของทีมคุณที่ยังฝากไว้กับ prompt อย่างเดียว

### ทำพรุ่งนี้
เจ้าของกระบวนการคืนเงินไล่รายการกฎใน prompt ของ agent แล้วติดป้ายข้อที่ "พลาดแล้วเสียเงิน" เพื่อย้ายไปเป็นตัวตรวจก่อน

---

## เจาะลึก
### โครงของต้นฉบับ
ปรัชญาครู ("only make") → สองสายประวัติ: agent (McCarthy, Minsky) กับ ontology (Aristotle → Quine → Gruber) → neurosymbolic = ราวกั้นรอบโมเดลคาดเดา → ontology คืออะไร (entity · relationship · property, graph ยืดหยุ่นกว่าตาราง) → สร้างแบบ top-down (ผู้เชี่ยวชาญ ยุค expert systems) หรือ bottom-up (จากเหตุการณ์จริง) → ใช้ของมีอยู่ (schema.org, FOAF, Dublin Core, DBpedia) → RDFS/OWL อนุมานและบังคับ → loop: ทรงพลังแต่พังได้ (วนไม่จบ · drift · เผาเงิน) → วง Claude tool use + validator → Pydantic at the door, ontology at the ledger → ตารางความผิดที่ ontology จับได้

| กลไก | ทำอะไร | ตัวอย่างในคลิป |
|---|---|---|
| RDFS domain / range | อนุมานชนิดจากความสัมพันธ์ | "Bob teaches Scooter" → Bob เป็นครู Scooter เป็นนักเรียน |
| OWL transitive | อนุมานต่อทอด | Sue บรรพบุรุษของ Mary, Mary ของ Ann → Sue ของ Ann |
| OWL functional | ค่ามีได้ค่าเดียว | hasFather มีได้คนเดียว |
| OWL disjoint | สองชนิดซ้อนกันไม่ได้ | customer ≠ support rep |
| ค่าที่อนุญาต | ล็อกรายการค่า | status ∈ {paid, shipped, refunded} |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| hallucination เป็น feature ของ LLM | อย่าพยายามกำจัด ให้ล้อมด้วยกฎ (เรียบเรียง) |
| ontology อยู่ข้างกราฟ ไม่ใช่ในกราฟ | กฎกับข้อมูลแยกกัน แก้กฎได้โดยไม่ยุ่งกับข้อมูล (อนุมาน) |
| agent ควรไม่มี side effect | agent เสนอ ตัวตรวจอนุมัติ แล้วค่อยเขียนลงระบบ เหมือนหลัก "agent เสนอ กฎตัดสิน" ใน [[2026-12-03-agent-policy-decision-point]] (ความเห็น) |
| เรากำลังกลับไปหา expert systems | ต่างจากยุค 80 ตรงที่โมเดลช่วยร่างกฎได้ ส่วนคนยืนยัน (ความเห็น) |

### มุมวิพากษ์
- ตัวอย่างที่ยกมาเกือบทั้งหมด (ค่าเดียว · ค่าที่อนุญาต · ชนิดต่างกัน) เขียนเป็น constraint ในฐานข้อมูลหรือ SHACL ได้ง่ายกว่า คลิปไม่ได้แสดงว่าเมื่อไรต้องใช้ OWL จริง ๆ (ความเห็น)
- OWL เป็นโลกเปิด จึงจับ "คืนเงินซ้ำ" ไม่ได้โดยตรง ต้องออกแบบเพิ่ม (ดูหัวข้อระวัง)
- ข้อเท็จจริงประกอบในคลิปหลายจุดคลาดเคลื่อน เช่น OWL ย่อมาจาก Web Ontology Language และ Wikipedia ไม่ได้สร้างบน DBpedia แต่ DBpedia ดึงข้อมูลมาจาก Wikipedia (ดูตรวจข้อเท็จจริง)
- ค่าใช้จ่ายของการสร้างและดูแล ontology ไม่ถูกพูดถึง ทั้งที่เป็นเหตุผลที่ expert systems ขยายไม่ได้ ตามที่คลิปเล่าเอง

### นำไปใช้
- **เจ้าของกระบวนการคืนเงิน** · ตัดสินว่ากฎข้อไหนต้องเป็นตัวตรวจ ไม่ใช่ prompt · วัดจำนวนการคืนเงินซ้ำหรือผิดผู้รับต่อเดือน (ต้องวัดก่อน)
- **ทีม AI engineering** · ตัดสินจุดวางตัวตรวจในวง tool use (ก่อนทุก tool ที่เขียนข้อมูล) · วัดสัดส่วนการเรียก tool ที่ถูกตีกลับและเหตุผล (ต้องวัดก่อน)
- **data/ontology owner** · ตัดสินชนิด ความสัมพันธ์ และค่าที่อนุญาต โดยเริ่มจาก schema.org · วัดจำนวนกฎที่มีเจ้าของและมีเทสต์ (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"ต่างจากเขียน if-else ในโค้ดยังไง"** — ผลลัพธ์คล้ายกัน แต่ ontology เป็นกฎชุดเดียวที่ agent ทุกตัวและทุก tool ใช้ร่วมกัน และอนุมานข้อเท็จจริงเพิ่มได้ ไม่ต้องเขียนซ้ำในทุก tool
- **"ต้องใช้ OWL จริงไหม"** — ยังไม่มีข้อมูลยืนยันว่าจำเป็น งานส่วนใหญ่เริ่มจาก Pydantic กับ SHACL หรือ constraint ในฐานข้อมูลก็พอ ส่วน OWL คุ้มเมื่อต้องอนุมานข้ามหลายชนิด
- **"เริ่มยังไง"** — เจ้าของกระบวนการเลือกกฎสามข้อที่พลาดแล้วเสียเงิน แล้วให้ทีม engineering ทำเป็นตัวตรวจก่อน tool เขียนข้อมูลเพียงจุดเดียว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Neurosymbolic AI | ระบบที่ใช้โมเดลคาดเดา (neural) คู่กับกฎตรรกะ (symbolic) | โมเดลเสนอ กฎตัดสิน | ลดความผิดที่ราคาแพงโดยไม่ต้องรอโมเดลเก่งขึ้น | LLM เสนอคืนเงิน ontology ตรวจก่อนจ่าย | กฎไม่มีเจ้าของก็ล้าสมัยเร็ว |
| RDFS domain / range | กำหนดชนิดของต้นทางและปลายทางของความสัมพันธ์ | บอกว่าใครอยู่ซ้าย ใครอยู่ขวา ของคำกริยา | อนุมานชนิดของข้อมูลใหม่ได้เอง | teaches: ซ้ายเป็นครู ขวาเป็นนักเรียน | เป็นกฎอนุมาน ไม่ใช่ตัวห้าม ใส่ผิดก็ได้ข้อสรุปผิด |
| Functional property | ความสัมพันธ์ที่มีค่าได้ค่าเดียว | มีพ่อได้คนเดียว | กันข้อมูลซ้ำซ้อน | hasFather | ใน OWL สองค่าถูกตีความว่าเป็นตัวเดียวกัน ไม่ใช่ error |
| Disjoint classes | สองชนิดที่ไม่มีของชิ้นใดเป็นทั้งสองอย่าง | ลูกค้าไม่ใช่พนักงาน | กันเงินไปผิดคน | Customer ⊥ SupportRep | ต้องประกาศเอง OWL ไม่ถือว่าต่างกันให้ |
| Pydantic | ไลบรารี Python ที่ตรวจชนิดและรูปแบบข้อมูล | ด่านตรวจรูปแบบ | กันพารามิเตอร์ผิดก่อนเรียก tool | amount ต้องเป็นตัวเลข | ตรวจรูปแบบ ไม่ตรวจความหมาย |
| SHACL | ภาษาตรวจข้อมูลกราฟแบบปิด | แบบฟอร์มที่ต้องกรอกให้ครบ | ใช้ห้ามจริงในจุดที่ OWL ห้ามไม่ได้ | status ต้องอยู่ในสามค่า | ไม่อนุมานเพิ่ม ทำแค่ตรวจ |

**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] · [[glossary#OWL (Web Ontology Language)]] · [[glossary#Guardrail]] · [[glossary#Reasoner]] · [[glossary#Open-world assumption]] — เหตุที่ OWL ห้ามไม่ได้ตรง ๆ

## ทบทวนความจำ
1. ทำไม prompt ห้ามคืนเงินซ้ำแล้วยังพลาด → LLM คาดเดา คำสั่งภาษาคนกันไม่ได้แน่นอน ต้องมีกฎนอกโมเดล
2. ontology ประกอบด้วยอะไร → ชนิด ความสัมพันธ์ และข้อจำกัด เขียนด้วย RDFS/OWL
3. "Pydantic at the door, ontology at the ledger" หมายถึงอะไร → ตรวจชนิดข้อมูลก่อนเรียก tool แล้วตรวจความหมายของผลก่อนเขียนลงระบบ
4. ไม่ผ่านตัวตรวจแล้วทำอะไร → ส่งกลับให้โมเดลแก้ หรือส่งให้คนตัดสิน
5. กับดักของ functional property ใน OWL คืออะไร → สองค่าถูกสรุปว่าเป็นของเดียวกัน ไม่แจ้ง error ต้องประกาศว่าต่างกันหรือใช้ SHACL

## เชื่อมโยง
- [[2026-12-08-ontology-modeling-anti-patterns]] — โลกเปิดในโน้ตนั้นอธิบายว่าทำไมกฎ OWL ในคลิปนี้ห้ามไม่ได้ตรง ๆ และ ontology ที่ออกแบบผิดจะทำให้ตัวตรวจผิดตาม
- [[2026-12-03-agent-policy-decision-point]] — ตัวตรวจในวง tool use คือจุดตัดสินนโยบายก่อน agent ลงมือ ตามหลัก "agent เสนอ กฎตัดสิน"
- [[2026-12-01-ai-guardrails-working-layers]] — ตัวตรวจ ontology อยู่ในด่าน "การกระทำ" ของ guardrails หกด่าน
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — โน้ตนั้นใช้ ontology ให้ agent เข้าใจตรงกัน โน้ตนี้ใช้ ontology เป็นกฎห้าม
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — ชั้น Verification ในโน้ตนั้นทำได้ด้วย validator แบบในคลิป
- [[2026-12-08-own-your-ontology]] — วิธีให้กติกาใน ontology ทำงานในวง tool use (Pydantic ที่ประตู SHACL ที่บัญชี)
- [[2026-12-13-nvidia-auto-ontology-hands-on]] — ontology แบบ OWL/SHACL ในวง agent
- [[2026-12-14-ontologies-graphs-semantic-spine]] — ontology เป็นด่านตรวจของ agent
- [[2026-12-15-ontology-evolution-meaning-to-action]] — ontology เป็นรั้วของ agent ในวงเรียกเครื่องมือ
- [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]] — กฎต้องอยู่นอกโมเดล query gate คือกฎแบบนั้น

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Gruber 1993 นิยาม ontology ว่า "formal specification of a shared conceptualization" | ⚠️ ปนกัน: Gruber 1993 ใช้ "explicit specification of a conceptualization" ส่วนคำว่า formal และ shared มาจาก Borst และ Studer et al. 1998 | งานวิชาการ — [Studer et al. 1998 (BibSonomy)](https://bibsonomy.org/user/mgraube/wp4) · [Gruber 1993 PDF](https://users.cs.utah.edu/~tch/CS4300F2016/resources/refs/Gruber1992.pdf) |
| Wikipedia สร้างบน ontology ชื่อ DBpedia | ❌ กลับด้าน: DBpedia ดึงข้อมูลโครงสร้างออกจาก Wikipedia (ส่วนใหญ่จาก infobox) | สารานุกรม/วิชาการ — [DBpedia (Wikimedia Meta)](https://meta.wikimedia.org/wiki/DBpedia) · [Semantic Web journal](https://www.doi.org/10.3233/SW-140134) |
| OWL มี functional property และ disjointness | ✅ ยืนยันว่ามีทั้งสองแบบ (ส่วนข้อที่ว่าสองค่าถูกสรุปว่าเป็นตัวเดียวกันยังไม่ได้เปิดเอกสารยืนยัน ⚠️) · คลิปเรียก OWL ว่า "web object language" แต่ชื่อจริงคือ Web Ontology Language | มาตรฐาน W3C — [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/) · [OWL 2 Quick Reference](https://www.w3.org/TR/2009/WD-owl2-quick-reference-20090611) |
| Böhm & Jacopini 1966: sequence, selection, iteration ก็พอ | ⚠️ ยังไม่ได้ตรวจในรอบนี้ | — |

### แหล่งอ้างอิง
- คลิปต้นฉบับ และหน้า talk ทางการ: https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:** หัวข้อในคำอธิบายคลิป: Intro and an educator's philosophy · Two lineages: agents and ontologies · Neurosymbolic AI: guardrails around a probabilistic model · What an ontology actually is · Building one, and the expert systems era · Reusing existing taxonomies · RDFS and OWL: inference and constraints · Agents, loops, and how they break · A Claude tool use loop with an ontology validator · Pydantic at the door, ontology at the ledger · The errors an ontology catches that English cannot — ตัวอย่างความผิด: second refund on the same order · payout sent to the support desk · "probably shipped" · status: paid, shipped, refunded — ของที่แนะนำให้ใช้ซ้ำ: schema.org · FOAF · Dublin Core · DBpedia
**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `hallucinations ... that's the feature` — แปล: การคาดเดาคือธรรมชาติของ LLM ไม่ใช่บั๊ก
2. `neuro-symbolic AI ... keep the LLM on its guardrails` — แปล: ใช้กฎตรรกะคุมโมเดลคาดเดา
3. `LLMs can't do anything` — แปล: โมเดลแค่เสนอการเรียก tool โปรแกรมเป็นผู้ลงมือ
4. `surround the input with checks` — แปล: ล้อมทุกการเรียกด้วยตัวตรวจ
5. `your agents should try to have no side effects` — แปล: อย่าให้ agent แก้ข้อมูลจริงก่อนผ่านตัวตรวจ
**อ้างตรง:** "Pydantic at the door, ontology at the ledger"
**อ้างอิง:** Frank Coyle (UC Berkeley) · Why Agentic Systems Need Ontologies · AI Engineer · https://www.youtube.com/watch?v=Sir59K8ZDPU · 2026-07-23 (21:18)
