---
title: Adaptive backfill — กู้เฉพาะข้อมูลที่หาย โดยให้ agent เลือกวิธี แต่ให้ด่านและระบบอื่นคุม
source: Infographic "AI-Driven Adaptive Backfill Architecture" + LinkedIn post "Why Reprocess Everything When Only Some Data Is Missing?" — ผู้เขียนไม่ระบุในภาพ (แนบโดยผู้ใช้)
source_date: unknown
captured: 2026-12-13
type: infographic
tags: [#data-engineering, #data-quality, #agentic-AI, #guardrails]
related: [[2026-12-13-agent-reasoning-vs-privileged-execution]], [[2026-12-13-right-ai-for-the-right-problem]], [[2026-12-04-data-stack-one-order-journey]], [[2026-12-13-defense-in-depth-autonomous-agents]], [[2026-12-13-lakehouse-delta-lake-transaction-layer]], [[2026-12-16-testing-data-pipelines-seven-layers]]
---

# Adaptive backfill — กู้เฉพาะข้อมูลที่หาย โดยให้ agent เลือกวิธี แต่ให้ด่านและระบบอื่นคุม

**Replica TH8 theme:** [2026-12-13-adaptive-backfill-th8.html](../assets/2026-12-13-adaptive-backfill-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-adaptive-backfill-th8.html)

**Infographic:** [2026-12-13-adaptive-backfill-infographic.html](../assets/2026-12-13-adaptive-backfill-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-adaptive-backfill-infographic.html)

## คำถาม
pipeline ส่งข้อมูลไปไม่ครบ ควรรันใหม่ทั้งหมด หรือกู้เฉพาะส่วนที่หาย และถ้าจะให้ AI ช่วยตัดสิน ต้องคุมอย่างไรไม่ให้ AI สั่งรันงานใหญ่เกินจำเป็น

## เข้าใจใน 2 นาที
**ฉาก (จากโพสต์ต้นฉบับ):** pipeline ย้ายข้อมูล 1,000,000 แถวจาก PostgreSQL ไป Google BigQuery แล้วสะดุดกลางทาง ข้อมูลหายไป 5,000 แถว ถ้ารันใหม่ทั้งหมดต้องประมวลผล 200 เท่าของส่วนที่หาย เสียเงิน cloud และเวลา ผู้เขียนเสนอให้ agent ดูหลักฐานจากการกระทบยอด (reconciliation) แล้วเลือกวิธีกู้ที่เล็กที่สุดที่พอ: หายเป็นรายแถว → กู้เฉพาะแถว · หายทั้ง partition → backfill เฉพาะช่วงเวลา · เสียหายเป็นวงกว้าง → backfill ทั้งหมดแต่ต้องมีคนอนุมัติ · ข้อมูลครบอยู่แล้ว → ไม่ต้องทำอะไร

**แก่น:** แยกสามหน้าที่ออกจากกัน — agent **ตัดสิน** ว่ากู้แค่ไหน · SQLMesh **ลงมือ** backfill ผ่าน Python API หลังผ่านด่าน policy · Dagster **เฝ้าดู** แยกต่างหาก บันทึก log และแจ้งเตือน โดยไม่มีสิทธิ์แก้ข้อมูล แต่ละส่วนมีตัวตนและสิทธิ์ของตัวเองเท่าที่จำเป็น และหลังกู้ต้องตรวจซ้ำกับต้นทางทุกครั้ง

### 3 เรื่องที่ต้องจำ
1. **กู้เท่าที่หาย เลือกจากหลักฐาน** — เทียบคีย์ ต้นทาง/CDC จำนวน hash และความครบ โดยใช้ขอบเขต batch เดียวกัน ได้เป็นหลักฐานการกู้: ID หรือช่วงคีย์ที่หาย · partition ที่กระทบ · ความถูกต้องและประมาณต้นทุน แล้วจึงเลือกสี่ทาง ในฉาก: 5,000 แถวที่หาย ถ้ากระจายเป็นรายแถวก็กู้เฉพาะแถว ไม่ต้องแตะอีก 995,000 แถว
2. **agent เสนอ ด่านตัดสิน** — คำขอทุกครั้งผ่าน trusted Python adapter ที่ตรวจตัวตนของ runtime · อนุญาตเฉพาะ tool/model ที่อยู่ในรายการ · จำกัดช่วงคีย์และวันที่ · จำกัดต้นทุน · ล็อกไม่ให้รันซ้อน · คำขอที่ไม่ถูกต้องถูกปฏิเสธ · backfill กว้างหรือกระทบสูงต้องมีคนอนุมัติ ในฉาก: ถ้า agent เสนอ full backfill ทั้งที่หลักฐานบอกหายแค่ 0.5% ด่านควรหยุดและส่งคน
3. **ผู้เฝ้าดูไม่ใช่ผู้ลงมือ และสิทธิ์แยกขาด** — Dagster อ่านอย่างเดียว ตรวจ timeout และเหตุการณ์ที่หาย ส่งแจ้งเตือนทาง email, Teams หรือ Slack · Python → SQLMesh รันในโปรเซสเดียวกัน ไม่มี API key ทางเครือข่ายให้รั่ว · SQLMesh → BigQuery ใช้ credential อายุสั้นและสิทธิ์เฉพาะ dataset ที่ต้องใช้ · Dagster → event store ใช้ตัวตนแยกแบบอ่านอย่างเดียว ในฉาก: ถ้าการกู้ผิดพลาด ความเสียหายถูกจำกัดอยู่ใน dataset เดียว

### เล่าต่อใน 1 นาที
"ข้อมูลล้านแถวหายไปห้าพันแถว ไม่จำเป็นต้องรันใหม่ทั้งล้าน สถาปัตยกรรมนี้กระทบยอดต้นทางกับปลายทางก่อน แล้วให้ agent เลือกวิธีที่เล็กที่สุด: กู้รายแถว กู้ทั้ง partition กู้ทั้งหมดโดยมีคนอนุมัติ หรือไม่ทำอะไรถ้าข้อมูลครบ แต่ agent ไม่ได้ลงมือเอง คำขอผ่านด่าน policy ก่อน แล้ว SQLMesh เป็นคนรัน ส่วน Dagster เฝ้าดูอยู่ข้างนอก อ่านอย่างเดียว แต่ละตัวมีสิทธิ์แค่ที่จำเป็น และหลังกู้ต้องกระทบยอดซ้ำทุกครั้ง"

### ทำพรุ่งนี้
ดู runbook การกู้ pipeline ของทีม ถามว่า "ครั้งล่าสุดที่ข้อมูลหาย เรารันใหม่ทั้งหมดหรือเฉพาะส่วน และใครเป็นคนตัดสิน"

## เจาะลึก

### สามโซนในภาพ
| โซน | ส่วนประกอบ | หน้าที่ |
|---|---|---|
| 01 Data plane | PostgreSQL (ต้นทาง อ่านอย่างเดียวเพื่อกระทบยอด) → BigQuery (raw/staged + model) → Reconciliation → Recovery evidence · Post-recovery validation | หาว่าอะไรหาย และตรวจผลหลังกู้ |
| 02 Recovery control plane | AI agent (ตัดสินขอบเขต) → Security & policy gate → Selective / Interval / Full → SQLMesh native Python API → Recovery outcome | ตัดสินและลงมือภายใต้ policy |
| 03 Observability | Event/audit store → Dagster (read-only monitor) → Alerts & escalation | บันทึกและเตือน แยกจากการลงมือ |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Dagster observes; it does not execute | แยกผู้ตรวจออกจากผู้ทำ หลักเดียวกับ maker-checker ในงานบัญชี (อนุมาน) |
| No action when source and target agree | การ "ไม่ทำอะไร" เป็นผลลัพธ์ที่ต้องออกแบบไว้ ไม่ใช่ข้อยกเว้น |
| Validation result feeds the next agent decision; failed validation escalates | มีวงป้อนกลับ แต่จำนวนรอบควรมีเพดาน ไม่อย่างนั้น agent อาจกู้วนไม่จบ (ความเห็น) |

### มุมวิพากษ์
- **ส่วนตัดสินดูเป็นกฎได้เกือบทั้งหมด** — ตารางสี่ทาง (รายแถว · partition · ทั้งหมด · ไม่ทำ) เขียนเป็นเงื่อนไขจากหลักฐานกระทบยอดได้ agent น่าจะคุ้มเฉพาะเคสกำกวม เช่น แยกว่าข้อมูลหายเพราะต้นทางผิดหรือ pipeline ผิด (ความเห็น เทียบ [[2026-12-13-right-ai-for-the-right-problem]])
- ภาพเป็นข้อเสนอสถาปัตยกรรม ("proposed architecture") ไม่มีตัวเลขผลลัพธ์จริง
- การกระทบยอดต้องใช้ขอบเขต batch เดียวกันทั้งสองฝั่ง ไม่อย่างนั้นข้อมูลที่ยังมาไม่ถึงจะถูกนับว่าหาย ภาพเขียนไว้แล้ว แต่เป็นจุดที่พลาดบ่อย
- ข้อดี: ตัวตนและสิทธิ์สามเส้นในแถบล่างเป็นแม่แบบที่ใช้กับ agent งานข้อมูลอื่นได้

### นำไปใช้
- **Data engineering lead** · ตัดสินเกณฑ์ว่าเมื่อไรต้องมีคนอนุมัติ (เช่น เกินกี่ partition หรือกี่บาท) · วัดปริมาณข้อมูลที่ประมวลผลซ้ำต่อเหตุการณ์ (ต้องวัดก่อน)
- **Platform / security** · ตัดสินตัวตนและสิทธิ์ของแต่ละส่วน · วัดจำนวน credential อายุยาวที่ยังเหลือ
- **เจ้าของข้อมูล (data owner)** · ตัดสินว่าข้อมูลต้นทางผิดต้องหยุดและส่งใคร · วัดเวลาตั้งแต่พบจนกู้เสร็จและตรวจผ่าน

### คนฟังอาจถาม
1. ทำไมไม่สั่งกู้ผ่าน Dagster เลย → ผู้เขียนต้องการลดการพึ่งพากัน ไม่ให้มี logic ตัดสินหรือ retry ซ้ำสองที่ และแยกการลงมือออกจากการกำกับดูแล
2. Interval backfill ต่างจาก full backfill อย่างไร → อย่างแรกคำนวณใหม่เฉพาะช่วงเวลาหรือ partition ที่กระทบ อย่างหลังคำนวณ model ใหม่ทั้งหมด
3. ถ้าข้อมูลต้นทางผิดเอง → ภาพบอกให้หยุดและส่งต่อคน ไม่กู้ต่อ

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Adaptive backfill | เลือกขนาดการกู้ข้อมูลตามหลักฐานว่าหายแค่ไหน | ซ่อมเฉพาะที่รั่ว | ลดค่า cloud และเวลากู้ | หาย 5,000 จาก 1,000,000 แถว กู้เฉพาะแถว | ตัดสินโดยไม่กระทบยอดก่อน |
| Reconciliation (data) | เทียบข้อมูลต้นทางกับปลายทางด้วยคีย์ จำนวน และ hash | กระทบยอดบัญชี | รู้ว่าอะไรหายจริง | เทียบคีย์ PostgreSQL กับ BigQuery | ใช้ขอบเขต batch คนละช่วง |
| Selective recovery | ดึงและ merge เฉพาะแถวที่หายหรือผิด | ปะเฉพาะรู | กู้เร็ว กระทบน้อย | merge 5,000 แถว | merge ซ้ำจนเกิดแถวซ้ำ |
| Interval backfill | คำนวณใหม่เฉพาะช่วงเวลาหรือ partition ที่กระทบ | ทำบัญชีใหม่เฉพาะเดือนที่ผิด | ไม่ต้องรันทั้งประวัติ | restate partition วันที่ 12 | ลืมคำนวณตารางปลายน้ำ |
| Short-lived credentials | credential ที่หมดอายุเอง | บัตรผ่านรายวัน | ลดผลกระทบเมื่อรั่ว | SQLMesh เข้า BigQuery | ใช้ key ถาวรเพราะสะดวก |

[[glossary#Backfill]] · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Idempotency]]

## ทบทวนความจำ
1. สี่ทางเลือกการกู้คืออะไร → กู้รายแถว · backfill เฉพาะช่วง · backfill ทั้งหมด (ต้องอนุมัติ) · ไม่ทำอะไรถ้าข้อมูลครบ
2. สามบทบาทในสถาปัตยกรรมนี้คืออะไร → agent ตัดสิน · SQLMesh ลงมือ · Dagster เฝ้าดู
3. ด่าน policy ตรวจอะไรบ้าง → ตัวตน runtime · tool/model ที่อนุญาต · ช่วงคีย์และวันที่ · เพดานต้นทุน · ล็อกการรัน · ส่งคนอนุมัติเมื่อกว้าง
4. ทำไม Dagster ต้องอ่านอย่างเดียว → แยกการกำกับดูแลออกจากการลงมือ และกันไม่ให้ผู้เฝ้าดูแก้ข้อมูลได้
5. หลังกู้ต้องทำอะไร → กระทบยอดขอบเขตเดิมกับต้นทาง ตรวจความครบและแถวซ้ำ ตรวจ model ปลายน้ำ

## เชื่อมโยง
- [[2026-12-13-agent-reasoning-vs-privileged-execution]] — agent คิด แต่การลงมือที่มีสิทธิ์สูงต้องผ่านชั้นอื่น
- [[2026-12-13-right-ai-for-the-right-problem]] — ส่วนไหนเป็นกฎได้ ใช้กฎ
- [[2026-12-04-data-stack-one-order-journey]] — orchestration และ data stack
- [[2026-12-13-defense-in-depth-autonomous-agents]] — ด่านซ้อนชั้นสำหรับ agent
- [[2026-12-13-lakehouse-delta-lake-transaction-layer]] — เมื่อข้อมูลหาย กู้อย่างไร
- [[2026-12-16-testing-data-pipelines-seven-layers]] — กระทบยอดก่อนแล้วกู้เฉพาะที่หาย ตรงกับชั้น 5 และ 7

## ภาคผนวก
### โครงสร้างภาพ
หัวแถบน้ำเงินเข้ม "AI-Driven Adaptive Backfill Architecture" · รอง "Direct SQLMesh Python API integration | Governed recovery | Independent Dagster monitoring" · แถวบทบาทสามกล่อง (ม่วง AI Agent · น้ำเงิน SQLMesh · ส้ม Dagster) · สามคอลัมน์ 01 Data plane (เขียว/น้ำเงิน) · 02 Recovery control plane · 03 Observability (ส้ม) · เส้นประส้มส่งเหตุการณ์ทุกขั้นไป audit store · กล่องเหลือง "Why not route via Dagster?" · แถบล่างน้ำเงินเข้ม Identity & Access Boundaries สามคอลัมน์

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| SQLMesh เรียกผ่าน Python API (Context) ได้ และ plan รองรับ restatement ของ model ตามช่วงเวลา รวม model ปลายน้ำ | ✅ ยืนยันจากเอกสาร SQLMesh | [SQLMesh Python API](https://sqlmesh.readthedocs.io/en/latest/reference/python/) · [Plans](https://sqlmesh.readthedocs.io/en/stable/concepts/plans/) |
| ใน production การ restate จะล้าง interval ทุกเวอร์ชันที่เกี่ยวข้อง แต่ backfill เฉพาะเวอร์ชันปัจจุบัน | ✅ ยืนยันจากเอกสาร CLI | [SQLMesh CLI](https://sqlmesh.readthedocs.io/en/latest/_readthedocs/html/sqlmesh/cli/main.html) |
| สถาปัตยกรรมนี้ลดต้นทุนและเวลากู้ | ⚠️ เป็นข้อเสนอ ไม่มีตัวเลขผลจริง | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "AI-Driven Adaptive Backfill Architecture" · "Direct SQLMesh Python API integration | Governed recovery | Independent Dagster monitoring"
- บทบาท: AI Agent "Determines the backfill strategy." · SQLMesh "Executes the backfill." · Dagster "Monitors execution, records logs and triggers alerts."
- 01 DATA PLANE "Source-to-target validation": PostgreSQL (Authoritative source, Read-only reconciliation) → Data ingestion → Google BigQuery (Raw/staged target data, Transformed model data) → Reconciliation (Compare source keys / CDC, Counts, hashes, completeness, Use consistent batch boundary) → Recovery evidence (Missing IDs / key ranges, Affected time partitions, Integrity and cost estimates) · Post-recovery validation (Reconcile the same source scope, Check completeness & duplicates, Verify downstream model output)
- 02 RECOVERY CONTROL PLANE "AI agent + trusted Python functions (same service)": AI Agent | Decision-making ("Use reconciliation evidence to select recovery scope; no action if data already matches.") → Security & policy gate | Trusted Python adapter (AUTHENTICATION: trusted runtime identity; in-process calls have no separate authentication. AUTHORIZATION: allowlisted tools/models, key/date bounds, cost limits, execution lock. Reject invalid requests; require human approval for broad or high-impact backfills.) → Selective recovery (Missing / invalid keys, Extract + merge affected rows) · Interval backfill (Affected batch or partition, Restate time intervals) · Full backfill (Widespread model corruption, Approval required) → SQLMesh | Native Python API (Pinned SQLMesh version; Context plan/apply for deployed models and affected intervals. Selective branch repairs raw data first, then restates affected downstream intervals.) → Recovery outcome (Return execution status, affected scope and processed volumes. No action when source and target agree; stop + escalate if source data is invalid.) · "Validation result feeds the next agent decision; failed validation escalates."
- 03 OBSERVABILITY "Separate from recovery execution" · "Events emitted at every stage": Event / audit store (Correlation / incident ID, Agent decision + policy result, SQLMesh status + costs, Validation and error details) → Dagster | Observability (Read-only operational monitor, Record logs & detect failures, Check timeouts / missing events) → Alerts & escalation (Failed or unauthorized job, Cost / duration thresholds, Email, Teams or Slack) · Why not route via Dagster? (No recovery execution dependency, Avoid duplicate decision / retry logic, Separate execution from oversight, Dagster observes; it does not execute.)
- IDENTITY & ACCESS BOUNDARIES: Python → SQLMesh (No network API key in-process, Trusted wrapper + policy) · SQLMesh → BigQuery (Short-lived cloud credentials, Least-privilege dataset permissions) · Dagster → Event store (Separate read-only identity, Notification credential only)
- คำพูดเด่นจากโพสต์: "Why Reprocess Everything When Only Some Data Is Missing?"
