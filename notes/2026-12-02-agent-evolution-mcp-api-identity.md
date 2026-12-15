---
title: จาก chatbot สู่ agent ที่ทำงานกับระบบหลักได้ — harness, MCP บน API และตัวตนของ agent
source: ภาพ "MCP vs API" (Vidvatta) · "The Evolution of AI Agents" (Arosti Nahas, Think AI First) · "Your AI Agents Need an Identity. Not Just an API Key." (Jasbir Singh Khanuja) พร้อมโพสต์ LinkedIn สามโพสต์
source_date: unknown (ราวปลายปี 2026)
captured: 2026-12-02
type: infographic
tags: [#agentic-AI, #MCP, #API, #agent-identity, #agent-harness, #BFSI, #IAM]
related: [[2026-12-02-agentic-harness-case-study]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-11-20-enterprise-ai-gateway-architecture]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-24-four-agentic-loops]], [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]], [[2026-12-03-ontology-connective-tissue-agentic-ai]], [[2026-12-03-core-banking-to-ai-first-banking]], [[2026-12-03-enterprise-ready-ai-agent]], [[2026-12-03-agent-delegation-architecture]], [[2026-12-03-agent-policy-decision-point]], [[2026-12-08-agent-harness-model-brain-body]], [[2026-12-15-banking-api-platform]]
---

# จาก chatbot สู่ agent ที่ทำงานกับระบบหลักได้ — harness, MCP บน API และตัวตนของ agent

**Infographic:** [agent-identity-infographic.html](../assets/agent-identity-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/PM8RuPM7tPoRfmEwoPK638) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [agent-identity-replica.html](../assets/agent-identity-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/4A6mwzyoiXG3sa1sNbvSaB) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

> **คำถามที่เรื่องนี้ตอบ:** ถ้าจะให้ AI agent เข้าไปทำงานกับระบบหลักของธนาคารหรือ ERP จริง ต้องต่อเข้าระบบอย่างไร และคุมอย่างไรให้พิสูจน์ได้ว่ามันทำอะไรไปบ้าง

## เข้าใจใน 2 นาที
ลองนึกถึงธนาคารไทยที่อยากให้ AI ช่วยเจ้าหน้าที่สินเชื่อ SME: ดึงงบการเงินจากคลังเอกสาร ดูยอดเดินบัญชีใน core banking แล้วร่างบันทึกเสนออนุมัติ ทีมไอทีลองทำแบบเร็ว คือเขียนโค้ดเรียก API ทีละระบบให้ agent แล้วใช้ API key ชุดเดียวกับระบบเดิม ใช้ได้ตอนสาธิต แต่ฝ่ายตรวจสอบถามว่า agent อ่านบัญชีของใครไปบ้าง ภายใต้สิทธิ์ของใคร ไม่มีใครตอบได้ (ตัวอย่างสมมติ)

แก่นของเรื่องคือ โมเดลยังไม่ใช่ agent ต้องมีสามอย่างรอบตัวมัน: harness (ชั้นที่คุมงบ สิทธิ์ การตรวจ และเงื่อนไขหยุด), ช่องทางต่อเข้าระบบที่ถูกแบบ (MCP สำหรับให้ agent หาเครื่องมือ บน API เดิมที่ทำธุรกรรม) และตัวตนของ agent เอง เหมือนพนักงานสัญญาจ้างใหม่ในธนาคาร: มีหัวหน้าคุมงาน มีเคาน์เตอร์บริการภายในที่บอกว่าขอใช้อะไรได้ การโอนเงินยังต้องผ่านแบบฟอร์มเดิม และต้องมีบัตรพนักงานของตัวเองที่เข้าได้เฉพาะห้องที่จำเป็นและหมดอายุ

