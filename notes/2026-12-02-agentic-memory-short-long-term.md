---
title: Agentic Memory — ความจำระยะสั้นกับระยะยาว ภายใน agent harness
date: 2026-12-02
captured: 2026-12-02
source: ภาพ "Agentic Memory" และโพสต์ประกอบ — Sonpaorong M. (LinkedIn)
source_date: unknown
type: infographic
tags: [#agent-memory, #context-engineering, #agent-harness, #RAG, #agentic-AI]
related: [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-11-12-ai-agent-context-types]], [[2026-12-01-what-is-agentic-ai-loop]], [[2026-12-01-controlling-hallucinations-agentic-ai]], [[2026-12-01-ai-guardrails-working-layers]], [[2026-12-01-agentic-sandbox-pattern]], [[2026-12-01-semantic-model-ontology-knowledge-graph]], [[2026-11-17-enterprise-context-fabric]], [[2026-12-02-agentic-harness-case-study]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-12-02-ai-skills-context-engineering-data-architecture]], [[2026-12-03-systematic-ai-backend-solo-work]], [[2026-12-03-second-brain-para-code-ai-era]], [[2026-12-08-agent-harness-model-brain-body]], [[2026-12-08-where-agent-memory-lives]], [[2026-12-08-agents-and-skills-desk-shelf]], [[2026-12-09-one-architecture-every-ai-agent]], [[2026-12-15-agent-harness-twelve-terms]]
---

# Agentic Memory — ความจำระยะสั้นกับระยะยาว ภายใน agent harness

**Infographic:** [agentic-memory-infographic.html](../assets/agentic-memory-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/6GFRMA5rYEL6Azfa7vff6j) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [agentic-memory-replica.html](../assets/agentic-memory-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/R1aVhHjCrLBYxn8YcWzzPY) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

> **คำถามที่เรื่องนี้ตอบ:** ทำไม AI agent ยิ่งทำงานนาน ยิ่งแพง ยิ่งช้า และบางทีตอบเพี้ยน แล้วต้องจัดการความจำของมันอย่างไร

## เข้าใจใน 2 นาที
ลองนึกถึง agent ที่ช่วยเจ้าหน้าที่บริษัทประกันตรวจเคลมรถ ทุกครั้งที่มันถามโมเดลหนึ่งรอบ มันต้องส่ง "ทุกอย่างที่รู้ตอนนี้" ไปด้วย ทั้งคำสั่งตั้งต้น รายชื่อเครื่องมือ บทสนทนาที่ผ่านมา และผลค้นทุกครั้ง ทำไปยี่สิบรอบ กองนี้ก็หนาขึ้นทุกรอบ ค่าใช้จ่ายจึงโตแบบทบต้น และพอกองหนา โมเดลก็เริ่มหลุดโฟกัส (ตัวอย่างสมมติ)

แก่นของเรื่องคือ แยก "โต๊ะทำงาน" ออกจาก "ตู้เอกสาร" โต๊ะ คือ context window (สิ่งที่โมเดลเห็นในรอบนี้) วางได้เฉพาะของที่กำลังใช้ ตู้ คือ long-term memory (ความจำที่เก็บข้ามวัน) เก็บได้มาก แต่ต้องจัดให้หยิบถูก คนที่ดูแลโต๊ะและตู้ให้ agent คือ harness (ระบบรอบตัวโมเดลที่คุมว่าอะไรเข้าอะไรออก) โมเดลเปลี่ยนได้ แต่ตู้ที่สะสมไว้เป็นของเรา

