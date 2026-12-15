---
title: Redis 10 งาน — เลือกโครงสร้างข้อมูลจากวิธีอ่านเขียน
source: Top 10 Redis Use Cases (infographic + post) — oolooroo (oolooroo.io / oolooroo.substack.com) — LinkedIn
source_date: unknown
captured: 2026-11-11
type: infographic
tags: [#system-design, #redis, #caching, #architecture, #AI-engineering]
related: [[2026-11-11-integration-architecture-design-for-failure]], [[2026-11-11-how-a-bank-works-interview]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-11-eea-part20-capability-maturity-coherence]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-12-ai-agent-context-types]], [[2026-11-17-event-driven-architecture-tech-lead]], [[2026-12-14-eight-caching-strategies]]
---

# Redis 10 งาน — เลือกโครงสร้างข้อมูลจากวิธีอ่านเขียน

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** Redis เป็นมากกว่า cache คือชุดโครงสร้างข้อมูลในหน่วยความจำที่ทำได้ 10 งาน ให้เริ่มจากถามว่าจะอ่านเขียนข้อมูลแบบไหน แล้วค่อยเลือกโครงสร้าง แต่ต้องรู้ด้วยว่าแต่ละงานพังได้ยังไง

**ภาพเปรียบ:** ไวท์บอร์ดกลางออฟฟิศ ใครเดินผ่านก็อ่านและเขียนได้ทันที เร็วกว่าเปิดตู้เอกสาร (database) มาก ไวท์บอร์ดแบ่งโซนตามงาน มีโน้ตที่ลบตัวเองเมื่อหมดเวลา (TTL) กระดานคะแนนทีมขาย (sorted set) ป้าย "ห้องประชุมไม่ว่าง" (lock) และรายการงานรอคิว (list) แต่ไวท์บอร์ดลบได้ ของที่ต้องเก็บเป็นหลักฐานยังต้องอยู่ในตู้เอกสาร (ภาพเปรียบ ใช้อธิบายกลไก)

**จำ 3 ข้อ**
1. **ถามวิธีอ่านเขียนก่อนเลือกโครงสร้าง** — 10 งานใช้ 7 โครงสร้าง: String (cache, rate limit, lock) · Hash (session, feature flag) · Sorted Set (leaderboard) · List (job queue) · Pub/Sub channel · Stream (analytics) · Vector (AI memory)
2. **ไวท์บอร์ดไม่ใช่ตู้เอกสาร** — Redis คือที่พักข้อมูลที่เร็ว ข้อมูลหมดอายุหรือหายได้ ความจริงของธุรกิจยังต้องอยู่ใน database
3. **รู้ว่าแต่ละงานพังยังไง** — Pub/Sub ส่งแล้วหายถ้าผู้รับไม่ออนไลน์ · lock ด้วย `SET NX PX` ไม่พอสำหรับงานที่ห้ามผิด · queue ด้วย `BRPOP` งานหายได้ถ้า worker ตายกลางทาง

**คำช่วยจำ:** "ถามวิธีอ่านก่อน · ไวท์บอร์ดไม่ใช่ตู้เอกสาร · รู้ว่ามันพังยังไง"

**ภาพรวมเป็นขั้นตอน:** ระบุงาน (เช่น นับครั้ง จัดอันดับ รอคิว) → ระบุ access pattern (อ่านด้วย key, เรียงคะแนน, ดึงจากหัวคิว, ค้นใกล้เคียง) → เลือกโครงสร้าง + คำสั่ง → ตั้ง TTL และขอบเขต → ถามว่าถ้าหาย/ซ้ำ/พังจะเกิดอะไร

