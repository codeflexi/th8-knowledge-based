---
title: แปดกลยุทธ์ caching — คำขอเดียว แปดวิธี
source: Infographic + post "8 caching strategies — one request, 8 ways" โดย AI Coach John (ProITBridge)
source_date: 2026-12
captured: 2026-12-14
type: image + post
tags: [#caching, #system-design, #redis, #performance]
related: [[2026-11-11-redis-ten-use-cases]], [[2026-12-08-ai-agent-eight-layer-stack]]
---

# แปดกลยุทธ์ caching — คำขอเดียว แปดวิธี

**Replica TH8 theme:** [2026-12-14-eight-caching-strategies-th8.html](../assets/2026-12-14-eight-caching-strategies-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-eight-caching-strategies-th8.html)

**Infographic:** [2026-12-14-eight-caching-strategies-infographic.html](../assets/2026-12-14-eight-caching-strategies-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-14-eight-caching-strategies-infographic.html)

## คำถาม
เมื่อจะใส่ cache หน้าฐานข้อมูล ควรอ่านอย่างไร เขียนอย่างไร และทำให้ข้อมูลสดอยู่อย่างไร แต่ละแบบเสี่ยงอะไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** ร้านค้าออนไลน์แห่งหนึ่งช่วง 11.11 หน้าสินค้า #42 ถูกเปิดหลายหมื่นครั้งต่อนาที ฐานข้อมูลเริ่มช้า ทีมใส่ Redis เป็น cache แต่ตอนแม่ค้าเปลี่ยนราคาเป็น 19 ดอลลาร์ ลูกค้าบางคนยังเห็นราคาเก่า

**แก่น:** ภาพใช้คำขอเดียวกันสองแบบ อ่าน `GET product #42` และเขียน `UPDATE price #42 → $19` แล้ววาดลำดับ App → Cache → DB ของแปดกลยุทธ์ แบ่งสามกลุ่ม:
- **อ่าน:** cache-aside (แอปเช็ก cache ถ้าไม่มีไปอ่าน DB แล้วเติม cache · ค่าเริ่มต้นของแอปที่อ่านมาก · เสี่ยง: อ่านครั้งแรกช้า) · read-through (cache ไปอ่าน DB เอง · โค้ดแอปง่าย · เสี่ยง: cache ต้องรู้จัก DB) · refresh-ahead (เติมก่อนหมดอายุ · สำหรับ key ฮิตที่คาดได้ · เสี่ยง: อาจเติม key ที่ไม่มีใครใช้)
- **เขียน:** write-through (เขียน cache และ DB พร้อมกัน · เมื่อการอ่านต้องสด · เสี่ยง: เขียนช้าลง) · write-back (เขียน cache ก่อน ค่อยลง DB · งานเขียนมาก · เสี่ยง: ข้อมูลหายถ้า cache ล่ม) · write-around (เขียนตรง DB ข้าม cache · ข้อมูลที่ไม่ค่อยถูกอ่านซ้ำ · เสี่ยง: อ่านครั้งถัดไป miss)
- **ความสดและขนาด:** TTL expiry (หมดอายุใน 60 วินาที · ยอมเก่าได้นิดหน่อย · เสี่ยง: เก่าได้ถึง 60 วินาที) · eviction แบบ LRU (ไล่ key ที่ไม่ได้ใช้นานที่สุดเมื่อหน่วยความจำเต็ม · เสี่ยง: key ฮิตถูกไล่ = miss)

ข้อสรุปของผู้เขียน: แอปส่วนใหญ่เริ่มที่ cache-aside + TTL แล้วค่อยเพิ่มแบบอื่น

### 3 เรื่องที่ต้องจำ
1. **การอ่านกับการเขียนเลือกแยกกัน** — ในฉาก: หน้าสินค้าใช้ cache-aside ส่วนการเปลี่ยนราคาใช้ write-through เพื่อให้ราคาใหม่เห็นทันที
2. **ทุกแบบแลกความสดกับความเร็ว** — TTL 60 วินาทีหมายถึงลูกค้าอาจเห็นราคาเก่าได้ถึงหนึ่งนาที ต้องถามธุรกิจว่ายอมได้ไหม
3. **write-back เร็วที่สุดแต่เสี่ยงที่สุด** — ถ้า cache ล่มก่อนลง DB ข้อมูลหาย ไม่เหมาะกับราคาหรือคำสั่งซื้อ

### เล่าต่อใน 1 นาที
cache คือที่เก็บข้อมูลไว้ใกล้ ๆ ให้อ่านเร็ว แต่ต้องตัดสินสามเรื่อง อ่านอย่างไร เขียนอย่างไร และข้อมูลเก่าได้แค่ไหน แบบที่ใช้บ่อยที่สุดคือแอปเช็ก cache ก่อน ถ้าไม่มีค่อยไปฐานข้อมูลแล้วเก็บไว้ พร้อมตั้งเวลาหมดอายุ แบบอื่นเพิ่มเมื่อมีเหตุ เช่นราคาต้องสดทันทีก็เขียนผ่าน cache พร้อมกัน ทุกแบบมีความเสี่ยงของตัวเอง

### ทำพรุ่งนี้
เลือกข้อมูลที่ cache อยู่หนึ่งตัว ถามเจ้าของธุรกิจว่า "เก่าได้นานสุดกี่วินาที" แล้วเทียบกับ TTL ที่ตั้งจริง

## เจาะลึก
### ภาพในหนึ่งตาราง
| # | กลยุทธ์ | ใช้เมื่อ | เสี่ยง |
|---|---|---|---|
| 1 | Cache-aside (lazy loading) | แอปที่อ่านมาก (ค่าเริ่มต้น) | อ่านครั้งแรกช้า |
| 2 | Read-through | อยากให้โค้ดแอปง่าย | cache ต้องรู้จัก DB |
| 3 | Refresh-ahead | key ฮิตที่คาดได้ | อาจเติม key ที่ไม่ได้ใช้ |
| 4 | Write-through | การอ่านต้องสด | เขียนช้าลง |
| 5 | Write-back (write-behind) | งานเขียนมาก | ข้อมูลหายถ้า cache ล่ม |
| 6 | Write-around | ข้อมูลไม่ค่อยถูกอ่านซ้ำ | อ่านครั้งถัดไป miss |
| 7 | TTL expiry (60 s) | ยอมเก่าได้นิดหน่อย | เก่าได้ถึง 60 วินาที |
| 8 | Eviction (LRU) | หน่วยความจำจำกัด | key ฮิตถูกไล่ = miss |

### ต้นฉบับพูด vs เราตีความ
- **ต้นฉบับ:** Redis และ PostgreSQL เป็นเครื่องมือตัวอย่าง ภาพเป็นตัวอย่างประกอบ
- **(ความเห็น):** สำหรับระบบ AI แนวคิดเดียวกันใช้กับ semantic cache ของคำตอบ LLM ได้ คำถามเรื่อง "เก่าได้นานแค่ไหน" ยังเป็นคำถามธุรกิจ

### มุมวิพากษ์
- ภาพไม่พูดถึง cache stampede (คำขอจำนวนมากพร้อมกันตอน key หมดอายุ) และการลบ cache เมื่อข้อมูลเปลี่ยน (invalidation)
- แปดแบบไม่ใช่ทางเลือกที่แยกกันขาด หลายแบบใช้ร่วมกัน (เช่น cache-aside + TTL + LRU)

### นำไปใช้
- **ทีม backend** · ตัดสินกลยุทธ์อ่าน/เขียนต่อชนิดข้อมูล · วัด hit rate และ latency p95 (ต้องวัดก่อน)
- **เจ้าของธุรกิจ** · ตัดสินว่าข้อมูลแต่ละชนิดเก่าได้นานแค่ไหน · วัดจำนวนเรื่องร้องเรียนราคาไม่ตรง

### คนฟังอาจถาม
1. เริ่มแบบไหน → cache-aside + TTL ตามที่ผู้เขียนแนะนำ
2. ราคาสินค้าควรใช้ TTL ไหม → ใช้ได้ถ้ายอมเก่าได้ ถ้าไม่ได้ ใช้ write-through หรือลบ key เมื่อแก้ราคา

## อภิธานศัพท์
| คำ | ความหมาย |
|---|---|
| Cache-aside | แอปเช็ก cache ก่อน ถ้าไม่มีอ่าน DB แล้วเก็บลง cache เอง |
| Write-back | เขียนลง cache ก่อน แล้วค่อยทยอยเขียนลงฐานข้อมูลภายหลัง |
| TTL (time to live) | เวลาที่ข้อมูลอยู่ใน cache ก่อนหมดอายุ |
| LRU eviction | เมื่อหน่วยความจำเต็ม ไล่ข้อมูลที่ไม่ได้ใช้นานที่สุดออก |

## ทบทวนความจำ
1. แปดกลยุทธ์แบ่งเป็นกี่กลุ่ม → สาม: อ่าน · เขียน · ความสดและขนาด
2. ค่าเริ่มต้นของแอปที่อ่านมาก → cache-aside
3. แบบไหนเสี่ยงข้อมูลหายถ้า cache ล่ม → write-back
4. TTL 60 วินาทีเสี่ยงอะไร → ข้อมูลเก่าได้ถึง 60 วินาที
5. ผู้เขียนแนะนำเริ่มที่อะไร → cache-aside + TTL

## เชื่อมโยง
- [[2026-11-11-redis-ten-use-cases]] — สิบวิธีใช้ Redis
- [[2026-12-08-ai-agent-eight-layer-stack]] — cache/router ใน agent stack

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้อความ | สถานะ | แหล่ง |
|---|---|---|
| นิยามแปดกลยุทธ์ตรงกับความหมายมาตรฐานในวงการ | ⚠️ ไม่ได้ค้นในรอบนี้ (ความรู้ทั่วไปด้าน system design) | — |

## ถ้อยคำจากต้นฉบับ
- ชื่อ: "8 caching strategies — one request, 8 ways" · ตัวอย่าง: read GET product #42 · write UPDATE price #42 → $19 · App / Cache / DB
- Reading: 1 Cache-aside (lazy loading) — read-heavy apps (the default) — risk: first read is slow · 2 Read-through — simple app code — risk: cache must know the DB · 3 Refresh-ahead — predictable hot keys — risk: may refresh unused keys
- Writing: 4 Write-through — reads must be fresh — risk: slower writes · 5 Write-back (write-behind) — write-heavy — risk: data loss if cache dies · 6 Write-around — data rarely re-read — risk: next read misses
- Freshness & size: 7 TTL expiry (60 s) — a little stale is OK — risk: stale for up to 60 s · 8 Eviction (LRU) — memory is limited — risk: evicted hot key = miss
- "Most apps start with cache-aside + TTL, then add the rest." · "Redis and PostgreSQL shown as example tools. Example illustrative."