### 3 เรื่องที่ต้องจำ
1. **โต๊ะแพงขึ้นทุกรอบ** — โมเดลอ่านโต๊ะใหม่ทั้งหมดทุกครั้ง ถ้าเริ่ม 20K token แล้วเพิ่มรอบละ 3K ยี่สิบรอบจะอ่านรวมราว 970K ทางแก้คือโหลดของเมื่อจะใช้ ย่อบทสนทนาเมื่อใกล้เต็ม และเก็บผลค้นเก่าออก · *ในฉากของเรา:* ผลค้นอู่ซ่อมสิบอู่ยังกองบนโต๊ะ ทั้งที่เลือกอู่ไปแล้ว ควรเก็บออก
2. **ของที่ต้องจำข้ามวัน เก็บลงตู้สี่ลิ้นชัก** — กติกาและข้อเท็จจริง · เคสที่ผ่านมา · วิธีทำงาน · ความชอบของผู้ใช้ แล้วหยิบขึ้นโต๊ะเฉพาะชิ้นที่เกี่ยว · *ในฉากของเรา:* เปิดเคสแล้วดึงเฉพาะกรมธรรม์ของรายนี้ เคลมคล้ายกันสามเคส และขั้นตอนตรวจเอกสารเคลมรถ ไม่ใช่ทั้งฐานข้อมูล
3. **ตู้รก หยิบผิดยิ่งแย่** — เก็บง่าย แต่หยิบให้ถูกยาก ของซ้ำหรือของเก่าที่ไม่หมดอายุทำให้ agent ตอบผิดอย่างมั่นใจ ต้องลบซ้ำ ตั้งวันหมดอายุ ลบได้เมื่อมีคนขอ และวัดว่าที่หยิบมาเกี่ยวจริง · *ในฉากของเรา:* เงื่อนไขกรมธรรม์ฉบับปีที่แล้วต้องไม่ถูกหยิบมาตอบลูกค้า

**คำช่วยจำ:** โต๊ะแพง · ตู้สี่ลิ้นชัก · ตู้ต้องล้าง

### ระวัง
- ตัวเลขทบต้นในข้อ 1 เป็นตัวอย่างคำนวณจากโพสต์ ไม่ใช่ค่าที่วัดจากระบบจริง ต้นทุนจริงขึ้นกับการแคชและการย่อ
- prompt caching (จำส่วนที่ส่งซ้ำไว้ให้ถูกลง) ลดค่าใช้จ่าย แต่โต๊ะไม่ได้เล็กลง

### เล่าต่อใน 1 นาที
> agent ไม่ได้เก่งขึ้นเพราะจำทุกอย่าง มันเก่งขึ้นเพราะรู้ว่าอะไรควรวางบนโต๊ะ อะไรควรเก็บเข้าตู้ ลองนึกถึง agent ตรวจเคลมรถ ทุกรอบมันหอบทุกอย่างไปถามโมเดล ยิ่งทำนานยิ่งแพงแบบทบต้น เรื่องแรก โต๊ะต้องโล่ง ใช้เสร็จก็เก็บ เรื่องที่สอง ของที่ต้องจำข้ามวันเก็บเป็นลิ้นชัก กติกา เคสเก่า วิธีทำงาน และความชอบผู้ใช้ เรื่องสุดท้าย ตู้ต้องล้าง เพราะเงื่อนไขเก่าที่หยิบผิดอันตรายกว่าไม่มีเลย แล้ว agent ที่ทีมคุณใช้อยู่ จำอะไรเกี่ยวกับลูกค้าไว้บ้าง

### ทำพรุ่งนี้
เจ้าของ agent เปิด log ของ agent หนึ่งตัว ดูว่า input token ต่อรอบโตแค่ไหนเมื่องานยาวขึ้น

---

## เจาะลึก

### โครงของต้นฉบับ
ภาพวาง harness เป็นกรอบกลาง มีโต๊ะ (Layer 1) อยู่ข้างใน และตู้ (Layer 2) อยู่ข้างล่าง ลำดับงานสิบขั้นวนรอบโต๊ะ:
Request → Assemble context → **Retrieve memory** → Load on demand → Reason → Approve (งานเสี่ยงสูง) → Act → Observe → Auto-compaction → **Write memory**

| ชั้น | อยู่ที่ไหน | จัดการอย่างไร |
|---|---|---|
| โต๊ะ (short-term) | context window: system prompt, นิยามเครื่องมือ, memory files (ส่วนนี้แคชได้) + ความจำที่ดึงมา, บทสนทนา, ผลเครื่องมือ | โหลดเมื่อจำเป็น · ย่ออัตโนมัติ · ล้างผลเครื่องมือ · แยกงานให้ subagent |
| ตู้ (long-term) | Semantic · Episodic · Procedural · User profile | ลบซ้ำ · อัปเดต · หมดอายุ · ลบเมื่อถูกขอ |