### 3 เรื่องที่ต้องจำ
1. **ตัวทำให้เป็น agent คือ harness ไม่ใช่โมเดล** — โมเดลเปล่า ๆ รับข้อความแล้วตอบข้อความ จะเป็น agent ต้องผ่านสามขั้น: ลงมือได้ (เรียกเครื่องมือ มีความจำ) ต่อกับระบบอื่นได้ และทำงานเองเป็นวง (วางแผน ทำ ตรวจ จนถึงเงื่อนไขหยุด) ทั้งหมดอยู่ใต้ harness ที่มีงบ sandbox สิทธิ์ และ audit trail · *ในฉากของเรา:* agent วางแผนเองว่าต้องใช้เอกสารอะไร แต่ harness หยุดมันเมื่อใช้งบเกินหรือทำครบ 10 ขั้น
2. **MCP ไม่ได้มาแทน API** — API คือช่องทางทำธุรกรรมที่แน่นอนและคาดเดาได้ ส่วน MCP (Model Context Protocol = มาตรฐานที่ให้ agent ถามได้ว่ามีเครื่องมืออะไรให้ใช้) คือชั้นที่เปิดความสามารถให้ agent หาเองตอนทำงาน ต่อเครื่องมือใหม่ได้โดยไม่ต้องแก้ agent ทุกตัว · *ในฉากของเรา:* อ่านเอกสารและค้นยอดผ่าน MCP ส่วนการเบิกจ่ายเงินกู้ยังผ่าน API เดิมที่มีคนทำและคนตรวจแยกกัน
3. **Agent ต้องมีตัวตนของตัวเอง ไม่ใช่แค่ API key** — ทุกการกระทำผ่านลำดับ ตัวตน → นโยบาย → เครื่องมือหรือข้อมูล → ลงมือ → บันทึก สิทธิ์ต้องน้อยที่สุด มีอายุ ถอนได้ และไม่สืบทอดสิทธิ์ทั้งหมดของคนที่สั่ง · *ในฉากของเรา:* agent ได้สิทธิ์อ่านบัญชีของลูกค้ารายนี้รายเดียว 2 ชั่วโมง ไม่มีสิทธิ์เบิกจ่าย และทุกการเรียกถูกบันทึกว่าใครสั่ง เพื่ออะไร

**คำช่วยจำ:** บังเหียน · ประตูสองแบบ · บัตรพนักงาน

### ระวัง
- ตัวเลข Gartner "25% ของการเจาะระบบจะมาจาก agent ภายในปี 2028" ในภาพ 3 ยังไม่ได้ยืนยันถ้อยคำและวันที่ พบตัวเลขใกล้เคียงในข่าว Gartner มิ.ย. 2026 ที่ใช้คำต่างกัน อ้างต่อให้ระบุว่าเป็นคำทำนาย
- MCP server เองก็เป็นช่องโจมตีใหม่ ถ้าให้สิทธิ์ server กว้าง agent ทุกตัวที่ต่อจะได้สิทธิ์กว้างตาม ต้องอยู่ใต้ตัวตนและนโยบายเดียวกัน (ความเห็น)

### เล่าต่อใน 1 นาที
> หลายทีมทำ chatbot แล้วเรียกว่า agent ลองนึกถึง AI ที่ช่วยเจ้าหน้าที่สินเชื่อดึงเอกสารและดูยอดบัญชี ใช้ได้ตอนสาธิต แต่พอฝ่ายตรวจสอบถามว่ามันอ่านบัญชีใครไปบ้าง ไม่มีใครตอบได้ เรื่องแรก สิ่งที่ทำให้ AI เป็น agent ที่ใช้จริงได้คือ harness: งบ สิทธิ์ การตรวจ และเงื่อนไขหยุด เรื่องที่สอง ต่อเข้าระบบด้วยสองประตู MCP ให้ agent หาเครื่องมือเอง ส่วนธุรกรรมเงินยังผ่าน API เดิม เรื่องสุดท้าย agent ต้องมีบัตรพนักงานของตัวเอง สิทธิ์น้อยที่สุด มีวันหมดอายุ และบันทึกทุกอย่าง ถ้า agent ทำงานกับ ERP ของคุณได้ ใครเป็นเจ้าของตัวตนของมัน

### ทำพรุ่งนี้
ทีม IAM นับว่าตอนนี้ AI หรือ automation ในองค์กรใช้ API key หรือบัญชีบริการร่วมกันกี่ชุด และแต่ละชุดมีเจ้าของเป็นคนชื่ออะไร

---

## เจาะลึก

