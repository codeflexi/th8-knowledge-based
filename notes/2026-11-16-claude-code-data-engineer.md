---
title: Claude Code สำหรับ data engineer — งานที่กินเวลาจริงไม่ใช่การเขียนโค้ด
source: "How I Use Claude Code as a Data Engineer (After 17 Years in Data)" — Baraa Khatib Salkini (Data with Baraa) — YouTube, 2026-10-29 — https://www.youtube.com/watch?v=F5lZj1bQyUw · skills: https://github.com/DataWithBaraa/claude-code-data-engineering-skills
source_date: 2026-10-29
captured: 2026-11-16
type: video
tags: [#data-engineering, #claude-code, #AI-agent, #data-quality, #metadata, #incident-management, #data-product]
related: [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-12-ai-agent-context-types]], [[2026-11-12-sales-e2e-readiness-example]], [[2026-11-16-levi-strauss-17-agents-sdlc]], [[2026-11-11-onelake-five-architecture-patterns]], [[2026-11-13-finops-financial-value-realization]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-18-claude-ai-operating-system]], [[2026-12-01-data-engineering-vs-ai-engineering]]
---

# Claude Code สำหรับ data engineer — งานที่กินเวลาจริงไม่ใช่การเขียนโค้ด

**Infographic:** [claude-code-data-engineer-infographic.html](../assets/claude-code-data-engineer-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** data engineer ใช้เวลาส่วนใหญ่กับงานรอบโค้ด — ทำความเข้าใจ source, ดับไฟ incident, เขียน metadata, ทำความเข้าใจระบบที่ซับซ้อน — ใช้ AI coding agent ช่วยงานเหล่านี้ แล้วเก็บวิธีทำที่ได้ผลเป็น skill ให้เรียกซ้ำได้ โดยคนยังเป็นผู้ตัดสินเสมอ

**ภาพเปรียบ:** เหมือนช่างซ่อมรถที่มีผู้ช่วยตรวจเช็กสภาพรถทุกคันที่เข้าอู่ จดอาการ เทียบกับประวัติการซ่อมเก่า แล้วร่างใบแจ้งลูกค้าให้ ช่างหัวหน้ายังเป็นคนตัดสินว่าจะซ่อมอะไร และวิธีตรวจที่ได้ผลก็ถูกเขียนเป็นคู่มือให้ผู้ช่วยทำแบบเดิมได้ทุกครั้ง (อนุมาน)

**จำ 3 ข้อ**
1. **ทำครั้งแรกให้ดี แล้วเก็บเป็น skill** — profile source, investigate incident, สร้าง metadata, ทำ toolkit ทำจนพอใจแล้วสั่ง "ทำเป็น skill" ครั้งต่อไปเรียก `/profile`, `/incidents` ได้เลย
2. **ให้ AI ทำงานบนหลักฐาน ไม่ใช่การเดา** — ดึงข้อมูลเทคนิคจากข้อมูลจริงด้วยสคริปต์ ดึงคำอธิบายจากเอกสาร ถ้าไม่พบให้เว้นว่าง · เก็บ incident log เป็น "ความจำร่วม" ให้ AI อ่านและเขียน
3. **ผลลัพธ์ต้องอ่านง่ายและคนตัดสิน** — สั่งให้ทำรายงานเป็น HTML · AI เสนอทางแก้หลายทาง คนเลือก strategy · "งานข้อมูลตั้งอยู่บนความไว้ใจ เสียไปแล้วเอาคืนยาก"

**คำช่วยจำ:** "ทำ · เก็บเป็น skill · ตั้งเวลา" (do it → skill it → schedule it)

**ภาพรวมเป็นขั้นตอน:** CLAUDE.md (onboarding) → ทำงานจริงกับ AI → ปรับจนพอใจ → สร้าง skill → ตั้งเวลา (routine) → AI กระจายงานเมื่อมีหลาย source → รายงาน HTML → คนรีวิวและตัดสิน

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายทีม data ซื้อ AI coding มาแล้วแต่ไม่ได้เร็วขึ้นมาก มีสามเรื่อง… **ปัญหา:** งานที่กินเวลาจริงของ data engineer ไม่ใช่การเขียน SQL แต่เป็นการทำความเข้าใจ source ใหม่ ดับไฟ pipeline ตอนเช้า และเขียน metadata ที่ไม่มีใครอยากทำ **สาเหตุ:** เราใช้ AI แค่ช่วยเขียนโค้ด ส่วนงานรอบ ๆ ยังทำด้วยมือทุกครั้ง และความรู้ว่า incident แบบนี้เคยแก้ยังไงอยู่ในหัวคนอาวุโส **ทางแก้:** ใช้ AI กับงานเหล่านั้น เก็บวิธีที่ได้ผลเป็น skill เก็บประวัติ incident เป็นไฟล์ให้ AI อ่าน และตั้งเวลาให้มันตรวจ pipeline ก่อนเราตื่น ยกตัวอย่าง source ส่งไฟล์มาโดยเปลี่ยนชื่อคอลัมน์ AI หาสาเหตุ บอกว่าเคยเกิดแล้ว เสนอทางแก้สองแบบ และร่างอีเมลแจ้งผู้ใช้ให้ — งานไหนของทีมคุณที่ทำซ้ำทุกสัปดาห์และควรเป็น skill?

**ทำพรุ่งนี้ได้เลย:** เขียน incident log หนึ่งไฟล์ (YAML หรือ markdown): วันที่ · ที่ไหน · อาการ · สาเหตุ · วิธีแก้ชั่วคราว · วิธีแก้ถาวร แล้วเติมทุกครั้งที่มี pipeline ล้ม

**⚠️ ข้อควรระวัง:** วิดีโอได้รับการสนับสนุนจาก Anthropic (#ad) · ตัวอย่างเป็น side project ของผู้พูด ไม่ใช่องค์กรจริง · ก่อนส่งเอกสารหรือข้อมูลของบริษัทให้ AI ต้องตรวจนโยบายบริษัทก่อน (ผู้พูดเตือนเอง) — ในไทยรวมถึง PDPA

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- data engineer ควรใช้ AI coding agent กับงานไหนนอกจากเขียนโค้ด
- ทำอย่างไรให้สิ่งที่ AI ช่วยทำครั้งหนึ่ง กลายเป็นกระบวนการที่ทำซ้ำได้

**ทำไมตอนนี้:** งานของ data engineer เพิ่มขึ้น — ต้องทำ data product, เตรียมข้อมูลให้ AI, ดูแลต้นทุน cloud — ขณะที่คนเท่าเดิม · coding agent ทำงานกับไฟล์ ข้อมูล และเครื่องมือได้แล้ว ตรงกับแนวคิด "หยุดการรอ" ใน [[2026-11-16-levi-strauss-17-agents-sdlc]] แต่ในฝั่ง data

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| การเขียนโค้ดอาจเป็นส่วนที่ง่ายที่สุดของงาน data engineer (เรียบเรียง) | ROI ของ AI ใน data team อยู่ที่งานวิเคราะห์ สืบสวน และเอกสาร มากกว่าการเขียน SQL |
| CLAUDE.md เหมือนเอกสาร onboarding ให้เพื่อนร่วมงานใหม่ ชัดแต่ไม่ยาว (เรียบเรียง) | ความรู้ของโปรเจกต์ต้องเขียนลงไฟล์ ไม่ใช่อยู่ในหัวคน — ตรงกับ "context อยู่ที่ agent เห็นได้" ของ Levi Strauss |
| incident ซ้ำได้ ความรู้ว่าแก้ยังไงอยู่ในหัวคนอาวุโส จึงเก็บเป็น log ให้ AI อ่านและเขียน (เรียบเรียง) | เป็น knowledge management แบบ postmortem ที่ AI ช่วยดูแล ลดการพึ่งคนคนเดียว |
| อย่าให้ AI เดา metadata ถ้าไม่พบในเอกสารให้เว้นว่าง (เรียบเรียง) | หลัก "ไม่ทิ้งของเสียเงียบ" ของ data platform ใช้กับ AI ด้วย: ว่างดีกว่าผิดอย่างมั่นใจ |
| ทุกครั้งที่เห็นงานซ้ำ ให้ AI ทำเป็น skill (เรียบเรียง) | skill คือ runbook ที่รันได้ — ทำให้วิธีทำงานของคนเก่งกลายเป็นมาตรฐานของทีม |
| งานข้อมูลตั้งอยู่บนความไว้ใจ ต้องรีวิวและคนตัดสินเสมอ (เรียบเรียง) | AI เสนอ คนอนุมัติ — หลักเดียวกับ [[2026-11-16-ai-agent-reference-architecture]] |

## หลักการสำคัญ
1. **AI กับงานรอบโค้ดก่อน** — profile, incident, metadata, ภาพรวมระบบ คือที่ที่เวลาหายไปมากที่สุด
2. **ทำครั้งแรกด้วยกัน แล้วเก็บเป็น skill** — ปรับจนพอใจก่อน จึงค่อยทำให้ทำซ้ำได้
3. **ให้ AI ทำงานบนหลักฐาน** — สคริปต์อ่านข้อมูลจริง เอกสารต้นทาง และเว้นว่างเมื่อไม่รู้
4. **สร้างความจำร่วม** — incident log ที่ AI อ่านก่อนและเขียนหลังทุกครั้ง
5. **ผลลัพธ์ต้องอ่านง่าย** — รายงาน HTML ดีกว่าข้อความยาวใน terminal
6. **คนตัดสินเสมอ** — AI เสนอทางแก้และร่างอีเมล คนเลือก strategy และส่ง

## เฟรมเวิร์ก

**Skill ที่ผู้พูดสาธิต**
| Skill | ใช้เมื่อ | AI ทำอะไร | ผลลัพธ์ |
|---|---|---|---|
| profile | มี source หรือตารางใหม่ | ตรวจ format, schema, คุณภาพ (null, ซ้ำ, PK), แถวเสีย, outlier, ข้อมูลส่วนบุคคล | รายงาน HTML → ใช้ต่อรองทำ data contract |
| incidents | pipeline ล้ม | ที่ไหน · อะไร · ทำไม · เคยเกิดไหม (อ่าน log) · ทางแก้ชั่วคราว · ทางแก้ถาวร · ความเสี่ยง · ร่างอีเมลสองฉบับ · บันทึก log | incident report HTML |
| metadata | ต้องเขียนคำอธิบายตาราง/คอลัมน์ | ดึง type จากข้อมูลด้วยสคริปต์ · ดึงคำอธิบายจาก PDF · ไม่พบให้เว้นว่าง | metadata YAML + สคริปต์ที่รันซ้ำได้ |
| toolkit | ต้องเข้าใจโปรเจกต์ที่ซับซ้อน | วาด architecture, lineage, call graph, data model, data quality, catalog (6 agents แยกหน้า) | เว็บไซต์เอกสารของโปรเจกต์ |
| data product | ส่งต่อข้อมูลให้ผู้ใช้ | guide, data model, semantic layer/metrics, ตัวอย่าง query, คุณภาพ, release notes, contract | หน้า data product |
| PR review / big review | ก่อน merge / ทบทวนทั้งระบบ | ตรวจ security, ความถูกต้อง, มาตรฐาน · ตารางที่ไม่มีใครใช้, query ช้าสุด, storage, ของที่ไม่ได้ใช้ | รายงานทบทวนและลดต้นทุน |

**ตัวอย่าง incident ที่สาธิต:** silver layer ล้มเพราะ source เปลี่ยนชื่อคอลัมน์ `status_code` → `status` และเพิ่มคอลัมน์ใหม่ (schema drift) · log บอกว่าเคยเกิดกับตารางอื่น · ทางแก้ชั่วคราว: ขอไฟล์ schema เดิม (gold ยังมีข้อมูลเมื่อวาน) · ทางแก้ 1: แก้สคริปต์ให้ตรง (~3 ชม.) · ทางแก้ 2: ใส่ schema gate ให้แถวที่ไม่ตรงค้างใน bronze โดย pipeline ไม่ล้มทั้งเส้น · ร่างอีเมลถึงผู้ใช้และเจ้าของ source

**ตัวอย่าง profile ที่สาธิต:** 10 ตาราง 90 ล้านแถว 205 คอลัมน์ · พบตัวคั่นต่างกัน (; กับ ,) encoding สองแบบ รูปแบบวันที่และ timestamp หลายแบบ วิธีแทน null ต่างกัน ID ไม่สะอาด แถวซ้ำส่งมาสองวัน schema drift ช่องว่างของข้อมูลวันทำการ และ source ลบแถว

**การกระจายงานและตั้งเวลา:** เมื่อมีหลาย source (ผู้พูดเคยมี 1,000+ ตารางจาก 12 source) สั่งให้แตก agent หลายตัวทำคู่ขนาน โดย session หลักเป็น orchestrator · ตั้งเวลาให้ตรวจ log ทุกเช้าและรัน `/incidents` ถ้าล้ม ทำงานบน cloud ได้โดยไม่ต้องเปิดเครื่อง

## วิเคราะห์ 5 มุม
### Business
- incident ที่เคยกินทั้งวัน เหลือการอ่านรายงานและตัดสินใจ — ผู้ใช้ได้ข้อมูลสดเร็วขึ้น
- metadata และ data product ที่เคยถูกข้ามเพราะไม่มีเวลา กลายเป็นทำได้ → ข้อมูลพร้อมใช้สำหรับ AI และ self-service
- big review ช่วยหาตารางที่ไม่มีใครใช้ ซึ่งเสียเงินทุกวันบน cloud แบบจ่ายตามใช้ ([[2026-11-13-finops-financial-value-realization]])
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** เวลาแก้ incident และเวลาเริ่มใช้ source ใหม่ลดลง ต้นทุน storage/compute ที่ไม่ได้ใช้ลดลง

### Process
- profile ก่อนสร้าง pipeline เสมอ แล้วใช้ผลไปต่อรอง data contract กับ source
- incident มีขั้นตอนเดียวกันทุกครั้ง: ที่ไหน → อะไร → ทำไม → เคยไหม → แก้ชั่วคราว → แก้ถาวร → แจ้ง → บันทึก
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** วิธีทำงานไม่ขึ้นกับว่าใครอยู่เวร

### People
- ความรู้ของคนอาวุโสถูกเขียนลง log และ skill → คนใหม่ทำได้เร็วขึ้น
- บทบาทเปลี่ยนเป็นผู้ตรวจและผู้ตัดสิน ต้องรีวิวผลของ AI อย่างวิพากษ์
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** ทีมพึ่งคนเก่งคนเดียวน้อยลง

### Technology
- CLAUDE.md + `.claude/skills/<name>/SKILL.md` (+ สคริปต์) อยู่ใน repo แชร์ทั้งทีมได้
- metadata เป็น YAML ใช้ต่อทำ lineage, data quality และ generator ของโค้ด
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** เอกสารและ metadata อัปเดตจาก repo จริง ไม่ล้าหลังโค้ด

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Data profiling | การตรวจข้อมูลจาก source ใหม่ก่อนสร้าง pipeline: format, schema, คุณภาพ, ข้อมูลส่วนบุคคล | ตรวจสภาพรถมือสองก่อนซื้อ | รู้ปัญหาก่อนลงทุนสร้าง ลดงานแก้กลางทาง | พบตัวคั่นสองแบบและวันที่สองรูปแบบ | ตรวจแค่ตัวอย่างเล็ก ๆ แล้วเจอปัญหาตอนรันจริง |
| Data contract | ข้อตกลงระหว่างผู้ส่งกับผู้ใช้ข้อมูล: schema, format, ความสด, คุณภาพ, การแจ้งเปลี่ยนแปลง | สัญญาซื้อขายที่ระบุสเปกสินค้า | source เปลี่ยนแล้วต้องแจ้ง ไม่ทำ pipeline ล้มเงียบ ๆ | "ใช้ encoding เดียว ตัวคั่นเดียว แจ้งก่อนเปลี่ยนชื่อคอลัมน์" | เขียนแล้วไม่มีใครบังคับใช้ |
| Schema drift | โครงสร้างข้อมูลจาก source เปลี่ยนไปตามเวลา (เปลี่ยนชื่อ เพิ่ม ลบคอลัมน์) | ร้านค้าเปลี่ยนแบบฟอร์มสั่งของโดยไม่บอก | สาเหตุคลาสสิกของ pipeline ล้มและรายงานผิด | `status_code` → `status` | แก้เฉพาะหน้าทุกครั้งโดยไม่มี gate |
| Incident knowledge log | ไฟล์บันทึก incident ทุกครั้ง (อาการ สาเหตุ วิธีแก้) ให้คนและ AI อ่านก่อนสืบสวน | สมุดประวัติการซ่อมของรถแต่ละคัน | ลดเวลาแก้ปัญหาซ้ำ ลดการพึ่งคนอาวุโส | YAML ที่ `/incidents` อ่านและเขียน | บันทึกไม่ครบ เลยไม่มีใครเชื่อ |
| Claude Code skill | โฟลเดอร์ที่มี SKILL.md (คำอธิบาย + ขั้นตอน) และสคริปต์ ให้ Claude Code เรียกใช้ซ้ำ | คู่มือทำงานที่ผู้ช่วยหยิบมาใช้ได้ทันที | วิธีทำงานที่ดีกลายเป็นมาตรฐานของทีม | `/profile`, `/incidents` | skill ยาวเกินจนสับสน (docs แนะนำไม่เกิน ~500 บรรทัด) |

**คำที่มีอยู่แล้ว:**
- [[glossary#Medallion architecture]] — incident ตัวอย่างเกิดที่ silver และทางแก้ระยะยาวให้แถวผิดค้างใน bronze
- [[glossary#Data catalog / Lineage]] — toolkit สร้าง lineage และ catalog จาก repo
- [[glossary#Data product]] · [[glossary#Data mesh]] — skill data-product ทำหน้าต่างให้ผู้ใช้เลือกข้อมูล
- [[glossary#Semantic layer]] — ส่วนหนึ่งของหน้า data product
- [[glossary#Ingestion metadata / Provenance]] — metadata ต้องมาจากหลักฐาน ไม่ใช่การเดา
- [[glossary#Custom agent (agent profile)]] — คล้าย skill ใน Claude Code: markdown ที่อยู่ใน repo

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** เรื่องนี้คือการใช้ AI เอง คำถามคือส่วนไหนต้องเป็นคน (ความเห็น)
| งาน | ให้ AI ทำ | ต้องเป็นคน |
|---|---|---|
| profile | ตรวจทุกไฟล์ ทำรายงาน | ตัดสินว่าจะขอแก้ที่ source หรือจัดการใน pipeline |
| incident | หาสาเหตุ เทียบ log เสนอทางแก้ ร่างอีเมล | เลือก strategy ตรวจและส่งอีเมล |
| metadata | ดึง type และคำอธิบายจากหลักฐาน | เติมช่องว่าง ยืนยันความหมายกับเจ้าของข้อมูล |
| review | ตรวจตามมาตรฐาน | ตัดสินใจ merge และลบของที่ไม่ใช้ |
- **สัญญาณว่าใช้ผิดทาง:** metadata ที่ AI แต่งขึ้นเองโดยไม่มีแหล่ง · ส่งอีเมลที่ AI ร่างโดยไม่อ่าน · ส่งข้อมูลลูกค้าจริงให้ AI โดยไม่ตรวจนโยบาย

## มุมวิพากษ์
- **เป็นวิดีโอสนับสนุน** — Anthropic เป็นผู้สนับสนุน (#ad) และลิงก์ในคำอธิบายบางส่วนเป็น affiliate
- **ตัวอย่างเป็น side project** — ข้อมูลและ incident สร้างขึ้นเพื่อสาธิต ยังไม่เห็นผลในองค์กรจริงที่มีสิทธิ์ข้อมูล การกำกับ และ audit
- **ไม่มีตัวเลขผลลัพธ์** — บอกว่า "เร็วขึ้นมาก" แต่ไม่ได้วัด
- **ความเสี่ยงด้านข้อมูล** — การ profile และส่งเอกสารให้ AI ต้องผ่านนโยบายข้อมูลและ PDPA โดยเฉพาะเมื่อพบข้อมูลส่วนบุคคล
- **ทางแก้ที่ AI เสนอ (ขอไฟล์ schema เดิม)** ใช้ได้จริงน้อย ผู้พูดก็ยอมรับ — ยืนยันว่าคนต้องตัดสิน
- **ชื่อโหมดกระจาย agent** ที่ผู้พูดเรียก ("ultra code") ฟังจากคำบรรยายอัตโนมัติ ตรวจชื่อจริงไม่ได้

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เริ่ม incident knowledge log ทันที | Data platform lead | บันทึกไม่สม่ำเสมอ · ถ้าไม่ทำ: ความรู้อยู่ในหัวคนเดียว | เวลาเฉลี่ยในการแก้ incident (ต้องวัด baseline ก่อน) |
| profile ทุก source ใหม่ก่อนสร้าง pipeline และทำ data contract | Data engineer + เจ้าของ source | source ไม่ยอมเซ็น · ถ้าไม่ทำ: pipeline ล้มจาก schema drift | จำนวน incident จาก schema drift ต่อเดือน |
| ทำ skill สำหรับงานซ้ำ 3 ตัวแรก (profile, incident, metadata) | Senior data engineer | skill ไม่ตรงงานจริง · ถ้าไม่ทำ: คุณภาพขึ้นกับคน | % ตาราง gold ที่มีคำอธิบายครบ |
| ตรวจนโยบายข้อมูลก่อนส่งเอกสาร/ข้อมูลให้ AI | Data governance / DPO | ช้าลง · ถ้าไม่ทำ: ผิด PDPA | จำนวน use case ที่ผ่านการอนุมัติ |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ทีม data ของค้าปลีกไทยที่รับไฟล์ยอดขายจากสาขาและ marketplace ทุกวัน — ใช้ `/profile` กับไฟล์จาก marketplace ใหม่ พบวันที่ทั้ง พ.ศ. และ ค.ศ. ปนกัน และเบอร์โทรลูกค้า (ข้อมูลส่วนบุคคล) → ขอให้ส่งแบบไม่มีเบอร์และใช้ ค.ศ. เป็น contract · ตั้งเวลาตรวจ pipeline 06:00 ถ้าล้มรัน `/incidents` และร่างไลน์แจ้งทีมขาย

**คำถามสำหรับที่ประชุม**
1. งานไหนของทีม data ที่กินเวลามากที่สุดแต่ไม่ใช่การเขียนโค้ด
2. incident ที่แก้ไปแล้ว ถูกบันทึกไว้ที่ไหน คนใหม่หาเจอไหม
3. นโยบายบริษัทอนุญาตให้ส่งข้อมูลหรือเอกสารชนิดไหนให้ AI ได้บ้าง

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: งานข้อมูลส่วนใหญ่คือหาว่าทำไมตัวเลขผิด AI ช่วยหาและจดประวัติให้
- ทีม: ทำงานซ้ำครั้งแรกด้วยกันกับ AI แล้วเก็บเป็น skill พร้อมเริ่มเขียน incident log วันนี้
- ผู้บริหาร: AI ช่วยลดเวลาแก้ปัญหาข้อมูลและทำให้ข้อมูลพร้อมใช้สำหรับ AI โดยคนยังตัดสินทุกเรื่องสำคัญ

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): skill ต่างจาก prompt ที่เก็บไว้ยังไง → ตอบ: skill เป็นโฟลเดอร์ใน repo มีขั้นตอนและสคริปต์ที่รันได้ เรียกด้วยชื่อ และแชร์ทั้งทีมผ่าน git
- ถาม (ท้าทาย): ให้ AI เขียน metadata จะเชื่อได้ไหม → ตอบ: ได้ถ้าให้มันดึง type จากข้อมูลจริงด้วยสคริปต์และคำอธิบายจากเอกสาร ส่วนที่ไม่พบให้เว้นว่าง แล้วเจ้าของข้อมูลยืนยัน
- ถาม (ท้าทาย): วิดีโอนี้เป็นโฆษณาไม่ใช่เหรอ → ตอบ: ใช่ มีผู้สนับสนุน แต่วิธีคิด (log, skill, profile ก่อนสร้าง, คนตัดสิน) ใช้ได้กับเครื่องมือ AI อื่นด้วย
- ถาม (เริ่มยังไง): ไม่มีงบเครื่องมือจะเริ่มตรงไหน → ตอบ: incident log และ checklist การ profile ทำได้ทันทีโดยไม่ต้องมี AI แล้วค่อยให้ AI มาช่วยรัน

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: ลำดับ "ทำ · เก็บเป็น skill · ตั้งเวลา" หมายถึงอะไร → ตอบ: ทำงานกับ AI จนพอใจ แล้วสั่งให้เก็บเป็น skill และตั้งเวลารัน เช่น ตรวจ pipeline ทุกเช้า
2. ถาม: profile source ตรวจอะไรบ้าง → ตอบ: format, schema, คุณภาพ (null, ซ้ำ, PK), แถวเสีย/outlier, ข้อมูลส่วนบุคคล
3. ถาม: ขั้นตอนสืบสวน incident → ตอบ: ที่ไหน · อะไร · ทำไม · เคยเกิดไหม · แก้ชั่วคราว · แก้ถาวร · ความเสี่ยง · แจ้ง · บันทึก
4. ถาม: กฎสามข้อในการสร้าง metadata ด้วย AI → ตอบ: technical จากข้อมูลจริงด้วยสคริปต์ · คำอธิบายจากเอกสาร · ไม่พบให้เว้นว่าง
5. ถาม: knowledge layer คืออะไร → ตอบ: ประวัติที่สะสมในโปรเจกต์ (เช่น incident log) ให้ AI อ่านและเขียน แทนความรู้ในหัวคนอาวุโส

## เชื่อมโยง
- [[2026-11-12-databricks-medallion-architecture-guide]] — incident เกิดที่ silver และทางแก้คือ gate + quarantine ที่ bronze
- [[2026-11-12-modern-data-platform-meaning-layers]] — metadata และ catalog เป็นชั้นที่ทำให้ข้อมูลมีความหมาย
- [[2026-11-12-ai-agent-context-types]] — CLAUDE.md และ incident log คือ context ที่ agent ต้องการ
- [[2026-11-12-sales-e2e-readiness-example]] — ตัวอย่าง data project ของเราเองที่ใช้ skill เหล่านี้ได้
- [[2026-11-16-levi-strauss-17-agents-sdlc]] — แนวคิดเดียวกันฝั่ง software: context อยู่ใน repo, agent ลงมือ คนตัดสิน
- [[2026-11-11-onelake-five-architecture-patterns]] — data product และ data mesh
- [[2026-11-13-finops-financial-value-realization]] — big review หาตารางที่ไม่มีใครใช้และต้นทุนที่ตัดได้
- [[2026-11-17-self-service-data-platform-ai-agents]] — data quality / metadata agent ในภาพ reference ระดับองค์กร
- [[2026-11-18-claude-ai-operating-system]] — ตัวอย่างใช้ Claude Code, skill และงานตั้งเวลาในงาน data engineering จริง
- [[2026-12-01-data-engineering-vs-ai-engineering]] — AI ช่วยงาน data engineering

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### สรุปตามช่วงเวลา (เรียบเรียงจากคำบรรยายอัตโนมัติภาษาอังกฤษ)
- **00:00** งานจริงของ data engineer: เข้าใจ source, ออกแบบ data model/architecture, รีวิวโค้ด, re-engineer, ดับไฟ, data product, เตรียมข้อมูลให้ AI · ใช้ Claude Code ทุกวันตั้งแต่ปลายปี 2025
- **01:22** setup: VS Code + extension · ใช้ Opus 5.5 เป็นหลัก สลับไป Fable เมื่องานซับซ้อนมาก · CLAUDE.md = onboarding · skills · ขอผลเป็น HTML
- **03:02** data profiling: format, schema, quality, แถวเสีย, outlier, ข้อมูลส่วนบุคคล → รายงาน HTML (10 ตาราง 90 ล้านแถว 205 คอลัมน์) · พบตัวคั่น/encoding/วันที่หลายแบบ, ID ไม่สะอาด, แถวซ้ำ, schema drift, ช่องว่างข้อมูล, การลบแถว
- **07:42** สร้าง skill: "make a skill out of this" → `.claude/skills/profile/SKILL.md` + โค้ด
- **09:04** incident + knowledge layer: log (YAML) ของ incident ทุกครั้ง แทนความรู้ในหัวคนอาวุโส
- **10:52** สืบสวน: ที่ไหน · สถานะ · สาเหตุ · เคยเกิดไหม · แก้ชั่วคราว · แก้ถาวร · ความเสี่ยง · ร่างอีเมล 2 ฉบับ · บันทึก log · HTML — ตัวอย่าง schema drift `status_code` → `status`
- **15:32** ตั้งเวลา skill ด้วย `/schedule` ทุกเช้า · routine รันบน cloud ของ Anthropic เชื่อม GitHub repo ปิดเครื่องได้
- **16:37** metadata: YAML (ตาราง คำอธิบาย คอลัมน์ type) · technical จากข้อมูลด้วย Python · คำอธิบายจาก PDF · ไม่พบให้เว้นว่าง · ตรวจนโยบายบริษัทก่อน · 1,000+ ตาราง 12 source → แตก agent 10 ตัว · ใช้ metadata สร้าง generator
- **20:38** engineering toolkit: เว็บไซต์ architecture, lineage, call graph, data model, data quality, catalog (6 agents) · งานส่วนใหญ่คือวิเคราะห์และวางแผน ราว 20% คือการสร้าง
- **24:56** data product: overview, guide, data model, semantic layer/metrics, example queries, quality, releases, contract
- **26:32** PR review (security, ความถูกต้อง, ซ้ำ, มาตรฐาน) · big review (ตารางยอดนิยม, query ช้าสุด, ตารางไม่มีใครใช้, storage, ของที่ไม่ใช้) — เคยทำปีละ 2 ครั้ง
- **28:16** สรุป: งานข้อมูลตั้งอยู่บนความไว้ใจ ต้องรีวิวเสมอ และคนตัดสิน

**หมายเหตุ transcript:** คำบรรยายอัตโนมัติถอด "Claude" เป็น "cloth/cloud" หลายจุด · ภาพหน้าจอรายงานในวิดีโอยังไม่ได้แคปมาดู

### Skills ใน repo ที่ผู้พูดแชร์ (MIT license, 16 skills)
- **เมื่อมีข้อมูลใหม่:** profile · contract (Open Data Contract Standard) · metadata
- **เมื่อมีอะไรพัง:** incident · quality · reconcile
- **ก่อน merge:** impact · test-data · pr-review
- **ภาพรวม:** toolkit · big-review · cost-review
- **ส่งต่อผู้ใช้:** data-product · docs
- **เมื่อโปรเจกต์โต:** knowledge-refresh · migration

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Skill เก็บที่ `.claude/skills/<name>/SKILL.md` มีสคริปต์ประกอบได้ | ✅ ยืนยัน — project skills อยู่ใน repo แชร์ทีมผ่าน git ได้ · docs แนะนำ SKILL.md ไม่เกิน ~500 บรรทัด | หลัก: [Claude Code docs — Skills](https://code.claude.com/docs/en/skills) |
| ตั้งเวลา skill ให้รันบน cloud ของ Anthropic โดยปิดเครื่องได้ เชื่อม GitHub repo | ✅ ยืนยัน — docs ปัจจุบันเรียกว่า cloud scheduled task (เดิมชื่อ routine) สร้างด้วย `/schedule` · clone repo ทุกครั้งที่รัน | หลัก: [Claude Code docs — Routines](https://code.claude.com/docs/en/routines) · [Web scheduled tasks](https://code.claude.com/docs/en/web-scheduled-tasks) |
| ผู้พูดแชร์ skills ทั้งหมดใน GitHub | ✅ ยืนยัน — 16 skills, MIT license | หลัก: [GitHub repo](https://github.com/DataWithBaraa/claude-code-data-engineering-skills) |
| Opus 5.5 และ Fable เป็นโมเดลของ Claude | ✅ สอดคล้องกับรุ่นปัจจุบัน (Claude 5: Opus 5.5, Fable 5.2) | ความรู้ของระบบ |
| โหมดแตก agent หลายตัว ("ultra code") | ⚠️ ชื่อมาจากคำบรรยายอัตโนมัติ ตรวจชื่อฟีเจอร์ไม่ได้ | วิดีโอ |
| "data engineer ใช้เวลาครึ่งหนึ่งแก้ pipeline ที่ล้ม" · "งานสร้างจริงราว 20%" | ⚠️ ความเห็นจากประสบการณ์ ไม่มีข้อมูลอ้างอิง | วิดีโอ |

### แหล่งอ้างอิง
- วิดีโอ: Baraa Khatib Salkini, "How I Use Claude Code as a Data Engineer (After 17 Years in Data)", Data with Baraa, 2026-10-29 (29:12) — sponsored by Anthropic
- GitHub: DataWithBaraa/claude-code-data-engineering-skills (MIT)
- Claude Code docs — Skills, Routines / scheduled tasks