ส่วนอื่นใน harness: Skills · Subagents · State · Loop control · Sandbox · Guardrails · Evals and tracing (ป้ายตรงตัวอยู่ในถ้อยคำจากต้นฉบับ)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด (เรียบเรียง) | เราตีความ |
|---|---|
| ความน่าเชื่อถือขึ้นกับการที่ harness คุม context ไม่ใช่โมเดลอย่างเดียว | งบควรลงที่ harness และ memory ด้วย ไม่ใช่แค่เลือกโมเดล |
| เปลี่ยนโมเดลได้ แต่ความจำเป็นของเรา | memory คือสินทรัพย์ข้อมูล ต้องมีเจ้าของและนโยบาย |
| caching ลดเงิน ไม่ลดขนาด | ต้องออกแบบการย่อและล้าง ไม่พึ่งแคชอย่างเดียว |
| ความจำผิดแย่กว่าไม่มี | memory ต้องมีการวัดของตัวเอง ไม่ใช่วัดแค่คำตอบสุดท้าย |

### มุมวิพากษ์
- แชตบอตที่จบในบทสนทนาเดียวไม่ต้องมีตู้ซับซ้อน memory files ก็พอ
- ข้อโต้แย้ง: context window ใหญ่ขึ้นและแคชถูกลงทุกปี ยัดทั้งหมดไปเลยไม่ได้หรือ คำตอบคือยังติดเรื่องความเร็ว โฟกัส และสิทธิ์ที่ต้องกรองตามผู้ใช้
- ตัวเลขในภาพและโพสต์เป็นตัวอย่างคำนวณ ไม่มีผลวัดจากระบบจริง
- ภาพไม่พูดถึงสิทธิ์เข้าถึงตู้ของผู้ใช้แต่ละคน และความจำที่ถูกฝังคำสั่งร้าย (memory poisoning) เมื่อ agent เขียนลงตู้เอง (ความเห็น)

### นำไปใช้
- **เจ้าของ agent** ตั้งเกณฑ์ย่อ context และล้างผลเครื่องมือ · วัด input token ต่องานที่สำเร็จ (ต้องวัด baseline ก่อน)
- **เจ้าของข้อมูล + DPO** กำหนดว่าลิ้นชักไหนเก็บอะไร หมดอายุเมื่อไร ลบตามคำขอได้ไหม · วัด % ความจำที่มีเจ้าของและวันหมดอายุ
- **ทีม AI quality** วัดว่าที่หยิบมาเกี่ยวจริง และคำตอบยืนอยู่บนสิ่งที่หยิบมา · วัด precision ของการดึง และ % คำตอบที่อ้างแหล่งได้