### โครงของต้นฉบับ
- **ภาพ 1 (MCP vs API):** สองแถบซ้อนกัน แต่ละแถบ: ผู้เรียก → ชั้นกลาง (MCP Protocol / API Gateway) → server หรือ service สามตัว → ระบบปลายทาง · กล่อง BFSI Considerations · แถบสรุป · 4 ช่อง Discovery · State · Consumer · 2026 Status
- **ภาพ 2 (Evolution):** สถานีเริ่ม LLM แยกสามสาย ACT · CONNECT · RUN มาบรรจบที่ THE HARNESS → Heartbeats and Persistent Agents · เส้นขั้น Chatbot → Assistant → Agent → Multi-Agent System → Persistent Agent
- **ภาพ 3 (Identity):** Agent → Identity → Policy → Tool/Data → Action → Audit · Key Identity Controls 5 ข้อ · CIO Takeaway

| เรื่อง | API | MCP |
|---|---|---|
| ผู้ใช้หลัก | แอปที่คนกดสั่ง | LLM หรือ agent |
| การรู้ว่ามีอะไรให้เรียก | นักพัฒนาเขียนไว้ล่วงหน้า | agent ถามตอนทำงาน |
| เหมาะกับ | ธุรกรรมที่ต้องแน่นอน ตรวจสอบได้ | อ่าน ค้น และเครื่องมือที่เปลี่ยนบ่อย |

ป้ายตรงตัวอยู่ใน "ถ้อยคำจากต้นฉบับ"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| API เปิดบริการ MCP เปิดความสามารถให้ agent | MCP server ส่วนใหญ่ห่อ API เดิม จึงเป็นชั้นบน ไม่ใช่ทางเลือกแทน (อนุมาน) |
| ในสถาบันการเงิน harness คือตัวสินค้า | งบโครงการ agent ต้องมีก้อนของ harness ไม่ใช่แค่ค่าโมเดล |
| agent ไม่ควรสืบทอดสิทธิ์ทั้งหมดของคนที่สั่ง | สิทธิ์ต้องคิดจากงาน ไม่ใช่จากตำแหน่งของคนสั่ง |
| IAM ยุคหน้าต้องดูแล คน + แอป + agent | ทะเบียน agent ควรอยู่ระบบเดียวกับทะเบียนพนักงานและบัญชีบริการ |

### มุมวิพากษ์
- ภาพ 1 เทียบเหมือนเป็นคู่แข่ง ทั้งที่โพสต์บอกว่าใช้ร่วมกัน ป้าย "2026 Status" เป็นความเห็นผู้เขียน และกล่อง Service C ฝั่ง API ใช้คำว่า "Tool" ซึ่งไม่ตรงกับแนวคิด endpoint
- ภาพ 1 บอกว่า MCP "carry context across calls" แต่บริบทของงานส่วนใหญ่อยู่ที่ตัว agent และ harness มากกว่าตัวโปรโตคอล (ความเห็น)
- กล่อง BFSI ในภาพ 1 อ้างเกณฑ์ RBI ของอินเดีย ธนาคารไทยต้องเทียบกับเกณฑ์ ธปท. และ PDPA เอง
- ภาพ 2 แสดง persistent agent เป็นปลายทาง แต่ในองค์กรที่มีผู้กำกับ งานที่ไม่มีคนสั่งทุกรอบต้องมีเพดานสิทธิ์ต่ำกว่าและตรวจถี่กว่า (ความเห็น)

### นำไปใช้
- **CISO / ทีม IAM** ทำทะเบียน agent ทุกตัวพร้อมเจ้าของ จุดประสงค์ และวันหมดอายุของสิทธิ์ · วัดจำนวน agent ที่ยังใช้ API key ร่วม (ต้องวัด baseline ก่อน)
- **สถาปนิกองค์กร** กำหนดว่างานไหนผ่าน MCP งานไหนต้องผ่าน API ที่มี maker-checker · วัดจำนวนธุรกรรมเงินที่ agent ทำโดยไม่ผ่าน API ที่คุม (เป้าคือศูนย์)
- **เจ้าของ use case** ตั้งงบ เงื่อนไขหยุด และชุดทดสอบใน harness ก่อนขึ้นจริง · วัดสัดส่วนงานที่จบในเพดานงบ

