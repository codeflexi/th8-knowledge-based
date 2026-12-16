---
title: Ontology และกราฟให้อะไรกับ AI agent — ความหมาย · ข้อเท็จจริง · การกระทำ (NVIDIA · AWS · Google)
source: Infographic "What ontologies and graphs give an AI Agent — Semantic context from NVIDIA, AWS and Google" โดย Rakesh Gohel (@rakeshgohel01) · มีแค่ภาพ
source_date: 2026-12
captured: 2026-12-14
type: image
tags: [#ontology, #knowledge-graph, #semantic-layer, #agent]
related: [[2026-12-13-nvidia-auto-ontology-hands-on]], [[2026-12-08-own-your-ontology]], [[2026-12-08-ontology-guardrails-agent-loop]], [[2026-12-14-enterprise-semantic-architecture]]
---

# Ontology และกราฟให้อะไรกับ AI agent — ความหมาย · ข้อเท็จจริง · การกระทำ

**Replica TH8 theme:** [2026-12-14-ontologies-graphs-th8.html](../assets/2026-12-14-ontologies-graphs-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-ontologies-graphs-th8.html)

**Infographic:** [2026-12-14-ontologies-graphs-infographic.html](../assets/2026-12-14-ontologies-graphs-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-ontologies-graphs-infographic.html)

## คำถาม
เมื่อ agent ถามว่า "ทำไมรายได้ไตรมาส 3 ลดลง" มันต้องรู้อะไรบ้างก่อนตอบได้ถูก และเครื่องมือ ontology จาก NVIDIA, AWS และ Google ช่วยคนละส่วนอย่างไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ผู้บริหารบริษัทค้าปลีกแห่งหนึ่งพิมพ์ถาม agent ว่า "ทำไมรายได้ Q3 ลดลง" ข้อมูลอยู่ในฐานข้อมูล metadata และเอกสาร แต่คำว่า "รายได้" ในทีมบัญชีหักคืนสินค้าแล้ว ส่วนทีมขายไม่หัก

**แก่น:** ภาพแบ่งงานของ agent เป็นสามคำถาม แต่ละคำถามมีเครื่องมือตอบคนละตัว:
1. **ความหมาย (Meaning) — NVIDIA Auto Ontology:** "คำนี้หมายถึงอะไรที่นี่" จับคู่คำธุรกิจกับคอลัมน์ เช่น `orders.amount` และ `refunds.amount` → Revenue → SQL attribute ที่ใช้ซ้ำได้
2. **ข้อเท็จจริง (Facts) — AWS Context Ontology Accelerator:** "เชื่อนิยามนี้ข้ามระบบได้ไหม" AI ร่าง ผู้เชี่ยวชาญอนุมัติทุกส่วน เก็บเป็น knowledge graph ที่องค์กรเป็นเจ้าของ (RDF · OWL 2 · SHACL · SPARQL)
3. **การกระทำ (Action) — Google Procedural Graphs:** "ควรทำอะไรต่อ" เปลี่ยนกราฟย่อยใกล้ ๆ เป็นคำใบ้สำหรับขั้นถัดไป (หาตัวชี้วัด → ตรวจนิยาม → รัน query → เทียบไตรมาส → รายงาน) แนะนำ ไม่ได้สั่ง

ทั้งสามต่อกันเป็น **Semantic Spine**: Meaning → Facts → Context → Action โดยภาพบอกว่า **Context ยังไม่มีเครื่องมือใดในสามตัวนี้ครอบคลุม**

### 3 เรื่องที่ต้องจำ
1. **ความหมาย ความน่าเชื่อถือ และขั้นถัดไป เป็นสามปัญหาแยกกัน** — ในฉาก: ต้องตกลงว่า "รายได้" หักคืนสินค้า (ความหมาย) · นิยามนั้นผ่านการอนุมัติจากฝ่ายบัญชี (ข้อเท็จจริง) · และ agent ต้องตรวจนิยามก่อนรัน query (การกระทำ)
2. **AI ร่าง คนอนุมัติ ก่อน agent ใช้** — ภาพเน้นว่านิยามต้อง "approved before agents use it" และกราฟเป็นของเราเอง ไม่ใช่ของผู้ขาย
3. **คำใบ้ไม่ใช่คำสั่ง** — procedural graph ให้ guidance model เสนอขั้นถัดไป แต่ agent ยังคิดเอง และกราฟปรับจากการแก้ของคนและรอบที่สำเร็จ/ล้มเหลว ภาพติดป้ายว่าเป็นงานวิจัยระยะต้น ต้องทดสอบก่อน

### เล่าต่อใน 1 นาที
agent ที่ตอบเรื่องตัวเลขธุรกิจต้องผ่านสามด่าน ด่านแรกรู้ว่าคำว่ารายได้ในองค์กรนี้หมายถึงคอลัมน์ไหน ด่านสองรู้ว่านิยามนั้นมีคนอนุมัติแล้ว ใช้ข้ามระบบได้ ด่านสามรู้ว่าควรทำอะไรก่อนหลัง NVIDIA, AWS และ Google ทำเครื่องมือคนละด่าน แต่ยังไม่มีใครดูแลเรื่องบริบทของสถานการณ์ตรงหน้า

### ทำพรุ่งนี้
เลือกตัวชี้วัดที่ผู้บริหารถามบ่อยหนึ่งตัว เขียนว่าใช้คอลัมน์ไหน ใครอนุมัตินิยาม และ agent ควรตรวจอะไรก่อนรัน query สามบรรทัดนี้คือ ontology ฉบับแรก

## เจาะลึก
### ภาพในหนึ่งตาราง
| ส่วน | สิ่งที่ภาพบอก |
|---|---|
| ซ้าย: The idea | agent ทุกตัวอ่านข้อมูล · ontology และกราฟตัดสินว่ามันเข้าใจอะไร |
| ซ้าย: What the agent asks | NVIDIA Auto Ontology: คำนี้หมายถึงอะไร · AWS Context Ontology Accelerator: เชื่อนิยามข้ามระบบได้ไหม · Google Procedural Graphs: ควรทำอะไรต่อ |
| กลาง | AI Agent ("Why did Q3 revenue drop?") → Databases · Metadata · Documents → Meaning → Facts → Action → Grounded answer |
| ขวา: Where it fits | Enterprise analytics (MCP · CLI · API) · Shared definitions across systems (MCP; มาตรฐานช่วยให้ให้เหตุผลได้ แต่ไม่รับประกัน) · Long multi-step tasks (งานวิจัยระยะต้น) |
| ล่าง | Semantic Spine: Meaning → Facts → Context → Action · NVIDIA + AWS ครอบ Meaning/Facts · Context ไม่มีใครครอบ · Google ครอบ Action |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** ป้าย "Illustrative: how the three approaches could fit together" — เป็นการประกอบภาพของผู้เขียน ไม่ใช่สถาปัตยกรรมที่ทั้งสามบริษัทออกแบบร่วมกัน
- **(ความเห็น):** ช่อง "Context" ที่ว่างคือที่ข้อมูลสถานการณ์ เช่น ใครถาม สิทธิ์อะไร ช่วงเวลาไหน ต้องมาจาก context layer ขององค์กรเอง

### มุมวิพากษ์
- ทั้งสามเครื่องมืออายุน้อย Procedural Graphs เป็นงานวิจัย ส่วน AWS Context เองยังมีข้อมูลสถานะไม่ตรงกันระหว่างแหล่ง
- ภาพไม่พูดถึงต้นทุนดูแล ontology หลังเปิดใช้ ใครเป็นเจ้าของนิยามเมื่อธุรกิจเปลี่ยน

### นำไปใช้
- **เจ้าของข้อมูล (data owner)** · ตัดสินนิยามตัวชี้วัดหลัก · วัดจำนวนนิยามที่อนุมัติแล้วเทียบกับที่ใช้จริง
- **ทีม analytics** · ตัดสินว่า agent อ่านนิยามผ่าน MCP หรือ semantic layer · วัดคำตอบที่ตัวเลขตรงกับรายงานทางการ (ต้องวัดก่อน)

### คนฟังอาจถาม
1. ต้องใช้ทั้งสามเครื่องมือไหม → ไม่ ภาพแยกปัญหาให้เห็น เลือกตามปัญหาที่เจอก่อน
2. RDF/OWL จำเป็นไหม → จำเป็นเมื่อต้องแชร์นิยามข้ามระบบ ถ้าใช้ในเครื่องมือเดียว semantic layer อาจพอ

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Procedural graph | กราฟของขั้นตอนงาน (ขั้นนี้ → สัมพันธ์ → ขั้นนั้น) ใช้แนะนำ agent ว่าควรทำอะไรต่อ |
| Guidance model | โมเดลที่อ่านกราฟย่อยแล้วเขียนคำใบ้ใส่ prompt ของ agent โดยไม่บังคับ |
| Semantic spine | แนวคิดในภาพ: ความหมาย → ข้อเท็จจริง → บริบท → การกระทำ ต่อเป็นแกนเดียว |
| SHACL | ภาษาตรวจรูปร่างข้อมูลในกราฟ RDF ว่าตรงกติกาไหม |

## ทบทวนความจำ
1. NVIDIA, AWS, Google ตอบคำถามอะไร → คำนี้หมายถึงอะไร · เชื่อนิยามได้ไหม · ทำอะไรต่อ
2. Semantic Spine มีสี่ส่วนอะไร → Meaning · Facts · Context · Action
3. ส่วนไหนภาพบอกว่ายังไม่มีใครครอบ → Context
4. AWS COA เก็บกราฟด้วยมาตรฐานอะไร → RDF · OWL 2 · SHACL · SPARQL
5. guidance model ทำอะไร → เขียนคำใบ้สำหรับขั้นปัจจุบัน แนะนำ ไม่ได้สั่ง

## เชื่อมโยง
- [[2026-12-13-nvidia-auto-ontology-hands-on]] — ลอง NVIDIA Auto Ontology จริง
- [[2026-12-08-own-your-ontology]] — เป็นเจ้าของ ontology เอง (ผู้เขียนคนเดียวกัน)
- [[2026-12-08-ontology-guardrails-agent-loop]] — ontology เป็นด่านตรวจของ agent
- [[2026-12-14-enterprise-semantic-architecture]] — สถาปัตยกรรมความหมายระดับองค์กร

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| AWS Context Ontology Accelerator เป็น open source · AI ร่าง ผู้เชี่ยวชาญอนุมัติ · กราฟมาตรฐาน W3C · ใช้ผ่าน MCP | ✅ ยืนยัน (ประกาศ 31 ก.ค. 2026 · Apache 2.0) | [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2026/07/aws-context--ontology-accelarator-generally-available) · [GitHub](https://github.com/aws/context-ontology-accelerator) |
| Google Procedural Graphs: guidance model แนะนำ ไม่สั่ง · กราฟปรับตัวเอง | ✅ ยืนยัน (arXiv 2609.09153 · Google, Georgia Tech, Peking University) | [arXiv](https://arxiv.org/pdf/2609.09153) |
| NVIDIA Auto Ontology จับคู่คำธุรกิจกับคอลัมน์และ SQL attribute | ✅ ตรงกับที่ตรวจไว้ใน [[2026-12-13-nvidia-auto-ontology-hands-on]] | โน้ตเดิม |

## ถ้อยคำจากต้นฉบับ
- ชื่อ: "What ontologies and graphs give an AI Agent" · ซับ: "Semantic context from NVIDIA, AWS and Google" · ป้าย "Illustrative: how the three approaches could fit together"
- The idea: "Every AI Agent reads your data. Ontology and graph decide what it understands."
- What the agent asks (Three questions, three answers): NVIDIA Auto Ontology "What does this term mean here? Maps business terms to columns and reusable SQL attributes" · AWS Context Ontology Accelerator "Can I trust this definition across systems? AI drafts, experts approve every element" · Google Procedural Graphs "What should I do next? Turns the nearby subgraph into a step hint"
- กลาง: AI Agent "Why did Q3 revenue drop?" · Enterprise data in: Databases · Metadata · Documents · Meaning: orders.amount / refunds.amount —maps_to→ Revenue → SQL attribute · "One term, mapped to its columns" · "same term, now approved" · Facts: "Approved before agents use it" · Revenue — Customer · Product · Region · "Knowledge graph you own" · RDF · OWL 2 · SHACL · SPARQL · Action: Subgraph (Find metric → Check definition → Run query → Compare quarters → Report) · Guidance model → "Hint for the current step — Guides, does not dictate" · "Refiner edits the graph" · "Failed + successful runs" · Grounded answer "One meaning, approved facts, a guided next step"
- ขวา: Three sources: NVIDIA (open-source library) · AWS (open-source accelerator) · Google (research paper) · Where it fits: Enterprise analytics (MCP · CLI · API) "Same number for the same metric" · Shared definitions across systems (MCP) "Standards enable reasoning, not guarantee it" · Long, multi-step tasks ("Early research: test first") "Where agents lose the objective or call tools out of order" · "Meaning, trust and next steps are three separate problems"
- ล่าง: The Semantic Spine: Meaning → Facts → Context → Action · "NVIDIA + AWS" · "Not covered by these three" · "Google"
- โลโก้บริษัทและรูปผู้เขียนในภาพไม่ได้นำมาใช้
