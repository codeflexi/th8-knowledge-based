---
title: Context engineering หน้าเดียว — หกช่องที่โมเดลอ่าน และสี่วิธีคุมหน้าต่าง
source: Context engineering, on one page — AI Coach John (ProITBridge) — โพสต์ LinkedIn (ภาพ + ข้อความ) อิง LangChain และ Anthropic (2025)
source_date: unknown
captured: 2026-12-04
type: infographic
tags: [#context-engineering, #AI-agent, #RAG, #agent-memory]
related: [[2026-11-12-ai-agent-context-types]], [[2026-11-20-ai-agent-cost-context-engineering]], [[2026-12-02-ai-skills-context-engineering-data-architecture]], [[2026-12-08-agenticrag-multi-tenant-support-platform]], [[2026-12-13-ai-sdlc-15-concepts]], [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]], [[2026-12-16-enterprise-context-architecture-buy-vs-own]]
---

# Context engineering หน้าเดียว — หกช่องที่โมเดลอ่าน และสี่วิธีคุมหน้าต่าง

**Infographic:** [2026-12-04-context-engineering-infographic.html](../assets/2026-12-04-context-engineering-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-context-engineering-infographic.html)

**Infographic:** [2026-12-04-context-engineering-replica.html](../assets/2026-12-04-context-engineering-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-04-context-engineering-replica.html)

> **คำถามที่เรื่องนี้ตอบ:** ก่อน agent ตัดสินใจ มันควรได้เห็นข้อมูลอะไรบ้าง และเท่าไรถึงพอดี

## เข้าใจใน 2 นาที
คนไข้พิมพ์ใน LINE ของคลินิกทันตกรรมว่า "เลื่อนนัดทำฟันเป็นวันศุกร์ให้หน่อย" ถ้า agent เห็นแค่ประโยคนี้ มันอาจจองบ่ายสาม ทั้งที่คนไข้ชอบช่วงเช้า คลินิกมีกฎต้องแจ้งล่วงหน้า 24 ชั่วโมง และคุยกันไปแล้วว่าไม่เอาหมอคนเดิม คำสั่งดีแค่ไหนก็ช่วยไม่ได้ ถ้าข้อมูลที่จำเป็นไม่อยู่ตรงหน้าโมเดล (ตัวอย่างจากภาพ ปรับเป็นคลินิกไทย)

แก่นของภาพคือ **context window (ทุกอย่างที่โมเดลอ่านก่อนตอบในรอบนี้) แบ่งเป็นหกช่อง และงานของเราคือใส่ข้อมูลที่ถูก ในช่องที่ถูก ขนาดที่พอดี** เหมือนแฟ้มที่เลขาเตรียมให้ผู้บริหารก่อนประชุม ใส่ทุกอย่างก็อ่านไม่ทันและหาประเด็นไม่เจอ ใส่น้อยไปก็ตัดสินผิด แฟ้มที่ดีมีเฉพาะหน้าที่ต้องใช้ เรียงให้คำถามอยู่หน้าสุดท้าย

### 3 เรื่องที่ต้องจำ
1. **หกช่องที่โมเดลอ่าน** — system prompt (บทบาทและกฎ) · memory (สิ่งที่จำเกี่ยวกับผู้ใช้) · เอกสารที่ค้นมา (RAG) · เครื่องมือและผลที่ได้ · ประวัติสนทนาแบบสรุป · คำถามของผู้ใช้ไว้ท้ายสุด · *ในฉากของเรา:* กฎ "ถามก่อนจอง" · ชอบช่วงเช้า · ข้อ 2 ของนโยบาย แจ้งล่วงหน้า 24 ชม. · คิวว่างศุกร์สามช่วง · สรุปที่คุยมา · "เลื่อนเป็นศุกร์"
2. **ไม่ใช่ใส่ทุกอย่าง แต่ใส่เท่าที่ต้องใช้** — context มากไปทำให้แพง ช้า และหาเรื่องสำคัญไม่เจอ เลือกเฉพาะส่วนที่เกี่ยว และคิดเป็นงบ token (หน่วยนับข้อความของโมเดล) · *ในฉากของเรา:* นโยบายคลินิกมี 12 ส่วน ดึงมาแค่ส่วนเรื่องเลื่อนนัด
3. **สี่วิธีคุมหน้าต่าง: จด · เลือก · ย่อ · แยก** — Write จดไว้นอกหน้าต่าง Select ดึงเฉพาะที่เกี่ยว Compress สรุปของเก่าให้สั้นลง Isolate แบ่งงานให้ sub-agent (agent ย่อยที่มีหน้าต่างของตัวเอง) · *ในฉากของเรา:* บทสนทนา 18 รอบถูกย่อเหลือสรุปเดียว โดยยังเก็บข้อตกลง "ไม่เอาหมอคนเดิม" ไว้