### คนฟังอาจถาม
- **ถาม (เข้าใจ):** มี API อยู่แล้ว ทำไมต้องมี MCP → **ตอบ:** API ทำให้แอปเรียกบริการได้ MCP ทำให้ agent รู้ว่ามีอะไรให้เรียกและต่อเครื่องมือใหม่โดยไม่ต้องแก้ agent ทุกตัว ข้างใต้ยังเป็น API เดิม
- **ถาม (ท้าทาย):** ใช้บัญชีบริการเหมือนระบบอัตโนมัติเดิมไม่พอหรือ → **ตอบ:** บัญชีบริการมักมีสิทธิ์ถาวรและกว้าง agent เลือกทำเองได้ จึงต้องมีสิทธิ์ตามงาน มีอายุ และตรวจทุกครั้งที่ลงมือ
- **ถาม (เริ่มยังไง):** เริ่มตรงไหน → **ตอบ:** agent ตัวเดียวที่อ่านอย่างเดียว ให้ตัวตนแยก สิทธิ์อ่านเฉพาะที่ต้องใช้ บันทึกทุกการเรียก แล้วค่อยเพิ่มสิทธิ์เขียนผ่าน API ที่มีคนอนุมัติ (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Runtime tool discovery | agent ถามระบบตอนทำงานว่ามีเครื่องมืออะไรให้ใช้ แทนการเขียนรายการไว้ล่วงหน้า | พนักงานใหม่ดูป้ายเคาน์เตอร์บริการภายในว่าขออะไรได้บ้าง | เพิ่มเครื่องมือใหม่โดยไม่ต้องแก้และปล่อย agent ใหม่ | เพิ่มเครื่องมือตรวจ KYC แล้ว agent เห็นทันที | agent เห็นเครื่องมือมากเกินงาน ต้องกรองตามสิทธิ์ |
| N + M integration | ต่อ agent N ตัวกับเครื่องมือ M ตัวผ่านมาตรฐานกลาง ต้องสร้างตัวต่อ N + M แทน N × M | ปลั๊กมาตรฐานเดียว ไม่ต้องทำสายเฉพาะทุกคู่ | ต้นทุนต่อระบบโตช้ากว่าเมื่อ agent และระบบเพิ่ม | 3 agent × 3 ระบบ: ทำ 6 ตัวต่อแทน 9 | ยังต้องดูแลสิทธิ์และคุณภาพของทุก server |
| Agent skills | ชุดคำสั่ง ขั้นตอน และความรู้ที่ agent โหลดใช้เมื่อเจองานนั้น | คู่มือปฏิบัติงานของแต่ละแผนก | ทำให้ agent ทำงานตามวิธีขององค์กร | skill การเขียนบันทึกเสนออนุมัติสินเชื่อ | มี tool แต่ไม่มี skill agent ใช้ผิดวิธี |
| Persistent agent (heartbeat) | agent ที่ตื่นตามรอบ ตรวจสภาพแวดล้อม หางาน ทำ แล้วหลับ โดยไม่ต้องมีคนสั่งทุกรอบ | ยามที่เดินตรวจตามเวลาเอง | ทำงานเฝ้าระวังต่อเนื่อง | ตื่นทุกชั่วโมงตรวจรายการผิดปกติ | ไม่มีเพดานงบและสิทธิ์ ทำงานผิดต่อเนื่องโดยไม่มีใครเห็น |
| Non-human identity (NHI) | ตัวตนในระบบ IAM ของสิ่งที่ไม่ใช่คน: แอป บัญชีบริการ และ agent | บัตรผ่านของผู้รับเหมา แยกจากบัตรพนักงาน | ระบุได้ว่าใครหรืออะไรทำรายการ | agent สินเชื่อมีตัวตนของตัวเองใน IAM | ใช้ API key ร่วมกันหลายระบบ ตามรอยไม่ได้ |
| Time-bound (just-in-time) access | สิทธิ์ที่ออกให้เฉพาะงานและหมดอายุเอง | บัตรผู้มาติดต่อที่ใช้ได้ถึง 5 โมงเย็น | ลดความเสียหายถ้าตัวตนถูกขโมย | สิทธิ์อ่านบัญชีลูกค้ารายนี้ 2 ชั่วโมง | ต่ออายุอัตโนมัติจนกลายเป็นสิทธิ์ถาวร |

**คำที่มีอยู่แล้ว:** [[glossary#MCP (Model Context Protocol)]] · [[glossary#A2A (Agent2Agent)]] · [[glossary#API Gateway]] · [[glossary#Agent identity]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Zero Trust]] · [[glossary#Agent sandbox]]

## ทบทวนความจำ
1. LLM กลายเป็น agent ผ่านสามขั้นอะไร → ACT (ลงมือ) · CONNECT (ต่อระบบ) · RUN (ทำเองเป็นวง) แล้วคุมด้วย harness
2. MCP กับ API ต่างกันอย่างไร → API เปิดบริการให้แอปที่รู้ endpoint ล่วงหน้า MCP เปิดความสามารถให้ agent หาเองตอนทำงาน
3. งานแบบไหนควรผ่าน API ไม่ใช่ MCP → ธุรกรรมที่ต้องแน่นอน ตรวจสอบได้ เช่น เบิกจ่ายเงิน
4. ลำดับการคุม agent แบบมีตัวตนคืออะไร → Agent → Identity → Policy → Tool/Data → Action → Audit
5. กับดักเรื่องสิทธิ์ของ agent คืออะไร → ใช้ API key ร่วม หรือให้ agent สืบทอดสิทธิ์ทั้งหมดของคนที่สั่ง

## เชื่อมโยง
- [[2026-12-02-agentic-harness-case-study]] — harness ด้านวงตรวจและลองใหม่ ภาพ 2 ขยายเป็นงบ sandbox สิทธิ์ ตัวตน และ audit
- [[2026-12-02-agentic-memory-short-long-term]] — Memory ในสาย ACT ของภาพ 2
- [[2026-11-23-zero-trust-ai-agents-reference]] — control ของ zero trust ตรงกับ Key Identity Controls ในภาพ 3
- [[2026-11-23-nine-ai-concepts-before-buying]] — MCP, harness, agent loop คือคำที่ต้องรู้ก่อนซื้อ
- [[2026-11-20-enterprise-ai-gateway-architecture]] — agent gateway คือที่วาง identity และ policy ของภาพ 3
- [[2026-11-16-ai-agent-reference-architecture]] — "โมเดลเสนอ policy นอกโมเดลอนุญาต" ตรงกับขั้น Policy ในภาพ 3
- [[2026-11-24-four-agentic-loops]] — persistent agent ในภาพ 2 คือ loop แบบ scheduled และ event-driven
- [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]] — MCP, API และตัวตนของ agent แบบละเอียด
- [[2026-12-03-ontology-connective-tissue-agentic-ai]] — MCP บน API และตัวตนของ agent ตรงกับ "what can happen / who is authorised"
- [[2026-12-03-core-banking-to-ai-first-banking]] — MCP อยู่บน API ไม่ได้แทน ธุรกรรมเงินยังผ่าน API ตรงกับขั้น 05
- [[2026-12-03-enterprise-ready-ai-agent]] — Identity → Policy → Tool → Action → Audit คือเส้นเดียวกับวง Security และ Tools
- [[2026-12-03-agent-delegation-architecture]] — Identity → Policy → Tool → Action → Audit ขยายเป็นหลายทอด
- [[2026-12-03-agent-policy-decision-point]] — Identity → Policy → Tool: PDP คือขั้น Policy
- [[2026-12-08-agent-harness-model-brain-body]] — harness ทำให้เป็น agent (ACT · CONNECT · RUN) ตรงกับ tools และ environment ในภาพนี้
- [[2026-12-15-banking-api-platform]] — MCP บน API และ agent มีตัวตนของตัวเอง

## ภาคผนวก
### โครงสร้างภาพ
- ภาพ 1: เปรียบเทียบบนล่าง สีม่วง (MCP) กับสีเขียว (API) โครงเดียวกันเพื่อให้เทียบทีละช่อง
- ภาพ 2: แผนที่รถไฟ สามสายจากสถานี LLM มาบรรจบที่ harness ตรงกลาง ข้างซ้ายคือสิ่งที่ harness ต่อ ข้างขวาคือสิ่งที่ harness คุม
- ภาพ 3: พื้นมืด ลำดับหกขั้นเป็นแถว ปิดด้วยคำถามถึง CIO · ข้อความหลักของทั้งสามภาพ: agent ที่ใช้จริงขึ้นกับสิ่งรอบโมเดล

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| MCP เป็นมาตรฐานเปิด | ✅ Anthropic มอบ MCP ให้ Agentic AI Foundation ใต้ Linux Foundation เมื่อ 9 ธ.ค. 2025 | [Anthropic: Donating the Model Context Protocol](https://anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) (ต้นทาง) · [Linux Foundation press release](https://linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) (ต้นทาง) |
| A2A ให้ agent ค้นหาและส่งงานให้กัน | ✅ Google มอบ A2A ให้ Linux Foundation มิ.ย. 2025 · MCP ต่อเครื่องมือ A2A ต่อ agent | [The New Stack](https://thenewstack.io/google-donates-the-agent2agent-protocol-to-the-linux-foundation/) (สื่อ) |
| Gartner (11 พ.ย. 2026): 25% ของการเจาะระบบภายใน 2028 มาจาก AI agent abuse | ⚠️ ไม่พบข่าวที่ตรงถ้อยคำและวันที่ ผลค้นพบข่าว Gartner 1 มิ.ย. 2026 ที่ทำนาย 25% ของการเจาะระบบผ่านช่องทางของ agent เพราะตัวตนเครื่องที่อ่อนแอ (เปิดหน้าข่าวไม่ได้ 403) และพบสื่อรองใช้คำว่า agent abuse · อย่าสับสนกับข่าว 9 เม.ย. 2026 เรื่องเหตุการณ์เล็กในแอป GenAI | [Gartner CISO focus areas (1 มิ.ย. 2026)](https://www.gartner.com/en/newsroom/press-releases/2026-06-01-gartner-identifies-strategic-focus-areas-for-cisos-to-seize-moments-of-opportunity-among-ai-chaos) (ต้นทาง ยังไม่ได้อ่าน) · [Gartner 9 เม.ย. 2026](https://www.gartner.com/en/newsroom/press-releases/2026-04-09-gartner-predicts-25-percent-of-all-enterprise-gen-ai-applications-will-experience-at-least-five-minor-security-incidents-per-year-by-2028) (ต้นทาง) |
| Gartner มีแนวทาง zero trust สำหรับ agentic AI เดือน พ.ย. | ⚠️ ไม่พบในรอบนี้ อาจเป็นรายงานสำหรับลูกค้า | — |
| เกณฑ์ RBI data localization | ℹ️ เป็นเกณฑ์ของอินเดีย ไม่ได้ตรวจในรอบนี้ ธนาคารไทยใช้เกณฑ์ต่างกัน | — |

### แหล่งอ้างอิง
- ภาพสามภาพและโพสต์ LinkedIn สามโพสต์ที่ผู้ใช้วางมา: Vidvatta (ผู้เขียนโพสต์ไม่ระบุชื่อ) · Arosti Nahas · Jasbir Singh Khanuja
- ลิงก์ในตารางตรวจข้อเท็จจริง

## ถ้อยคำจากต้นฉบับ
**ภาพ 1:** MCP VS API · Architecture Breakdown for AI Agent Systems (2026)
- **Model Context Protocol (MCP):** Built for autonomous AI agents that discover and call tools dynamically · AI Client / Agent (Autonomous Agent · Orchestrator Agent · Copilot Agent) → MCP Protocol (Runtime Discovery) → MCP Server A (Tool: Document Store → Google drive) · B (Tool: Core Banking DB → Postgres DB) · C (Tool: Code Repository → GitHub)
- **BFSI (MCP):** Agent level permission scoping · RBI data localization check per MCP server location · Full audit trail per tool call · Agent can retry / switch tool on failure automatically · Fast KYC tool updates without redeployment cycles
- **แถบ:** Integration cost scales N + M. One protocol layer serves every connected server. · Discovery: Runtime, dynamic tool discovery · State: Context carried across calls · Consumer: LLM or autonomous agent · 2026 Status: Default for agentic AI stacks
- **Application Programming Interface (API):** Built for apps that request predefined, deterministic operations · Client / App (Web App · Mobile App · Internal Service) → HTTP Request (REST / JSON) → API Gateway (Fixed Endpoints) → Service A (Document Endpoint) · B (Core Banking Endpoint) · C (Tool: Code Repository)
- **BFSI (API):** Endpoint level auth via OAuth or API keys · Single point data residency control at gateway · Preferred for deterministic, high compliance transactions · New endpoint needs client update and redeployment
- **แถบ:** Each integration is built and maintained separately. Gateway centralizes access, not discovery. · Discovery: Hardcoded, documented endpoints · State: Stateless per request · Consumer: Human triggered application · 2026 Status: Backbone for core transactions

**ภาพ 2:** The Evolution of AI Agents · Start station: LLM (Text in, text out)
- **ACT — From answering to acting:** Function and Tool Calling (Model decides which function to call · Search, query, execute, browse, read · Reasoning layer on top of software) · Memory (Short-term context, long-term recall · User preferences, prior actions · No memory means starting from zero)
- **CONNECT — From isolated to interoperable:** MCP (Common interface for tools and data · Agent → MCP → Tools / Systems · Ends custom per-agent integrations) · Skills (Workflows, instructions & expertise · Tools: what an agent can do · Skills: what an agent knows how to do) · A2A (Agents discover capabilities · Delegate tasks & share context · MCP connects tools; A2A connects agents)
- **RUN — From single calls to autonomy:** Planning (Goals decomposed into steps · Plan → Act → Observe → Adjust · Model decides what happens next) · Agent Loop (Observe, reason, act, evaluate · Runs until exit condition · The point where agents become agents)
- **THE HARNESS:** The model is not the agent. The harness is. · ซ้าย: Context · Tools · Skills · Memory · MCP · A2A · Permissions · Retries · ขวา: Budgets · Sandboxing · Sub-agents · Evaluations · Guardrails · Exit conditions · Agent identity · Audit trails
- **Security and Identity:** Authenticate agents: Verify identity · Scope permissions: Least privilege · Standards connect; enterprises control access
- **Heartbeats and Persistent Agents:** Wake, check environment, find work · Act, sleep, repeat · No human prompt needed per cycle
- **เส้นขั้น:** Chatbot → Assistant → Agent → Multi-Agent System → Persistent Agent

**ภาพ 3:** Your AI Agents Need an Identity. Not Just an API Key. · As enterprises scale AI agents from assistance to action, the security focus is shifting from human identities to machine (agent) identities.
- **Gartner (Nov 11, 2026):** By 2028, 25% of enterprise security breaches will trace back to AI agent abuse due to unmanaged machine privileges and legacy credential practices. · Gartner recommends dynamic identity controls with policy-controlled access.
- **A Secure Identity Lifecycle for AI Agents:** Agent (requests access to perform a business task) → Identity (dynamic, unique and time-bound) → Policy (roles, permissions, context, risk, guardrails) → Tool/Data (controlled access, e.g., SAP ERP, S/4HANA, BTP, APIs) → Action (approved task with scoped permissions, least privilege) → Audit (who, what, when, which data; automatic revocation)
- **Key Identity Controls:** Unique agent identity · Least privilege access · Policy-based authorization · Time-bound & revocable · Continuous monitoring & audit
- **CIO Takeaway:** Treat every agent as a non-human employee: identity, least privilege, authorization, auditability, lifecycle. · If an AI agent can act on your ERP, who owns its identity?

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `APIs expose services. MCP exposes capabilities to AI agents.` — แปล: API เปิดบริการ MCP เปิดความสามารถให้ agent
2. `APIs for deterministic transactions. MCP for agentic tool access.` — แปล: ธุรกรรมที่ต้องแน่นอนใช้ API การเข้าถึงเครื่องมือของ agent ใช้ MCP
3. `In a regulated institution, this layer is the product.` — แปล: ในองค์กรที่มีผู้กำกับ harness คือตัวสินค้า
4. `what the agent touched, under whose authority, and within which spending limit` — แปล: agent แตะอะไร ภายใต้อำนาจของใคร ในงบเท่าไร
5. `An agent should not inherit all the permissions of the human who initiated it.` — แปล: agent ไม่ควรได้สิทธิ์ทั้งหมดของคนที่สั่ง
6. `People + Applications + AI Agents` — แปล: IAM ต้องดูแลทั้งคน แอป และ agent

**อ้างตรง:** "The model is not the agent. The harness is." (Arosti Nahas)

**อ้างอิง:** Vidvatta · "MCP vs API" · Arosti Nahas (Think AI First) · "The Evolution of AI Agents" · Jasbir Singh Khanuja · "Your AI Agents Need an Identity. Not Just an API Key." · โพสต์ LinkedIn ที่ผู้ใช้วางมา ไม่มีลิงก์โพสต์ · บันทึก 2 ธ.ค. 2026