**Think on Your Feet (60–90 วินาที)** — โครง: PREP (Point → Reason → Example → Point)
> **ประเด็น**คือ Redis ไม่ได้เป็นแค่ cache ครับ เป็นโครงสร้างข้อมูลในหน่วยความจำที่ใช้ได้อย่างน้อยสิบงาน
> **เหตุผล**คือแต่ละโครงสร้างเหมาะกับวิธีอ่านเขียนคนละแบบ อยากนับก็ใช้ counter อยากจัดอันดับก็ใช้ sorted set อยากมีคิวงานก็ใช้ list อยากเก็บความจำแชตบอตก็ใช้ vector index ทุกงานเร็วเพราะอยู่ในหน่วยความจำ
> **ตัวอย่าง** แอปธนาคารจำกัดการขอ OTP ได้ด้วย counter ต่อผู้ใช้ต่อนาที เกินเมื่อไหร่ gateway ปฏิเสธทันที ไม่ต้องไปถามฐานข้อมูลหลัก แต่ต้องรู้ข้อจำกัดด้วย เช่น pub/sub ส่งแล้วหายถ้าผู้รับไม่ออนไลน์ และ lock แบบง่ายไม่พอสำหรับงานเงิน
> **สรุป**คือ ให้ถามว่าเราจะอ่านเขียนข้อมูลแบบไหน แล้วเลือกโครงสร้างให้ตรง และอย่าลืมถามต่อว่าถ้ามันหายจะเป็นยังไง

**ทำพรุ่งนี้ได้เลย:** ถ้าองค์กรใช้ Redis อยู่ ให้ไล่ดูว่าใช้ทำงานไหนใน 10 ข้อ และงานไหนที่ถ้าข้อมูลใน Redis หายแล้วธุรกิจเสียหาย งานนั้นต้องมีแผนสำรอง

**⚠️ ข้อควรระวัง:** "ไม่ถึงหนึ่งมิลลิวินาที" และ "ranks millions live" เป็นตัวเลขทั่วไปที่ขึ้นกับระบบ อย่าอ้างเป็นตัวเลขรับประกัน · ใบอนุญาต Redis เปลี่ยนในปี 2024–2025 (ปัจจุบันเลือกได้ RSALv2 / SSPLv1 / AGPLv3) และมี Valkey เป็นทางเลือกแบบ BSD องค์กรต้องให้ฝ่ายกฎหมายดู

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- **คำถาม:** Redis ทำงานอะไรได้บ้างนอกจาก cache และควรเลือกใช้โครงสร้างไหนกับงานไหน
- **ทำไมสำคัญตอนนี้:** แอปที่คนไทยใช้ทุกวัน ทั้งแอปธนาคาร แคมเปญ flash sale และแชตบอต LINE OA ต้องรับโหลดพุ่งสูงในเวลาสั้น ๆ ขณะเดียวกันงาน AI ก็ต้องการที่เก็บความจำแชตและค้นหาเชิงความหมาย ทีมที่เข้าใจว่าเครื่องมือเดียวทำอะไรได้บ้าง จะลดจำนวนระบบที่ต้องดูแลได้ (ความเห็น)

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| วิศวกรส่วนใหญ่คิดว่า Redis เป็นแค่ cache | ก่อนเพิ่มระบบใหม่ (queue, lock service, vector DB) ให้ดูว่า Redis ที่มีอยู่ทำได้ไหม แต่ต้องดูข้อจำกัดด้วย |
| แต่ละงานคือโครงสร้างเดียว + คำสั่งเดียว | จริงสำหรับตัวอย่างพื้นฐาน งานจริงต้องมีเรื่อง TTL, ความทนทาน และการกันซ้ำเพิ่ม |
| rate limit ด้วย INCR + EXPIRE เป็น atomic จึงทนโหลด | INCR เป็น atomic แต่ INCR กับ EXPIRE เป็นสองคำสั่ง ถ้าไม่รวมเป็นชุดเดียว key อาจไม่หมดอายุ (อนุมาน จากพฤติกรรมคำสั่ง) |
| Pub/Sub เป็น fire-and-forget ผู้รับที่ออฟไลน์จะพลาด | ต้นฉบับบอกข้อจำกัดนี้เอง ถ้าข้อความห้ามหาย ใช้ Streams หรือ message broker |
| lock: มีหนึ่ง service ที่ชนะ และ expiry ปลด lock ถ้าผู้ชนะล่ม | expiry ก็ทำให้สองตัวทำงานพร้อมกันได้ ถ้าผู้ชนะแค่ช้าไม่ได้ล่ม |
| เลือกโครงสร้างจาก access pattern | หลักนี้ใช้ได้กับการออกแบบข้อมูลทุกแบบ ไม่ใช่แค่ Redis |

