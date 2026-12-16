---
title: สถาปัตยกรรม agent ในธนาคาร 8 ชั้น และ Agent Skills ต่างจาก MCP อย่างไร (ตัวอย่างสไลด์ทบทวนพอร์ตสินเชื่อ SME)
source: ภาพ "8-layer architecture powering agentic banking AI in 2026" (Arosti Nahas) · "AI Agents: Agent Skills vs MCP: Clearly Explained" (Poornachandra Kongara) พร้อมโพสต์ LinkedIn สองโพสต์
source_date: unknown (ราวปลายปี 2026)
captured: 2026-12-02
type: infographic
tags: [#agentic-AI, #banking, #architecture, #MCP, #agent-skills, #model-risk]
related: [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-30-ledger-core-erp-thought-machine]], [[2026-12-02-judgement-work-agent-governance-controls]], [[2026-12-02-eight-ai-risks-cto-owners]], [[2026-11-18-claude-ai-operating-system]], [[2026-11-11-how-a-bank-works-interview]], [[2026-12-02-as-is-to-be-ai-harness-secure-rag]], [[2026-12-03-ai-native-enterprise-h2l-ontology]], [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-12-08-agents-and-skills-desk-shelf]], [[2026-12-16-seven-layers-of-agentic-ai]]
---

# สถาปัตยกรรม agent ในธนาคาร 8 ชั้น และ Agent Skills ต่างจาก MCP อย่างไร

**Infographic:** [agentic-banking-skills-mcp-infographic.html](../assets/agentic-banking-skills-mcp-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/agentic-banking-skills-mcp-infographic.html)

