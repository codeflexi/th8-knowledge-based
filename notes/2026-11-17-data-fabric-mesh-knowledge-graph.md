---
title: Data fabric vs data mesh vs knowledge graph — สามปัญหาที่ต่างกัน ทางที่ไหล ใครเป็นเจ้าของ และความหมาย
source: infographic "Data Fabric vs. Data Mesh vs. Knowledge Graph" + โพสต์ LinkedIn ประกอบ (ผู้เขียนจาก Eclipse Consulting Group ตามที่โพสต์ระบุ ไม่ระบุชื่อบุคคล)
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#data-architecture, #data-mesh, #data-fabric, #knowledge-graph, #data-governance]
related: [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-17-enterprise-context-fabric]], [[2026-11-17-medallion-architecture-three-infographics]], [[2026-11-17-gcp-lakehouse-reference-architecture]], [[2026-11-23-data-modelling-architecture-wheel]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-12-02-end-to-end-data-mesh-architecture]], [[2026-12-04-genai-databases-nine-types]], [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]], [[2026-12-16-twelve-data-architectures-where-context-lives]]
---

# Data fabric vs data mesh vs knowledge graph — สามปัญหาที่ต่างกัน ทางที่ไหล ใครเป็นเจ้าของ และความหมาย

**Infographic:** [fabric-mesh-graph-infographic.html](../assets/fabric-mesh-graph-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [fabric-mesh-graph-replica.html](../assets/fabric-mesh-graph-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** สามคำนี้ไม่ได้แข่งกัน แต่ตอบคนละคำถาม: fabric ตอบว่าข้อมูลไหลข้ามระบบอย่างไร (สถาปัตยกรรม), mesh ตอบว่าใครรับผิดชอบข้อมูล (operating model), knowledge graph ตอบว่าสิ่งต่าง ๆ เกี่ยวข้องกันอย่างไร (ความหมาย) และเอาเครื่องมือของข้อหนึ่งไปแก้ปัญหาของอีกข้อไม่ได้
**ภาพเปรียบ:** การบริหารเมือง: ถนน ท่อประปา สายไฟ ที่เชื่อมทุกย่าน คือ fabric · สำนักงานเขตที่แต่ละเขตดูแลพื้นที่ของตัวเองภายใต้กติกากลางของกรุงเทพฯ คือ mesh · แผนที่ที่บอกว่าโรงพยาบาลนี้อยู่เขตไหน ใกล้สถานีอะไร รับสิทธิ์บัตรทองไหม คือ knowledge graph สร้างถนนเพิ่มไม่ได้ทำให้รู้ว่าใครต้องซ่อมท่อ
**จำ 3 ข้อ**
1. **Fabric เชื่อมสภาพแวดล้อม** — integration, metadata, lineage, quality, governance, access, automation ข้ามระบบที่กระจัดกระจาย
2. **Mesh กระจายความรับผิดชอบ** — domain เป็นเจ้าของ data product บน self-service platform ภายใต้ federated governance
3. **Graph เชื่อมความหมาย** — entity และความสัมพันธ์ที่เครื่องอ่านได้ พร้อมบริบททางธุรกิจ
**คำช่วยจำ:** "ทางไหล · เจ้าของ · ความหมาย"
**ภาพรวมเป็นขั้นตอน:** Mesh กำหนดว่าใครเป็นเจ้าของ → Fabric ให้ความสามารถกลางในการเชื่อม กำกับ ค้นหา ส่งต่อ → Graph ทำให้คนและเครื่องเข้าใจความสัมพันธ์ข้าม domain
**Think on Your Feet (60–90 วินาที)** — โครง: 3 ด้าน
> สามคำนี้มักถูกพูดรวมกัน แต่แก้ปัญหาคนละเรื่อง… เรื่องแรก fabric คือถนนและท่อของเมืองข้อมูล ตอบว่าข้อมูลไหลข้ามระบบได้อย่างไร… เรื่องที่สอง mesh คือสำนักงานเขต ตอบว่าใครรับผิดชอบข้อมูลไหน ภายใต้กติกากลาง… เรื่องที่สาม knowledge graph คือแผนที่ที่บอกว่าอะไรเกี่ยวกับอะไร… ความผิดพลาดที่พบบ่อยคือซื้อเครื่องมือ integration มาแก้ปัญหาว่าไม่มีเจ้าของข้อมูล หรือวาดแผนผัง operating model แล้วหวังว่าระบบจะเชื่อมกันเอง… ปัญหาข้อมูลของคุณตอนนี้ เป็นเรื่องทางไหล เจ้าของ หรือความหมาย
**ทำพรุ่งนี้ได้เลย:** ไล่ปัญหาข้อมูล 5 เรื่องที่ทีมบ่นบ่อยที่สุด แล้วติดป้ายว่าแต่ละเรื่องเป็นปัญหาทางไหล เจ้าของ หรือความหมาย ก่อนคุยเรื่องเครื่องมือ
**⚠️ ข้อควรระวัง:** ทั้งสามคำถูกใช้ขายเครื่องมือราคาแพง ("marketecture") ได้ง่าย ตามที่โพสต์เตือนเอง · องค์กรขนาดกลางไม่จำเป็นต้องมีครบทั้งสามในรูปเต็ม

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** fabric, mesh, knowledge graph ต่างกันอย่างไร และทำงานร่วมกันอย่างไร · **ทำไมตอนนี้:** vendor ใช้สามคำนี้ปนกัน และ AI ต้องการทั้งข้อมูลที่ไหลถึง มีเจ้าของ และมีความหมาย ทำให้ทั้งสามถูกพูดถึงพร้อมกัน
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Fabric เป็น architectural approach, mesh เป็น operating model, graph เป็น semantic structure | สามระดับของการตัดสินใจ: เทคโนโลยี, คนและความรับผิดชอบ, ภาษาร่วมขององค์กร |
| แก้ ownership ที่ไม่ชัดด้วยเทคโนโลยี integration ไม่ได้ | ซื้อ fabric platform ไม่ได้ทำให้ฝ่ายขายยอมรับผิดชอบคุณภาพข้อมูลลูกค้า |
| แก้ infrastructure ที่กระจัดกระจายด้วยแผนผัง operating model ไม่ได้ | ประกาศ domain ownership แล้ว ถ้าไม่มี platform กลาง แต่ละ domain สร้างท่อของตัวเองซ้ำกัน |
| สร้างความหมายร่วมด้วยการเชื่อมระบบเพิ่มไม่ได้ | ต่อระบบได้ครบ แต่ "ลูกค้า" ใน CRM กับ ERP ยังนิยามไม่ตรงกัน ต้องตกลงความหมายก่อน |
| องค์กรที่โตแล้วต้องมีทั้งสามทำงานร่วมกัน | ลำดับการลงทุนขึ้นกับว่าปัญหาที่เจ็บที่สุดอยู่ตรงไหน ไม่ต้องเริ่มพร้อมกัน (ความเห็น) |

## หลักการสำคัญ
1. **วินิจฉัยก่อนเลือกเครื่องมือ** — ปัญหาทางไหล เจ้าของ หรือความหมาย ต้องตอบก่อนพูดชื่อสถาปัตยกรรม
2. **Mesh ต้องมี platform รองรับ** — ความรับผิดชอบที่กระจายโดยไม่มีของกลาง กลายเป็นการทำซ้ำ
3. **Graph เริ่มจากคำถามธุรกิจ** — ออกแบบ ontology จากคำถามที่ต้องตอบ ไม่ใช่จากการโยงทุกตาราง
4. **Fabric ไม่ได้แทนการกำกับดูแล** — metadata อัตโนมัติช่วยได้ แต่ต้องมีคนตัดสินว่าอะไรถูก

## เฟรมเวิร์ก
| | Data fabric | Data mesh | Knowledge graph |
|---|---|---|---|
| คืออะไร | Architectural approach | Operating model | Semantic structure |
| ทำอะไร | เชื่อมข้อมูลข้ามองค์กรด้วยความสามารถกลาง | จัดคนและทีมตาม domain ที่เป็นเจ้าของและส่ง data product | จับและเชื่อมความหมายข้ามข้อมูล เผยความสัมพันธ์ |
| ตอบคำถาม | ข้อมูลไหลข้ามสภาพแวดล้อมซับซ้อนอย่างฉลาดและสม่ำเสมอได้อย่างไร | ความรับผิดชอบในการสร้างและดูแลข้อมูลควรกระจายอย่างไร | สิ่งเหล่านี้เกี่ยวข้องกันอย่างไร และเรียนรู้อะไรจากความสัมพันธ์ได้ |
| Key focus | integration · connectivity · automation · governance | domain ownership · data products · self-service · federated governance | entities · relationships · semantics · context |
| ผลลัพธ์หลัก | ข้อมูลไหลราบรื่นและเชื่อถือได้ทั่วองค์กร | ความรับผิดชอบชัดและขยายได้ | ความหมายร่วมที่ทำให้เข้าใจและใช้ข้อมูลอย่างฉลาด |
**รวมกัน:** fabric (connective tissue) + mesh (ownership, products) + graph (shared meaning) = connected environment · aligned accountability · shared meaning · real business value

## วิเคราะห์ 5 มุม
- **Business:** ปัญหาที่ผู้บริหารเห็น ("ตัวเลขไม่ตรงกัน", "รอข้อมูลนาน", "ไม่รู้ใครรับผิดชอบ") แต่ละอาการชี้ไปคนละแนวทาง
- **People:** mesh เปลี่ยนงานของฝ่ายธุรกิจมากที่สุด ต้องมีคนใน domain รับเป็นเจ้าของ data product จริง
- **Technology:** fabric และ graph พึ่ง metadata ร่วมกัน catalog ที่ดีเป็นฐานของทั้งสอง
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** คำถามข้ามฝ่าย เช่น "ลูกค้ากลุ่มนี้ซื้ออะไร ผ่านสาขาไหน เสี่ยงแค่ไหน" ตอบได้จากข้อมูลที่มีเจ้าของ ไหลถึง และนิยามตรงกัน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Data fabric | แนวทางสถาปัตยกรรมที่ให้ความสามารถกลาง (integration, metadata, lineage, quality, governance, access, automation) เพื่อเชื่อมและส่งข้อมูลข้ามระบบและสภาพแวดล้อม | ถนน ท่อประปา สายไฟ ที่เชื่อมทุกย่านของเมือง | ทีมใช้ข้อมูลข้ามระบบได้โดยไม่ต้องสร้างท่อเองทุกครั้ง | ดึงข้อมูลลูกค้าจาก SaaS, ERP, cloud ผ่านชั้นเดียวที่มีสิทธิ์และ lineage | ซื้อเป็นผลิตภัณฑ์เดียวแล้วคิดว่าได้ governance มาด้วย |
| Active metadata | metadata ที่ระบบใช้ทำงานจริง เช่น แจ้งเตือน แนะนำ หรือสั่งงานอัตโนมัติ ไม่ใช่แค่เก็บไว้อ่าน | ป้ายจราจรอัจฉริยะที่เปลี่ยนสัญญาณตามรถจริง แทนป้ายเหล็กติดตาย | ลดงานคนในการดูแลคุณภาพและสิทธิ์ | ตารางถูกติดป้าย PII แล้วระบบปิดบังคอลัมน์ให้อัตโนมัติ | metadata ผิดแล้วระบบทำผิดอัตโนมัติด้วย |
| Domain ownership | ฝ่ายธุรกิจที่ใกล้ข้อมูลที่สุดเป็นเจ้าของ ดูแลคุณภาพ และส่งข้อมูลเป็น product ให้คนอื่นใช้ | สำนักงานเขตดูแลถนนในเขตตัวเอง | คนที่รู้ความหมายข้อมูลดีที่สุดรับผิดชอบคุณภาพ | ฝ่ายสินเชื่อเป็นเจ้าของ data product "สัญญาเงินกู้" | ให้ชื่อเจ้าของแต่ไม่ให้คนและงบ |
| Marketecture | แผนผังสถาปัตยกรรมที่ใช้ขายมากกว่าใช้สร้าง ฟังดีแต่ไม่บอกว่าทำงานอย่างไร | โบรชัวร์คอนโดที่สวยกว่าห้องจริง | ระวังซื้อเครื่องมือแพงเพื่อแก้ปัญหาที่ไม่ใช่ปัญหาเทคโนโลยี | vendor ขาย "data mesh platform" ทั้งที่ mesh เป็นเรื่องคน | ปฏิเสธทุกแนวคิดเพราะคิดว่าเป็นแค่คำขาย |
**คำที่มีอยู่แล้ว:** [[glossary#Data mesh]] · [[glossary#Data product]] · [[glossary#Federated governance]] · [[glossary#Self-serve data platform]] · [[glossary#Knowledge graph]] — ภาพนี้เทียบกับ fabric และ mesh · [[glossary#Ontology]] — โครงสร้างความหมายที่ graph ใช้ · [[glossary#Semantic layer]] · [[glossary#Context fabric]] — ใช้คำว่า fabric เหมือนกันแต่หมายถึงบริบทให้ AI ไม่ใช่ data fabric

## มุมวิพากษ์
- การแยกสามคำชัดในภาพ แต่ในตลาดเส้นแบ่งเบลอ: vendor ขาย "fabric" ที่มี knowledge graph ข้างใน และ catalog ที่อ้างว่ารองรับ mesh ต้องถามว่าเครื่องมือแก้ปัญหาข้อไหนจริง
- Mesh ต้องการความพร้อมขององค์กรสูง (domain ที่มีคนด้านข้อมูล) องค์กรไทยขนาดกลางหลายแห่งยังมีทีมข้อมูลกลางทีมเดียว การกระจายเร็วเกินไปทำให้คุณภาพตก (ความเห็น)
- Knowledge graph ในภาพดูง่าย แต่การตกลง ontology ข้ามฝ่ายเป็นงานการเมืองมากกว่างานเทคนิค ภาพไม่บอกต้นทุนนี้
- โพสต์มาจากบริษัทที่ปรึกษา ซึ่งได้ประโยชน์เมื่อองค์กรเห็นว่าต้องทำทั้งสามอย่าง
- ไม่มีตัวเลขหรือกรณีศึกษาในภาพ เป็นกรอบแนวคิดล้วน

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| จัดปัญหาข้อมูลหลักเป็นสามกลุ่ม: ทางไหล เจ้าของ ความหมาย | CDO / หัวหน้า data platform | จัดผิดกลุ่มแล้วซื้อเครื่องมือผิด · ไม่ทำ = ลงทุนตามกระแส | จำนวนปัญหาที่จัดกลุ่มและมีเจ้าภาพ |
| เลือก domain นำร่องหนึ่งแห่งให้เป็นเจ้าของ data product | ผู้บริหาร domain + CDO | ให้ชื่อเจ้าของแต่ไม่ให้คนและเวลา | % data product ที่มีเจ้าของ นิยาม และ SLA |
| ตกลงนิยาม entity หลัก 5–10 ตัวก่อนสร้าง graph | Data governance council | ถกนิยามไม่จบ | จำนวน entity ที่มีนิยามเดียวใช้ทั้งองค์กร |
| ทำ catalog และ lineage กลางเป็นฐานร่วมของ fabric และ graph | Data platform team | catalog ไม่มีคนอัปเดต | % ตารางสำคัญที่มี owner และ lineage (ต้องวัด baseline ก่อน) |
**ตัวอย่างในบริบทไทย (สมมติ):** ธนาคารขนาดกลางบ่นสามเรื่อง: รายงานลูกค้ารายใหญ่ต้องรอทีม IT ดึงจากห้าระบบ (ทางไหล → fabric), ยอดสินเชื่อของฝ่ายสินเชื่อกับฝ่ายบัญชีไม่ตรงกันและไม่มีใครรับผิดชอบ (เจ้าของ → mesh), และ RM ไม่รู้ว่าลูกค้าบริษัทนี้เกี่ยวข้องกับกลุ่มบริษัทไหนบ้าง (ความหมาย → knowledge graph) ทีมเริ่มที่เรื่องที่สองก่อน เพราะเครื่องมือใด ๆ ก็แก้ตัวเลขไม่ตรงกันไม่ได้ถ้าไม่มีเจ้าของ

## เล่าต่อ
- **ถาม (เข้าใจ):** data fabric กับ data mesh ต้องเลือกอย่างใดอย่างหนึ่งไหม → **ตอบ:** ไม่ต้อง fabric เป็นเรื่องเทคโนโลยีที่เชื่อมข้อมูล mesh เป็นเรื่องใครรับผิดชอบ ใช้ด้วยกันได้ และ mesh ต้องมี platform แบบ fabric รองรับ
- **ถาม (ท้าทาย):** ฟังดูเหมือนคำขายของ vendor → **ตอบ:** บางครั้งใช่ โพสต์เองก็เตือน วิธีกันคือถามว่าปัญหาจริงคือทางไหล เจ้าของ หรือความหมาย แล้วดูว่าเครื่องมือแก้ข้อนั้นจริงไหม
- **ถาม (เริ่มยังไง):** องค์กรกลาง ๆ ควรเริ่มอันไหน → **ตอบ:** เริ่มจากปัญหาที่เจ็บที่สุด ส่วนใหญ่เป็นเรื่องเจ้าของและนิยาม ซึ่งเริ่มได้โดยไม่ต้องซื้ออะไร แค่ตกลงเจ้าของและนิยาม entity หลัก

## ทบทวนความจำ
1. Fabric, mesh, graph เป็นแนวทางแบบไหนตามลำดับ → architectural approach · operating model · semantic structure
2. Data mesh มีหลักอะไร → domain ownership, data as a product, self-serve platform, federated governance
3. Knowledge graph ตอบคำถามอะไร → สิ่งต่าง ๆ เกี่ยวข้องกันอย่างไร และเรียนรู้อะไรจากความสัมพันธ์ได้
4. สามความผิดพลาดที่โพสต์เตือน → แก้ ownership ด้วย integration · แก้ infrastructure ด้วยแผนผัง operating model · สร้างความหมายด้วยการเชื่อมระบบเพิ่ม
5. Data mesh และ knowledge graph (แบบ Google) เริ่มเมื่อไร → data mesh: Zhamak Dehghani 2019 · Google Knowledge Graph: พ.ค. 2012

## เชื่อมโยง
- [[2026-11-17-self-service-data-platform-ai-agents]] — data mesh + marketplace ในภาพนั้นคือฝั่ง "เจ้าของ" ของภาพนี้
- [[2026-11-12-context-ontology-semantic-layer]] — ontology และ semantic layer คือฐานของ knowledge graph
- [[2026-11-17-enterprise-context-fabric]] — context fabric สำหรับ AI ใช้ทั้งสามอย่าง: ข้อมูลที่ไหลถึง มีเจ้าของ และมีความหมาย
- [[2026-11-17-medallion-architecture-three-infographics]] — วิวัฒนาการ warehouse → lake → lakehouse → mesh วางตำแหน่ง mesh ในประวัติศาสตร์
- [[2026-11-17-gcp-lakehouse-reference-architecture]] — platform services ใน lakehouse นั้นทำหน้าที่แบบ fabric (governance, lineage, access)
- [[2026-11-23-data-modelling-architecture-wheel]] — ลงลึกซี่ Data Mesh และเทียบกับ data fabric
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — knowledge graph ใน data fabric
- [[2026-12-02-end-to-end-data-mesh-architecture]] — mesh เทียบ fabric: mesh เน้นเจ้าของ fabric เน้นชั้นเชื่อมด้วย metadata
- [[2026-12-04-genai-databases-nine-types]] — knowledge graph ในองค์กร
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — KG แก้ปัญหาความหมาย ไม่ได้แก้ทางไหลหรือความเป็นเจ้าของ
- [[2026-12-16-twelve-data-architectures-where-context-lives]] — fabric, mesh และ knowledge graph

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน ไม่มีชื่อผู้เขียนหรือลายน้ำ · โพสต์ประกอบอ้าง Eclipse Consulting Group
**หัวเรื่อง:** Data Fabric vs. Data Mesh vs. Knowledge Graph · สามแนวคิดที่มักถูกพูดถึงพร้อมกัน แต่แก้ปัญหาต่างกันมาก (เรียบเรียง)
**Data fabric (เขียวน้ำทะเล) — Connects the environment:** แนวทางสถาปัตยกรรมที่ให้ความสามารถในการเชื่อม รวม กำกับ และส่งข้อมูลข้ามระบบและสภาพแวดล้อมที่กระจัดกระจาย (เรียบเรียง) · What it does: เชื่อมข้อมูลทั่วองค์กรด้วยความสามารถและปัญญาร่วม (เรียบเรียง) · แผนภาพ: Applications · Databases · Cloud platforms · SaaS · Files & logs · Devices/IoT → Data fabric → Integration · Metadata & lineage · Data quality · Governance & security · Access & delivery · Automation · It answers: "How can data move across a complex environment more intelligently and consistently?" · Key focus: integration · connectivity · automation · governance · Primary outcome: seamless, trusted data flow across the enterprise
**Data mesh (น้ำเงิน) — Distributes accountability:** operating model ที่กระจายความเป็นเจ้าของข้อมูลไปยัง domain ทางธุรกิจ และถือข้อมูลเป็น product บน self-service platform (เรียบเรียง) · What it does: จัดคนและทีมตาม domain ที่เป็นเจ้าของและส่ง data product (เรียบเรียง) · แผนภาพ: Federated governance → Customer domain · Product domain · Finance domain · Risk domain · … → data products → Self-service data platform · It answers: "How should responsibility for creating and managing data be distributed across the organization?" · Key focus: domain ownership · data products · self-service · federated governance · Primary outcome: clear accountability and scalable data ownership
**Knowledge graph (ม่วง) — Connects meaning:** โครงสร้างความหมายที่เชื่อม entity แนวคิด และความสัมพันธ์ในรูปแบบที่เครื่องอ่านได้ พร้อมความหมายและบริบททางธุรกิจ (เรียบเรียง) · แผนภาพ node: Customer · Address · Contact · Product · Channel · Branch · Transaction · Regulation · Risk rating · Balance · Product (ซ้ำ) และป้ายเพี้ยน "Bramp", "Dmgio", "Frodunt" [อ่านไม่ออก — น่าจะเป็นข้อความที่ AI สร้างภาพทำเพี้ยน] · It answers: "How are these things related, and what can we learn from those relationships?" · Key focus: entities · relationships · semantics · context · Primary outcome: shared meaning that powers understanding and intelligent use of data
**แถบล่าง:** The big picture — แก้ปัญหาต่างกัน รวมกันสร้างระบบนิเวศข้อมูลที่ทันสมัยและขยายได้ (เรียบเรียง) · The fabric: connective tissue · + The mesh: ownership และส่งข้อมูลเป็น product ผ่าน domain และ self-service platform · + The graph: ความหมายและความสัมพันธ์ร่วมให้คนและเครื่องเข้าใจ = The result: connected environment · aligned accountability · shared meaning · real business value
**โพสต์ประกอบ (เรียบเรียง):** fabric = architectural approach, mesh = operating-model approach, graph = semantic structure · ทำงานเสริมกัน: mesh กำหนดเจ้าของ, fabric ให้ความสามารถกลาง, graph ช่วยเข้าใจความสัมพันธ์ข้ามข้อมูลที่กระจาย · ความผิดพลาดที่พบ: ใช้แทนกัน หรือมองเป็นแค่ "marketure" ขายเครื่องมือแพง · แก้ ownership ด้วย integration ไม่ได้ · แก้ infrastructure ด้วยแผนผัง operating model ไม่ได้ · สร้างความหมายร่วมด้วยการเชื่อมระบบเพิ่มไม่ได้
**โครงสร้างภาพ:** สามคอลัมน์เทียบกัน แต่ละคอลัมน์มีโครงเดียวกัน (ชื่อ · คำกริยาหลัก · นิยาม · what it does · แผนภาพ · it answers · key focus · outcome) · แถบล่างเป็นสมการ fabric + mesh + graph = result · ข้อความหลักอยู่บรรทัดใต้ชื่อ (connects / distributes / connects meaning)
**สิ่งที่ภาพเพิ่มจากข้อความ:** แผนภาพสามแบบที่ต่างกันโดยรูป (hub แผ่ออก, ลำดับชั้นองค์กร, เครือข่าย node) ทำให้เห็นทันทีว่าเป็นคนละชนิดของสิ่ง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Data mesh มีหลัก domain ownership, data as product, self-serve platform, federated governance | ✅ ยืนยัน — Zhamak Dehghani (Thoughtworks) บทความ 20 พ.ค. 2019 ระบุหลักเหล่านี้ (ชื่อหลักที่สี่ในบทความแรกคือ global governance and standards) | ต้นทาง: [How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh](https://martinfowler.com/articles/data-monolith-to-mesh.html) |
| Knowledge graph = entity และความสัมพันธ์ที่เครื่องอ่านได้ | ✅ แนวคิดที่ Google ทำให้แพร่หลาย: เปิดตัว 16 พ.ค. 2012 "things, not strings" ราว 500 ล้าน object และ 3.5 พันล้านข้อเท็จจริง | ต้นทาง: [Introducing the Knowledge Graph — Google](https://blog.google/products/search/introducing-knowledge-graph-things-not/) |
| Data fabric เป็น architectural approach ด้วย integration, metadata, governance, automation | ⚠️ ยังไม่ได้ตรวจกับต้นทาง — หน้า Gartner ที่ใช้คำนี้แพร่หลายปิดการเข้าถึง (403) | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับและโพสต์ LinkedIn ประกอบ
- [Zhamak Dehghani, How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh — martinfowler.com (2019)](https://martinfowler.com/articles/data-monolith-to-mesh.html)
- [Introducing the Knowledge Graph: things, not strings — Google (2012)](https://blog.google/products/search/introducing-knowledge-graph-things-not/)