## หลักการสำคัญ
1. **access pattern มาก่อนเครื่องมือ** — รู้ว่าจะอ่านเขียนยังไง จึงรู้ว่าโครงสร้างไหนเร็วและง่าย
2. **ความเร็วมาจากหน่วยความจำ** — แลกกับขนาดที่จำกัดและข้อมูลที่หายได้
3. **TTL คือส่วนหนึ่งของการออกแบบ** — ข้อมูลชั่วคราวต้องมีอายุ ไม่อย่างนั้นหน่วยความจำเต็ม
4. **database ยังเป็นความจริง** — Redis เก็บสำเนาหรือสถานะชั่วคราว
5. **รู้รูปแบบการพังของแต่ละงาน** — หาย (pub/sub), ซ้อน (lock), ค้าง (queue), ทะลัก (rate limit)
6. **ลดระบบได้ แต่อย่าฝืน** — ถ้างานต้องการความทนทานสูง ใช้เครื่องมือที่ออกแบบมาเพื่องานนั้น

## เฟรมเวิร์ก
| # | งาน | โครงสร้าง | คำสั่ง | ได้อะไร | พังยังไง / ต้องระวัง |
|---|---|---|---|---|---|
| 1 | API response caching | String + TTL | GET · SET EX | ลดโหลด database | ข้อมูลเก่า, cache พร้อมกันหมดอายุ |
| 2 | Session storage | Hash + TTL | HSET · EXPIRE | app server แบบ stateless | Redis ล่ม = ทุกคนหลุด login |
| 3 | Rate limiting | String counter | INCR · EXPIRE | กันการใช้เกินและโหลดพุ่ง | fixed window ทะลักช่วงรอยต่อนาที, ต้องรวม INCR+EXPIRE เป็นชุดเดียว |
| 4 | Leaderboards | Sorted Set | ZADD · ZREVRANGE | จัดอันดับสด | ข้อมูลหายต้องสร้างใหม่จาก DB |
| 5 | Pub/Sub messaging | Channel | PUBLISH · SUBSCRIBE | กระจายข้อความทันที | at-most-once ผู้รับออฟไลน์พลาด |
| 6 | Distributed locks | String | SET NX PX | กันทำงานซ้อน | ไม่ปลอดภัยพอสำหรับงานที่ห้ามผิด ต้องมี fencing |
| 7 | Job queues | List | LPUSH · BRPOP | งานเบื้องหลังแบบ async | worker ตายหลังดึงงาน งานหาย |
| 8 | Real-time analytics | Stream | XADD · XREADGROUP | dashboard สด, consumer group | stream โตไม่หยุดถ้าไม่ตัด |
| 9 | Feature flags | Hash | HSET · HGET | เปิดปิดฟีเจอร์ไม่ต้อง deploy | ไม่มีประวัติว่าใครเปลี่ยน ถ้าไม่ทำเพิ่ม |
| 10 | AI chat memory | Vector index | FT.SEARCH KNN | ดึง context ให้ LLM | ข้อมูลส่วนบุคคลในแชต (PDPA) |

**วิธีจำแบบกลุ่ม** (ความเห็น)
- **เร่งความเร็ว:** cache, session
- **คุมการใช้งาน:** rate limit, lock, feature flag
- **ส่งต่องาน:** pub/sub, queue, stream
- **จัดอันดับและค้นหา:** leaderboard, vector

## วิเคราะห์ 5 มุม
### Business
- รับโหลดพุ่งช่วงแคมเปญได้โดยไม่ต้องขยาย database หลัก
- เปิดฟีเจอร์ทีละ 10% ลดความเสี่ยงการปล่อยของใหม่
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ระบบไม่ล่มช่วง flash sale และปล่อยฟีเจอร์ได้บ่อยขึ้น

