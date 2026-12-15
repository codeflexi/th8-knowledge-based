---
title: Replayability — log บอกว่าเกิดอะไร แต่ replay พิสูจน์ว่าทำไม
source: infographic "Replayability: The Missing Layer in Enterprise AI — Enterprise AI Trust Architecture Part 3" — Sudarshan Reddy Gurampatti (ตามที่ระบุในภาพ) + โพสต์ประกอบที่ผู้ใช้แปะมา
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#AI-governance, #AI-architecture, #audit, #LLMOps]
related: [[2026-11-17-eaga-constitutional-governance-architecture]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-17-ai-agent-end-to-end-loop]], [[2026-11-17-visualizing-rag-pipeline]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-19-government-intelligence-value-chain]], [[2026-11-19-ai-governance-map-6-layers]], [[2026-12-02-ai-governance-risk-assurance-compliance-audit]], [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]], [[2026-12-14-probabilistic-ai-deterministic-world]]
---

# Replayability — log บอกว่าเกิดอะไร แต่ replay พิสูจน์ว่าทำไม

**Infographic:** [ai-replayability-infographic.html](../assets/ai-replayability-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-replayability-replica.html](../assets/ai-replayability-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** การตัดสินใจของ AI ที่สำคัญต้องเก็บ "ชุดหลักฐานครบ" (คำขอ เอกสารที่ดึงมา prompt และโมเดลเวอร์ชัน เครื่องมือที่เรียก สิทธิ์ นโยบาย คำตอบ) พอให้คนอื่นสร้างเส้นทางการตัดสินใจขึ้นใหม่และตรวจได้ แม้ผ่านไปหกเดือน
**ภาพเปรียบ:** กล่องดำเครื่องบิน: ไม่ได้บันทึกแค่ว่า "เครื่องตก" แต่บันทึกทุกค่าบนแผงหน้าปัดและเสียงในห้องนักบิน ทีมสอบสวนจึงนำไปจำลองเที่ยวบินซ้ำในเครื่องฝึกได้ แล้วหาว่าแต่ละการตัดสินใจเกิดจากข้อมูลอะไร
**จำ 3 ข้อ**
1. **เก็บ snapshot ตอนตัดสินใจ ไม่ใช่แค่ log** — เอกสารที่ดึงมาจริง ณ ตอนนั้น เวอร์ชัน prompt/โมเดล/นโยบาย และสิทธิ์ของผู้ใช้
2. **Restore → Replay → Verify** — คืนสภาพเดิม รันซ้ำหรือสร้างเส้นทางใหม่ แล้วเทียบหลักฐาน นโยบาย และผลการตัดสินใจ
3. **ให้คนอื่นตรวจได้** — ผู้ตรวจอิสระควรได้ข้อสรุปเดียวกันจากหลักฐานชุดเดียวกัน
**คำช่วยจำ:** "เก็บครบ · ย้อนได้ · คนอื่นตรวจได้"
**ภาพรวมเป็นขั้นตอน:** Original runtime + snapshot → Enterprise replay package → Restore → Replay → Verify → Independent verification
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> สมมติผู้ตรวจสอบถามว่า "ทำไม AI ปฏิเสธเคลมนี้เมื่อหกเดือนก่อน"… ปัญหา องค์กรส่วนใหญ่เปิด log ได้ แต่สร้างการตัดสินใจนั้นขึ้นใหม่ไม่ได้… สาเหตุ เอกสารที่ AI อ่านถูกแก้ไปแล้ว prompt เปลี่ยนไปสามรอบ โมเดลเวอร์ชันเดิมถูกปลดแล้ว และสิทธิ์ของผู้ใช้ตอนนั้นไม่มีใครเก็บ… ทางแก้ ทำเหมือนกล่องดำเครื่องบิน เก็บทุกอย่างที่ใช้ตัดสินใจ ณ วินาทีนั้นเป็นชุดเดียว แล้วมีขั้นตอนคืนสภาพ รันซ้ำ และเทียบผล… ถ้าวันนี้มีคนถามถึงการตัดสินใจของ AI เมื่อเดือนที่แล้ว ทีมคุณตอบได้แค่ไหน
**ทำพรุ่งนี้ได้เลย:** เลือกการตัดสินใจของ AI หนึ่งรายการเมื่อเดือนก่อน แล้วลองตอบว่าตอนนั้นใช้ prompt เวอร์ชันไหน เอกสารฉบับไหน โมเดลอะไร ช่องที่ตอบไม่ได้คือสิ่งที่ต้องเริ่มเก็บ
**⚠️ ข้อควรระวัง:** รันซ้ำแล้วได้คำตอบเหมือนเดิมทุกตัวอักษรไม่ใช่เรื่องที่รับประกันได้ แม้ temperature 0 ก็ตาม · snapshot มีข้อมูลส่วนบุคคล ต้องกำหนดระยะเก็บให้สอดคล้อง PDPA

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** ต้องเก็บอะไรและมีกลไกอะไร เพื่อให้อธิบายการตัดสินใจของ AI ย้อนหลังได้จริง · **ทำไมตอนนี้:** AI เริ่มใช้กับเรื่องการเงิน ประกัน สุขภาพ compliance ซึ่งถูกตรวจย้อนหลังเสมอ และกฎหมายอย่าง EU AI Act เริ่มบังคับให้ระบบเสี่ยงสูงบันทึก log
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ส่วนใหญ่แสดง log ได้ แต่น้อยมากที่ reproduce การตัดสินใจได้ | log เก็บ "เหตุการณ์" แต่ไม่เก็บ "สภาพแวดล้อม" ตอนตัดสินใจ เช่น เอกสารฉบับที่ดึงมาและสิทธิ์ ณ วันนั้น |
| Runtime snapshot: request, retrieved documents, prompt/model version, context window, tool calls, identity, permissions, policy version, timestamp | ทุกอย่างที่ "เปลี่ยนได้ภายหลัง" ต้องถูกแช่แข็งไว้ ณ ตอนตัดสินใจ |
| Replay engine: restore → replay (execute same workflow, rebuild reasoning path, compare outputs) → verify | มีสองระดับ: สร้างเส้นทางจากสิ่งที่บันทึก (แม่นเสมอ) กับรันซ้ำจริง (ผลอาจต่างได้) ควรใช้อย่างแรกเป็นหลักฐาน อย่างหลังเป็นการตรวจ |
| Independent verification: reviewer คนอื่นได้ข้อสรุปเดียวกันไหม | ความน่าเชื่อถือมาจากการตรวจซ้ำได้โดยคนที่ไม่ได้สร้างระบบ |
| Logging tells what happened; replayability proves why | กฎหมายมักบังคับแค่ log ส่วน replay เป็นมาตรฐานที่สูงกว่า ใช้กับการตัดสินใจที่สำคัญ |

## หลักการสำคัญ
1. **แช่แข็งสิ่งที่เปลี่ยนได้** — เอกสาร prompt นโยบาย สิทธิ์ เปลี่ยนตลอด ต้องเก็บเวอร์ชันหรือสำเนาที่ใช้จริง
2. **เก็บผลจริงก่อน รันซ้ำทีหลัง** — คำตอบและผลเครื่องมือที่เกิดขึ้นจริงคือหลักฐานหลัก การรันซ้ำเป็นการตรวจความสม่ำเสมอ
3. **เลือกว่าอะไรต้อง replay ได้** — เก็บครบทุกคำขอแพงเกิน ใช้กับการตัดสินใจที่มีผลทางการเงิน กฎหมาย หรือต่อคน
4. **หลักฐานต้องแก้ไม่ได้** — ชุด replay ที่แก้ได้ เชื่อไม่ได้

## เฟรมเวิร์ก
| ส่วน | ทำอะไร | ประกอบด้วย |
|---|---|---|
| 1 Original AI runtime | ตัดสินใจและถ่าย snapshot | business request → context builder → LLM → tool calls → AI decision · snapshot 10 รายการ |
| Enterprise replay package | ห่อทุกอย่างเป็นชุดเดียว | request, context, prompt, model, retrieved data, tool calls, policies, permissions, response, decision |
| 2 Replay engine | ตอบว่า "reproduce ได้ไหมหลังหกเดือน" | Restore (prompt, context, model, policies, user permissions) → Replay (execute same workflow, rebuild reasoning path, compare outputs) → Verify (evidence, policy, decision match) |
| 3 Independent verification | ตอบว่า "คนอื่นได้ข้อสรุปเดียวกันไหม" | Evidence (sources, citations, tool outputs) · Traceability (prompt/model version, workflow trace) · Governance (policy validation, authorization, compliance review) → Replay successful |
| ฐาน | ระบบที่ต้องมี | audit trail, evidence store, version control, policy history, monitoring, verification, compliance, continuous improvement |
**ผลลัพธ์องค์กร:** AI response → business recommendation → workflow automation → official business record → enterprise action
**Without vs with replayability:** only logs, difficult investigation, unknown decision path, weak audit, limited trust → reproducible decisions, independent review, full evidence, faster audits, higher trust

## วิเคราะห์ 5 มุม
- **Business:** ตอบผู้ตรวจและลูกค้าที่ร้องเรียนได้เร็ว และป้องกันตัวเองได้เมื่อการตัดสินใจถูกโต้แย้ง
- **Technology:** ต้องมี version control ของ prompt และนโยบาย, เก็บเอกสารที่ดึงมาเป็นสำเนาหรืออ้างเวอร์ชัน, และ pin เวอร์ชันโมเดล
- **People:** ต้องมีคนตรวจที่ไม่ใช่ทีมที่สร้าง และกระบวนการรับคำขอตรวจย้อนหลัง
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** การสอบสวนเรื่องร้องเรียนลดจากหลายสัปดาห์ที่ต้องไล่ถามทีม เหลือการเปิดชุด replay หนึ่งชุด

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Replayability | ความสามารถในการสร้างการตัดสินใจของ AI ขึ้นใหม่จากหลักฐานที่เก็บไว้ และตรวจว่าทำไมได้ผลนั้น | กล่องดำเครื่องบินที่นำไปจำลองเที่ยวบินซ้ำได้ | อธิบายการตัดสินใจต่อผู้ตรวจ ศาล หรือลูกค้าได้ | อธิบายว่าทำไมเคลมถูกปฏิเสธเมื่อหกเดือนก่อน | คิดว่ารันซ้ำแล้วต้องได้ผลเหมือนเดิมทุกตัวอักษร |
| Runtime snapshot | ภาพนิ่งของทุกสิ่งที่ใช้ตัดสินใจ ณ วินาทีนั้น: คำขอ เอกสาร เวอร์ชัน สิทธิ์ นโยบาย เวลา | ถ่ายรูปโต๊ะทำงานพร้อมเอกสารทุกแผ่นตอนเซ็นอนุมัติ | ไม่ต้องเดาว่าตอนนั้นระบบเห็นอะไร | เก็บ policy v14 และเอกสาร 3 ฉบับที่ RAG ดึงมา | เก็บแค่ ID เอกสาร แต่เอกสารถูกแก้ทับไปแล้ว |
| Enterprise replay package | ชุดเดียวที่รวม snapshot คำตอบ และการตัดสินใจ เก็บแบบแก้ไม่ได้ | แฟ้มคดีที่มีหลักฐานครบในซองปิดผนึก | เปิดตรวจได้ทันทีโดยไม่ต้องไล่หาหลายระบบ | 1 การตัดสินใจ = 1 package ที่มี hash | ใหญ่และแพงถ้าเก็บทุกคำขอ |
| LLM nondeterminism | LLM ให้ผลต่างกันได้แม้ input เดิมและ temperature 0 เพราะผลคำนวณขึ้นกับขนาด batch บนเซิร์ฟเวอร์ | เครื่องชงกาแฟเดียวกัน สูตรเดิม แต่รสต่างเล็กน้อยตามจำนวนแก้วที่ชงพร้อมกัน | การรันซ้ำพิสูจน์ได้แค่ "คล้าย" ไม่ใช่ "เหมือน" | 1,000 ครั้งที่ temperature 0 ได้ 80 คำตอบต่างกัน | สัญญากับผู้ตรวจว่าจะ reproduce ได้ตรงทุกตัวอักษร |
| Model version pinning | ระบุเวอร์ชันโมเดลที่แน่นอนแทนชื่อกว้าง ๆ และวางแผนเมื่อเวอร์ชันนั้นถูกปลด | สั่งยาด้วยชื่อและล็อตการผลิต ไม่ใช่แค่ชื่อกลุ่มยา | รู้ว่าการตัดสินใจเกิดจากโมเดลตัวไหนจริง | ใช้ model ID ที่มีวันที่ ไม่ใช่ alias "latest" | ผู้ให้บริการปลดเวอร์ชัน แล้วรันซ้ำไม่ได้อีก |
**คำที่มีอยู่แล้ว:** [[glossary#Event replay]] — แนวคิดเดียวกันจากฝั่ง EDA แต่ replay ของ AI ต้องเก็บ context และเวอร์ชันด้วย · [[glossary#Immutable evidence store]] · [[glossary#Deterministic execution]] — ส่วนที่ deterministic (กฎ, เครื่องมือ) replay ได้ตรงกว่าส่วนที่เป็น LLM · [[glossary#Data catalog / Lineage]]

## มุมวิพากษ์
- ภาพไม่พูดถึงว่า LLM ไม่ deterministic: งานของ Thinking Machines (ก.ย. 2025) พบว่าโมเดลเดียวกันที่ temperature 0 รัน 1,000 ครั้งได้ 80 คำตอบต่างกัน "compare outputs" จึงต้องเทียบความหมายหรือการตัดสินใจ ไม่ใช่ข้อความ
- โมเดลที่ใช้ผ่าน API ถูกปลดเวอร์ชันเป็นระยะ หกเดือนต่อมาอาจรันซ้ำด้วยโมเดลเดิมไม่ได้แล้ว ภาพไม่บอกทางออก (เก็บผลจริงเป็นหลักฐานหลัก หรือ self-host โมเดลสำหรับงานที่ต้อง replay)
- snapshot มีข้อมูลส่วนบุคคลและเอกสารลับครบชุด ขัดกับหลักเก็บเท่าที่จำเป็นและสิทธิ์ลบข้อมูลตาม PDPA ต้องกำหนดระยะเก็บและการเข้าถึง
- ต้นทุน storage และการดูแลสูง ภาพไม่แยกว่าการตัดสินใจแบบไหนต้อง replay ได้
- EU AI Act มาตรา 12 บังคับ log อัตโนมัติสำหรับระบบเสี่ยงสูง ไม่ได้บังคับ replay การอ้างว่าเป็นข้อบังคับทางกฎหมายจึงเกินจริง (ความเห็น)

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| กำหนดว่าการตัดสินใจประเภทไหนต้อง replay ได้ | Risk + เจ้าของกระบวนการ | เก็บทุกอย่างจนแพง · ไม่ทำ = ตอบผู้ตรวจไม่ได้ | จำนวนประเภทการตัดสินใจที่จัดระดับแล้ว |
| เก็บ prompt, นโยบาย, เอกสาร RAG เป็นเวอร์ชันที่อ้างได้ | AI platform lead | เก็บแค่ ID แต่ต้นฉบับถูกแก้ | % การตัดสินใจที่มี snapshot ครบ 10 รายการ |
| เลือกวิธีรับมือเมื่อโมเดลถูกปลด | Architecture board | รันซ้ำไม่ได้ในวันที่ต้องใช้ | % การตัดสินใจที่ใช้ model ID แบบระบุวันที่ |
| กำหนดระยะเก็บและสิทธิ์เข้าถึง replay package | DPO + Security | เก็บนานเกินขัด PDPA หรือสั้นเกินกว่าระยะตรวจสอบ | ระยะเก็บตามประเภท, จำนวนคนที่เปิดได้ |
| ซ้อมตรวจย้อนหลังทุกไตรมาส | Internal audit | มีระบบแต่ไม่เคยใช้จริง | เวลาตอบคำถาม "ทำไม" หนึ่งรายการ (ต้องวัด baseline ก่อน) |
**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทประกันใช้ AI คัดเคลมค่ารักษาเบื้องต้น ลูกค้าร้องเรียนต่อ คปภ. ว่าเคลมเดือนพฤษภาคมถูกปฏิเสธไม่เป็นธรรม ทีมเปิด replay package ของเคลมนั้น เห็นว่า AI ใช้เงื่อนไขกรมธรรม์ฉบับปี 2025 ข้อ 7.2 นโยบายคัดกรอง v14 และผลตรวจของโรงพยาบาลที่ดึงมา เจ้าหน้าที่อีกคนตรวจด้วยหลักฐานชุดเดียวกันแล้วได้ข้อสรุปเดียวกัน ทีมจึงส่งคำชี้แจงได้ในสองวัน แทนที่จะไล่ถามทีมพัฒนาหลายสัปดาห์

## เล่าต่อ
- **ถาม (เข้าใจ):** replay ต่างจาก log ยังไง → **ตอบ:** log บอกว่ามีคำขอและคำตอบ replay เก็บทุกอย่างที่ใช้ตัดสินใจ ณ ตอนนั้นด้วย เช่น เอกสารฉบับไหน นโยบายเวอร์ชันไหน สิทธิ์ของใคร จึงอธิบายเหตุผลได้
- **ถาม (ท้าทาย):** LLM ตอบไม่เหมือนเดิมอยู่แล้ว replay จะมีประโยชน์อะไร → **ตอบ:** หลักฐานหลักคือสิ่งที่เกิดจริงซึ่งเก็บไว้ การรันซ้ำเป็นแค่การตรวจว่ายังได้การตัดสินใจเดิมไหม ถ้าได้ข้อสรุปต่างก็เป็นสัญญาณว่าระบบไม่เสถียร ซึ่งก็ควรรู้
- **ถาม (เริ่มยังไง):** เริ่มเล็ก ๆ ได้ไหม → **ตอบ:** เริ่มจากประเภทการตัดสินใจเดียวที่ถูกตรวจบ่อย เก็บ prompt และนโยบายใน Git อ้างเวอร์ชันโมเดลแบบระบุวันที่ และเก็บสำเนาเอกสารที่ RAG ดึงมา

## ทบทวนความจำ
1. ภาพแบ่ง replayability เป็นกี่ส่วนหลัก → 3: original AI runtime (พร้อม snapshot), replay engine, independent verification
2. Replay engine มีสามขั้นอะไร → Restore → Replay → Verify
3. Runtime snapshot เก็บอะไรบ้าง (5 อย่าง) → request, retrieved documents, prompt/model version, permissions, policy version (และ tool calls, identity, timestamp, context window)
4. ทำไมรันซ้ำแล้วอาจได้คำตอบต่างแม้ temperature 0 → ผลคำนวณของ LLM ขึ้นกับขนาด batch บนเซิร์ฟเวอร์ (ไม่ batch-invariant)
5. EU AI Act มาตรา 12 บังคับอะไร → ระบบเสี่ยงสูงต้องบันทึก log เหตุการณ์อัตโนมัติตลอดอายุระบบ (ไม่ได้บังคับ replay)

## เชื่อมโยง
- [[2026-11-17-eaga-constitutional-governance-architecture]] — evidence runtime และ immutable evidence store ของ EAGA คือที่เก็บ replay package
- [[2026-11-17-enterprise-ai-orchestration-engine]] — ผู้สร้างภาพคนเดียวกัน ชั้น observability ในภาพนั้นวัดภาพรวม ส่วน replay ตรวจรายการตัดสินใจ
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — "คนตรวจไม่สร้าง" ตรงกับ independent verification
- [[2026-11-16-ai-agent-reference-architecture]] — การลงมือแบบย้อนได้และยืนยันผล ต้องอาศัยหลักฐานแบบเดียวกัน
- [[2026-11-17-event-driven-architecture-tech-lead]] — event replay ใน EDA ใช้ประมวลผลซ้ำ ส่วน replay ของ AI ใช้อธิบายและตรวจ
- [[2026-11-17-enterprise-ai-data-leak-points]] — replay ต้องการ log ครบ แต่ข้อ 6 ต้องการ log สั้นและปิดบัง ต้องออกแบบคู่กัน
- [[2026-11-17-ai-agent-end-to-end-loop]] — trace ในขั้น 6 คือวัตถุดิบของ replay package
- [[2026-11-17-visualizing-rag-pipeline]] — การเก็บ chunk ที่ใช้ตอบคือส่วนหนึ่งของ runtime snapshot
- [[2026-11-18-six-layers-ai-governance]] — ชั้น 6 Audit Trails ต้องย้อนเล่นซ้ำได้
- [[2026-11-18-ai-agent-operating-foundation]] — decision traceability ที่ลึกถึงขั้นเล่นซ้ำได้
- [[2026-11-19-government-intelligence-value-chain]] — ตรวจย้อนการตัดสินใจของ AI
- [[2026-11-19-ai-governance-map-6-layers]] — log ที่เล่นซ้ำการตัดสินใจได้
- [[2026-12-02-ai-governance-risk-assurance-compliance-audit]] — การเล่นซ้ำผลของ AI เป็นหลักฐานแบบหนึ่งของ assurance
- [[2026-12-02-ai-governance-policy-to-implementation-decision-architecture]] — เล่าย้อนการตัดสินใจของ AI ได้
- [[2026-12-14-probabilistic-ai-deterministic-world]] — replay เพื่อตรวจย้อน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวตั้ง ท้ายภาพ "AI Architecture Insights | Created by Sudarshan Reddy Gurampatti"
**หัวเรื่อง:** Replayability: The Missing Layer in Enterprise AI · Enterprise AI Trust Architecture — Part 3 · AI ที่ใช้จริงไม่ได้มีแค่การบันทึกการตัดสินใจ แต่ต้องสร้างมันขึ้นใหม่ได้ (เรียบเรียง)
**ซ้าย — Without replayability (แดง):** Only logs · Difficult investigation · Unknown decision path · Weak audit · Limited trust
**1 Original AI runtime (น้ำเงิน):** Business request → Context builder → LLM → Tool calls → AI decision · Runtime snapshot: user request, retrieved documents, prompt version, model version, context window, tool calls, user identity, permissions, policy version, timestamp · เก็บทุกอย่างที่จำเป็นเพื่อ reproduce การตัดสินใจ (เรียบเรียง)
**2 Replay engine (ม่วง):** "Can we reproduce this decision six months later?" · Restore — prompt, context, model, policies, user permissions · Replay — execute same workflow, rebuild reasoning path, compare outputs · Verify — evidence match, policy match, decision match
**3 Independent verification (เขียว):** "Would another reviewer reach the same conclusion?" · Evidence — retrieved sources, citations, tool outputs · Traceability — prompt version, model version, workflow trace · Governance — policy validation, authorization, compliance review · Replay successful
**ขวา — With replayability (เขียว):** Reproducible decisions · Independent review · Full evidence · Faster audits · Higher trust
**Enterprise replay package:** Request · Context · Prompt · Model · Retrieved data · Tool calls · Policies · Permissions · Response · Decision → Replay engine
**Trust • governance • replay:** Audit trail · Evidence store · Version control · Policy history · Monitoring · Verification · Compliance · Continuous improvement
**Enterprise outcome:** AI response → Business recommendation → Workflow automation → Official business record → Enterprise action
**กล่องท้าย:** Logging tells you what happened. Replayability allows you to prove why it happened. Enterprise AI needs both. · คำพูดในกรอบ: ถ้าการตัดสินใจสำคัญของ AI reproduce ไม่ได้ ก็เชื่อได้ไม่เต็มที่ (เรียบเรียง)
**โครงสร้างภาพ:** สามคอลัมน์กลาง (น้ำเงิน → ม่วง → เขียว) ซ้ายขวาขนาบด้วยก่อน/หลัง · ใต้คอลัมน์มี replay package, replay engine, แถบระบบฐาน และผลลัพธ์องค์กรเรียงลง · อ่านซ้ายไปขวาแล้วบนลงล่าง ข้อความหลักอยู่กล่องท้าย
**สิ่งที่ภาพเพิ่มจากข้อความ:** แยกสองคำถามชัด: "reproduce ได้ไหม" (replay engine) กับ "คนอื่นได้ข้อสรุปเดียวกันไหม" (independent verification)

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Replay engine "execute same workflow, compare outputs" เพื่อ reproduce การตัดสินใจ | ⚠️ ทำได้บางส่วน — LLM ไม่ deterministic ในทางปฏิบัติแม้ temperature 0: ทดลอง Qwen3-235B 1,000 ครั้งได้ 80 คำตอบต่างกัน สาเหตุหลักคือ kernel ไม่ batch-invariant (Horace He, Thinking Machines, 10 ก.ย. 2025) | ต้นทาง: [Defeating Nondeterminism in LLM Inference](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) |
| การตัดสินใจของ AI ที่สำคัญต้องตรวจย้อนหลังได้ (บริบทกฎหมาย) | ✅ EU AI Act มาตรา 12 บังคับให้ระบบ AI เสี่ยงสูงบันทึก log เหตุการณ์อัตโนมัติตลอดอายุระบบ (หน้าที่ตรวจระบุว่าใช้กับระบบ Annex III ตั้งแต่ 2 ธ.ค. 2027) แต่ไม่ได้บังคับ replay | แหล่งรวบรวมกฎหมาย: [EU AI Act Article 12](https://artificialintelligenceact.eu/article/12/) |
| ผู้สร้างภาพคือ Sudarshan Reddy Gurampatti | ⚠️ ตามที่เขียนในภาพ | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับและโพสต์ประกอบที่ผู้ใช้แนบมา
- [Horace He et al., Defeating Nondeterminism in LLM Inference — Thinking Machines (2025)](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)
- [EU AI Act, Article 12: Record-keeping](https://artificialintelligenceact.eu/article/12/)
