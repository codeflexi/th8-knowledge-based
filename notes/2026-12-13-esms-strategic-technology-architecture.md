---
title: ESMS Post 13 — สถาปัตยกรรมเทคโนโลยีเชิงกลยุทธ์ คือ backbone ของระบบบริหารกลยุทธ์
source: Infographic + LinkedIn post "Enterprise Strategy Management Series Post 13 of 20 — What technology foundation does the strategy management system need to thrive in the AI era?" — Gaitsewe Lenepa (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#strategy-management, #technology-architecture, #esms, #enterprise-architecture]
related: [[2026-12-13-esms-strategic-application-architecture]], [[2026-11-19-strategic-information-architecture]], [[2026-12-13-aieaf-six-layer-framework]]
---

# ESMS Post 13 — สถาปัตยกรรมเทคโนโลยีเชิงกลยุทธ์ คือ backbone ของระบบบริหารกลยุทธ์

**Replica TH8 theme:** [2026-12-13-esms-tech-th8.html](../assets/2026-12-13-esms-tech-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-esms-tech-th8.html)

**Infographic:** [2026-12-13-esms-tech-infographic.html](../assets/2026-12-13-esms-tech-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-esms-tech-infographic.html)

## คำถาม
องค์กรมี cloud มี data lake มีเครื่องมือ AI แล้ว ทำไมการทบทวนกลยุทธ์ยังต้องรวบตัวเลขด้วยมือทุกไตรมาส

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทค้าปลีกแห่งหนึ่งมีระบบกลยุทธ์ ระบบติดตามโครงการ ระบบ KPI และทะเบียนความเสี่ยงครบ (ต่อจากโพสต์ 12) แต่ทุกระบบรันบนเครื่องคนละที่ ข้อมูลโอนด้วยไฟล์ Excel โมเดลพยากรณ์ยอดขายของทีม data science อยู่ในเครื่องโน้ตบุ๊กของคนหนึ่ง และสิทธิ์เข้าถึงไม่มีใครดูแล ก่อนประชุมทบทวนกลยุทธ์ ทีม PMO ใช้สองสัปดาห์รวมตัวเลข เมื่อวาง backbone หกชั้น:
- cloud
- แพลตฟอร์มข้อมูล
- integration
- analytics & AI infrastructure
- automation & collaboration
- security

และมี control กลางครอบทุกชั้น ตัวเลขไหลเข้าเอง และทีมใช้เวลาไปกับการตีความแทนการรวมข้อมูล

**แก่น:** ผู้เขียนบอกว่าปัญหาไม่ใช่การขาดเทคโนโลยี แต่คือการขาด **strategic technology architecture** หน้าที่ของ application คือบอกว่าระบบทำอะไร ส่วนสถาปัตยกรรมเทคโนโลยีบอกว่าระบบรัน เชื่อม ขยาย และปลอดภัยอย่างไร backbone นี้ทำให้การบริหารกลยุทธ์หมุนต่อเนื่อง (Sense → Interpret → Decide → Adapt) โดย AI ช่วยตัดสิน แต่คนยังรับผิดชอบ

### 3 เรื่องที่ต้องจำ
1. **หกชั้นของ backbone**
   - Cloud & compute: hosting, storage, network
   - Data platforms: storage, pipeline, data access
   - Integration services: API, event, ระบบที่คุยกันได้
   - Analytics & AI infrastructure: deploy, monitor และ evaluate โมเดล
   - Automation & collaboration: workflow และพื้นที่ทำงานที่ปลอดภัย
   - Security & resilience: identity, encryption, recovery, availability

   ทั้งหกชั้นรองรับ application ห้ากลุ่ม: strategy, portfolio, performance, risk, knowledge
2. **control ที่ครอบทุกชั้น**
   - ความเป็นส่วนตัว
   - การคุมสิทธิ์
   - observability
   - AI governance
   - การคุมต้นทุน

   ในฉาก: โมเดลพยากรณ์ย้ายจากโน้ตบุ๊กขึ้นแพลตฟอร์มที่มี monitoring และสิทธิ์
3. **ฐานแยกส่วน vs ฐานที่เชื่อมกัน**

   | ฐานแยกส่วน | ฐานที่เชื่อมกัน |
   |---|---|
   | โอนข้อมูลด้วยมือ | ข้อมูลไหลเชื่อมกัน |
   | analytics แยกเกาะ | บริการ intelligence ที่ขยายได้ |
   | เข้าถึงไม่แน่นอน | เข้าถึงปลอดภัยและเชื่อถือได้ |
   | ตอบสนองช้า | เรียนรู้และปรับตัวทันเวลา |

   ผลงานของสถาปัตยกรรมมีสี่ชิ้น: technology blueprint, มาตรฐาน integration, การออกแบบ security & resilience และ technology roadmap

### เล่าต่อใน 1 นาที
"หลายองค์กรลงทุนเทคโนโลยีเยอะ แต่ไม่ได้ออกแบบให้มันรองรับการบริหารกลยุทธ์ ผลคือข้อมูลกลยุทธ์กระจาย analytics แยกเกาะ AI ขยายไม่ได้ และการทบทวนยังทำด้วยมือ ผู้เขียนเสนอ backbone หกชั้น คือ cloud, ข้อมูล, integration, AI infrastructure, automation และ security แล้วมี control กลางครอบ เช่น สิทธิ์ ความเป็นส่วนตัว และการคุมต้นทุน application บอกว่าระบบทำอะไร เทคโนโลยีบอกว่ามันรันและเชื่อมกันอย่างไร เทคโนโลยีช่วยให้บริหารกลยุทธ์ได้ แต่ไม่ได้แทนผู้นำ governance หรือวิจารณญาณ"

### ทำพรุ่งนี้
ถาม PMO ว่าก่อนประชุมทบทวนกลยุทธ์ครั้งล่าสุด ใช้เวลารวมตัวเลขด้วยมือกี่วัน และขั้นไหนกินเวลาที่สุด ขั้นนั้นคือชั้น backbone ที่ควรดูก่อน

## เจาะลึก

### ส่วนประกอบในภาพ
| ส่วน | เนื้อหา |
|---|---|
| ข้อความเปิด | Build the digital backbone — not another collection of disconnected tools |
| ชั้นบน | Supports the ESMS application ecosystem: Strategy · Portfolio · Performance · Risk · Knowledge |
| หกชั้น | 1 Cloud & compute · 2 Data platforms · 3 Integration services · 4 Analytics & AI infrastructure · 5 Automation & collaboration · 6 Security & resilience |
| ครอบทุกชั้น | Cross-cutting controls: Privacy · Access control · Observability · AI governance · Cost management |
| วงจร | Sense (gather relevant signals) → Interpret (generate trusted insights) → Decide (apply accountable judgement) → Adapt (adjust and learn) · AI supports decisions. People retain accountability. |
| ผลงาน | Technology blueprint · Integration standards · Security & resilience design · Technology roadmap |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| โพสต์ลิสต์ "Strategy Management Platforms" และ "Performance & Risk Platforms" เป็นเทคโนโลยี | ในภาพย้ายไปอยู่ชั้น application (Post 12) ส่วนนี้เหลือเฉพาะฐานที่รองรับ (อนุมาน) |
| Continuous sensing → intelligence → decision-making → adaptation | คือการเปลี่ยนจากทบทวนกลยุทธ์เป็นรอบ ไปเป็นทบทวนต่อเนื่อง (ตามโพสต์) |
| Cost management เป็น control กลาง | ในยุค AI ค่า inference และ compute ต้องมีเจ้าของ ไม่ใช่ปล่อยให้ทีม IT แบกคนเดียว (ความเห็น) |

### มุมวิพากษ์
- หกชั้นเป็นโครงทั่วไปของ enterprise technology architecture ไม่ได้เฉพาะกับงานกลยุทธ์ จุดเฉพาะคือการผูกกับวงจร Sense → Adapt (ความเห็น)
- ไม่มีลำดับว่าควรลงทุนชั้นไหนก่อน
- ข้อดี: แยก application กับ technology ชัด และย้ำว่าเทคโนโลยีไม่แทนผู้นำ

### นำไปใช้
- **CIO / enterprise architect**
  - ตัดสินว่าชั้นไหนต้องลงทุนก่อน
  - วัดจำนวนวันที่ใช้รวมข้อมูลก่อนประชุมกลยุทธ์ (ต้องวัดก่อน)
- **หัวหน้า ESMO / PMO**
  - ตัดสินว่าข้อมูลกลยุทธ์ชุดไหนต้องไหลอัตโนมัติ
  - วัดสัดส่วน KPI กลยุทธ์ที่อัปเดตโดยไม่ต้องโอนไฟล์
- **CISO**
  - ตัดสิน control กลางสำหรับ AI
  - วัดสัดส่วนโมเดลที่มี monitoring และสิทธิ์ครบ

### คนฟังอาจถาม
1. ต้องซื้อแพลตฟอร์มใหม่ไหม → ภาพเน้นการเชื่อมและมาตรฐาน มากกว่าการซื้อเพิ่ม
2. ต่างจาก Post 12 อย่างไร → Post 12 คือ application ที่ทำงานกลยุทธ์ ส่วน Post 13 คือฐานที่ application เหล่านั้นรันและเชื่อมกัน
3. AI ตัดสินกลยุทธ์ได้ไหม → ภาพย้ำว่า AI ช่วยตัดสิน แต่คนยังรับผิดชอบ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Strategic technology architecture | การออกแบบฐานเทคโนโลยีให้รองรับการบริหารกลยุทธ์ต่อเนื่อง | ฐานที่ทำให้ข้อมูลกลยุทธ์ไหล | ทบทวนกลยุทธ์ได้เร็วและเชื่อถือได้ | backbone หกชั้น | ซื้อเครื่องมือเพิ่มโดยไม่เชื่อม |
| Digital backbone | ชั้นเทคโนโลยีร่วมที่ทุก application ใช้ | กระดูกสันหลังดิจิทัล | ไม่ต้องสร้างซ้ำทุกโครงการ | data platform + integration | กลายเป็นโครงการ IT ที่ไม่ผูกกับกลยุทธ์ |
| Cross-cutting controls | control ที่ครอบทุกชั้น เช่น privacy, access, observability, AI governance, cost | กติกากลางทุกชั้น | ความเสี่ยงไม่หลุดระหว่างชั้น | คุมสิทธิ์โมเดลพยากรณ์ | ทำแยกทีละระบบ |
| Observability | ความสามารถในการเห็นสถานะและพฤติกรรมของระบบ | มองเห็นว่าระบบเป็นอย่างไร | รู้ปัญหาก่อนผู้ใช้ | monitor โมเดลและ pipeline | เก็บ log แต่ไม่มีใครดู |

[[glossary#ESMO (Enterprise Strategy Management Office)]]

## ทบทวนความจำ
1. หกชั้นของ backbone → Cloud & compute · Data platforms · Integration services · Analytics & AI infrastructure · Automation & collaboration · Security & resilience
2. control กลางห้าข้อ → Privacy · Access control · Observability · AI governance · Cost management
3. application กับ technology ต่างกันอย่างไร → application บอกว่าระบบทำอะไร technology บอกว่ารัน เชื่อม ขยาย และปลอดภัยอย่างไร
4. วงจรสี่ขั้นในภาพ → Sense · Interpret · Decide · Adapt
5. ผลงานสี่ชิ้น → Technology blueprint · Integration standards · Security & resilience design · Technology roadmap

## เชื่อมโยง
- [[2026-12-13-esms-strategic-application-architecture]] — Post 12: application ที่ backbone นี้รองรับ
- [[2026-11-19-strategic-information-architecture]] — ESMS Post 11: ข้อมูลกลยุทธ์
- [[2026-12-13-aieaf-six-layer-framework]] — ชั้น platforms & technology ใน AIEAF

## ภาคผนวก
### โครงสร้างภาพ
- **หัวภาพ:** แนวตั้ง พื้นขาวกับฟ้าอ่อน แถบบนกรมท่า "Enterprise Strategy Management Series | Post 13 of 20" หัวเรื่องกรมท่าตัวหนา หัวรองฟ้า
- **แถบเปิด:** แถบฟ้าอ่อนพร้อมไอคอนเฟือง
- **กรอบหลัก:**
  - แถบกรมท่า "Supports the ESMS application ecosystem"
  - ตาราง 2×3 การ์ดสีฟ้า เขียวอมฟ้า ม่วง เหลือง ฟ้า เขียว เส้นเชื่อมลงแกนกลาง
  - แถบกรมท่า Cross-cutting controls
- **แถบคำพูด:** มีไอคอนอัญประกาศ
- **วงจร:** สี่ chevron (น้ำเงิน เขียว ม่วง เหลือง) พร้อมลูกศรวนกลับ
- **กล่องเปรียบเทียบ:** แดง Fragmented foundations กับเขียว Connected foundations
- **ผลงาน:** สี่ไอคอน Key architecture outputs
- **ท้ายภาพ:** แถบกรมท่าพร้อมคำพูดกับคำถาม ตามด้วยชื่อผู้เขียนและคำขวัญท้าย

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| หกชั้นและ control กลาง | ⚠️ กรอบของผู้เขียน ไม่มีข้ออ้างเชิงตัวเลข | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "Enterprise Strategy Management Series | Post 13 of 20" · "What technology foundation does the strategy management system need to thrive in the AI era?" · "Strategic Technology Architecture" · "A domain of the AIEAF – ESMS architecture"
- มุมขวาบน: People | Insights | Technology | Governance | For a better tomorrow
- "Build the digital backbone—not another collection of disconnected tools."
- Supports the ESMS application ecosystem: Strategy • Portfolio • Performance • Risk • Knowledge
- หกชั้น:
  1. Cloud & Compute: Scalable hosting, storage and networks
  2. Data Platforms: Trusted storage, pipelines and data access
  3. Integration Services: APIs, events and interoperable systems
  4. Analytics & AI Infrastructure: Model deployment, monitoring and evaluation
  5. Automation & Collaboration: Workflow services and secure digital workspaces
  6. Security & Resilience: Identity, encryption, recovery and availability
- Cross-cutting controls: Privacy • Access control • Observability • AI governance • Cost management
- "Applications define what the system does. Technology architecture defines how it runs, connects, scales and stays secure."
- Enables continuous strategy management: Sense (Gather relevant signals) → Interpret (Generate trusted insights) → Decide (Apply accountable judgement) → Adapt (Adjust and learn) · "AI supports decisions. People retain accountability."
- Fragmented foundations: Manual data transfers · Isolated analytics · Unreliable access · Slow response to change
- Connected foundations: Integrated information flows · Scalable intelligence services · Secure, reliable access · Timely learning and adaptation
- Key architecture outputs: Technology blueprint · Integration standards · Security & resilience design · Technology roadmap
- "Technology enables strategy management capability. It does not replace leadership, governance or judgement." · "Is your technology enabling continuous strategy management—or automating fragmentation?"
- ท้าย: Enterprise Strategy Management Systems (ESMS) — Institutionalising strategy management capability. · Gaitsewe Lenepa, Strategy & Enterprise Transformation Management Leader, Enterprise Strategy Management (ESMS) Thought Leader · "Align strategy. Mobilise people. Optimise resources. Manage risk. Learn. Adapt. Create lasting value."
- คำพูดเด่น (โพสต์): "Technology does not drive strategy."