### Process
- ทุกงานที่ใช้ Redis ต้องตอบได้ว่า "ถ้าข้อมูลหายจะกู้ยังไง"
- การเปลี่ยน feature flag ควรมีบันทึกและผู้อนุมัติ
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: incident จาก cache หรือ lock ลดลง

### Technology
- เลือก Redis vs message broker vs vector DB จากความทนทานที่งานต้องการ
- ต้องตั้ง persistence, replication และ memory limit ให้ตรงกับงาน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: จำนวนระบบที่ต้องดูแลลดลงโดยไม่เพิ่มความเสี่ยง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Redis | ฐานข้อมูลในหน่วยความจำแบบ key-value ที่มีโครงสร้างข้อมูลหลายแบบ | ไวท์บอร์ดกลางออฟฟิศ | ทำให้แอปเร็วและรับโหลดสูง | cache, session, queue | ใช้เป็นที่เก็บข้อมูลหลักโดยไม่มีแผนกู้ |
| TTL (Time to live) | อายุของ key หมดแล้วลบเอง | โน้ตที่ลบตัวเองเมื่อหมดเวลา | คุมขนาดหน่วยความจำและความสดของข้อมูล | session หมดอายุใน 30 นาที | ทุก key หมดอายุพร้อมกัน → database โดนถล่ม |
| Cache-aside | อ่าน cache ก่อน ถ้าไม่เจอค่อยอ่าน DB แล้วเขียนลง cache | ดูไวท์บอร์ดก่อน ไม่มีค่อยเปิดตู้แล้วจดไว้ | ลดโหลด DB | GET → miss → อ่าน DB → SET EX | ข้อมูลใน cache เก่ากว่า DB |
| Sorted set | ชุดข้อมูลที่ไม่ซ้ำและเรียงตามคะแนนเสมอ | กระดานคะแนนที่เรียงให้เองทุกครั้งที่อัปเดต | จัดอันดับแบบสด | leaderboard, top สินค้าขายดี | อันดับหายถ้าไม่มีข้อมูลต้นทาง |
| Distributed lock / Fencing token | กุญแจกันหลาย service ทำงานเดียวกันพร้อมกัน / เลขลำดับที่ปลายทางใช้ปฏิเสธคนถือกุญแจเก่า | ป้ายห้องประชุมไม่ว่าง + เลขคิวที่ห้องตรวจ | กันงานซ้อน | job สิ้นวันรันเครื่องเดียว | lock หมดอายุขณะงานยังไม่เสร็จ → สองตัวทำพร้อมกัน |
| Rate limiting (fixed window) | นับคำขอต่อช่วงเวลา เกินแล้วปฏิเสธ (HTTP 429) | บัตรคิวจำกัดต่อชั่วโมง | กันการใช้เกินและการโจมตี | จำกัดขอ OTP ต่อผู้ใช้ต่อนาที | ทะลักช่วงรอยต่อหน้าต่างเวลา |
| Redis Streams / Consumer group | log ของ event ที่เก็บไว้ อ่านต่อได้ และแบ่งงานให้หลาย consumer | สมุดบันทึกเหตุการณ์ที่หลายคนช่วยกันอ่าน | ข้อความไม่หายเมื่อผู้รับออฟไลน์ | event คลิก → dashboard | ไม่ตัดความยาว stream ใช้หน่วยความจำเพิ่มเรื่อย ๆ |
| Vector index / KNN | ดัชนีค้นหาข้อมูลที่ความหมายใกล้เคียงกันที่สุด k รายการ | หาโน้ตที่เนื้อหาใกล้กับคำถามที่สุด | ให้ LLM ได้ context ที่ถูก | ความจำแชตบอต, RAG | เก็บข้อมูลส่วนบุคคลจากแชตโดยไม่มีนโยบาย |