**คำช่วยจำ:** หกช่อง · พอดีไม่ใช่มากสุด · จด เลือก ย่อ แยก

### ระวัง
- ตัวเลข token ทุกช่องในภาพ (รวม 6.2K จาก 128K) เป็นตัวอย่าง ผู้เขียนระบุเอง
- การย่อประวัติเสี่ยงทำข้อตกลงสำคัญหาย ต้องกำหนดว่าอะไรห้ามหายจากสรุป

### เล่าต่อใน 1 นาที
> prompt ที่ดีอย่างเดียวไม่พอ ถ้า agent ไม่เห็นข้อมูลที่ต้องใช้ ลองนึกถึงคนไข้ที่ขอเลื่อนนัดทำฟันเป็นวันศุกร์ agent ต้องรู้บทบาทและกฎของตัวเอง รู้ว่าคนไข้ชอบช่วงเช้า รู้กฎแจ้งล่วงหน้า 24 ชั่วโมง เห็นคิวว่างวันศุกร์ เห็นสรุปที่คุยกันมา และเห็นคำถามไว้ท้ายสุด แต่ใส่ทุกอย่างก็แพงและช้า เลยมีสี่วิธี จดไว้ข้างนอก ดึงเฉพาะที่เกี่ยว ย่อของเก่า และแยกงานให้ agent ย่อย หลักคือข้อมูลที่ถูก ในช่องที่ถูก ขนาดที่พอดี

### ทำพรุ่งนี้
เจ้าของ agent เปิด log คำขอหนึ่งครั้ง นับ token แยกหกช่อง แล้วดูว่าช่องไหนใหญ่เกินจำเป็น

---

## เจาะลึก
### โครงของต้นฉบับ
หัวเรื่อง + กล่อง ONE ASK มุมขวา → กลาง: CONTEXT WINDOW 6.2K / 128K tokens หกช่องซ้อน → รอบนอก: ป้ายหกช่องพร้อมภาพ (เอกสาร · memory store · RAG · ปฏิทิน · ประวัติ · คน) เส้นประชี้เข้า → LLM → "Booked Fri 9:30" → ล่าง: 4 moves that manage the window · ป้ายเต็มดูถ้อยคำจากต้นฉบับ

| ช่อง | ในภาพ | token (ตัวอย่าง) |
|---|---|---|
| System prompt | role: scheduler · rule: ask first | 1.1K |
| Memory | prefers mornings | 0.2K |
| Retrieved docs | policy §2: 24h notice (1 จาก 12 chunks) | 1.4K |
| Tools + results | calendar.find_slots → Fri 9:30 · 11:00 · 14:00 | 2.1K |
| Conversation history | 18-turn summary | 1.3K |
| User question | move it to Friday | 0.1K |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The ask itself, placed last | ลำดับในหน้าต่างมีผล คำถามไว้ท้ายให้โมเดลโฟกัส |
| Tools + results ใหญ่สุด (2.1K) | ผลจากเครื่องมือมักกินพื้นที่มากที่สุด ควรตัดให้เหลือเฉพาะที่ใช้ **(อนุมาน)** |
| 9.6K → 1.3K | การย่อประหยัดมาก แต่ต้องมีกติกาว่าห้ามทิ้งอะไร **(ความเห็น)** |
| at the right size | วัดเป็นงบ token ต่อช่อง ไม่ใช่แค่ขนาดรวม |

### มุมวิพากษ์
- ภาพแสดงคำขอเดียวที่ง่าย งานจริงมีเครื่องมือหลายสิบตัว และคำอธิบายเครื่องมือเองก็กิน context มาก
- ไม่พูดถึงสิทธิ์การเข้าถึง ข้อมูลที่ดึงมาต้องผ่านการตรวจสิทธิ์ก่อนเข้าหน้าต่าง
- ไม่มีตัวเลขว่าคุมหน้าต่างแล้วแม่นขึ้นเท่าไร ต้องวัดเอง