### คนฟังอาจถาม
- **ถาม (เข้าใจ):** context window 1 ล้าน token แล้วยังต้องมีตู้ไหม → **ตอบ:** ต้อง โต๊ะใหญ่ขึ้นแต่ยังแพง ช้า และหลุดโฟกัสเมื่อรก และของบนโต๊ะหายเมื่อจบ session
- **ถาม (ท้าทาย):** fine-tune โมเดลแทนการมีตู้ได้ไหม → **ตอบ:** fine-tune ปรับนิสัยการทำงาน แต่ข้อเท็จจริงที่เปลี่ยนบ่อย เช่น เงื่อนไขกรมธรรม์ ควรหยิบจากตู้
- **ถาม (เริ่มยังไง):** เริ่มตรงไหนก่อน → **ตอบ:** วัด token ต่อรอบก่อน แล้วจัดโต๊ะ (ย่อและล้าง) ก่อนลงทุนสร้างตู้ (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Short-term vs long-term memory (agent) | ระยะสั้น = สิ่งที่อยู่ใน context window รอบนี้ ระยะยาว = สิ่งที่เก็บข้าม session แล้วดึงกลับมาเมื่อต้องใช้ | โต๊ะทำงานกับตู้เอกสาร | แยกต้นทุนการคิด (ต่อรอบ) กับต้นทุนการเก็บ (สะสม) | agent จำว่าลูกค้าชอบรับเอกสารทางอีเมล | คิดว่า context window ใหญ่ขึ้นแล้วไม่ต้องมี memory |
| Procedural memory | ความจำว่างานนี้ทำอย่างไร เช่น playbook, memory.md, skill | คู่มือปฏิบัติงานที่หัวหน้าเขียนให้คนใหม่ | agent ทำงานแบบเดียวกันทุกครั้ง | ขั้นตอนตรวจเอกสารเคลม | ให้ agent แก้วิธีทำงานเองโดยไม่มีคนตรวจ |
| Context compaction (auto-compaction) | สรุปย่อประวัติใน context เมื่อใกล้เต็ม แล้วทำงานต่อด้วยฉบับย่อ | สรุปประชุมสามชั่วโมงเหลือหน้าเดียวแล้วประชุมต่อ | งานยาวไม่ล่ม ต้นทุนต่อรอบไม่โตไม่จบ | ย่อเมื่อถึงเกณฑ์ token | สรุปทิ้งรายละเอียดที่ต้องใช้ภายหลัง |
| Tool result clearing | ลบผลของ tool call เก่าออกจาก context เหลือไว้ไม่กี่ครั้งล่าสุด | ทิ้งกระดาษทดหลังได้คำตอบ | ลด token ที่ส่งซ้ำ | ลบผลค้นอู่ซ่อมหลังเลือกอู่ | ลบแล้วแคชส่วนนั้นใช้ไม่ได้ ต้องล้างทีละมากพอให้คุ้ม |
| Just-in-time context loading | ไม่โหลดทุกอย่างตั้งแต่ต้น ดึงข้อมูลหรือ skill เมื่อถึงขั้นที่ต้องใช้ | หยิบแฟ้มเมื่อจะใช้ ไม่ขนมาทั้งตู้ | context เล็ก เร็ว ถูก | โหลดคู่มือเคลมรถเฉพาะเคสเคลมรถ | agent ไม่รู้ว่ามีอะไรให้โหลด ต้องมีรายการสั้นให้ |
| Memory maintenance | ดูแลความจำระยะยาว: ลบซ้ำ อัปเดต หมดอายุ ลบเมื่อถูกขอ | ล้างตู้เย็นทุกสัปดาห์ | ความจำไม่เน่า และทำตามกฎคุ้มครองข้อมูล | ลบ profile ลูกค้าที่ขอใช้สิทธิ์ลบตาม PDPA (ความเห็น) | เก็บไม่หมดอายุ ข้อมูลเก่าขัดกับใหม่ |

**คำที่มีอยู่แล้ว:** [[glossary#Harness (agent harness / model setup)]] — harness คุม context ทุกขั้น · [[glossary#Context window]] · [[glossary#Semantic memory]] · [[glossary#Episodic memory]] · [[glossary#Prompt caching]] — ลดเงิน ไม่ลดขนาด · [[glossary#Subagent]] · [[glossary#Context rot]] · [[glossary#Reranking]] · [[glossary#GraphRAG]] · [[glossary#Hybrid search]]

## ทบทวนความจำ
1. ประโยคปิดของภาพคืออะไร → Context is for thinking now. Memory is for later.
2. ทำไม context จึงเป็นต้นทุนทบต้น → ทุกรอบโมเดลอ่าน context ใหม่ทั้งก้อน และก้อนโตขึ้นทุกขั้น
3. สี่วิธีจัดโต๊ะ (ระยะสั้น) → โหลดเมื่อจำเป็น · ย่ออัตโนมัติ · ล้างผลเครื่องมือ · แยกงานให้ subagent
4. ตู้สี่ลิ้นชัก (ระยะยาว) → Semantic · Episodic · Procedural · User profile
5. ทำไมตู้ต้องล้าง → ความจำซ้ำหรือเก่าทำให้ agent ตอบผิดอย่างมั่นใจ ต้องลบซ้ำ หมดอายุ ลบตามคำขอ และวัดว่าหยิบถูก

## เชื่อมโยง
- [[2026-11-20-ai-agent-cost-context-engineering]] — ต้นทุนบริบทที่ส่งซ้ำ ภาพนี้ให้ตัวเลขทบต้นและแยกชั้นความจำชัดขึ้น
- [[2026-11-12-ai-agent-context-types]] — ประเภทของ context และ context rot
- [[2026-12-01-what-is-agentic-ai-loop]] — memory ข้างวง agent ภาพนี้ขยายว่า memory ข้างในคืออะไร
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — grounding ลด hallucination แต่ความจำผิดทำให้ผิดหนักขึ้น
- [[2026-12-01-ai-guardrails-working-layers]] — guardrails และ approval ใน harness
- [[2026-12-01-agentic-sandbox-pattern]] — sandbox ใน harness
- [[2026-12-01-semantic-model-ontology-knowledge-graph]] — semantic memory บน graph
- [[2026-11-17-enterprise-context-fabric]] — context admission และ minimum sufficient context
- [[2026-12-02-agentic-harness-case-study]] — harness ตัวเดียวกันนี้คุมความจำ ภาพนี้เน้นวงตรวจและลองใหม่
- [[2026-12-02-agent-evolution-mcp-api-identity]] — Memory ในสาย ACT ของภาพ 2
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — ช่อง Memory และท่า Write/Compress เมื่อ agent ทำงานยาว
- [[2026-12-03-systematic-ai-backend-solo-work]] — โต๊ะกับตู้: Second brain คือตู้ที่จัดลิ้นชักด้วย ROUTING
- [[2026-12-03-second-brain-para-code-ai-era]] — Second brain คือตู้เอกสาร และป้ายหมดอายุคือ "ตู้ต้องล้าง"
- [[2026-12-08-agent-harness-model-brain-body]] — ขยายกล่อง Context: memory และ compaction
- [[2026-12-08-where-agent-memory-lives]] — โต๊ะทำงานกับตู้เอกสาร ภาพนี้แตกตู้เป็นห้าบ้าน
- [[2026-12-08-agents-and-skills-desk-shelf]] — ใช้ภาพโต๊ะกับตู้เหมือนกัน โน้ตนั้นลงลึกเรื่องต้นทุน context และ memory สี่แบบ โน้ตนี้เป็นฉบับปูพื้นสำหรับคนทั่วไป
- [[2026-12-09-one-architecture-every-ai-agent]] — ขยายกล่อง Memory
- [[2026-12-15-agent-harness-twelve-terms]] — context กับ memory, compaction และ subagent ละเอียดขึ้น

## ภาคผนวก
### โครงสร้างภาพ
- architecture diagram แนวตั้งสามแถบ: ผู้เกี่ยวข้องด้านบน → กรอบ harness ตรงกลาง (มีโต๊ะสีเขียวมะนาว) → ตู้พื้นเข้มด้านล่าง
- ตัวเลข 1–10 ในวงกลมบอกลำดับงานรอบโต๊ะ สีเขียวมะนาวเน้นสิ่งที่เป็นความจำ
- ข้อความหลักอยู่บรรทัดท้าย ภาพเพิ่มจากโพสต์คือลำดับสิบขั้นและส่วนประกอบของโต๊ะ ส่วนโพสต์เพิ่มตัวเลขต้นทุนและเรื่องหยิบผิด

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| 20K +3K ต่อรอบ: 20 รอบ ≈ 970K, 40 รอบ ≈ 3.1M | ✅ คำนวณได้ 970,000 และ 3,140,000 | คำนวณเอง (ผลรวมอนุกรมเลขคณิต) |
| prompt caching ลดต้นทุน ไม่ลดขนาดหน้าต่าง | ✅ cache read ปกติ 0.1× ราคา input แต่ token ยังนับใน context | [Prompt caching docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Pricing](https://docs.anthropic.com/en/docs/about-claude/pricing) (ต้นทาง) |
| มีการล้างผลเครื่องมือและ memory ข้าม session จริง | ✅ Anthropic มี context editing (clear tool uses, beta) และ memory tool การล้างทำให้แคชส่วนนั้นใช้ไม่ได้ | [Context management](https://www.anthropic.com/news/context-management) · [Context editing docs](https://platform.claude.com/docs/en/build-with-claude/context-editing) (ต้นทาง) |
| context มากขึ้นอาจลดโฟกัส | ✅ Chroma "Context Rot" (ก.ค. 2025, 18 โมเดล) พบผลแย่ลงเมื่อ input ยาวขึ้น | [Chroma Research](https://research.trychroma.com/context-rot) (ต้นทาง ผู้ขาย vector DB) |
| แบ่ง semantic / episodic / procedural | ✅ ตรงกับกรอบ CoALA (2023) ซึ่งเตือนว่าการเขียน procedural memory เสี่ยงกว่า | [arXiv 2309.02427](https://arxiv.org/abs/2309.02427) (งานวิจัย) |
| ความจำผิดแย่กว่าไม่มี | ⚠️ ความเห็นของผู้เขียน ไม่ได้อ้างงานวิจัย | — |

### แหล่งอ้างอิง
- ภาพ "Agentic Memory" และโพสต์ LinkedIn ของ Sonpaorong M. (ผู้ใช้ส่งมา 2 ธ.ค. 2026)
- ลิงก์ในตารางตรวจข้อเท็จจริงด้านบน

## ถ้อยคำจากต้นฉบับ
**หัวเรื่อง:** Agentic Memory · Short-term vs. long-term, inside the agent harness

**ป้ายในภาพ (ตรงตัว ตามลำดับการอ่าน):**
- **แถวบน:** Users — Staff, clients, events · Human-in-the-loop — Approves and corrects · Systems — Records, CRM, tickets
- **ใน harness:** Orchestrator — Runs the agent loop · LLM — Reasons and picks tools → Tools — APIs and MCP servers
- **ขั้น:** 1 Request and the reply · 2 Assemble build the context · 3 Retrieve memory search, rank, inject · 4 Load on demand · 5 Reason over the context · 6 Approve high-risk actions · 7 Act on real systems · 8 Observe results enter context · 9 Auto-compaction · 10 Write memory outcomes and lessons
- **SHORT-TERM MEMORY — Layer 1: the context window:** illustrative sizes · auto-compact · cached · 62% full · Free space — room for reasoning and output
  - ADDED DURING THE TASK: Tool results · Conversation history · Retrieved memory
  - LOADED AT SESSION START · PROMPT CACHED: Memory files (memory.md, project notes) · Tool and MCP definitions (server instructions, schemas) · System prompt (role, rules, policies)
  - ปุ่ม: Load on demand · Auto-compaction · Clear tool results
- **ALSO IN THE HARNESS:** Skills — Loaded when needed · Subagents — Isolated context windows · State — Plans and checkpoints · Loop control — Stops, retries, limits · Sandbox — Isolated execution · Guardrails — Permissions, injection defense · Evals and tracing — Trace, test, measure
- **LONG-TERM MEMORY — Layer 2: persists across sessions:** Semantic — Facts and domain rules (graph and vector stores) · Episodic — Past cases and outcomes (session logs, case history) · Procedural — How the work gets done (memory.md, playbooks) · User profile — Preferences, role, tone (profile store)
- **ล่าง:** Memory maintenance: deduplicate • update • expire • delete on request

**ข้อความสำคัญจากโพสต์ (ใกล้ต้นฉบับ):**
1. `Agent reliability takes more than a capable model` — แปล: agent จะน่าเชื่อถือ ต้องมีมากกว่าโมเดลเก่ง
2. `Models can be swapped. The memory you build stays yours` — แปล: เปลี่ยนโมเดลได้ แต่ความจำที่สร้างเป็นของเรา
3. `1. Context is a compounding cost` · `20K tokens, +3K per step → 20 calls ≈ 970K; 40 calls ≈ 3.1M` · `Prompt caching lowers the cost, not the size of the window` — แปล: context เป็นต้นทุนทบต้น แคชลดเงินแต่ไม่ลดขนาด
4. `2. Memory management is core engineering` — short-term: just-in-time loading, context compaction, tool result clearing, subagent context isolation · long-term: vector or hybrid RAG, GraphRAG, memory files, databases
5. `3. More memory can mean more noise` — metadata filters, reranking, deduplication, expiry — แปล: ความจำมากขึ้นอาจเป็นเสียงรบกวน
6. `4. Reliability isn't only in the weights` — fine-tuning shapes behavior; retrieval supplies facts that change; evaluate retrieval relevance and grounding — แปล: ความน่าเชื่อถือไม่ได้อยู่ในตัวโมเดลอย่างเดียว

**อ้างตรง:** "Context is for thinking now. Memory is for later."

**อ้างอิง:** Sonpaorong M. · "Agentic Memory" (ภาพและโพสต์ LinkedIn) · ไม่มีลิงก์ (ผู้ใช้วางมา) · บันทึก 2 ธ.ค. 2026