คำที่มีแล้ว: [[glossary#Idempotency]] — job queue และ lock ต้องคู่กับการกันซ้ำ · [[glossary#Event bus / Message broker]] — ถ้าข้อความห้ามหาย ใช้ broker หรือ Streams แทน Pub/Sub · [[glossary#Dead-letter queue (DLQ)]] — List queue ไม่มี DLQ ในตัว ต้องทำเอง

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** 9 ใน 10 งานไม่เกี่ยวกับ AI งานที่ 10 คือ Redis เป็นที่เก็บความจำให้ AI (ความเห็น)

| งาน | AI เกี่ยวไหม | หมายเหตุ |
|---|---|---|
| AI chat memory / RAG | เกี่ยวโดยตรง | ต้องมีนโยบายเก็บและลบข้อมูลแชตตาม PDPA |
| semantic cache (cache คำตอบ LLM ตามความหมาย) | เกี่ยว | ลดค่าใช้จ่าย LLM แต่คำตอบอาจไม่ตรงบริบท (อนุมาน) |
| rate limit การเรียก LLM | เกี่ยว | ใช้ counter แบบงานที่ 3 คุมงบและโควตา |
| เลือกโครงสร้างให้ระบบ | AI ช่วยแนะนำได้ | คนต้องตัดสินเรื่องความทนทานเอง |

- **สัญญาณว่าใช้ผิดทาง:** เก็บประวัติแชตลูกค้าไม่มีวันหมดอายุ, ใช้ semantic cache กับคำถามที่คำตอบขึ้นกับข้อมูลส่วนตัว

## มุมวิพากษ์
- **"single-threaded" ในภาพ:** Redis ประมวลผลคำสั่งบนเธรดหลัก จึงทำให้คำสั่งเดี่ยวเป็น atomic แต่รุ่นใหม่ใช้เธรดเพิ่มสำหรับ I/O แล้ว (⚠️ ยังไม่ได้ตรวจรายละเอียด)
- **ทำให้ดูง่ายเกินจริง:** "โครงสร้างเดียว + คำสั่งเดียว" ข้ามเรื่อง persistence, replication, failover และหน่วยความจำ ซึ่งเป็นที่มาของ incident จริง
- **lock คือจุดอันตรายที่สุดในรายการ:** มีข้อถกเถียงระหว่าง Martin Kleppmann กับผู้สร้าง Redis ว่า lock บน Redis ปลอดภัยแค่ไหน งานที่ห้ามผิด เช่น ตัดเงิน ควรใช้ fencing token หรือระบบ consensus
- **ใบอนุญาตและทางเลือก:** องค์กรต้องเลือกระหว่าง Redis (tri-license) กับ Valkey ซึ่ง cloud provider หลายรายหันไปใช้
- **ข้อดี:** วิธีคิด "ระบุ access pattern ก่อนเลือกโครงสร้าง" ใช้ได้ทั่วไป และตารางท้ายภาพช่วยจำได้ดี

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| จัดประเภทงานที่ใช้ Redis เป็น "หายได้" กับ "หายไม่ได้" | tech lead + architect | จัดผิด · ไม่ทำ = ข้อมูลสำคัญหายตอน restart | % งานที่มีแผนกู้คืน |
| ใช้ Streams หรือ broker แทน Pub/Sub กับข้อความสำคัญ | integration architect | ซับซ้อนขึ้น · ไม่ทำ = ข้อความหายเงียบ | จำนวนข้อความที่หาย (ต้องวัด baseline ก่อน) |
| ห้ามใช้ Redis lock อย่างเดียวกับธุรกรรมเงิน | หัวหน้าทีม payment | ต้องแก้ระบบเพิ่ม · ไม่ทำ = ตัดเงินซ้อน | จำนวนธุรกรรมซ้ำ |
| ตั้งนโยบาย TTL และลบข้อมูลแชตใน AI memory | DPO + เจ้าของแชตบอต | ความจำสั้นลง · ไม่ทำ = ผิด PDPA | % key ที่มี TTL |

- **ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** แคมเปญ 11.11 ของค้าปลีกไทย ใช้ cache หน้าราคาสินค้า (1), จำกัดการกดสั่งต่อผู้ใช้ต่อนาทีเพื่อกันบอต (3), ใช้ queue ส่งอีเมลยืนยัน (7) และเปิดหน้าโปรโมชันใหม่ด้วย feature flag ทีละ 10% (9) แต่การตัดสต็อกจริงต้องทำที่ระบบหลัก (เช่น SAP หรือ order DB) ไม่ใช่ตัวเลขใน Redis

**คำถามสำหรับที่ประชุม (รีวิว system design)**
1. ถ้า Redis restart ตอนนี้ งานไหนเสียหาย
2. lock ตัวไหนคุมงานที่ห้ามทำซ้ำ และมี fencing หรือ idempotency ไหม
3. ข้อความไหนวิ่งผ่าน Pub/Sub ที่จริง ๆ แล้วห้ามหาย
4. ใช้ Redis หรือ Valkey และฝ่ายกฎหมายรับรู้เรื่องใบอนุญาตหรือยัง

## เล่าต่อ
**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): ทำไม Redis เร็ว → ตอบ: ข้อมูลอยู่ในหน่วยความจำ และคำสั่งถูกประมวลผลทีละคำสั่งบนเธรดหลัก จึงไม่ต้องรอดิสก์และไม่ต้องจัดการล็อกภายในมาก
- ถาม (ท้าทาย): ใช้ Redis แทน Kafka หรือ RabbitMQ ได้ไหม → ตอบ: งานเล็กหรือข้อความที่หายได้ใช้ได้ ถ้าต้องการเก็บนาน ส่งซ้ำได้ และมี DLQ ครบ broker เฉพาะทางเหมาะกว่า
- ถาม (ท้าทาย): lock บน Redis ปลอดภัยไหม → ตอบ: พอสำหรับกันงานซ้อนที่ซ้ำได้ไม่เสียหาย ถ้าเป็นงานเงินต้องมี fencing token หรือ idempotency ที่ปลายทาง
- ถาม (เริ่มยังไง): ทีมควรเริ่มใช้งานไหนก่อน → ตอบ: cache กับ rate limit ได้ผลเร็วและเสี่ยงต่ำ เพราะข้อมูลหายก็สร้างใหม่ได้

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: หลักเลือกโครงสร้างใน Redis คืออะไร → ตอบ: ระบุ access pattern ก่อน แล้วเลือกโครงสร้างที่ตรงกับวิธีอ่านเขียน
2. ถาม: งานไหนใช้ Sorted Set และทำไม → ตอบ: leaderboard เพราะเรียงตามคะแนนให้เองทุกครั้งที่อัปเดต
3. ถาม: ข้อจำกัดของ Pub/Sub คืออะไร และใช้อะไรแทน → ตอบ: at-most-once ผู้รับออฟไลน์พลาด ถ้าห้ามหายใช้ Streams หรือ message broker
4. ถาม: ทำไม `SET NX PX` ไม่พอสำหรับงานเงิน → ตอบ: lock หมดอายุได้ขณะงานยังไม่เสร็จหรือเมื่อ failover ทำให้สองตัวทำพร้อมกัน ต้องมี fencing token หรือ idempotency
5. ถาม: ทำไม Redis ไม่ควรเป็นความจริงของธุรกิจ → ตอบ: ข้อมูลอยู่ในหน่วยความจำ หมดอายุหรือหายได้ database ยังต้องเป็นแหล่งข้อมูลหลัก

## เชื่อมโยง
- [[2026-11-11-integration-architecture-design-for-failure]] — Pub/Sub, queue และ lock ใน Redis ต้องคิดเรื่องทางพังแบบเดียวกัน: ข้อความหาย ซ้ำ และพังครึ่งทาง
- [[2026-11-11-how-a-bank-works-interview]] — session, rate limit OTP และ cache ในช่องทางดิจิทัลของธนาคาร ส่วนยอดเงินจริงอยู่ใน core banking ไม่ใช่ Redis
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — AI chat memory ต้องมีนโยบายข้อมูลก่อนขยายจาก pilot ไปใช้กับลูกค้าจริง
- [[2026-11-11-eea-part20-capability-maturity-coherence]] — Redis ที่ทีมกลางดูแลให้ทุกทีมใช้ร่วม ดีกว่าแต่ละทีมตั้ง cache และ queue ของตัวเอง
- **[[2026-11-11-multi-agent-orchestration-vs-swarm]]:** blackboard / shared context ของ agent ต้องคิดเรื่องความสดและการเขียนทับแบบเดียวกับ Redis
- **[[2026-11-12-ai-agent-context-types]]:** AI chat memory และ session คือ historical/dynamic context ที่ต้องมี TTL
- [[2026-11-17-event-driven-architecture-tech-lead]] — Redis Streams / pub-sub เป็นทางเลือก broker ขนาดเล็ก
- [[2026-12-14-eight-caching-strategies]] — สิบวิธีใช้ Redis

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** oolooroo.io · oolooroo.substack.com (ท้ายภาพ)

**หัวบน:** SYSTEM DESIGN · REDIS — EVERY ENGINEER SHOULD KNOW
**ชื่อเรื่อง:** Top 10 Redis Use Cases
**ศูนย์กลาง:** Redis — single-threaded (วงล้อหลายสี)

#### ฝั่งซ้าย (1–5)
1. **USE CASE 01 · STRING + TTL — API Response Caching:** Client → API → Redis Cache → Database · `GET · SET EX` — cuts database load
2. **USE CASE 02 · HASH + TTL — Session Storage:** User → Web App → Session Store · `HSET · EXPIRE` — stateless app servers
3. **USE CASE 03 · STRING · INCR — Rate Limiting:** Client → Redis Counter → API Gateway · `INCR · EXPIRE` — stops abuse and spikes
4. **USE CASE 04 · SORTED SET — Real-Time Leaderboards:** Game / App → Sorted Set → Live Ranks · `ZADD · ZREVRANGE` — ranks millions live
5. **USE CASE 05 · PUB/SUB CHANNEL — Pub/Sub Messaging:** Publisher → Redis Pub/Sub → Subscribers · `PUBLISH · SUBSCRIBE` — real-time fan-out

#### ฝั่งขวา (6–10)
6. **USE CASE 06 · STRING · NX — Distributed Locks:** Service A, Service B → Redis Lock → Lock Acquired · `SET NX PX` — no race conditions
7. **USE CASE 07 · LIST — Job Queues:** App → Redis Queue → Jobs → Worker · `LPUSH · BRPOP` — async background work
8. **USE CASE 08 · STREAM — Real-Time Analytics:** Events → Redis Streams → Dashboard · `XADD · XREADGROUP` — live metrics
9. **USE CASE 09 · HASH — Feature Flags:** Deploy → Redis Config → Application · `HSET · HGET` — toggle, no redeploy
10. **USE CASE 10 · VECTOR INDEX — AI Chat Memory:** LLM App → Vector Store → Recall → Context · `FT.SEARCH KNN` — context for LLMs

#### แถบล่าง: THE DATA STRUCTURE BEHIND EACH JOB — pick by access pattern
| โครงสร้าง | ใช้ในงาน |
|---|---|
| STRING | 1 · 3 · 6 |
| HASH | 2 · 9 |
| SORTED SET | 4 |
| LIST | 7 |
| CHANNEL | 5 |
| STREAM | 8 |
| VECTOR | 10 |

**การจัดกลุ่มในภาพ:** สีกล่องจับคู่กับสีแถบโครงสร้างด้านล่าง (แดง = String/Hash ช่วงต้น, ส้ม = Sorted Set/Channel, เขียว = List, ฟ้าเข้ม = Stream, น้ำเงิน = Vector) ใช้ให้ผู้อ่านโยงงานกับโครงสร้างได้ (อนุมาน)

### โครงสร้างภาพ
- **ประเภทโครง:** ตาราง 2 คอลัมน์ 10 ช่องรอบศูนย์กลาง + ตารางสรุปด้านล่าง
- **ความสัมพันธ์:** แต่ละงานเป็นอิสระต่อกัน เชื่อมกันด้วยโครงสร้างข้อมูลที่ใช้
- **ลำดับการอ่าน:** ซ้าย 1–5 → ขวา 6–10 → แถบโครงสร้างด้านล่าง
- **ข้อความสำคัญ:** "pick by access pattern" ที่มุมขวาของแถบล่าง

**สิ่งที่ภาพเพิ่มจากข้อความ:** ตารางสรุปว่าโครงสร้างไหนใช้ในงานไหน (String ใช้ 3 งาน, Hash 2 งาน) และคำว่า "single-threaded" ที่ศูนย์กลาง ส่วนโพสต์เพิ่มข้อจำกัดที่ภาพไม่มี เช่น Pub/Sub เป็น fire-and-forget และตัวอย่างเกิน 100 ครั้งตอบ 429

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Pub/Sub เป็น fire-and-forget ผู้รับออฟไลน์พลาด | ✅ ยืนยัน — Redis docs ระบุ at-most-once ส่วน Streams รองรับ at-least-once | ต้นทาง: [Redis docs — Pub/Sub](https://redis.io/docs/latest/develop/pubsub/) |
| `SET NX PX` ให้ service เดียวชนะ ไม่มี race condition | ⚠️ จริงบางส่วน — node เดียวพอสำหรับงานที่ซ้ำได้ แต่ failover หรือ lock หมดอายุทำให้สองตัวถือ lock ได้ งานที่ห้ามผิดต้องมี fencing token | ต้นทาง: [Redlock (antirez)](https://redis.antirez.com/fundamental/redlock.html); แหล่งรอง: [Distributed locks & the Redlock controversy](https://themainthread.beehiiv.com/p/distributed-locks-patterns-pitfalls-and-the-redlock-controversy) |
| Redis 8 มี vector search / Query Engine ในรุ่น open source | ✅ ยืนยัน (vector sets ยังเป็น beta) | สื่อ: [InfoQ](https://www.infoq.com/news/2025/05/redis-agpl-license) |
| ใบอนุญาต Redis: RSALv2 / SSPLv1 / AGPLv3 ตั้งแต่ Redis 8; Valkey (BSD) เป็น fork ใต้ Linux Foundation | ✅ ยืนยัน | สื่อ: [InfoWorld](https://infoworld.com/article/3975620/redis-bets-big-on-an-open-source-return.html), [Redis — What is Valkey](https://redis.io/blog/what-is-valkey/) |
| rate limit ด้วย INCR + EXPIRE เป็น atomic | ⚠️ INCR เป็น atomic แต่คู่ INCR+EXPIRE ต้องรวมเป็นชุดเดียว (MULTI หรือ script) ไม่อย่างนั้น key อาจไม่หมดอายุ | อนุมานจากพฤติกรรมคำสั่ง ยังไม่ได้เปิดหน้า docs ของ INCR |
| ZADD/ZINCRBY เป็น O(log N); ZREVRANGE ยังใช้ได้ (รุ่นใหม่แนะนำ ZRANGE … REV) | ⚠️ ยังไม่ได้ตรวจในรอบนี้ | — |
| cache hit กลับมาไม่ถึง 1 มิลลิวินาที | ⚠️ ตัวเลขทั่วไป ขึ้นกับเครือข่ายและขนาดข้อมูล | — |

### แหล่งอ้างอิง
- oolooroo, "Top 10 Redis Use Cases" — infographic + โพสต์ LinkedIn (ไม่ทราบวันที่)
- Redis docs — Pub/Sub: https://redis.io/docs/latest/develop/pubsub/
- Redlock — https://redis.antirez.com/fundamental/redlock.html
- InfoQ / InfoWorld — Redis 8 กับใบอนุญาต AGPLv3 (2025)