### นำไปใช้
- เจ้าของ agent · ตั้งงบ token ต่อช่อง · วัด token เฉลี่ยต่อคำขอและอัตราตอบถูก (baseline = log ปัจจุบัน)
- ทีม RAG · ดึงเฉพาะ chunk ที่เกี่ยว · วัดจำนวน chunk ที่ใช้จริงเทียบที่ดึงมา (ต้องวัดก่อน)
- ทีมผลิตภัณฑ์ · กำหนดข้อตกลงที่ห้ามหายจากสรุป · วัดจำนวนครั้งที่ agent ลืมข้อตกลง (ต้องวัดก่อน)

### คนฟังอาจถาม
- **"context engineering ต่างจาก prompt engineering ยังไง"** — prompt คือคำสั่ง context คือทุกอย่างที่โมเดลเห็น รวมความจำ เอกสาร ผลเครื่องมือ และประวัติ
- **"หน้าต่างใหญ่ขึ้นแล้วยังต้องคุมไหม"** — ยังต้อง เพราะยิ่งยาวยิ่งแพง ช้า และโมเดลหาเรื่องสำคัญยากขึ้น
- **"เริ่มจากวิธีไหนก่อน"** — Select ก่อน เพราะลดได้มากที่สุดโดยไม่ต้องเปลี่ยนสถาปัตยกรรม **(ความเห็น)**

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| System prompt | คำสั่งตั้งต้นที่กำหนดบทบาทและกฎของ agent | ใบมอบหมายงาน | คุมพฤติกรรมทุกรอบ | role: scheduler · rule: ask first | ยัดกฎทุกข้อจนยาวเกิน |
| Tool result | ข้อมูลที่เครื่องมือส่งกลับเข้าหน้าต่าง | ผลค้นจากระบบจริง | ให้ agent ตัดสินจากข้อมูลจริง | calendar.find_slots → 3 ช่วง | ส่งผลดิบทั้งก้อนเข้าไป |
| Conversation summary | สรุปบทสนทนาก่อนหน้าแทนข้อความเต็ม | บันทึกประชุมย่อ | ประหยัด token โดยยังจำข้อตกลง | 18 รอบ → สรุปเดียว | สรุปแล้วข้อตกลงหาย |
| Token budget | เพดาน token ที่แบ่งให้แต่ละช่อง | งบประมาณหน้ากระดาษ | คุมต้นทุนและความเร็ว | ประวัติไม่เกิน 1.5K | ตั้งงบรวมแต่ไม่แบ่งช่อง |
| Sub-agent isolation | แยกงานย่อยให้ agent ที่มีหน้าต่างของตัวเอง | ส่งงานให้ผู้ช่วยทำในห้องอื่น | หน้าต่างหลักไม่รก | sub-agent ค้นคิวแยก | แยกแล้วส่งผลกลับยาวเท่าเดิม |
**คำที่มีอยู่แล้ว:** [[glossary#Context engineering]] — หัวข้อของภาพ · [[glossary#Context window]] — กล่องกลางภาพ · [[glossary#Context moves (Write · Select · Compress · Isolate)]] — สี่วิธีในแถบล่าง · [[glossary#RAG (retrieval-augmented generation)]] — ช่องที่ 3 · [[glossary#Agent memory (historical context)]] — ช่องที่ 2

## ทบทวนความจำ
1. context window คืออะไร → ทุกอย่างที่โมเดลอ่านก่อนตอบในรอบนั้น
2. หกช่องมีอะไรบ้าง → system prompt · memory · เอกสารที่ค้นมา · เครื่องมือและผล · ประวัติแบบสรุป · คำถามผู้ใช้ (ท้ายสุด)
3. ทำไมไม่ใส่ทุกอย่าง → แพง ช้า และหาเรื่องสำคัญยาก
4. สี่วิธีคุมหน้าต่างคืออะไร → Write · Select · Compress · Isolate
5. กับดักของการย่อคืออะไร → ข้อตกลงสำคัญหายไปจากสรุป

## เชื่อมโยง
- [[2026-11-12-ai-agent-context-types]] — แยกชนิด context ที่ agent ใช้ ภาพนี้จัดเป็นหกช่องในหน้าต่างเดียว
- [[2026-11-20-ai-agent-cost-context-engineering]] — เรื่องต้นทุน token ที่ภาพนี้แตะผ่านงบ 6.2K/128K
- [[2026-12-02-ai-skills-context-engineering-data-architecture]] — ที่มาของสี่วิธี Write · Select · Compress · Isolate ในคลัง
- [[2026-12-08-agenticrag-multi-tenant-support-platform]] — RAG เป็นหนึ่งในหกช่องของ context
- [[2026-12-13-ai-sdlc-15-concepts]] — context engineering หน้าเดียว
- [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]] — context engineering
- [[2026-12-16-enterprise-context-architecture-buy-vs-own]] — context engineering หน้าเดียว

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาว หัวน้ำเงิน-ดำ กล่อง ONE ASK มุมขวาบน · คอลัมน์กลางคือหน้าต่าง context กรอบดำมนหกแถบสี (ฟ้า เขียวอมฟ้า เทาน้ำเงิน สลับ) มีเลขและ token ขวา · ป้ายหกช่องรอบนอกซ้าย/ขวา เส้นประชี้เข้า · ลูกศรลง LLM → Booked Fri 9:30 · แถบล่าง 4 moves พร้อมภาพเล็ก · บรรทัดแหล่ง

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| สี่วิธี Write · Select · Compress · Isolate มาจาก LangChain "Context engineering for agents" (2025) | ✅ ยืนยัน | บล็อก [LangChain](https://www.langchain.com/blog/context-engineering-for-agents) |
| Anthropic มีบทความ "Effective context engineering for AI agents" (2025) | ✅ ยืนยัน (บทความนี้ไม่ได้ใช้ชื่อสี่วิธีนี้) | บทความ [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |
| ตัวเลข token คำขอ และช่องในภาพ | ✅ ภาพระบุเองว่าเป็นตัวอย่าง | ภาพต้นฉบับ |

### แหล่งอ้างอิง
- AI Coach John (ProITBridge), "Context engineering, on one page" — ภาพและโพสต์ LinkedIn ที่ผู้ใช้ส่งมา (ไม่มีลิงก์)
- LangChain, [Context engineering for agents](https://www.langchain.com/blog/context-engineering-for-agents) (2025)
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (2025)

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: Context engineering, on one page · Everything your LLM reads before it answers · ONE ASK: Reschedule my dentist appointment to Friday
- CONTEXT WINDOW 6.2K / 128K tokens: 1 role + rules 1.1K · 2 prefers mornings 0.2K · 3 24h notice to move 1.4K · 4 3 free Fri slots 2.1K · 5 18-turn summary 1.3K · 6 move it to Friday 0.1K
- 1 System prompt: Role and rules, set once · role: scheduler · rule: ask first
- 2 Memory: Saved facts about this user · prefers mornings · store
- 3 Retrieved docs (RAG): Only the chunk that matters · 12 chunks · policy §2 24h notice
- 4 Tools + results: Tool specs + what came back · calendar.find_slots → Fri 9:30 · Fri 11:00 · Fri 14:00
- 5 Conversation history: Earlier turns, summarised · summary 18 → 1
- 6 The user's question: The ask itself, placed last · …to Friday?
- LLM → Booked Fri 9:30 ✓
- 4 moves that manage the window (LangChain, 2025): 1 Write — Save notes outside the window (notes.md) · 2 Select — Pull in only what's relevant (1 of 12) · 3 Compress — Summarise old turns into fewer tokens (9.6K→1.3K) · 4 Isolate — Split the work across sub-agents (sub · sub)
- Footer: The right info, in the right slot, at the right size. · Sources: LangChain, "Context engineering for agents" (2025); Anthropic, "Effective context engineering for AI agents" (2025). Request, tokens and slots are illustrative.

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `A better prompt alone won't fix an AI agent that lacks the right context` — แปล: prompt ดีอย่างเดียวแก้ agent ที่ขาด context ไม่ได้
2. `What information should the model see before it decides what to do?` — แปล: โมเดลควรเห็นอะไรก่อนตัดสินใจ
3. `Too much context can increase cost, slow responses` — แปล: context มากไปทำให้แพงและช้า
4. `preserving important decisions` — แปล: ย่อโดยยังเก็บการตัดสินใจสำคัญ

**อ้างตรง:** "Give the model the right information, at the right time, in a useful amount."
**อ้างอิง:** AI Coach John · Context engineering, on one page · โพสต์ LinkedIn (ไม่มีลิงก์) · วันที่ไม่ระบุ
