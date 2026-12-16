---
title: AI agent ตอบผิดเพราะขาด context สามชั้น — ความหมาย ความเชื่อถือ ขั้นตอน
source: Why your AI agent gives wrong answers — Ashwini G — โพสต์ LinkedIn (ภาพ + ข้อความ)
source_date: unknown
captured: 2026-12-04
type: infographic
tags: [#ontology, #semantic-layer, #agentic-AI, #knowledge-graph]
related: [[2026-12-03-ontology-connective-tissue-agentic-ai]], [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-12-03-ontology-knowledge-layer-answer-path]], [[2026-12-13-nvidia-auto-ontology-hands-on]], [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]], [[2026-12-16-enterprise-context-architecture-buy-vs-own]]
---

# AI agent ตอบผิดเพราะขาด context สามชั้น — ความหมาย ความเชื่อถือ ขั้นตอน

**Infographic:** [2026-12-04-agent-context-gaps-infographic.html](../assets/2026-12-04-agent-context-gaps-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-agent-context-gaps-infographic.html)

**Replica:** [2026-12-04-agent-context-gaps-replica.html](../assets/2026-12-04-agent-context-gaps-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-agent-context-gaps-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** agent ที่ต่อฐานข้อมูลองค์กรแล้วยังตอบตัวเลขผิด ผิดที่โมเดล หรือผิดที่ข้อมูลที่ให้มันรู้

## เข้าใจใน 2 นาที
ผู้บริหารบริษัทค้าปลีกถาม agent ว่า "ทำไมรายได้ไตรมาส 3 ลด" agent ตอบเร็วและมั่นใจ แต่ตัวเลขไม่ตรงกับฝ่ายบัญชี เพราะมันรวมยอดขายแต่ลืมหักยอดคืนเงิน แถมคำว่า "ลูกค้า" ของฝ่ายขายกับฝ่ายบัญชีนับไม่เหมือนกัน และมันรันรายงานก่อนเช็กว่าใช้สูตรไหน (ตัวอย่างสมมติ)

แก่นของภาพนี้คือ **agent ตอบผิดส่วนใหญ่ไม่ใช่เพราะโมเดลแย่ แต่เพราะขาด context** และ context ที่ขาดมีสามชั้นแยกกัน คือความหมาย (คำนี้คำนวณยังไง) ความเชื่อถือ (ทุกระบบตกลงนิยามเดียวกันไหม) และขั้นตอน (ควรทำอะไรต่อ) เหมือนพนักงานใหม่เก่งมาก แต่ยังไม่รู้ศัพท์บริษัท ไม่รู้ว่าฝ่ายไหนนับแบบไหน และไม่รู้ลำดับงาน ซ่อมแค่ชั้นเดียว agent ก็ยังพลาดในอีกสองชั้น

### 3 เรื่องที่ต้องจำ
1. **ช่องว่างความหมาย: "รายได้" ไหน** — ผูกคำธุรกิจกับคอลัมน์จริง และเขียนสูตรเป็น SQL ที่คนตรวจรับรองแล้ว ก่อนให้ agent ใช้ · *ในฉากของเรา:* รายได้ = ยอดขาย − ยอดคืนเงิน เป็นสูตรเดียวที่ทุกทีมใช้ ภาพยกตัวอย่าง NVIDIA Auto Ontology
2. **ช่องว่างความเชื่อถือ: ทุกระบบตกลงตรงกันไหม** — ให้ AI ร่าง ontology (แผนที่ความหมายและความสัมพันธ์ของคำ) แล้วให้ผู้เชี่ยวชาญอนุมัติ เก็บใน knowledge graph (ฐานข้อมูลที่เก็บความสัมพันธ์ของสิ่งต่าง ๆ) ขององค์กรเอง · *ในฉากของเรา:* ฝ่ายขายกับฝ่ายบัญชีใช้นิยาม "ลูกค้า" ที่อนุมัติแล้วชุดเดียว ภาพยกตัวอย่าง AWS Context Ontology Accelerator
3. **ช่องว่างขั้นตอน: ต้องทำอะไรต่อ** — เก็บลำดับงานเป็นกราฟ ให้โมเดลแนะนำขั้นถัดไปแบบ "สะกิด ไม่ใช่สั่ง" และปรับกราฟจากรอบที่สำเร็จกับรอบที่พลาด · *ในฉากของเรา:* ก่อนรันรายงาน agent ถูกสะกิดให้เช็กนิยามตัวชี้วัดก่อน ภาพยกตัวอย่าง Google Procedural Graphs

**คำช่วยจำ:** คำนี้คืออะไร · ทุกคนตกลงไหม · ทำอะไรต่อ

### ระวัง
- Procedural Graphs ยังเป็นงานวิจัย ผู้เขียนเองแนะนำให้ทดลองก่อนใช้จริง
- ใช้มาตรฐาน RDF/OWL ไม่ได้แปลว่า agent จะให้เหตุผลถูกเอง ผู้เขียนเตือนว่ามาตรฐานทำให้ "เป็นไปได้" ไม่ใช่ "อัตโนมัติ"

### เล่าต่อใน 1 นาที
> agent ตอบผิดส่วนใหญ่ไม่ใช่ความผิดของโมเดล แต่เพราะมันขาด context ลองนึกถึงผู้บริหารที่ถามว่าทำไมรายได้ไตรมาส 3 ลด แล้วได้ตัวเลขที่ไม่ตรงกับบัญชี เรื่องแรก มันไม่รู้ว่ารายได้ต้องหักยอดคืนเงิน ต้องมีสูตรที่คนรับรองแล้ว เรื่องที่สอง ฝ่ายขายกับบัญชีนับลูกค้าไม่เหมือนกัน ต้องมีนิยามที่อนุมัติชุดเดียว เรื่องสุดท้าย มันรันรายงานก่อนเช็กนิยาม ต้องมีคนหรือระบบสะกิดลำดับงาน ลองเอาคำตอบผิดสิบข้อล่าสุดมาแยกว่าผิดชั้นไหน กองที่ใหญ่สุดคือจุดเริ่ม

### ทำพรุ่งนี้
เจ้าของ agent ดึงคำตอบผิด 10 ข้อล่าสุด ติดป้าย meaning / trust / procedure แล้วนับว่ากองไหนใหญ่สุด

---

## เจาะลึก
### โครงของต้นฉบับ
คำถาม "Why did Q3 revenue drop?" → สามแถว แต่ละแถว: ช่องว่าง (ซ้าย สีเขียว/ส้ม/น้ำเงิน) → กลไก (กลาง) → ใช้ที่ไหน (ขวา) → Grounded answer · รายละเอียดป้ายดูถ้อยคำจากต้นฉบับ

| ชั้น | ช่องว่าง | กลไกในภาพ | ใช้กับ |
|---|---|---|---|
| Meaning | "รายได้" ไหน | คอลัมน์ → คำธุรกิจ → SQL ที่รับรองแล้ว | analytics agent (MCP · CLI · API) |
| Trust | ทุกระบบตกลงไหม | AI ร่าง ผู้เชี่ยวชาญอนุมัติ เก็บใน knowledge graph (RDF · OWL 2 · SHACL · SPARQL) | คำศัพท์กลางข้ามระบบและคู่ค้า (MCP · SPARQL) |
| Procedure | ทำอะไรต่อ | กราฟขั้นตอน + guidance model + refiner | งานหลายขั้นที่หลุดทาง (งานวิจัย) |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| fix what it understands before its prompts | แก้ข้อมูลความหมายก่อนแก้ prompt คุ้มกว่า เพราะใช้ซ้ำได้กับทุก agent **(ความเห็น)** |
| สามชั้นแยกกัน แก้ชั้นเดียวยังพลาดอีกสองชั้น | งานสามชั้นมีเจ้าของต่างกัน: data/BI · data governance · ทีม agent **(อนุมาน)** |
| AI proposes · experts sign off | ตรงกับหลัก "agent เสนอ คนอนุมัติ" ที่ใช้กับงานเขียนข้อมูล |
| ติดป้ายคำตอบผิด 10 ข้อ | เป็นการทำ error analysis ขนาดเล็ก ใช้แทนการเดาว่าควรลงทุนชั้นไหน |

### มุมวิพากษ์
- สามเครื่องมือที่ยกมาเป็นตัวอย่างของแต่ละชั้น ไม่ใช่ทางเดียว องค์กรที่มี semantic layer ใน BI อยู่แล้ว (เช่น dbt, LookML) อาจปิดชั้นความหมายได้โดยไม่ต้องเปลี่ยนเครื่องมือ **(ความเห็น)**
- การให้คนรับรองทุกสูตรและนิยามใช้เวลามาก ภาพไม่ได้บอกว่าใครรับผิดชอบและใช้เวลาเท่าไร
- ผล "21 ใน 24" มาจากชุดทดสอบของงานวิจัย ไม่ใช่งานจริงในองค์กร
- ยังมีสาเหตุอื่นที่ทำให้ตอบผิด เช่นข้อมูลต้นทางผิดหรือล้าสมัย ซึ่งสามชั้นนี้ไม่ได้แก้

### นำไปใช้
- Data/BI owner · รับรองสูตรตัวชี้วัดหลัก 10 ตัวก่อนเปิดให้ agent · วัดสัดส่วนคำตอบที่ตรงกับรายงานบัญชี (ต้องวัดก่อน)
- Data governance · อนุมัตินิยามคำที่ขัดกันข้ามฝ่าย เช่น ลูกค้า สาขา · วัดจำนวนคำที่มีนิยามอนุมัติแล้ว (ต้องวัดก่อน)
- เจ้าของ agent · ติดป้ายคำตอบผิดตามสามชั้นทุกเดือน · วัดว่ากองใหญ่สุดลดลงหลังแก้ (baseline = 10 ข้อแรก)

### คนฟังอาจถาม
- **"ontology กับ semantic layer ต่างกันยังไง"** — semantic layer ผูกคำกับคอลัมน์และสูตรเพื่อให้ได้ตัวเลขเดียว ontology กว้างกว่า บอกว่าคำต่าง ๆ สัมพันธ์กันอย่างไรข้ามระบบ
- **"ใช้โมเดลเก่งขึ้นไม่พอเหรอ"** — โมเดลเก่งแค่ไหนก็ไม่รู้ว่าบริษัทคุณหักยอดคืนเงินจากรายได้หรือเปล่า ต้องบอกมัน ส่วนตัวเลขว่าแก้ context แล้วแม่นขึ้นเท่าไรในองค์กรยังไม่มีข้อมูลยืนยัน
- **"เริ่มยังไง"** — ติดป้ายคำตอบผิดสิบข้อ แล้วเริ่มที่ชั้นที่ผิดมากสุด

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Meaning gap | agent ไม่รู้ว่าคำธุรกิจคำนวณจากอะไร | รู้คำแต่ไม่รู้สูตร | ตัวเลขไม่ตรงรายงานทางการ | รวมยอดขายแต่ไม่หักคืนเงิน | แก้ด้วย prompt ทีละ agent |
| Trust gap | ระบบหรือฝ่ายต่าง ๆ นิยามคำเดียวกันไม่ตรงกัน | แต่ละฝ่ายพูดภาษาต่างกัน | ตัวเลขเถียงกันข้ามฝ่าย | ฝ่ายขายกับบัญชีนับลูกค้าต่างกัน | ให้ AI ตัดสินนิยามเองโดยไม่มีคนอนุมัติ |
| Procedure gap | agent ไม่รู้ลำดับขั้นตอนที่ถูก | เก่งแต่ทำผิดลำดับ | งานหลายขั้นหลุดทาง | รันรายงานก่อนเช็กนิยาม | ใช้กฎตายตัวทุกขั้นจนยืดหยุ่นไม่ได้ |
| Certified metric | สูตรตัวชี้วัดที่คนตรวจและรับรองแล้ว | สูตรทางการที่ทุกคนใช้ | ตัวเลขเดียวทั้งองค์กร | SUM(orders) − SUM(refunds) | รับรองแล้วไม่มีเจ้าของดูแลต่อ |
| Procedural graph | กราฟที่เก็บขั้นตอนและความสัมพันธ์ของขั้นตอน | แผนผังลำดับงานที่ปรับตัวได้ | ลดการหลุดทางในงานหลายขั้น | หาตัวชี้วัด → เช็กนิยาม → รัน → เทียบ → รายงาน | ยังเป็นงานวิจัย |
| Guidance model | โมเดลที่อ่านกราฟรอบ ๆ แล้วแนะนำขั้นถัดไป | คนสะกิดข้างหลัง | ช่วยโดยไม่แย่งการตัดสินใจ | "ลองเช็กนิยามก่อน" | ทำให้คำแนะนำกลายเป็นคำสั่ง |
**คำที่มีอยู่แล้ว:** [[glossary#Ontology]] — ในภาพนี้ AI ร่างและคนอนุมัติ · [[glossary#Semantic layer]] — กลไกของชั้น meaning · [[glossary#Knowledge graph]] — ที่เก็บ ontology ของชั้น trust

## ทบทวนความจำ
1. ตามภาพนี้ agent ตอบผิดส่วนใหญ่เพราะอะไร → ขาด context ไม่ใช่โมเดลแย่
2. ช่องว่างความหมายแก้อย่างไร → ผูกคำธุรกิจกับคอลัมน์ และใช้สูตร SQL ที่คนรับรองแล้ว
3. ช่องว่างความเชื่อถือแก้อย่างไร → AI ร่าง ontology ผู้เชี่ยวชาญอนุมัติ เก็บใน knowledge graph ขององค์กร
4. ช่องว่างขั้นตอนแก้อย่างไร → กราฟขั้นตอน + โมเดลแนะนำขั้นถัดไป + ปรับกราฟจากรอบที่พลาดและสำเร็จ
5. กับดัก: แก้ชั้นเดียวพอไหม → ไม่พอ agent ยังพลาดในอีกสองชั้น

## เชื่อมโยง
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — ontology ตอบสี่คำถาม มีอะไร หมายถึงอะไร ต่อกันอย่างไร ทำอะไรได้ ภาพนี้ใช้สามข้อหลังเป็นสามชั้น
- [[2026-12-03-shared-enterprise-ontology-agents]] — ความหมายร่วมมีเจ้าของและเวอร์ชัน คือชั้น trust ในภาพนี้
- [[2026-12-03-ontology-knowledge-layer-answer-path]] — แยกทางตอบตามชนิดคำถาม ชั้น meaning ในภาพนี้คือทางของคำถามตัวเลข
- [[2026-12-13-nvidia-auto-ontology-hands-on]] — agent ตอบผิดเพราะขาดบริบทสามชั้น (กล่าวถึง Auto Ontology)
- [[2026-12-16-ontology-agentic-rag-vs-agentic-rag]] — ช่องว่าง meaning คือสิ่งที่ Ground ปิด
- [[2026-12-16-enterprise-context-architecture-buy-vs-own]] — agent ตอบผิดเพราะขาด context สามชั้น

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวลายจุด หัวดำ-ส้ม กล่อง AI Agent สีดำด้านบน สามแถวสี เขียว (meaning) ส้ม (trust) น้ำเงิน (next step) แต่ละแถวมีการ์ดช่องว่างซ้าย กรอบเส้นประกลาง และการ์ด "Where it fits" ขวา เส้นประเหลืองต่อทุกกล่อง จบที่ Grounded answer และข้อสรุป

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| NVIDIA Auto Ontology สร้าง semantic layer จาก metadata ให้คนรับรอง และเปิดผ่าน MCP, CLI, API (โอเพนซอร์ส) | ✅ ยืนยัน | README ของโครงการ [GitHub](https://raw.githubusercontent.com/NVIDIA/auto-ontology/HEAD/README.md) · ข่าว [MarkTechPost](https://www.marktechpost.com/2026/11/01/nvidia-auto-ontology-open-source-semantic-layer-ai-agents/) |
| AWS Context Ontology Accelerator: AI ร่าง ผู้เชี่ยวชาญอนุมัติ เก็บใน knowledge graph ตามมาตรฐาน W3C มี MCP server | ✅ ยืนยัน | ประกาศ [AWS](https://aws.amazon.com/about-aws/whats-new/2026/07/aws-context--ontology-accelarator-generally-available) · [GitHub](https://github.com/aws/context-ontology-accelerator) |
| Procedural Graphs: guidance model แนะนำ refiner แก้กราฟ อันดับ 1 หรือเสมอใน 21 จาก 24 การทดสอบ | ✅ ยืนยันจากสรุปรอง (ยังไม่ได้เปิดตัวเปเปอร์) | งานวิจัย [arXiv 2609.09153](https://arxiv.org/pdf/2609.09153) · สรุป [DAIR AI](https://academy.dair.ai/papers/procedural-graphs-self-evolving-execution-structures-for-llm-agents-2609.09153) |
| Procedural Graphs เป็นของ Google | ⚠️ ยังไม่ได้ตรวจจากตัวเปเปอร์ (แหล่งรองบอกว่ามีผู้เขียนจาก Google Cloud) | [Crypto Briefing](https://cryptobriefing.com/google-procedural-graphs-llm-agents/) |

### แหล่งอ้างอิง
- Ashwini G, "Why your AI agent gives wrong answers" — ภาพและโพสต์ LinkedIn ที่ผู้ใช้ส่งมา (ไม่มีลิงก์)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Why your AI agent gives wrong answers · 3 context gaps, and how ontologies & graphs close them
- Top: AI Agent · "Why did Q3 revenue drop?" · reads databases · metadata · docs
- Row 1 (green): NVIDIA Auto Ontology · THE MEANING GAP · Which "revenue" do you mean? · ✗ Sums orders, forgets refunds · ✓ One certified revenue formula · 1 · MEANING: orders.amount, refunds.amount —maps_to→ Revenue → SUM(orders) − SUM(refunds) · Certified SQL attribute · WHERE IT FITS: MCP · CLI · API · Analytics agents · One agreed number for every team. · Open source · people certify it first
- Row 2 (orange): AWS Context Ontology Accelerator · THE TRUST GAP · Do all my systems agree on it? · ✗ Sales and Finance define "customer" differently · ✓ One approved definition, everywhere · 2 · TRUST: Revenue → Customer · Product · Region (✓) · AI proposes · experts sign off · Stored in your own knowledge graph · RDF · OWL 2 · SHACL · SPARQL · WHERE IT FITS: MCP · SPARQL · One shared vocabulary · Same definitions across systems and partners. · ⚠ Formal standards make reasoning possible, not automatic
- Row 3 (blue): Google Procedural Graphs · THE PROCEDURE GAP · What's my next move? · ✗ Runs the report before checking the metric · ✓ A hint: check the definition first · 3 · NEXT STEP: Find metric → Check definition → Run query → Compare quarters → Report (subgraph) · Guidance model → Suggested next step (a nudge, not an order) · Refiner compares failed vs successful runs · Rewrites the graph over time · WHERE IT FITS: Early research · Long, multi-step tasks · Workflows that drift off course. · Research paper · pilot first · #1 or tied in 21 of 24 tests
- Bottom: ✓ Grounded answer · Right term · trusted definition · sensible next step · Meaning, trust and procedure are different layers. Fix only one, and the agent still fails on the other two. · Save this for your next agent design review · Ashwini G · Senior AI/ML Engineer

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `I'd fix what it understands before I fix its prompts` — แปล: แก้สิ่งที่มันเข้าใจก่อนแก้ prompt
2. `Most wrong agent answers aren't model failures. They're missing context.` — แปล: คำตอบผิดส่วนใหญ่ไม่ใช่โมเดลพัง แต่ขาด context
3. `reviewed SQL that people certify before agents query it` — แปล: SQL ที่คนรับรองก่อนให้ agent ใช้
4. `formal standards make reasoning possible, not automatic` — แปล: มาตรฐานทำให้ให้เหตุผลได้ ไม่ใช่ได้เอง
5. `The biggest pile tells you where to start` — แปล: กองที่ใหญ่สุดบอกว่าเริ่มตรงไหน

**อ้างตรง:** "Fix only one, and the agent still fails on the other two."
**อ้างอิง:** Ashwini G · Why your AI agent gives wrong answers · โพสต์ LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
