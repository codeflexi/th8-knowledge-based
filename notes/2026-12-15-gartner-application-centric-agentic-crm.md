---
title: Application-centric agentic architecture — ใส่ AI agent ลงในระบบเดิม โดยใช้ CRM เป็นตัวอย่าง (Gartner)
source: Application-centric agentic architecture — Gartner (CTMKT_5576450) — ภาพที่ผู้ใช้แนบ พร้อมคำบรรยายจากโพสต์ที่แชร์ต่อ
source_date: 2026
captured: 2026-12-15
type: infographic
tags: [#agentic-AI, #CRM, #integration, #MCP, #agent-governance]
related: [[2026-12-13-agent-control-plane-seven-capabilities]], [[2026-12-14-enterprise-agent-workspaces]], [[2026-12-13-openai-azure-agentic-architecture]], [[2026-12-15-agentic-orchestration-when-not-to]], [[2026-12-15-ontology-evolution-meaning-to-action]], [[2026-12-15-grc-standards-and-controls]], [[2026-12-15-erp-to-erx]]
---

# Application-centric agentic architecture — ใส่ AI agent ลงในระบบเดิม (Gartner)

**Infographic:** [2026-12-15-gartner-application-centric-agentic-crm-infographic.html](../assets/2026-12-15-gartner-application-centric-agentic-crm-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-gartner-application-centric-agentic-crm-infographic.html)

**Replica TH8 theme:** [2026-12-15-gartner-application-centric-agentic-crm-th8.html](../assets/2026-12-15-gartner-application-centric-agentic-crm-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-15-gartner-application-centric-agentic-crm-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** จะเอา AI agent เข้ามาทำงานกับ CRM, ERP และข้อมูลที่มีอยู่แล้วได้ยังไง โดยไม่ต้องรื้อระบบเดิมทิ้ง

## เข้าใจใน 2 นาที
ร้านเครื่องใช้ไฟฟ้าออนไลน์แห่งหนึ่ง ลูกค้าทักแชตมาสองเรื่อง เรื่องแรกถามว่าพัดลมออร์เดอร์ A1024 ถึงไหนแล้ว เรื่องที่สองบอกว่าพัดลมราคา 1,290 บาทที่ได้รับแตก ขอเปลี่ยนตัวใหม่โดยไม่จ่ายเพิ่ม ข้อมูลที่ต้องใช้กระจายอยู่หลายที่ ออร์เดอร์อยู่ใน CRM สต็อกอยู่ใน ERP สถานะขนส่งอยู่กับบริษัทขนส่ง (ตัวอย่างสมมติ)

แก่นของภาพ Gartner คือให้ agent "อยู่ในแอปที่ทำงานนั้นอยู่แล้ว" แล้วต่อออกไปหาระบบอื่นผ่านประตูกลางที่คุมได้ เหมือนเพิ่มพนักงานใหม่ในแผนกบริการลูกค้า เขานั่งโต๊ะเดิม ใช้ระบบเดิม ขอข้อมูลจากคลังผ่านช่องทางที่บริษัทกำหนด และมีหัวหน้าที่ดูว่าเขาทำอะไรอยู่

### 3 เรื่องที่ต้องจำ
1. **Agent ฝังอยู่ในแพลตฟอร์มเดิม** — กล่องกลางของภาพคือ Agentic CRM platform มี Core CRM (กระบวนการ ข้อมูล บริการลูกค้า การขาย) ซ้อนอยู่บน Agentic CRM framework (agent ที่ฝังอยู่ การจัดลำดับงาน การเรียกเครื่องมือ การส่งต่อให้คน) · *ในฉากของเรา:* agent ใน CRM อ่านออร์เดอร์ A1024 ได้ทันที เพราะอยู่ที่เดียวกับข้อมูลลูกค้า
2. **ต่อออกไปผ่านประตูกลาง** — งานที่ต้องใช้ระบบอื่นวิ่งผ่าน Integration services (API, event, connector, MCP — มาตรฐานให้ AI เรียกเครื่องมือ) และ API/MCP gateway ไปหา ERP, การเงิน, supply chain ส่วนงานที่ทำซ้ำเป็นขั้นตอนให้ Automation services (workflow, RPA, low-code) ทำ · *ในฉากของเรา:* เช็กสต็อกพัดลมใน ERP ผ่าน gateway และให้ workflow เดิมเปิดใบส่งของใหม่
3. **มี governance ชั้นล่างคุมทุก agent** — แถบล่างสุดคือ Agent control plane (จุดกลางคุม agent) กับห้าส่วน: ตัวตนและสิทธิ์ของ agent, ทะเบียน AI, การสังเกตการทำงาน, การประเมินผล และ guardrails (รั้วกั้น) · *ในฉากของเรา:* agent มีสิทธิ์อนุมัติเปลี่ยนของไม่เกิน 2,000 บาท ทุกการกระทำถูกบันทึกและตรวจย้อนได้

**คำช่วยจำ:** อยู่บ้านเดิม · ออกประตูกลาง · มีหัวหน้าคุม

### ระวัง
- ภาพนี้เป็นสถาปัตยกรรมอ้างอิงที่ใช้ CRM เป็นตัวอย่าง ไม่ได้บอกว่าต้องซื้อแพลตฟอร์มใหม่ และไม่ได้บอกลำดับการสร้าง
- Gartner เองเตือนในงานอีกชิ้นว่าคำโฆษณาเรื่อง agent ทำงานข้ามระบบได้อิสระ ยังไม่ตรงกับความจริงในปัจจุบัน

### เล่าต่อใน 1 นาที
> ถ้าจะเอา AI agent เข้ามาในบริษัท Gartner แนะนำให้เริ่มจากแอปที่งานนั้นอยู่แล้ว เช่น CRM ลองดูร้านขายเครื่องใช้ไฟฟ้าที่ลูกค้าขอเปลี่ยนพัดลมแตก agent ใน CRM เห็นออร์เดอร์อยู่แล้ว ส่วนสต็อกใน ERP ให้ไปขอผ่านประตูกลางคือ API กับ MCP gateway งานที่ทำซ้ำให้ workflow เดิมทำ และสำคัญที่สุดคือชั้นล่างที่คุมทุก agent ว่าใครเป็นใคร ทำอะไรได้แค่ไหน และทำอะไรไปแล้วบ้าง แบบนี้เราใช้ของที่ลงทุนไปแล้วได้เต็มที่ ไม่ต้องรื้อใหม่

### ทำพรุ่งนี้
ทีม IT เขียนรายการว่า agent ตัวแรกที่จะทำ ต้องอ่านหรือเขียนระบบไหนบ้าง และตอนนี้แต่ละระบบมี API หรือยัง

---

## เจาะลึก
### โครงของต้นฉบับ
| ส่วน | อยู่ตรงไหนในภาพ | หน้าที่ |
|---|---|---|
| CRM actors | กลางบน | ผู้ใช้ ลูกค้า และ agent ภายนอก (เข้าทาง API/MCP connector) |
| Agentic CRM experience layer | ซ้ายบน | แอปธุรกิจ ประสบการณ์ทำงานร่วม copilot ในแอป หน้าจอสนทนา |
| Agentic CRM platform | กลาง | Core CRM + Agentic CRM framework |
| Automation services | ซ้าย | workflow · BPA · RPA · BOAT · low-code |
| Integration services + API/MCP gateway | ขวากลาง | API · event · connector · tool catalog · MCP · iPaaS |
| Enterprise platforms / data sources | ขวา | ERP · การเงิน · supply chain · HR · BI / data lake · CDP · MDM · knowledge |
| Agentic governance | ล่าง | control plane + IAM · registry · observability · evaluations · guardrails |
รายละเอียดป้ายทุกกล่องอยู่ใน "ถ้อยคำจากต้นฉบับ"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Application-centric: agent อยู่ในแอป | เริ่ม agent ตัวแรกในระบบที่ข้อมูลและเจ้าของงานชัดที่สุด ไม่ต้องสร้างแพลตฟอร์ม agent กลางก่อน (ความเห็น) |
| External AI agents เข้าทาง API/MCP connector | agent ของคู่ค้าหรือของลูกค้าจะมาเรียกระบบเราเอง ต้องคุมที่ประตูเหมือนผู้ใช้ภายนอก (อนุมาน) |
| Human handoff อยู่ใน framework | การส่งต่อให้คนเป็นความสามารถหลักที่ต้องออกแบบตั้งแต่ต้น (อนุมาน) |
| Agent control plane แยกจากแพลตฟอร์ม | ถ้ามี agent หลายแอป (CRM, ERP, HR) ชั้นนี้ควรเป็นของกลางขององค์กร (ความเห็น) |

### มุมวิพากษ์
- ภาพไม่บอกว่าข้อมูลขัดกันระหว่าง CRM กับ ERP จะตัดสินที่ไหน ต้องมีนิยามกลาง (ดูโน้ต ontology)
- ภาพไม่แยกงานอ่านกับงานเขียน การเปลี่ยนสินค้าที่ตัดสต็อกและออกเอกสารต้องมีการตรวจที่จุดทำธุรกรรม (ดูโน้ต orchestration)
- application-centric เหมาะกับงานในโดเมนเดียว งานข้ามหลายโดเมนอาจต้องชั้นประสานงานกลาง (อนุมาน)
- เป็นภาพของผู้ขายงานวิจัย ใช้เป็นแผนที่คิด ไม่ใช่ข้อกำหนด

### นำไปใช้
- **หัวหน้าบริการลูกค้า** · ตัดสินว่างานไหนให้ agent ทำเอง งานไหนส่งคน · วัดเวลาปิดเคสและอัตราเคสที่ต้องส่งต่อ (ต้องวัดก่อน)
- **สถาปนิก / IT** · ตัดสินว่า agent เรียกระบบไหนผ่าน gateway ด้วยสิทธิ์อะไร · วัดจำนวนการเรียกที่ถูกปฏิเสธและเหตุผล
- **ฝ่ายความเสี่ยง** · ตัดสินวงเงินและเงื่อนไขที่ agent ทำได้เอง · วัดจำนวนกรณีเกินวงเงินที่ระบบจับได้

### คนฟังอาจถาม
- *ต้องซื้อ CRM รุ่นที่มี agent ไหม* — ภาพแสดงหน้าที่ ไม่ได้บังคับยี่ห้อ ตัว framework อาจมาจากผู้ขาย CRM หรือสร้างเองก็ได้
- *MCP แทน API ไหม* — ไม่แทน MCP เป็นอีกช่องทางให้ AI เรียกเครื่องมือ อยู่ข้าง API และ event ในกล่องเดียวกัน
- *เริ่มที่ governance ทั้งห้าส่วนพร้อมกันเลยไหม* — เริ่มจากตัวตนและสิทธิ์ของ agent กับการบันทึกการทำงาน แล้วค่อยเติม (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Application-centric agentic architecture | สถาปัตยกรรมที่ฝัง agent ไว้ในแอปธุรกิจเดิม แล้วต่อออกผ่านชั้น integration | agent นั่งโต๊ะในแผนกเดิม | ใช้ระบบที่ลงทุนแล้วให้คุ้ม | agent ใน CRM ตอบเรื่องออร์เดอร์ | คิดว่า agent ในแอปเดียวพอสำหรับงานข้ามทุกโดเมน |
| API/MCP gateway | ประตูกลางที่ agent และระบบใช้เรียกกัน ทั้งแบบ API และ MCP | ป้อมยามหน้าคลัง | คุมสิทธิ์และบันทึกการเรียกได้ที่จุดเดียว | agent ขอสต็อกจาก ERP | เปิดให้ agent ต่อระบบตรงโดยไม่ผ่านประตู |
| Human handoff | การส่งงานต่อให้คนเมื่อเกินขอบเขต agent | ส่งเรื่องให้หัวหน้า | ลดความผิดพลาดในเคสยาก | ขอเปลี่ยนสินค้าเกินวงเงิน | ส่งต่อแล้วคนไม่เห็นบริบทเดิม |
| Agent observability | การติดตามว่า agent ทำอะไร เรียกอะไร ได้ผลอะไร | กล้องวงจรปิดของงาน | ตรวจย้อนและแก้ปัญหาได้ | ดูว่าทำไม agent อนุมัติเคสนี้ | เก็บ log แต่ไม่มีใครดู |

**คำที่มีอยู่แล้ว:** [[glossary#MCP (Model Context Protocol)]] · [[glossary#Agent control plane]] · [[glossary#Guardrails]]

## ทบทวนความจำ
1. คำว่า application-centric หมายถึงอะไร → agent อยู่ในแอปที่งานนั้นอยู่แล้ว แล้วต่อออกผ่านชั้นกลาง
2. agent ขอข้อมูลจาก ERP ผ่านอะไร → Integration services และ API/MCP gateway
3. ห้าส่วนใต้ agent control plane → IAM · AI asset registry · observability · evaluations · guardrails
4. งานซ้ำเป็นขั้นตอนควรให้ใครทำ → Automation services เช่น workflow, RPA
5. กับดักของภาพนี้ → คิดว่าเป็นคำสั่งให้ซื้อแพลตฟอร์ม หรือข้ามการคุมที่จุดทำธุรกรรม

## เชื่อมโยง
- [[2026-12-13-agent-control-plane-seven-capabilities]] — ขยายชั้น agent control plane เป็นเจ็ดความสามารถ
- [[2026-12-14-enterprise-agent-workspaces]] — มุมตรงข้าม: ชั้นกลางสำหรับ agent จำนวนมากข้ามแอป
- [[2026-12-13-openai-azure-agentic-architecture]] — AI เสนอ บริการ deterministic ทำธุรกรรม คล้าย Core CRM กับ framework
- [[2026-12-15-agentic-orchestration-when-not-to]] — ตัดสินว่างานในภาพนี้ต้องมี orchestration แค่ไหน
- [[2026-12-15-ontology-evolution-meaning-to-action]] — ให้ agent รู้ว่า Order คืออะไรและทำอะไรได้
- [[2026-12-15-grc-standards-and-controls]] — governance ระดับองค์กรที่ชั้น agentic governance ต้องต่อเข้า
- [[2026-12-15-erp-to-erx]] — Gartner มอง CRM เปลี่ยนแบบเดียวกัน แอปเดิมเป็นแกน agent ต่อด้านบน

## ภาคผนวก
### โครงสร้างภาพ
พื้นฟ้าอ่อน กล่องหัวน้ำเงินเข้ม = component · กรอบม่วง = logical grouping · ลูกศรเทา = transactional flow · แถบเขียวหัวเป็ด = referenced components (API/MCP gateway, ชั้น governance) · มุมซ้ายบนป้าย "Most Liked / Highest Viewer Approval"

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ภาพเป็นของ Gartner ปี 2026 รหัส CTMKT_5576450 | ⚠️ อ่านจากภาพ ไม่พบหน้าเผยแพร่ภาพนี้ | — |
| Gartner มีงานวิจัย Reference Architecture Brief: Agentic CRM Platforms (ก.ย. 2026) ว่าด้วยการรวม agentic กับ automation โดยคง governance | ✅ ยืนยันจากบทคัดย่อ | Gartner (ผู้จัดทำ) https://www.gartner.com/en/documents/8340717 |
| Gartner เตือนว่าการประสาน agent ข้ามระบบ CRM ยังไม่ตรงกับความจริง และคาดว่าการทำงานร่วมกันจริงไม่น่าเกิดก่อนปี 2028 | ✅ ยืนยันจากบทคัดย่อ | Gartner (ผู้จัดทำ) https://www.gartner.com/en/documents/7919909 |

### แหล่งอ้างอิง
- ภาพ "Application-centric agentic architecture" © 2026 Gartner (แนบโดยผู้ใช้)
- Gartner abstracts ตามตารางด้านบน

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Application-centric agentic architecture · Legend: Components · Logical grouping · Transactional flow · Referenced components
- Agentic CRM experience layer: Business applications · Collaboration experiences · Embedded copilots · Conversational interfaces
- CRM actors: Users · Customers · External AI agents → API/MCP connector
- Enterprise platforms: ERP · Finance · Supply chain · HR · Asset management · BI and analytics · Industry applications
- Agentic CRM platform › Core CRM: CRM processes · Digital commerce · CRM data · Sales · Customer service · Marketing
- Agentic CRM platform › Agentic CRM framework: Embedded agents · Task orchestration · Context grounding · Tool invocation · Agent runtime and state · Human handoff
- Automation services: Workflows · BPA · RPA · BOAT · Low code automation
- Integration services: APIs · Events · Connectors · Tool catalogs · MCP · iPaaS · (แถบตั้ง) API/MCP gateway
- Enterprise data sources: Data lakes/data warehouses · CDP · MDM · Knowledge
- Agentic governance: Agent control plane → Agent IAM infrastructure · AI asset registries · Agent observability · Agent evaluations · Agent guardrails
- Footer: Source: Gartner · © 2026 Gartner, Inc. and/or its affiliates. All rights reserved. CTMKT_5576450

**ข้อความสำคัญ (จากคำบรรยายที่แชร์ต่อ):**
1. `application-centric agentic architecture using CRM as an example` — แปล: ใช้ CRM เป็นตัวอย่างของการฝัง agent ในแอป
2. `embedded AI agents, task orchestration, automation services, APIs, and MCP connectors` — แปล: ส่วนประกอบที่ต่อกับแพลตฟอร์มและข้อมูลองค์กร
3. `identity management, observability, evaluations, and guardrails` — แปล: governance ที่จำเป็นเพื่อให้ปลอดภัยและเชื่อถือได้

**อ้างตรง:** "maximizing the value of your existing technology investments"
**อ้างอิง:** Gartner · Application-centric agentic architecture · ภาพแนบ · 2026
