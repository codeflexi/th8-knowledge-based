---
title: 15 ชั้นของ AI ในองค์กร — ขาดชั้นไหน อะไรพัง และต้นทุนเท่าไร
date: 2026-11-24
source: Alex Barakov, "Fifteen layers of your own AI: what each one does and what it costs", Stop Token, 14 พ.ย. 2026 — https://stop-token.com/blog/own-ai-layers/ + ภาพ "Fifteen layers and what breaks without each"
type: framework
tags: [#ai-adoption, #AI-platform, #AI-cost, #agentic-AI, #evals]
---

# 15 ชั้นของ AI ในองค์กร — ขาดชั้นไหน อะไรพัง และต้นทุนเท่าไร

**Infographic:** [fifteen-ai-layers-infographic.html](../assets/fifteen-ai-layers-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [fifteen-ai-layers-replica.html](../assets/fifteen-ai-layers-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** assistant ขององค์กรต้องมีอีก 14 ชั้นนอกจากตัวโมเดล ถ้าขาดชั้นไหนก็พังได้ชัดเจน เช่น แต่งนโยบายขึ้นเอง เปิดเผยข้อมูลเงินเดือน หรือให้ตัวเลขสองค่า และงบสร้างเกือบครึ่งไปอยู่ที่ชั้น context ไม่ใช่ที่โมเดล

**ภาพเปรียบ:** โมเดลคือเชฟฝีมือดี ส่วนอีก 14 ชั้นคือร้านทั้งร้าน ได้แก่ สูตรมาตรฐาน วัตถุดิบที่ตรวจแล้ว ใบสั่งอาหาร ประตูหลังร้าน กล้องวงจรปิด และการชิมก่อนเสิร์ฟ เชฟเก่งแค่ไหน ถ้าวัตถุดิบเสียหรือใครก็เดินเข้าครัวได้ ร้านก็พังอยู่ดี

**จำ 3 ข้อ**
1. **ทุกชั้นมี "เสร็จเมื่อ" ที่วัดได้:** เช่น knowledge base ต้องมีแหล่งที่ถูกใน top 5 สำหรับ 90% ของคำถามทดสอบ และ semantic layer ต้องให้ metric ตรงกับ BI
2. **เงินไปที่ context:** งบสร้างไปที่ context 46% และ agent 28% ส่วนโมเดลแค่ราว 1% แต่ค่าโมเดลจะมาทีหลังในรูปค่า token
3. **ขนาดเป็นตัวเลือก stack:** ที่ 2,000 คำขอต่อวัน hybrid, open source และ SaaS ใช้เงินใกล้กัน แต่ที่ 50,000 คำขอต่อวัน open source ถูกกว่า SaaS ราว 3 เท่า

**คำช่วยจำ:** "เสร็จต้องวัดได้ · เงินอยู่ที่ context · ขนาดเลือก stack"

**ภาพรวมเป็นขั้นตอน:** Model → Context (system prompt, knowledge base, semantic layer, data quality) → Agent (harness, memory, MCP hub, channel) → Access (identity, filter) → Run & Cost (gateway) → Control (traces, evals, feedback)

**Think on Your Feet (60–90 วินาที)**
> เวลาพูดว่า "ทำ AI assistant ให้บริษัท" คนมักนึกถึงแค่การเลือกโมเดล แต่บทความนี้แตกออกเป็น 15 ชั้น และบอกว่าขาดชั้นไหนแล้วอะไรพัง ผมขอสรุปเป็นสามกลุ่ม **กลุ่มแรกคือ context:** ถ้าไม่มี knowledge base ระบบจะแต่งนโยบายขึ้นเอง ถ้าไม่มี semantic layer ระบบจะเดา SQL จนได้ตัวเลขสองค่า และถ้าไม่มี data quality ต่อให้ SQL ถูกก็รันบนข้อมูลเสีย กลุ่มนี้ใช้งบสร้างเกือบครึ่ง **กลุ่มที่สองคือการคุมสิทธิ์และต้นทุน:** ถ้าไม่มี identity ระบบจะบอกทุกอย่างกับทุกคน และถ้าไม่มี gateway ค่าใช้จ่ายจะโตตาม traffic **กลุ่มที่สามคือการวัด:** ถ้าไม่มี traces กับ evals ระบบจะพังเงียบหลังทุกการแก้ไข สิ่งที่ผมชอบที่สุดคือทุกชั้นมีเกณฑ์ "เสร็จเมื่อ" ที่วัดได้ ถ้าจะเอาไปใช้ ให้เริ่มจากถามว่าระบบเราผ่านเกณฑ์ "เสร็จเมื่อ" ไปแล้วกี่ข้อจากทั้ง 15

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เอาตาราง "เสร็จเมื่อ" 15 ข้อไปเทียบกับ AI ที่ใช้อยู่ แล้วติ๊กว่าข้อไหนผ่าน ข้อไหนไม่ผ่าน และข้อไหนยังไม่รู้ ข้อที่ยังไม่รู้คือสิ่งที่ต้องเริ่มวัด

**⚠️ ข้อควรระวัง**
- บทความแนะนำ LiteLLM เป็นตัวเลือกแรกของ gateway แต่ LiteLLM ถูกเจาะ supply chain บน PyPI ถึง 2 ครั้งในปี 2026 (มี.ค. และ ต.ค.) ถ้าจะใช้ต้อง pin เวอร์ชันและตรวจ advisory
- ตัวเลขทั้งหมดผู้เขียนบอกว่าเป็นแค่ "order of magnitude" และคิดค่าวิศวกรที่ $600 ต่อวัน ใช้เทียบสัดส่วนได้ แต่ไม่ควรใช้เป็นงบขององค์กรไทยโดยตรง

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
AI ขององค์กรเองต้องมีอะไรบ้างนอกจากโมเดล แต่ละชั้นกันความเสียหายแบบไหน ทำแค่ไหนจึงนับว่าเสร็จ และต้นทุนเท่าไรเมื่อเลือก open source, hybrid หรือ SaaS

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| ถ้าไม่มีชั้นเหล่านี้ assistant จะแต่งนโยบาย ทำข้อมูลเงินเดือนรั่ว และให้ตัวเลขผิด | ความเสี่ยงของ AI ในองค์กรอยู่ที่ชั้นรอบโมเดล ไม่ได้อยู่ที่ตัวโมเดล |
| งบสร้าง: context 46%, agent 28%, access 11%, control 10%, run & cost 3%, model 1% | ทีมที่เอางบไปเลือกโมเดลกำลังลงเงินผิดที่ (ความเห็น) |
| ตัวเลขต้องมาจาก semantic layer ไม่ใช่จากการค้นข้อความหรือ SQL ที่ agent เขียนเอง | ตรงกับ B2 ในโน้ต data governance |
| ใส่ evals และ traces ก่อนแก้ prompt ครั้งแรก | ตรงกับโน้ตลำดับการสร้าง (pilot ทำ evals และ traces เต็ม) |
| ที่ปริมาณต่ำ ทั้ง 3 stack ใช้เงินต่างกันไม่เกินราว 15% แต่ปริมาณเป็นตัวกำหนดเมื่อบริษัทโต | ให้ตัดสินจากต้นทุนต่อคำขอที่แก้ปัญหาได้ ไม่ใช่จากราคา token |

### หลักการ
1. **ทุกชั้นต้องตอบ 3 คำถาม:** ทำอะไร ถ้าไม่มีแล้วอะไรพัง และเสร็จเมื่อไร เพราะถ้าไม่มีเกณฑ์ "เสร็จเมื่อ" จะไม่รู้ว่าลงทุนพอแล้วหรือยัง
2. **อาการพังบอกว่าขาดชั้นไหน:** ตัวเลขสองค่า → semantic layer · แต่งราคา → knowledge base · ถามซ้ำ → memory · วนไม่จบ → harness
3. **วัดก่อนแก้:** ต้องมี traces และ evals ก่อนแก้ prompt ครั้งแรก ไม่อย่างนั้นทุกการแก้จะเสี่ยงพังเงียบ
4. **ทุกอย่างต้องมีเจ้าของ:** tool, skill และ alert ของ data quality ต้องมีเจ้าของ เพราะเกณฑ์ "เสร็จเมื่อ" หลายข้อพูดถึงเจ้าของ ไม่ได้พูดถึงเทคโนโลยี
5. **เทียบต้นทุนต่อคำขอที่แก้ปัญหาได้:** อย่าเทียบด้วยราคา token อย่างเดียว
6. **ขนาดเลือก stack:** ปริมาณน้อยใช้ hybrid หรือ SaaS ได้ ส่วนปริมาณมาก open source คุ้มกว่า

### 15 ชั้น: ทำอะไร · ถ้าไม่มี จะพัง · เสร็จเมื่อ
(ดึงจากข้อมูลของ pyramid ในหน้าเว็บ แปลเป็นไทยแบบเรียบเรียง เรียงจากล่างขึ้นบน)

| # | ชั้น | กลุ่ม | ทำอะไร | ถ้าไม่มี จะพัง | เสร็จเมื่อ |
|---|---|---|---|---|---|
| 01 | Model | Model | เขียนคำตอบ | ความเสี่ยง: API ภายนอกเห็นข้อมูลของคุณ | ผ่านเกณฑ์ eval ภายในงบ latency |
| 02 | System prompt | Context | กำหนดบทบาทและขอบเขต | ตอบนอกเรื่องของตัวเอง | อยู่ใน git และทุกการแก้รัน evals |
| 03 | Knowledge base | Context | เอกสาร data catalogue และความเชื่อมโยง ค้นเฉพาะสิ่งที่ผู้ใช้มีสิทธิ์เห็น | แต่งนโยบายและราคาขึ้นเอง | แหล่งที่ถูกอยู่ใน top 5 สำหรับ 90% ของคำถามทดสอบ |
| 04 | Semantic layer | Context | ส่งนิยาม metric ที่ตกลงกันแล้ว | SQL เดา ได้ตัวเลขสองค่า | metric หลักตรงกับ dashboard ใน BI |
| 05 | Data quality | Context | ตรวจว่าตารางสดและถูกต้อง | SQL ถูก แต่รันบนข้อมูลเสีย | มีการตรวจทุกแหล่ง และทุก alert มีเจ้าของ |
| 06 | Harness | Agent | คุม agent loop: วางแผน เรียกเครื่องมือ และลิมิต | วนไม่จบและเผา token | งานจบครบวงจร มี retry และลิมิต |
| 07 | Memory | Agent | จำบทสนทนาและลูกค้าข้าม session | ถามคำถามเดิมทุกครั้ง | เก็บบริบทผู้ใช้ และลบได้เมื่อขอ |
| 08 | MCP & skills hub | Agent | แคตตาล็อกเดียวของเครื่องมือ skill และ sandbox โค้ด พร้อมสิทธิ์และเวอร์ชัน | แต่ละทีมเขียนเครื่องมือเอง และ agent ได้แค่ให้คำแนะนำ | ทุกเครื่องมือและ skill มีเจ้าของ มีเทสต์ และมีขอบเขตสิทธิ์ |
| 09 | Channel + handoff | Agent | แชตสำหรับพนักงานและลูกค้า เคสยากส่งต่อให้คน | ลูกค้าติดอยู่กับบอต | ใช้งานจริงในช่องทาง และส่งต่อให้คนพร้อมบริบท |
| 10 | Identity + access | Access | ทำงานในนามผู้ใช้หรือตัวตนของตัวเอง พร้อมสิทธิ์และ secrets | บอกทุกอย่างกับทุกคน | ตอบจากข้อมูลที่ผู้ใช้มีสิทธิ์เห็นเท่านั้น |
| 11 | Filter | Access | กัน prompt injection และตรวจคำตอบขาออก | ข้อความจากภายนอกกลายเป็นคำสั่ง | กันชุดทดสอบ injection ได้ |
| 12 | Gateway | Run & Cost | ทุกการเรียกโมเดลผ่านจุดเดียว ปิดข้อมูลส่วนบุคคล คุม key และงบ มีโมเดลสำรอง cache ตามสิทธิ์ routing ตามราคาและคุณภาพ และ log ทุกครั้ง | ค่าใช้จ่ายโตตาม traffic ผู้ให้บริการล่มครั้งเดียว assistant หยุด | ไม่มีข้อมูลส่วนบุคคลถึงโมเดล เห็นต้นทุนต่อคำขอ และตั้งแจ้งเตือนงบแล้ว |
| 13 | Traces | Control | บันทึกทุกขั้นของ agent โดยไม่มีข้อมูลส่วนบุคคล | ผิดพลาดแต่หาสาเหตุไม่ได้ | ทุกคำตอบย้อนถึง prompt แหล่ง และเครื่องมือได้ |
| 14 | Evals | Control | ทดสอบทุกการเปลี่ยนแปลงกับคำถามอ้างอิง | พังเงียบหลังแก้ | gold set รันทุก release และกันไม่ให้คะแนนตก |
| 15 | Feedback | Control | เอาคำตอบแย่จากผู้ใช้จริงมาทำเป็นเทสต์และแก้ | eval เก่าภายในเดือนเดียว | คะแนนจากผู้ใช้เข้า eval set ทุกสัปดาห์ |

### ต้นทุนรายชั้น (ประมาณการของผู้เขียน · ค่าวิศวกร $600/วัน)

| ชั้น | สร้าง | ดูแล/เดือน | infra/เดือน | Hybrid 5 ปี (startup / marketplace) | Open source | SaaS |
|---|---|---|---|---|---|---|
| Model | $0.6–1.2k | $0.3–0.6k | $1–3k | $425k / $3.7M | API or open weight: Qwen, Kimi | OpenAI, Anthropic API |
| System prompt | $1.2–2.4k | $0.6–1.2k | $0 | $56k / $100k | git, Langfuse Prompts | PromptLayer, LangSmith Hub |
| Knowledge base | $9–16k | $1.8–3k | $150–300 | $184k / $574k | OpenSearch, pgvector, DataHub, Neo4j | Pinecone, Atlan, Azure AI Search |
| Semantic layer | $12–24k | $1.8–3k | $100–500 | $200k / $681k | Cube, dbt MetricFlow | Cube Cloud, dbt Cloud |
| Data quality | $3–6k | $0.6–1.2k | $50–100 | $62k / $107k | Soda, dbt tests, GX | Monte Carlo |
| Harness | $3–6k | $0.6–1.2k | $0–50 | $59k / $106k | LangGraph, Pydantic AI | LangGraph Platform |
| Memory | $3–6k | $0.6–1.2k | $50–100 | $67k / $202k | Mem0, Zep, Postgres | Zep Cloud, Mem0 Platform |
| MCP & skills hub | $3–6k | $0.6–1.2k | $50–100 | $62k / $107k | MCP SDK, MetaMCP, Agent Skills, E2B | Composio, Smithery, E2B Cloud |
| Channel + handoff | $6–12k | $0.6–1.2k | $50–200 | $144k / $1.2M | Open WebUI, LibreChat, your helpdesk | Intercom Fin, Zendesk AI, Copilot Studio |
| Identity + access | $5–8k | $0.3–0.6k | $0–50 | $35k / $61k | OpenFGA, OPA, OpenBao | Auth0, Okta, Entra Agent ID |
| Filter | $1.8–3k | $0.3–0.6k | $100–200 | $88k / $801k | LLM Guard, NeMo Guardrails | Lakera Guard |
| Gateway | $1.8–3k | $0.3–0.6k | $50–100 | $51k / $412k | LiteLLM, Presidio, RouteLLM | Portkey, OpenRouter, Cloudflare AI Gateway |
| Traces | $1.2–2.4k | $0.3–0.6k | $150–300 | $88k / $801k | Langfuse, Phoenix | LangSmith, Datadog LLM |
| Evals | $2.4–4.8k | $1.2–2.4k | $100–300 | $136k / $913k | promptfoo, DeepEval | Braintrust |
| Feedback | $1.8–3k | $0.6–1.2k | $0–50 | $30k / $52k | Langfuse scores, Argilla | LangSmith, Braintrust |

**ยอดรวมทุกชั้น**
- สร้าง $55–104k
- ดูแล $10–20k ต่อเดือน
- infra $1.9–5.4k ต่อเดือน

### ต้นทุน 5 ปีตามขนาดบริษัท (จากบทความ)
| บริษัท | คำขอ/วัน | Open source | Hybrid | SaaS | เหมาะสุด |
|---|---|---|---|---|---|
| Startup 150 คน | 2,000 | $1.97M | $1.69M | $1.83M | hybrid |
| Mid-size 1,000 คน | 10,000 | $2.4M | $3.0M | $4.1M | open source |
| Marketplace 3,000 คน | 50,000 | $4.7M | $9.8M | $16.2M | open source |

- **Hybrid ตามนิยามของผู้เขียน:**
  - งานง่ายใช้โมเดล open weight ของตัวเอง
  - งานยากส่งไป API ภายนอก
  - ส่วน chat, filter และ observability ซื้อเป็น SaaS
- **จุดคุ้มทุนของโมเดลตัวเอง:**
  - โมเดลขนาดกลางคุ้มเมื่อราว 7,000 คำขอต่อวัน
  - โมเดลระดับ frontier คุ้มเมื่อราว 11,000 คำขอต่อวัน
  - ต่ำกว่า 5,000 คำขอต่อวัน ใช้ API ถูกกว่า
- **ความเสี่ยงราคา token:** ถ้าราคา token เพิ่มเป็น 2 เท่า ต้นทุน 5 ปีเพิ่ม $316k สำหรับ SaaS และ $160k สำหรับ hybrid

### ห้าเลนส์
- **Business**
  - งบสร้างครึ่งหนึ่งควรไปที่ context
  - ต้นทุน 5 ปีของโมเดลใน hybrid marketplace อยู่ที่ $3.7M ซึ่งเป็นก้อนใหญ่สุด
  - ถ้าทำได้: business case ที่แยกค่าสร้าง ค่าดูแล infra และ token
- **Process**
  - เกณฑ์ "เสร็จเมื่อ" ใช้เป็น definition of done ของแต่ละ sprint ได้
  - ถ้าทำได้: ทีมรู้ว่าชั้นไหนเสร็จจริง
- **People**
  - หลายเกณฑ์ต้องการเจ้าของ: tool, skill, alert และ gold set
  - ผู้เขียนนับเวลาของผู้เชี่ยวชาญ domain 3–5 วันสำหรับเขียนคำตอบอ้างอิง
  - ถ้าทำได้: ไม่มีชั้นไหนเป็นของทุกคนแต่ไม่มีใครดูแล
- **Technology**
  - แต่ละชั้นมีตัวเลือกทั้ง OSS และ SaaS
  - ผู้เขียนระบุตัวเลือกแรกไว้ ได้แก่ LangGraph, Langfuse, LiteLLM, Cube และ OpenBao
  - ถ้าทำได้: เปลี่ยนเครื่องมือในชั้นเดียวโดยไม่กระทบชั้นอื่น
- **Life**
  - เหมือนซื้อรถ ราคารถเป็นแค่ส่วนน้อย ค่าน้ำมัน ประกัน และซ่อมบำรุง 5 ปีมากกว่าหลายเท่า

### ศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายทางธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Definition of done (ต่อชั้น AI) | เกณฑ์ที่วัดได้ว่าชั้นนั้นเสร็จ | ใบตรวจรับงานบ้านก่อนจ่ายเงินงวดสุดท้าย | รู้ว่าลงทุนพอหรือยัง | KB: แหล่งถูกอยู่ใน top 5 สำหรับ 90% ของคำถามทดสอบ | เกณฑ์ที่วัดไม่ได้ เช่น "ใช้งานได้ดี" |
| Cost per resolved request | ต้นทุนต่อคำขอที่แก้ปัญหาได้จริง | ค่าช่างต่อปัญหาที่ซ่อมหาย ไม่ใช่ค่าช่างต่อครั้งที่มาบ้าน | เทียบ stack อย่างเป็นธรรม | ต้นทุน SaaS ÷ จำนวนเคสที่ปิดได้โดยไม่ต้องส่งต่อคน | นับคำขอทั้งหมดรวมที่ตอบผิด |
| Permission-aware cache | cache คำตอบที่คำนึงถึงสิทธิ์ของผู้ถาม | ล็อกเกอร์ที่ใส่ของซ้ำได้ แต่เปิดได้เฉพาะเจ้าของ | ประหยัดค่า token โดยไม่ทำข้อมูลรั่วข้ามคน | คำถามเรื่องเงินเดือนของ HR ไม่ cache ให้คนอื่น | cache ตามข้อความคำถามอย่างเดียว |

ศัพท์ที่มีในคลังแล้ว
- [[glossary#Semantic layer]] · [[glossary#AI gateway]]
- [[glossary#Harness (agent harness / model setup)]] · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Evals]]
- [[glossary#Golden evaluation dataset]] · [[glossary#Execution trace]] · [[glossary#Handoff]] · [[glossary#Permission-aware retrieval]]
- [[glossary#Knowledge routing]] · [[glossary#Lite layer]] · [[glossary#Eval loop]]

### ตรวจข้อเท็จจริง (สรุป)
- ✅ ผลรวมรายชั้นตรงกับยอดรวมที่ผู้เขียนบอก
  - สร้าง 54.8–103.8k ≈ $55–104k
  - ดูแล 10.5–19.8k ≈ $10–20k
  - hybrid 5 ปีของ startup รวม $1.687M ≈ $1.69M
  - hybrid 5 ปีของ marketplace รวม $9.82M ≈ $9.8M
- ✅ สัดส่วนงบตาม block ตรง (คิดจากปลายล่าง context ได้ 46%)
- ⚠️ ค่า hybrid 5 ปีของบางชั้นซ้ำกันพอดี (Filter = Traces = $88k/$801k และ MCP hub = Data quality = $62k/$107k) อาจเป็นการคัดลอกค่าผิดในข้อมูลต้นฉบับ
- ⚠️ "marketplace" ในบทความนี้หมายถึงบริษัท 3,000 คน แต่ในภาพ "In what order do you build AI?" หมายถึงบริษัท 500 คน ตัวเลขสองชุดนี้จึงเทียบกันตรง ๆ ไม่ได้
- ❗ LiteLLM ซึ่งเป็นตัวเลือกแรกของ gateway ถูกเจาะบน PyPI เมื่อ 24 มี.ค. 2026 (v1.82.7–1.82.8) และอีกครั้งใน ต.ค. 2026 (v1.107.0)

### มุมวิพากษ์
- **ใช้ไม่ได้เมื่อ:** ใช้ AI แค่สำหรับเขียนอีเมลหรือสรุปเอกสารส่วนตัว ไม่ต้องมีครบ 15 ชั้น ภาพนี้เหมาะกับ assistant ที่ตอบจากข้อมูลบริษัทและใช้ร่วมกันหลายคน
- **ข้อโต้แย้งที่แรงที่สุด:** แพลตฟอร์มอย่าง Microsoft Foundry, Bedrock AgentCore หรือ Copilot Studio รวมหลายชั้นไว้แล้ว การแยก 15 ชั้นจึงอาจทำให้ดูซับซ้อนเกินจริงสำหรับองค์กรที่อยู่ในระบบนิเวศเดียว คำตอบคือแม้ซื้อแบบรวม เกณฑ์ "เสร็จเมื่อ" ก็ยังใช้ตรวจได้
- **ความเห็นกับหลักฐาน:** ตัวเลขมาจากแบบจำลองของผู้เขียน ซึ่งบอกว่า "ใกล้เคียง" กับการคำนวณของบริษัทจริง แต่ไม่ได้เปิดข้อมูล
- **ผลประโยชน์ทับซ้อน:** Stop Token เป็น agency ที่รับสร้างระบบเหล่านี้

### AI ช่วยได้ไหม (ความเห็น)
ต้นฉบับเป็นเรื่อง AI โดยตรง ส่วนที่ AI ช่วยงานได้มีดังนี้
- ร่าง eval set จาก trace
- สรุปสาเหตุของคำตอบที่พัง
- ตรวจ prompt ใน git

ส่วนที่คนต้องตัดสิน
- เกณฑ์ "เสร็จเมื่อ"
- สิทธิ์
- การเลือก stack

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ใช้เกณฑ์ "เสร็จเมื่อ" 15 ข้อเป็น gate ก่อนขยายผู้ใช้ | หัวหน้าทีม AI | ถ้าไม่ทำ จะขยายบนชั้นที่ยังไม่เสร็จ | จำนวนข้อที่ผ่าน / 15 |
| เลือก OSS / hybrid / SaaS ตามปริมาณที่คาด | CIO + FinOps | ถ้าเลือกตามราคาปีแรก ปีที่ 3 อาจแพงกว่า 3 เท่า | ต้นทุนต่อคำขอที่แก้ได้ (ต้องวัด baseline ก่อน) |
| นโยบาย supply chain ของเครื่องมือ OSS (pin version, ตรวจ advisory) | Security | ถ้าไม่ทำ credential รั่วผ่าน gateway เช่นกรณี LiteLLM | % dependency ที่ pin และสแกน |
| ใช้ semantic layer เป็นแหล่งตัวเลขเดียวของ agent | Data owner | ถ้าไม่ทำ จะได้ตัวเลขสองค่าในที่ประชุม | % คำตอบเชิงตัวเลขที่มาจาก semantic layer |

### คำถามสำหรับประชุมพรุ่งนี้
1. AI ที่ใช้อยู่ผ่านเกณฑ์ "เสร็จเมื่อ" กี่ข้อจาก 15
2. ปีหน้าคาดว่าจะมีกี่คำขอต่อวัน และจุดนั้นควรใช้ stack แบบไหน
3. ใครเป็นเจ้าของ gold set และ eval ที่รันทุก release
4. gateway ของเราใช้ไลบรารีอะไร และ pin เวอร์ชันไว้หรือยัง

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
ธนาคารขนาดกลางทำ assistant ให้พนักงานสาขาตอบคำถามผลิตภัณฑ์
- ใช้ knowledge base จากคู่มือผลิตภัณฑ์ที่มีเจ้าของรายผลิตภัณฑ์
- identity ผูกกับ AD ของพนักงาน พนักงานสาขาจึงไม่เห็นเอกสารภายในของฝ่ายสินเชื่อ
- gateway ปิดเลขบัตรประชาชนก่อนส่งข้อความไปที่โมเดล
- filter มีชุดทดสอบ injection 100 ข้อ
- evals มี gold set 300 คำถามจากหัวหน้าสาขา
- ใช้แบบ hybrid ในปีแรก เพราะปริมาณยังต่ำกว่า 5,000 คำขอต่อวัน

### เชื่อมโยง
- [[2026-11-24-ai-build-order-pilot-production-scale]] — ภาพต่อของ 15 ชั้นนี้: แต่ละ stage ทำชั้นไหน
- [[2026-11-24-data-governance-14-topics-ai-era]] — semantic layer, data quality และ knowledge base ต้องมีเจ้าของ
- [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — แบ่งชั้นอีกแบบ (7 ชั้น)
- [[2026-11-20-enterprise-ai-gateway-architecture]] — gateway เต็มรูป
- [[2026-11-23-zero-trust-ai-agents-reference]] — identity, filter และ traces ในมุม zero trust
- [[2026-11-23-nine-ai-concepts-before-buying]] — harness, evals และ MCP

## ทบทวนความจำ
1. งบสร้างส่วนใหญ่ไปที่ชั้นไหน → context 46% และ agent 28% ส่วนโมเดลราว 1%
2. ถ้าไม่มี semantic layer จะเกิดอะไร → SQL เดา ได้ตัวเลขสองค่า
3. knowledge base "เสร็จเมื่อ" → แหล่งที่ถูกอยู่ใน top 5 สำหรับ 90% ของคำถามทดสอบ
4. ที่ 50,000 คำขอต่อวัน stack ไหนถูกสุด → open source ($4.7M ใน 5 ปี เทียบกับ SaaS $16.2M)
5. ข้อควรระวังเรื่อง gateway ตัวเลือกแรก → LiteLLM ถูกเจาะ PyPI ในเดือน มี.ค. และ ต.ค. 2026

---
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — ชั้นไหนพังแล้วเกิดอะไร
- [[2026-12-08-how-to-explain-it-five-domains]] — แยกชั้นแล้วถามว่าชั้นไหนพังเกิดอะไร คล้ายการเล่าทีละวง
- [[2026-12-16-seven-layers-of-agentic-ai]] — สิบห้าชั้นของ AI และจุดที่พัง

## ภาคผนวก

### ข้อความจากภาพ
**หัวเรื่อง:** Fifteen layers and what breaks without each

**pyramid:** มี 15 แถบ แถบล่างกว้างที่สุด แต่ละแถบมีชื่อชั้นและคำอธิบายสั้น (บน → ล่าง)
- Feedback · bad answers into tests
- Evals · tests every change
- Traces · logs every step
- Gateway · one door to the models
- Filter · blocks injections
- Identity + access · permissions and secrets
- Channel + handoff · chat, then a person
- MCP & skills hub · tools, skills, sandboxes
- Memory · remembers the customer
- Harness · runs the agent loop
- **Data quality · checks the data** (ถูกเลือกอยู่ เป็นสีม่วงเข้ม)
- Semantic layer · metric definitions
- Knowledge base · documents, catalogue, links
- System prompt · role and limits
- Model · writes the answer

**ป้ายกลุ่มด้านซ้าย:** มีเส้นสีแนวตั้ง
- Control (ฟ้า) = 3 ชั้นบน
- Run & Cost (ส้ม) = Gateway
- Access (แดง) = Filter, Identity
- Agent (เขียวน้ำทะเล) = 4 ชั้น
- Context (ม่วง) = 4 ชั้น
- Model (เทา)

**การ์ดด้านขวา (ชั้น Data quality)**
- CONTEXT · Data quality
- WHAT IT DOES: checks tables are fresh and correct
- WITHOUT IT: correct SQL on broken data
- DONE WHEN: checks on every source, each alert has an owner
- build $3–6k · upkeep a month $0.6–1.2k · infrastructure a month $50–100
- Hybrid over 5 years: startup $62k · marketplace $107k
- Open source: Soda, dbt tests, GX · SaaS: Monte Carlo

### โครงสร้างภาพ
- **รูปแบบ:** pyramid แนวนอนแบบ interactive ชี้ที่ชั้นไหน การ์ดขวาจะเปลี่ยนเป็นข้อมูลของชั้นนั้น ความกว้างของแถบเป็นแค่รูปทรง ไม่ได้แทนตัวเลข
- **สีและกลุ่ม:** สีแทนกลุ่ม 6 กลุ่ม
- **ทางอ่าน:** ชั้นบนอ่านจากซ้ายเป็นกลุ่มลงมา แล้วเลือกชั้นเพื่ออ่านการ์ด
- **สิ่งที่ภาพให้:** ภาพรวมทั้ง 15 ชั้น ส่วนตัวเลขของทุกชั้นอยู่ในข้อมูลของหน้าเว็บ ซึ่งดึงมาใส่ในโน้ตนี้แล้ว

### ตรวจข้อเท็จจริง (24 พ.ย. 2026)
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| ผลรวมรายชั้น = ยอดรวมในบทความ | ✅ คำนวณจากข้อมูลในหน้าเว็บ | [บทความ](https://stop-token.com/blog/own-ai-layers/) |
| สัดส่วนงบ context 46% | ✅ ปลายล่าง 25.2 / 54.8 | คำนวณเอง |
| ค่า hybrid ของ Filter = Traces และ MCP = Data quality | ⚠️ ซ้ำกันพอดี อาจคัดลอกค่าผิด | ข้อมูลในหน้าเว็บ |
| LiteLLM PyPI ถูกเจาะ มี.ค. 2026 | ✅ advisory ของผู้พัฒนา | [LiteLLM security update](https://docs.litellm.ai/blog/security-update-march-2026) · [InfoQ](https://infoq.com/news/2026/03/litellm-supply-chain-attack/) |
| LiteLLM ถูกเจาะอีกครั้ง ต.ค. 2026 (v1.107.0) | ✅ สื่อด้านความปลอดภัย (ยังไม่ได้อ่านเนื้อหาเต็ม) | [Help Net Security](https://www.helpnetsecurity.com/2026/10/22/litellm-compromised-supply-chain-attack-pypi-docker/) · [Datadog Security Labs](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-docker.md) |
| Promptfoo เป็นของ OpenAI | ✅ ประกาศ 9 มี.ค. 2026 แต่ยังไม่พบข่าวว่าปิดดีลแล้ว | [OpenAI](https://openai.com/index/openai-to-acquire-promptfoo/) |
| Langfuse เป็นของ ClickHouse | ✅ ตรวจไว้แล้วในโน้ต 7 ชั้น (ม.ค. 2026) | [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] |
| การเข้าซื้ออื่นในหน้า stack (Portkey–Palo Alto, Guardrails AI–Harvey, OpenRouter–Stripe ฯลฯ) | ⚠️ ยังไม่ได้ตรวจ | [stack page](https://stop-token.com/m/stack/) |