**Replica:** [agentic-banking-skills-mcp-replica.html](../assets/agentic-banking-skills-mcp-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/agentic-banking-skills-mcp-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ธนาคารที่อยากให้ AI agent ทำงานจริง ต้องมีชั้นอะไรบ้างรอบตัวโมเดล และในชั้นที่ agent ทำงาน "ทักษะ" กับ "การเชื่อมระบบ" ต่างกันอย่างไร

## เข้าใจใน 2 นาที
ลองนึกถึงผู้ดูแลลูกค้า SME (RM) ของธนาคารไทยแห่งหนึ่ง ทุกสิ้นไตรมาสต้องทำสไลด์ทบทวนพอร์ตสินเชื่อ ดึงตัวเลขจากระบบสินเชื่อหลัก (core banking) และ CRM แล้วจัดลงแบบฟอร์มของธนาคาร ใช้เวลาครึ่งวัน ธนาคารอยากให้ agent ทำแทน แต่ฝ่ายความเสี่ยงถามว่า agent เห็นเลขบัญชีลูกค้าไหม แก้ข้อมูลในระบบหลักได้ไหม และถ้ามันแนะนำให้ปรับวงเงิน ใครรับผิดชอบ (ตัวอย่างสมมติ)

แก่นของเรื่องคือ โมเดลเป็นแค่หนึ่งในแปดชั้น ภาพแรกวางชั้นจากบนลงล่าง: ช่องทางที่ลูกค้าหรือพนักงานใช้ → AI gateway (ด่านกลางที่ทุกคำขอถึงโมเดลต้องผ่าน) → ชั้น agent ที่แบ่งงานและเรียกเครื่องมือ → โมเดลกับข้อมูลคู่กัน → โครงสร้างพื้นฐาน และมีสองเสาข้าง ๆ คือความปลอดภัย กับ governance ความเสี่ยง และ compliance ส่วนภาพสองซูมเข้าไปในชั้น agent: **Agent Skills สอนวิธีทำ** ส่วน **MCP (Model Context Protocol) ต่อไปหาข้อมูลและระบบ** ภาพเปรียบคือพนักงานใหม่ในสาขา: คู่มือการทำงานในลิ้นชักคือ skill ส่วนบัตรผ่านเข้าระบบต่าง ๆ คือ MCP และตึกทั้งหลัง ทั้ง รปภ. กล้อง และฝ่ายตรวจสอบ คือแปดชั้น

### 3 เรื่องที่ต้องจำ
1. **โมเดลเป็นหนึ่งในแปดชั้น** — ชั้นที่ทำให้ผ่านการตรวจของธนาคารคือ gateway (ปิดข้อมูลส่วนบุคคลก่อนส่งโมเดล คิดต้นทุนรายทีม เก็บ log) ชั้นข้อมูล (data fabric, medallion, CDC) และเสา governance (คนตัดสินเรื่องผลกระทบสูง บันทึกเหตุผล ทะเบียนโมเดลตาม SR 11-7) · *ในฉากของเรา:* gateway ปิดเลขบัญชีก่อนส่งโมเดล และ agent อ่านข้อมูลได้อย่างเดียว ไม่แตะบัญชีแยกประเภท (ledger) ซึ่งภาพเรียกว่า Thin-Core Agent–Ledger Decoupling
2. **Skill สอนวิธีทำ และโหลดเท่าที่ใช้** — agent เห็นแค่ชื่อและคำอธิบายของทุก skill (ราว 100 token ต่อ skill) พองานตรงกับ skill ไหนจึงอ่านคำแนะนำเต็มของ skill นั้น แล้วรันสคริปต์ที่แนบมา และรับกลับมาเฉพาะผลลัพธ์ · *ในฉากของเรา:* skill "สไลด์ทบทวนพอร์ต" เก็บแบบฟอร์ม สีของธนาคาร และสคริปต์สร้างไฟล์ไว้ในโฟลเดอร์เดียว
3. **MCP ต่อระบบจริง และโหลดรายการเครื่องมือตั้งแต่ต้น** — agent ถาม MCP server ว่ามีเครื่องมืออะไร ได้รายการพร้อม schema กลับมาวางในหน้าต่างบริบท แล้วเรียกเครื่องมือด้วยอาร์กิวเมนต์ที่มีโครงสร้าง และได้ผลเป็น JSON · *ในฉากของเรา:* MCP ดึงยอดสินเชื่อ NPL และการจ่ายชำระของพอร์ตไตรมาส 3 จาก core banking และ CRM แล้ว skill เปลี่ยนตัวเลขเป็นสไลด์

**คำช่วยจำ:** แปดชั้นรอบโมเดล · skill สอน MCP เชื่อม · gateway คือประตูเดียว

### ระวัง
- ภาพสองเป็นตัวอย่าง: ยอด $4.2M และ +12% QoQ เป็นตัวเลขสมมติ ส่วน "~100 token" และ "<5k token" มาจากสเปกเปิดของ Agent Skills ซึ่งเป็นคำแนะนำ ไม่ใช่ขีดจำกัด
- ภาพแรกอ้าง SR 11-7 (สหรัฐ) และ EU AI Act ธนาคารไทยต้องดูแนวนโยบายการบริหารความเสี่ยง AI ของ ธปท. ด้วย และมีรายงานว่าสหรัฐออก SR 26-2 มาแทน SR 11-7 ในปี 2026 ซึ่งยังไม่ได้ยืนยันจากหน่วยงานเอง

### เล่าต่อใน 1 นาที
> RM ธนาคารใช้เวลาครึ่งวันทำสไลด์พอร์ตสินเชื่อทุกไตรมาส ถ้าให้ agent ทำ มีสองเรื่องที่ต้องเข้าใจ เรื่องแรก agent ต้องการสองอย่าง คือการเชื่อมระบบ ซึ่ง MCP ทำหน้าที่ดึงตัวเลขจาก core banking และ CRM กับวิธีทำงาน ซึ่ง skill เก็บแบบฟอร์มและสคริปต์ทำสไลด์ MCP ให้สิทธิ์เข้าถึง skill ให้ความเชี่ยวชาญ เรื่องที่สอง ในธนาคาร ตัวโมเดลเป็นแค่หนึ่งในแปดชั้น ต้องมีประตูกลางที่ปิดเลขบัญชีก่อนส่งโมเดล มีชั้นข้อมูลที่ตัวเลขตรงกัน และมีคนตัดสินเรื่องที่กระทบลูกค้า ลองถามทีมคุณว่า agent ตัวแรกที่จะทำ ผ่านประตูเดียวหรือยัง

### ทำพรุ่งนี้
เลือกงานหนึ่งที่จะให้ agent ทำ แล้วแยกสองคอลัมน์: ระบบที่ต้องต่อ (ทำเป็น MCP) กับวิธีทำที่ต้องสอน (ทำเป็น skill) จากนั้นเช็กว่าทุกการเรียกผ่าน gateway เดียว

## เจาะลึก

### โครงของต้นฉบับ
**ภาพ 1 — แปดชั้น (บนลงล่าง):**
| ชั้น | ตัวอย่างในภาพ |
|---|---|
| Application & Channel | Agent-Powered Banking Interfaces · Embedded Finance · Contact centre co-pilots · Real-time 1:1 personalization |
| AI Gateway | PII redaction · Team Cost Attribution & Rate Limits · Prompt/Response Logs · Single control point |
| Orchestration & Agent | Multi-Agent Orchestration · MCP-based tool integration · Task Decomposition · Thin-Core Agent–Ledger Decoupling |
| Model ↔ Data Foundation | Foundation + fine-tuned SLMs · domain models · SR 11-7 inventory · INT8/INT4 ↔ data fabric · Medallion · feature stores · CDC |
| Compute & Infrastructure | GPU/TPU · Confidential Computing · Hybrid cloud/VPC/on-prem · Data Residency |
| เสาข้าง: Security | Zero-trust for agent identities · Tokenization for PCI DSS · Adversarial testing · Encryption |
| เสาข้าง: GRC | Human-in-the-loop · Explainability logs · EU AI Act high-risk checks · drift monitoring |

**ภาพ 2 — Skills vs MCP:**
| | Agent Skills | MCP |
|---|---|---|
| ทำอะไร | สอนวิธีทำ (Teaches HOW) | ให้สิทธิ์เข้าถึง (Gives Access) |
| อยู่ที่ไหน | โฟลเดอร์บนเครื่องของ agent | server แยก process (local stdio หรือ remote HTTP) |
| เข้าหน้าต่างบริบทอย่างไร | ชื่อ+คำอธิบายเสมอ · คำแนะนำเต็มเมื่อใช้ · ผลสคริปต์เท่านั้น | schema ของทุกเครื่องมือตั้งแต่ต้น · ผลเรียกเป็น JSON |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| จาก pilot สู่ production ต้องเก่งทุกชั้น | pilot มักข้าม gateway และ GRC ทำให้ขึ้นจริงไม่ได้ |
| Skills สอน MCP เชื่อม ใช้ร่วมกัน | MCP อยู่ในชั้น Orchestration ของภาพแรก skill ก็อยู่ชั้นเดียวกัน (อนุมาน) |
| MCP โหลด schema ทุกเครื่องมือตั้งแต่ต้น | MCP server ที่มีเครื่องมือมากกินหน้าต่างบริบท ควรเปิดเท่าที่งานใช้ (ความเห็น) |

### มุมวิพากษ์
- ภาพแรกเป็นรายการ ไม่ได้บอกลำดับการสร้าง ธนาคารส่วนใหญ่ควรทำ gateway และข้อมูลก่อน agent หลายตัว (ความเห็น)
- ภาพสองวาด MCP เหมือนต้องโหลดทุก schema เสมอ แต่ client บางตัวเลือกโหลดเฉพาะเครื่องมือที่เกี่ยว จึงขึ้นกับการ implement
- ภาพสองไม่ได้พูดถึงความปลอดภัยของ skill: สคริปต์ที่แนบมารันบนเครื่องของ agent จึงต้องตรวจที่มาเหมือนโค้ด

### นำไปใช้
- **CTO / หัวหน้าสถาปัตยกรรม** ตัดสินว่า agent ทุกตัวผ่าน gateway เดียว · วัดสัดส่วนการเรียกโมเดลที่ไม่ผ่าน gateway (ต้องเป็นศูนย์)
- **หัวหน้า model risk** ตัดสินว่า agent ตัวไหนเข้าทะเบียนโมเดลและต้องมีคนตัดสิน · วัดจำนวน use case ที่ผ่านการจัดระดับความเสี่ยงก่อนใช้
- **ทีม platform** ตัดสินว่าความรู้ไหนทำเป็น skill ระบบไหนทำเป็น MCP server · วัดเวลาทำสไลด์ต่อพอร์ตก่อนและหลัง (ต้องวัด baseline ก่อน)

### คนฟังอาจถาม
- **"มี MCP แล้วต้องมี skill ทำไม"** — MCP ให้ตัวเลข แต่ไม่ได้บอกว่าสไลด์ของธนาคารต้องหน้าตาแบบไหน skill เก็บวิธีทำนั้น
- **"agent แก้ข้อมูลใน core banking ได้ไหม"** — ภาพแนะนำแยก agent ออกจาก ledger ให้ agent เสนอ ส่วนการเขียนผ่านกติกาและคนอนุมัติ
- **"ต้องทำครบแปดชั้นก่อนเริ่มไหม"** — ไม่ต้อง เริ่มจาก gateway ชั้นข้อมูลที่งานนั้นใช้ และคนตัดสิน แล้วขยาย

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| SR 11-7 | แนวกำกับการบริหารความเสี่ยงของโมเดลจาก Federal Reserve และ OCC สหรัฐ ปี 2011 ครอบคลุมการพัฒนา การตรวจสอบอิสระ และทะเบียนโมเดล | สมุดทะเบียนเครื่องจักรที่ต้องมีผลตรวจทุกเครื่อง | ธนาคารต้องรู้ว่าใช้โมเดลอะไร ใครตรวจ | ทะเบียนโมเดลรวมโมเดลพิจารณาสินเชื่อ | มีรายงานว่าถูกแทนด้วย SR 26-2 ต้องตรวจก่อนอ้าง |
| Tokenization (PCI DSS) | แทนเลขบัตรจริงด้วยรหัสแทนที่ไม่มีความหมาย เพื่อลดระบบที่อยู่ในขอบเขตการตรวจ PCI DSS | ฝากของแล้วได้บัตรคิวแทน | ระบบที่เห็นแค่รหัสแทนไม่ต้องคุมเข้มเท่าระบบที่เห็นเลขจริง | agent เห็น tok_8F2 แทนเลขบัตร | คิดว่าเหมือนเข้ารหัส ซึ่งถอดกลับได้ด้วยกุญแจ |
| Thin core (agent–ledger decoupling) | แยก agent ออกจากบัญชีแยกประเภทของระบบหลัก ให้ agent อ่านและเสนอ ส่วนการบันทึกบัญชีทำผ่านกติกาของระบบหลัก | ผู้ช่วยเตรียมเอกสาร แต่คนเดียวที่ลงสมุดบัญชีคือสมุห์บัญชี | ระบบหลักนิ่ง เปลี่ยน agent ได้โดยไม่เสี่ยงยอดเงิน | agent เสนอปรับวงเงิน ระบบหลักเป็นผู้บันทึก | ให้ agent เขียน ledger ตรงเพราะเร็วกว่า |
| Quantization (INT8/INT4) | ลดความละเอียดของตัวเลขในโมเดลจาก 16/32 บิตเหลือ 8 หรือ 4 บิต เพื่อใช้หน่วยความจำและค่าประมวลผลน้อยลง | ย่อรูปถ่ายให้ไฟล์เล็กลง | ลดต้นทุนรันโมเดล โดยเฉพาะโมเดลเล็กในเครื่องของธนาคาร | รันโมเดลจัดหมวดเรื่องร้องเรียนแบบ INT8 | ความแม่นอาจตก ต้องทดสอบก่อนใช้ |
| Confidential computing | ประมวลผลข้อมูลในพื้นที่ฮาร์ดแวร์ที่เข้ารหัสระหว่างใช้งาน แม้ผู้ดูแลระบบก็มองไม่เห็น | ห้องนิรภัยที่ทำงานข้างในได้ | ใช้ cloud กับข้อมูลอ่อนไหวได้มั่นใจขึ้น | รันโมเดลกับข้อมูลลูกค้าใน enclave | คิดว่าแทนการคุมสิทธิ์ได้ |

**คำที่มีอยู่แล้ว:** [[glossary#MCP (Model Context Protocol)]] · [[glossary#Agent skills]] · [[glossary#AI gateway]] · [[glossary#Zero Trust]] · [[glossary#PCI DSS]] · [[glossary#EU AI Act]] · [[glossary#Medallion architecture]] · [[glossary#Change Data Capture (CDC)]] · [[glossary#Feature store]] · [[glossary#Data residency]] · [[glossary#Explainability vs Transparency]]

## ทบทวนความจำ
1. ภาพแรกมีกี่ชั้นหลักและกี่เสาข้าง → หกชั้นหลัก (Model กับ Data อยู่แถวเดียวกัน) กับสองเสา: Security และ GRC รวมเป็นแปด
2. ชั้นไหนเป็นประตูเดียวที่ทุกคำขอถึงโมเดลต้องผ่าน และทำอะไร → AI Gateway · ปิด PII คิดต้นทุนรายทีม จำกัดอัตรา เก็บ log
3. Agent Skills โหลดเข้าหน้าต่างบริบทอย่างไร → ชื่อ+คำอธิบายเสมอ · SKILL.md เต็มเมื่องานตรง · ผลสคริปต์เท่านั้น
4. MCP ทำงานกี่ขั้นหลัก → initialize + tools/list · ได้ schema · tools/call พร้อมอาร์กิวเมนต์ · ได้ผล JSON
5. สรุป skill กับ MCP ในประโยคเดียว → MCP ให้การเข้าถึง skill ให้ความเชี่ยวชาญ

## เชื่อมโยง
- [[2026-12-02-agent-evolution-mcp-api-identity]] — MCP, API และตัวตนของ agent แบบละเอียด
- [[2026-11-16-ai-agent-reference-architecture]] — สถาปัตยกรรม agent องค์กรทั่วไป เทียบกับแปดชั้นของธนาคาร
- [[2026-11-30-ledger-core-erp-thought-machine]] — แนวคิด ledger core ที่อยู่เบื้องหลัง Thin-Core Agent–Ledger Decoupling
- [[2026-12-02-judgement-work-agent-governance-controls]] · [[2026-12-02-eight-ai-risks-cto-owners]] — gateway, log และเจ้าของความเสี่ยง
- [[2026-11-18-claude-ai-operating-system]] — skills ในการใช้งานจริง
- [[2026-11-11-how-a-bank-works-interview]] — ธนาคารทำงานอย่างไร
- [[2026-12-02-as-is-to-be-ai-harness-secure-rag]] — gateway และเสา governance ในธนาคาร
- [[2026-12-03-ai-native-enterprise-h2l-ontology]] — Skills สอนวิธีทำ MCP เชื่อมระบบ ตรงกับชั้น orchestration ในภาพ
- [[2026-12-03-core-banking-to-ai-first-banking]] — แปดชั้นของ agent ในธนาคาร ภาพนี้เพิ่มมุมเส้นทางจาก core เดิมไปถึงชั้นนั้น
- [[2026-12-08-agents-and-skills-desk-shelf]] — skill สอนวิธีทำ ส่วน MCP เชื่อมระบบ ซึ่งคลิปนี้ไม่ได้แยก
- [[2026-12-16-seven-layers-of-agentic-ai]] — agentic banking แปดชั้น

## ภาคผนวก
### โครงสร้างภาพ
- ภาพ 1: แถบหัวดำ ตัวอักษรทองบางคำ ผู้ใช้อยู่บนสุด ลูกศรลงผ่านแถบชั้นสีทองและน้ำเงินสลับ (ป้ายชั้นซ้าย กล่องเทาสี่กล่องขวา) แถว Model กับ Data วางคู่มีลูกศรสองทาง แถบทอง "Response assembled" แล้วชั้น Compute เสาน้ำเงินสองต้นด้านขวา
- ภาพ 2: แบ่งสองแผง บน Agent Skills (พื้นครีม) ล่าง MCP (พื้นชมพู) แต่ละแผงมีผู้ใช้ซ้าย agent และ context window กลาง ระบบภายนอกขวา ลูกศรเลขลำดับ และป้ายสรุปสามป้าย ประโยคปิดด้านล่าง
- สิ่งที่ภาพเพิ่มจากโพสต์: ภาพ 2 แสดงว่าอะไรเข้าหน้าต่างบริบทเมื่อไร ซึ่งโพสต์ไม่ได้บอก

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| Skill โหลดแบบเป็นชั้น (progressive disclosure) ชื่อ+คำอธิบายก่อน | ✅ ยืนยัน | [Anthropic Engineering](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) · [agentskills.io](https://agentskills.io/what-are-skills) |
| ~100 token ต่อ skill และคำแนะนำเต็ม <5k token | ✅ ตรงกับสเปกเปิด (เป็นคำแนะนำ) · Anthropic เองแนะนำ SKILL.md ไม่เกิน 500 บรรทัด | [agentskills.io](https://agentskills.io/) · [Claude docs best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) |
| การให้คะแนนเครดิตบุคคลเป็น high-risk ใน EU AI Act | ✅ Annex III(5)(b) | [EBA](https://www.eba.europa.eu/sites/default/files/2025-11/d8b999ce-a1d9-4964-9606-971bbc2aaf89/AI%20Act%20implications%20for%20the%20EU%20banking%20sector.pdf) |
| SR 11-7 เป็นแนวกำกับ model risk ของสหรัฐ | ✅ ปี 2011 · ⚠️ มีรายงานจากแหล่งผู้ขายว่า SR 26-2 (เม.ย. 2026) มาแทน ยังไม่ได้ยืนยันจากหน่วยงาน | [Capgemini](https://www.capgemini.com/wp-content/uploads/2025/07/Model-Risk-Management-%E2%80%93-Scaling-AI-within-Compliance-Requirements.pdf) |
| บริบทไทย | ℹ️ ธปท. เปิดรับฟังร่างแนวนโยบายบริหารความเสี่ยง AI 12–30 มิ.ย. 2568 ยังไม่ได้ตรวจฉบับสุดท้าย | [ธปท.](https://www.bot.or.th/th/laws-and-rules/public-hearing/public-hearing-20250612.html) |
| ตัวเลข Q3 ในภาพสอง | ℹ️ ตัวอย่างสมมติ | ภาพ 2 |

### แหล่งอ้างอิง
ดูบรรทัดอ้างอิงในส่วนถ้อยคำจากต้นฉบับ และลิงก์ในตารางตรวจข้อเท็จจริง

## ถ้อยคำจากต้นฉบับ
**ภาพ 1 (Arosti Nahas · Think AI First):** 8-layer architecture powering agentic banking AI in 2026 · Customer / Banker · Application & Channel Layer · AI Gateway Layer · Orchestration & Agent Layer · Model Layer · Data Foundation Layer · Response assembled - Returned via gateway to user · Compute & Infrastructure Layer · Security Layer · Governance, Risk & Compliance

**ภาพ 2 (Poornachandra Kongara):** AI Agents: Agent Skills vs MCP: Clearly Explained
- **Agent Skills:** Make a Q3 sales deck · 1 Load name + description of every skill · ~100 tokens per skill, always in context · 3 Task matches pptx → read its SKILL.md · 4 Full instructions enter context (< 5k tokens) · 5 Python scripts/build_deck.py · 6 Only the script output comes back · On demand · Lives with agent · Teaches HOW
- **MCP:** What were Q3 sales? · 1 Initialize + tools/list · 2 Available tools + JSON schemas · 4 query_sales({"quarter": "Q3"}) · 5 result as JSON · Live data · Runs outside agent · Gives Access · local (stdio) or remote (HTTP)
- ประโยคปิด: MCP fetches the Q3 numbers, the pptx Skill turns them into the deck.

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `requires much more than just foundation models` — แปล: ต้องการมากกว่าโมเดลพื้นฐาน
2. `equally prioritizes the Data Foundation` — แปล: ให้น้ำหนักชั้นข้อมูลเท่ากับชั้นโมเดล
3. `Agent Skills teach. MCP connects.` — แปล: skill สอน MCP เชื่อม
4. `They aren't competing technologies.` — แปล: สองอย่างนี้ไม่ได้แข่งกัน
5. `MCP provides access. Skills provide expertise.` — แปล: MCP ให้การเข้าถึง skill ให้ความเชี่ยวชาญ

**อ้างตรง:** "MCP fetches the Q3 numbers, the pptx Skill turns them into the deck." (ภาพ 2)

**อ้างอิง:** Arosti Nahas · "8-layer architecture powering agentic banking AI in 2026" · Poornachandra Kongara · "AI Agents: Agent Skills vs MCP: Clearly Explained" · โพสต์ LinkedIn ที่ผู้ใช้วางมา ไม่มีลิงก์โพสต์ · บันทึก 2 ธ.ค. 2026
