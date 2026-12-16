---
title: Where AI Agent Memory Lives — ความจำของ agent มีหกบ้าน
source: "Where AI Agent Memory Lives" (ภาพ + โพสต์ LinkedIn) — oolooroo (oolooroo.io / oolooroo.substack.com) — ลิงก์ไม่ระบุ
source_date: November 2026 (ตามหัวภาพ)
captured: 2026-12-08
type: infographic
tags: [#agent-memory, #context-engineering, #agentic-AI, #RAG]
related: [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-08-agent-harness-model-brain-body]], [[2026-11-12-ai-agent-context-types]], [[2026-12-08-agent-devops-eight-stages]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-08-context-graph-what-how-why]], [[2026-12-08-anatomy-of-an-ai-agent]], [[2026-12-14-mosaic-multi-agent-clinical-trial]], [[2026-12-14-persistent-agent-loop]], [[2026-12-16-twelve-data-architectures-where-context-lives]]
---

# Where AI Agent Memory Lives — ความจำของ agent มีหกบ้าน

**Replica TH8 theme:** [2026-12-08-where-agent-memory-lives-th8.html](../assets/2026-12-08-where-agent-memory-lives-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-where-agent-memory-lives-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** เวลาบอกว่า agent "จำได้" มันจำไว้ที่ไหน และทำไมต้องแยกหลายที่

## เข้าใจใน 2 นาที
ลูกค้าบอก agent ของสายการบินว่า "จองเที่ยวเดิมไปเชียงใหม่ วันที่ 24 ธันวา" คำว่า "เที่ยวเดิม" ต้องหาจากการเดินทางปีที่แล้ว ที่นั่งริมหน้าต่างกับอาหารมังสวิรัติต้องดึงจากโปรไฟล์ ถ้าระบบล่มตอนกำลังจ่ายเงิน ต้องกลับมาทำต่อจากขั้นเดิม ไม่ใช่เริ่มใหม่ (ตัวอย่างสมมติ ดัดแปลงจากฉาก Priya จองเที่ยว Pune → Goa ในต้นฉบับ)

แก่นคือ agent ไม่ได้มี "ความจำ" ก้อนเดียว แต่มีหกที่เก็บ แต่ละที่แลกกันระหว่างความเร็วในการอ่าน อายุของข้อมูล และขอบเขตว่าเป็นของใคร เหมือนห้องครัว: ของที่ใช้ตอนนี้อยู่บนเคาน์เตอร์ ของใช้บ่อยอยู่ในตู้เย็น ของเก็บนานอยู่ในห้องเก็บของ ก่อนคิด agent อ่าน หลังทำ agent เขียนกลับ

### 3 เรื่องที่ต้องจำ
1. **ของร้อนอยู่ใกล้โมเดล** — context window (สิ่งที่โมเดลเห็นรอบนี้) หายหลังจบการเรียก · session store (Redis) เก็บตะกร้าและบทสนทนาล่าสุด หมดอายุถ้าเงียบ · checkpoint store บันทึกทุกขั้นเพื่อทำต่อหลังล่ม · *ในฉากของเรา:* ล่มตอนจ่ายเงิน ก็กลับมาที่ขั้นจ่ายเงิน
2. **ของถาวรอยู่ไกลออกไป และหาคนละวิธี** — vector database หาด้วยความหมาย ("เที่ยวเดิม") ส่วน profile DB หาแบบตรงตัว (ที่นั่ง อาหาร) ไม่ต้องเดา · file store เก็บโน้ตและเอกสารยาวที่ agent อ่านและแก้เหมือนไฟล์ · *ในฉากของเรา:* "เที่ยวเดิม" ใช้ vector ส่วนอาหารมังสวิรัติใช้ profile
3. **ทุกคีย์ต้องผูกกับผู้ใช้หรือเธรด** — scope ด้วย user_id หรือ thread_id และผลค้นที่คล้ายไม่พอต้องทิ้ง ไม่ใช่เดา · *ในฉากของเรา:* ทริปของลูกค้าคนอื่นต้องไม่โผล่มาเป็น "เที่ยวเดิม"

**คำช่วยจำ:** เคาน์เตอร์ ตู้เย็น ห้องเก็บของ · ความหมายกับตรงตัว · ติดชื่อเจ้าของทุกกล่อง

### ระวัง
- ตัวเลข latency ในภาพเป็นค่าทั่วไปจากเอกสารผู้ขาย ไม่ใช่ benchmark ของระบบคุณ
- ไม่ใช่ทุก agent ต้องมีครบหก agent ตอบคำถามสั้น ๆ อาจใช้แค่ context กับ profile

### เล่าต่อใน 1 นาที
> agent ไม่มีความจำก้อนเดียว มันมีหกที่ ลองนึกถึงลูกค้าที่บอกว่า "จองเที่ยวเดิมไปเชียงใหม่" เรื่องแรก ของที่ใช้ตอนนี้อยู่ใกล้โมเดล เร็วแต่อายุสั้น และมี checkpoint ให้ทำต่อได้ถ้าล่ม เรื่องที่สอง ของถาวรอยู่ไกลออกไป "เที่ยวเดิม" หาด้วยความหมาย แต่ที่นั่งริมหน้าต่างหาแบบตรงตัว เรื่องสุดท้าย ทุกอย่างต้องติดชื่อเจ้าของ ไม่อย่างนั้นทริปคนอื่นจะโผล่มา agent ของคุณขาดที่ไหน

### ทำพรุ่งนี้
ทีมที่ดูแล agent เขียนตารางหกแถวว่าตอนนี้ความจำแต่ละแบบเก็บที่ไหน อายุเท่าไร และ scope ด้วยอะไร

---

## เจาะลึก
### โครงของต้นฉบับ
แถบบน: หนึ่งรอบ Priya → Agent → Context (0 ms) · Session (< 1 ms) · Checkpoint (~1–5 ms) · Vector DB (10–50 ms) · Profile DB (1–5 ms) · Files (10s of ms) → Reason (LLM) → Act + reply · หกการ์ด (01 Working … 06 Artifacts) · แผงล่างซ้าย "How long each memory lives" · ล่างขวา "2026 Memory stack shelf" · แถบสรุป "Keep hot memory next to the model, durable memory further out"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Summarise old turns, keep recent ones (full at 80%) | ย่อก่อนเต็ม ไม่ใช่รอให้ล้น (อนุมาน) |
| Weak matches are dropped, not guessed (cut-off 0.75) | ตั้งเกณฑ์ความคล้าย ต่ำกว่านั้นให้ถามลูกค้าแทน |
| Exact answers, no similarity search | ข้อมูลที่ต้องถูกเป๊ะไม่ควรอยู่ใน vector DB |
| summarise · dedupe ตอนเขียนกลับ | การเขียนกลับต้องกรองก่อน ไม่อย่างนั้นความจำรก |

### มุมวิพากษ์
- ไม่ได้พูดถึงการลบตามคำขอลูกค้า (สิทธิ์ตาม PDPA) ซึ่งยากขึ้นเมื่อข้อมูลกระจายหกที่ (ความเห็น)
- ไม่มีเรื่องความจำร่วมระหว่าง agent หลายตัว
- ชื่อผลิตภัณฑ์บน shelf เปลี่ยนเร็ว ควรตรวจ freshness ก่อนเลือก

### นำไปใช้
- สถาปนิก agent · ตัดสินว่าข้อมูลแต่ละชนิดเก็บบ้านไหน · วัด latency ต่อรอบและอัตราดึงความจำผิด (ต้องวัดก่อน)
- เจ้าของข้อมูล / DPO · ตัดสินอายุการเก็บของแต่ละบ้าน · วัดเวลาที่ใช้ลบข้อมูลลูกค้าหนึ่งรายให้ครบทุกบ้าน
- ทีม security · ตัดสินกติกา scope ด้วย user_id · วัดจำนวนครั้งที่ดึงข้อมูลข้ามผู้ใช้ (เป้า 0)

### คนฟังอาจถาม
- **ใช้ vector DB ตัวเดียวเก็บทุกอย่างไม่ได้เหรอ** — ได้ แต่ข้อมูลที่ต้องถูกเป๊ะจะได้คำตอบ "ใกล้เคียง" แทน และช้ากว่า
- **checkpoint ต่างจาก session ยังไง** — session จำบทสนทนาให้ต่อเนื่อง checkpoint จำว่างานถึงขั้นไหนเพื่อทำต่อหลังล่ม
- **เริ่มยังไง** — เพิ่ม user_id ให้ทุกคีย์ก่อน แล้วค่อยแยกบ้าน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Session store | ที่เก็บข้อมูลของบทสนทนาปัจจุบัน มีอายุหมดเมื่อเงียบ | กระดาษโน้ตบนเคาน์เตอร์ | ต่อบทสนทนาได้โดยไม่ต้องถามซ้ำ | Redis TTL 30 นาที รีเซ็ตทุกครั้งที่คุย | เก็บของถาวรไว้ในนี้แล้วหาย |
| Checkpoint store | บันทึกสถานะของงานทุกขั้นเพื่อทำต่อหลังล่ม | ปุ่ม save ในเกม | ไม่ต้องเริ่มใหม่ ไม่จ่ายเงินซ้ำ | PostgresSaver ของ LangGraph | ไม่ล้าง checkpoint เก่า |
| Profile DB | ฐานข้อมูลข้อเท็จจริงของผู้ใช้แบบตรงตัว | บัตรสมาชิก | คำตอบที่ต้องถูกเป๊ะ | ที่นั่ง อาหาร วิธีจ่าย | เอาไปเก็บใน vector DB |
| Memory scope | ขอบเขตว่าความจำเป็นของใคร (user_id, thread_id) | ป้ายชื่อบนกล่อง | กันข้อมูลรั่วข้ามลูกค้า | คีย์ `user:123:prefs` | ลืม scope ตอนค้น vector |
**คำที่มีอยู่แล้ว:** context window, vector database, Agent memory — ดู [[2026-12-02-agentic-memory-short-long-term]]

## ทบทวนความจำ
1. หกบ้านของความจำ agent คืออะไร → context · session · checkpoint · vector DB · profile DB · files
2. กฎหลักเรื่องตำแหน่งคืออะไร → ของร้อนอยู่ใกล้โมเดล ของถาวรและค้นได้อยู่ไกลออกไป
3. เมื่อไรใช้ vector DB เมื่อไรใช้ profile DB → หาด้วยความหมายใช้ vector · ต้องตรงเป๊ะใช้ profile
4. checkpoint ช่วยอะไร → ทำต่อจากขั้นเดิมหลังระบบล่ม
5. กับดักที่ทำให้ข้อมูลรั่วคืออะไร → ไม่ scope คีย์ด้วย user_id หรือ thread_id

## เชื่อมโยง
- [[2026-12-02-agentic-memory-short-long-term]] — โต๊ะทำงานกับตู้เอกสาร ภาพนี้แตกตู้เป็นห้าบ้าน
- [[2026-12-08-agent-harness-model-brain-body]] — ความจำเป็นส่วน Context ของ harness
- [[2026-11-12-ai-agent-context-types]] — ชนิดของ context ที่ใส่ในแต่ละรอบ
- [[2026-12-08-agent-devops-eight-stages]] — stale RAG index คือความจำ vector ที่ไม่อัปเดต
- [[2026-12-08-ai-security-eight-checkpoints]] — context isolation ใช้กับทุกบ้าน
- [[2026-12-08-context-graph-what-how-why]] — ร่องรอยเป็นความจำถาวรที่อยู่ไกลจากโมเดล ต้อง scope และค้นได้
- [[2026-12-08-anatomy-of-an-ai-agent]] — ความจำ agent หกที่เก็บ ขยายส่วน Memory
- [[2026-12-14-mosaic-multi-agent-clinical-trial]] — ความจำของ agent อยู่ที่ไหน
- [[2026-12-14-persistent-agent-loop]] — memory ของ agent อยู่ที่ไหน
- [[2026-12-16-twelve-data-architectures-where-context-lives]] — agent memory อยู่ที่ไหน

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวลายจุด หัวเรื่องน้ำเงินเข้ม + ส้ม แถบบนเป็นเส้นทางหนึ่งรอบ (อ่านก่อนคิด เส้นประน้ำเงินบน · เขียนหลังทำ เส้นประเขียวล่าง) หกการ์ดสามคอลัมน์สองแถว คนละสี (แดง ส้ม เหลือง เขียว ฟ้า ม่วง) แต่ละใบมี WHERE IT LIVES และ READ / LIVES / SCOPE แผงล่างเป็นแถบเวลาและชั้นผลิตภัณฑ์
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| latency ต่อบ้าน (0 ms ถึง 10s of ms) | ⚠️ ผู้เขียนระบุ "latencies typical" จากเอกสารผู้ขาย ไม่ได้ตรวจ | ภาพต้นฉบับ |
### แหล่งอ้างอิง
- ภาพ "Where AI Agent Memory Lives" — oolooroo.io · vendor docs, Nov 2026

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: AGENTIC AI · NOVEMBER 2026 · SAVE THIS FOR YOUR NEXT BUILD · Six homes for one agent's memory. Each trades read speed, lifetime and scope. · ONE TURN · PRIYA: "BOOK MY USUAL PUNE → GOA TRIP FOR 24 DEC" · READ BEFORE REASONING · WRITE AFTER ACTING · summarise · dedupe
- 01 WORKING · Context window · What the model sees right now · CONTEXT WINDOW · 200K TOKENS · system/tools/chat · full at 80% · Summarise old turns, keep recent ones · Claude · GPT · Gemini · READ 0 ms · LIVES 1 call · SCOPE per call
- 02 SESSION · Session store · Recent turns, auto-expiring · turns 6 of 11 · cart Pune + Goa · lang Hindi · EXPIRES IN 30:00 · Each new turn resets the 30-min timer · Redis · Valkey · < 1 ms · TTL 30 min · per chat
- 03 WORKFLOW · Checkpoint store · Resume a task after a crash · plan · search · hold · pay · done · Saved every step: no restart from zero · PostgresSaver · RedisSaver · ~1–5 ms · until done · per task
- 04 SEMANTIC · Vector database · Find past memories by meaning · "same as last time" cut-off 0.75 · Goa, Dec 2025 0.91 MATCH · Pune → Goa, 6E 0.84 MATCH · Kochi, 2024 0.52 DROP · Weak matches are dropped, not guessed · pgvector · Qdrant · Pinecone · 10–50 ms · months · per user
- 05 PROFILE · SQL / NoSQL profile · Exact facts per user · seat window · meal veg · trips 6 · VERSION v12 · Exact answers, no similarity search · Postgres · DynamoDB · 1–5 ms · account · per user
- 06 ARTIFACTS · Object / file store · Notes, docs and big outputs · preferences.md · goa-2025.md · itinerary.pdf · AGENT IS reading · Agent reads and edits notes like files · S3 · GCS · memory tool · 10s of ms · years · per user
- HOW LONG EACH MEMORY LIVES: 1 call · 30 min · 1 day · 1 week · 1 month · years · ROUTE EACH WRITE: new turn → Session · task step → Checkpoint · reusable fact → Vector · Profile · big output → Files
- 2026 MEMORY STACK SHELF: FRAMEWORKS LangGraph Store · Agents SDK · Claude memory · MEMORY LAYER Mem0 · Letta · Zep·Graphiti · MANAGED AgentCore Memory · Vertex Memory Bank · STORES Redis · pgvector · Qdrant · S3
- ท้าย: Keep hot memory next to the model, durable memory further out · scope every key by user_id · vendor docs, Nov 2026 · latencies typical

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `doesn't have "a memory". It has six` — ไม่ได้มีความจำเดียว มีหก
2. `Before reasoning, the agent READS` / `After acting, it WRITES back` — อ่านก่อนคิด เขียนกลับหลังทำ
3. `Scope every key by user_id or thread_id` — ผูกทุกคีย์กับผู้ใช้หรือเธรด

**อ้างตรง:** "Keep hot memory next to the model, durable memory further out."
**อ้างอิง:** oolooroo · Where AI Agent Memory Lives · oolooroo.io · November 2026
