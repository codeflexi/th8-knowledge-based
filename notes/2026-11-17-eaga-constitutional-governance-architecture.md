---
title: EAGA — ให้ agent แตะข้อมูลองค์กรได้เฉพาะทางที่มีด่านและหลักฐาน
source: infographic "EAGA Constitutional Reference Implementation v1.0 — Enterprise Autonomous Governance Architecture" (ไม่ระบุผู้เขียน) + คำอธิบายภาษาไทยที่ผู้ใช้แปะมาพร้อมภาพ
source_date: unknown
captured: 2026-11-17
type: infographic
tags: [#AI-governance, #AI-agent, #enterprise-architecture, #AI-architecture]
related: [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-12-ai-agent-context-types]], [[2026-11-17-integration-to-autonomous-orchestration]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-11-17-enterprise-ai-orchestration-engine]], [[2026-11-17-ai-replayability]], [[2026-11-17-digital-workforce-system-challenges]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-18-retail-decision-authority-engineering]], [[2026-11-18-six-layers-ai-governance]], [[2026-11-18-ai-agent-operating-foundation]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-19-ai-governance-map-6-layers]], [[2026-12-13-architecture-governance-folklore-to-living-map]]
---

# EAGA — ให้ agent แตะข้อมูลองค์กรได้เฉพาะทางที่มีด่านและหลักฐาน

**Infographic:** [eaga-infographic.html](../assets/eaga-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [eaga-replica.html](../assets/eaga-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** สิ่งที่ต้องปกป้องคือ "สถานะขององค์กร" (เงิน สต็อก สัญญา ข้อมูลคน) ไม่ใช่ตัว AI ดังนั้นทุกการเปลี่ยนสถานะต้องผ่านเส้นเดียว: ยืนยันตัวตน → ตรวจบริบท → ตัดสินสิทธิ์ → ผูกสัญญา → ลงมือในขอบเขต → เก็บหลักฐาน แล้วจึงเปลี่ยนสถานะ
**ภาพเปรียบ:** สำนักงานที่ดิน: ไม่มีใครเขียนชื่อตัวเองลงโฉนดเองได้ ต้องยื่นคำขอ แสดงบัตร เจ้าหน้าที่ตรวจสิทธิ์และภาระผูกพัน จดทะเบียนพร้อมประทับตรา และบันทึกในสารบบที่ย้อนดูได้ทุกรายการ ใครจะเป็นคนยื่น คนหรือตัวแทน ก็ผ่านด่านเดียวกัน
**จำ 3 ข้อ**
1. **ปกป้องสถานะ ไม่ใช่ปกป้องโมเดล** — โมเดลเปลี่ยนได้ แต่ทางเข้าสู่ข้อมูลองค์กรต้องมีทางเดียวและคุมได้
2. **ตัดสินแยกจากลงมือ** — Decision runtime อนุญาต, Execution runtime ทำตามสัญญาที่ผูกไว้, Evidence runtime บันทึก สามส่วนนี้ไม่ใช่ตัวเดียวกัน
3. **กฎเหล็กต้องตรวจได้** — 10 invariants เช่น "ข้าม governance ไม่ได้" "ทุกการทำงานมีหลักฐาน" ต้องเขียนเป็น test และ monitor ไม่ใช่แค่ประกาศ
**คำช่วยจำ:** "ปกป้องสถานะ · แยกตัดสินกับลงมือ · กฎที่ตรวจได้"
**ภาพรวมเป็นขั้นตอน:** Intent → Identity attest → Context resolve → Authorize → Contract bind → Execute → Capture evidence → State transition
**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> เรื่องเดียวที่อยากให้จำคือ agent ไม่ควรเขียนข้อมูลองค์กรตรง ๆ… ปัญหา วันนี้หลายองค์กรให้ agent ถือ API key ของ ERP แล้วหวังว่า prompt ที่ดีจะคุมได้… สาเหตุ เพราะเราคิดว่าความเสี่ยงอยู่ที่โมเดล ทั้งที่ความเสียหายจริงเกิดตอนข้อมูลองค์กรเปลี่ยน เช่น โอนเงิน ตัดสต็อก แก้สัญญา… ทางแก้ ทำเหมือนสำนักงานที่ดิน ทุกการเปลี่ยนแปลงต้องยื่นคำขอ ยืนยันตัว ตรวจสิทธิ์ ผูกเงื่อนไข ลงมือ แล้วบันทึกหลักฐานที่แก้ไม่ได้ จะเป็นคนหรือ agent ก็ผ่านด่านเดียวกัน… ในองค์กรคุณ มี agent ตัวไหนที่ถือสิทธิ์เขียน ERP อยู่โดยไม่มีด่านกลางบ้าง
**ทำพรุ่งนี้ได้เลย:** ไล่ดูว่า agent หรือ automation ตัวไหนถือ credential ที่เขียนระบบหลักได้โดยตรง แล้วจดว่าการเขียนนั้นทิ้งหลักฐานอะไรไว้บ้าง
**⚠️ ข้อควรระวัง:** EAGA ไม่พบเป็นมาตรฐานหรือ framework ที่เผยแพร่สาธารณะ น่าจะเป็นกรอบของผู้ทำภาพ · คำอธิบายที่แนบบอกว่า "ควบคุมความเสี่ยงได้ 100%" เป็นคำกล่าวเกินจริง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** จะวาง governance อย่างไรเมื่อ agent ทำงานอัตโนมัติและเปลี่ยนข้อมูลองค์กรได้ · **ทำไมตอนนี้:** agent เริ่มเรียกเครื่องมือที่เขียนระบบจริง การคุมด้วย prompt หรือการตรวจหลังเกิดเหตุไม่พอแล้ว
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| Enterprise state คือ constitutional object ทุก domain มีไว้เพื่อปกป้องมัน | จุดเริ่มออกแบบคือ "อะไรห้ามเปลี่ยนโดยไม่ผ่านด่าน" ไม่ใช่ "agent ทำอะไรได้" |
| 6 governance domains ล้อมรอบ state: governance, identity, context, coordination, execution, assurance | หกคำถามที่ทุกการกระทำต้องตอบได้: ใครสั่ง ใครทำ ข้อมูลเชื่อได้ไหม ลำดับถูกไหม ทำเกินขอบเขตไหม พิสูจน์ได้ไหม |
| Traceability: principles → obligations → decision rights → guarantees → contracts → capabilities → runtimes → evidence → state impact | หลักการลอย ๆ ต้องแปลงลงไปถึง component และหลักฐาน ถ้าตามเส้นไม่ถึง หลักการนั้นไม่มีผลจริง |
| 4 runtime planes: decision, coordination, execution, evidence | ตรงกับแนวคิด policy decision point แยกจาก enforcement point ที่ใช้ใน access control มานาน (อนุมาน) |
| Pseudo code 21 บรรทัดของ constitutional flow | นี่คือ MVP ที่ทำได้จริง: หนึ่งฟังก์ชันกลางที่ทุกการเขียนต้องผ่าน |

## หลักการสำคัญ
1. **ทางเดียวเข้าสู่สถานะ** — ถ้ามีทางลัด (credential ตรง, script ฉุกเฉิน) invariants ทั้งหมดไม่มีความหมาย
2. **ตัวตนของ agent ต้องเพิกถอนได้** — agent ต้องมี identity ของตัวเอง ไม่ยืมของคน เพื่อให้ปิดได้ทันทีเมื่อผิดปกติ
3. **หลักฐานต้องแก้ไม่ได้** — append-only และตรวจความถูกต้องได้ ไม่งั้น audit ก็เชื่อไม่ได้
4. **ล้มให้ปลอดภัย** — ทุกความล้มเหลวต้องมีพฤติกรรมที่กำหนดไว้: degrade, contain, compensate, recover

## เฟรมเวิร์ก
**WHY → WHAT → HOW** (รายละเอียดรายการดูภาคผนวก)
| ระดับ | ประกอบด้วย |
|---|---|
| WHY: constitution & outcomes | 8 หลักการ (sovereignty, accountability, transparency, integrity, security & privacy, reliability, fairness, continuous governance) · 10 enterprise outcomes · เส้น traceability 9 ขั้น |
| WHAT: logical architecture | Protected enterprise state ตรงกลาง (operational, informational, strategic, financial, human, assets) ล้อมด้วย 6 domains แต่ละ domain มี guarantee · artifacts: decision right, guarantee, contract, pre/post conditions, evidence, failure/resilience semantics, temporal validity, version |
| HOW: implementation | 4 runtime planes · knowledge & data (operational systems → knowledge graph → vector index → immutable evidence store) · integration layer · deployment 5 แบบ · infra และ security services |
| กฎกำกับ | 10 runtime invariants · constitutional consensus (เมื่อ domain ขัดกัน) · resilience lifecycle: detect → degrade → contain → compensate → recover → restore → learn · trust boundaries 7 ด่าน |
**4 runtime planes:** Decision (intent → policy decide → authorize → contract bind) → Coordination (plan → orchestrate → assign → monitor) → Execution (select tool → invoke → execute → result) → Evidence (capture → validate → store → index)

## วิเคราะห์ 5 มุม
- **Business:** ผู้ตรวจสอบและ regulator ถามว่า "ใครอนุมัติ ด้วยข้อมูลอะไร" กรอบนี้ทำให้ตอบได้จากระบบ ไม่ใช่จากความจำของคน
- **Technology:** ส่วนใหญ่สร้างจากของที่มีอยู่แล้ว (IAM, policy engine, workflow engine, audit log) งานใหม่จริงคือตัวกลางที่บังคับให้ agent ผ่านทุกด่าน
- **People:** ต้องมีเจ้าของ decision rights ต่อประเภทการเปลี่ยนสถานะ ไม่งั้น policy engine ไม่รู้จะใช้กฎของใคร
**ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** เปิดดูการกระทำใดของ agent ก็ได้ แล้วเห็นตัวตน บริบท กฎที่อนุญาต สัญญา ผล และหลักฐานในที่เดียว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Protected enterprise state | ข้อมูลและสถานะที่องค์กรต้องปกป้อง (เงิน สต็อก สัญญา ข้อมูลพนักงาน) ซึ่งเปลี่ยนได้ผ่านทางที่ควบคุมเท่านั้น | ทะเบียนโฉนดที่ดิน | รู้ว่าอะไรคือสิ่งที่เสียหายจริงเมื่อ AI ทำผิด | ยอดเงินในบัญชีลูกค้า, ระดับวงเงินเครดิต | นิยามกว้างจนทุกอย่างเป็น protected แล้วไม่มีอะไรเดินได้ |
| Runtime invariant | กฎที่ต้องจริงเสมอระหว่างระบบทำงาน และตรวจได้อัตโนมัติ | กฎ "ประตูนิรภัยต้องเปิดด้วยกุญแจสองดอกเสมอ" | เปลี่ยนนโยบายเป็นสิ่งที่วัดและแจ้งเตือนได้ | "ทุก execution มี evidence record" ตรวจทุกชั่วโมง | เขียนเป็นประโยคสวย ๆ แต่ไม่มี test หรือ monitor รองรับ |
| Constitutional contract | ข้อตกลงที่ผูกกับการอนุญาตหนึ่งครั้ง: ทำอะไร ขอบเขตแค่ไหน เงื่อนไขก่อนหลัง หมดอายุเมื่อไร | ใบมอบอำนาจที่ระบุว่าทำได้เรื่องเดียว ถึงวันไหน | การอนุญาตไม่ติดตัว agent ตลอดไป | อนุญาตคืนเงินไม่เกิน 5,000 บาท ให้ order นี้ ภายใน 10 นาที | สัญญากว้างจนเท่ากับให้สิทธิ์ถาวร |
| Immutable evidence store | ที่เก็บหลักฐานแบบเพิ่มได้อย่างเดียว ตรวจสอบได้ว่าไม่มีใครแก้ | สมุดสารบบที่มีเลขหน้าและตราประทับทุกหน้า | audit เชื่อได้ ใช้เป็นหลักฐานต่อ regulator ได้ | log การตัดสินใจของ agent ที่ลงลายมือชื่อดิจิทัล | เก็บแต่ log ระบบ ไม่เก็บเหตุผลและบริบทของการตัดสินใจ |
| Attestation | การยืนยันว่าผู้กระทำ (คนหรือ agent) เป็นใคร และอยู่ในสภาพที่เชื่อถือได้ ณ ตอนนั้น | ตรวจบัตรพร้อมสแกนหน้าก่อนเข้าห้องนิรภัยทุกครั้ง | agent ปลอมหรือถูกแก้ไขจะถูกปฏิเสธ | agent ยืนยันเวอร์ชันและ signature ก่อนได้ token | ยืนยันครั้งเดียวตอนเริ่ม แล้วใช้ token ยาวทั้งวัน |
**คำที่มีอยู่แล้ว:** [[glossary#Decision rights]] — ขั้นที่สามของเส้น traceability · [[glossary#Policy-as-code]] — Decision runtime ใช้ policy engine · [[glossary#Tool gateway / Policy enforcement point]] — Execution runtime ต้องผ่านจุดนี้ · [[glossary#Human-in-the-loop / Approval gate]] — อยู่ใน coordination domain · [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Zero Trust]] · [[glossary#Ingestion metadata / Provenance]] — context governance domain · [[glossary#Guardrail]]

## มุมวิพากษ์
- ไม่พบ EAGA เป็นมาตรฐานหรือ framework สาธารณะ มีกรอบใกล้เคียงหลายตัวในงานวิจัยปี 2026 ใช้ชื่ออื่น ควรอ้างเป็น "กรอบของผู้ทำภาพ" ไม่ใช่มาตรฐาน
- ภาษา "constitution" ฟังหนักแน่นแต่เพิ่มคำศัพท์ให้ทีมต้องเรียน ส่วนใหญ่คือ access control, workflow และ audit ที่มีชื่อเรียกอยู่แล้ว
- ทุกการกระทำผ่าน 4 planes เพิ่มเวลาแฝงและจุดล่ม ถ้า Decision runtime ล่ม ทั้งองค์กรหยุด ภาพไม่บอกว่าจะทำอย่างไรตอน governance เองล้ม
- "ควบคุมความเสี่ยงได้ 100%" ในคำอธิบายที่แนบเกินจริง กรอบนี้ลดและทำให้ตรวจได้ ไม่ได้ทำให้ความเสี่ยงเป็นศูนย์ เช่น agent อาจทำสิ่งที่ถูกอนุญาตแต่ผิดเจตนา
- สำหรับองค์กรที่ยังมี agent ไม่กี่ตัว สร้างครบทุกส่วนเกินจำเป็น เริ่มจาก pseudo code บรรทัด 01–21 ให้ทำงานจริงก่อน (ความเห็น)

## นำไปใช้
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| นิยามว่าข้อมูลอะไรเป็น protected state และใครเป็นเจ้าของ decision rights | CDO + เจ้าของกระบวนการ | นิยามกว้างเกินจนทุกอย่างช้า · ไม่ทำ = agent เขียนระบบหลักโดยไม่มีใครรับผิด | จำนวนประเภทการเปลี่ยนสถานะที่มีเจ้าของ |
| ตัด credential ตรงของ agent ให้ผ่านตัวกลางเดียว | Security + platform team | กระทบงานที่ใช้อยู่ ต้องทำทีละระบบ | % การเขียนระบบหลักโดย agent ที่ผ่านตัวกลาง (ต้องวัด baseline ก่อน) |
| เขียน invariants 3 ข้อแรกเป็น automated check | Platform / SRE | check ผ่านแต่ไม่ครอบคลุมจริง | จำนวนครั้งที่ invariant ถูกละเมิดต่อเดือน |
| กำหนดพฤติกรรมเมื่อ decision runtime ล่ม (fail closed หรือ degrade) | Architecture board | ล่มแล้วทั้งองค์กรหยุด หรือเปิดทางลัดชั่วคราวจนกลายเป็นถาวร | เวลาที่ระบบอยู่ในโหมด degrade |
**ตัวอย่างในบริบทไทย (สมมติ):** บริษัทประกันให้ agent ช่วยอนุมัติเคลมค่ารักษาไม่เกิน 3,000 บาท agent ไม่มีสิทธิ์เขียนระบบเคลมตรง ทุกคำขอส่งไปที่ตัวกลางซึ่งยืนยันตัว agent ดึงประวัติกรมธรรม์ ตรวจกฎ (วงเงิน, ไม่มีประวัติฉ้อฉล) ออกสัญญาให้อนุมัติเคลมนั้นได้ครั้งเดียวภายใน 15 นาที แล้วเก็บเหตุผลและเอกสารประกอบลงที่เก็บหลักฐานแบบเพิ่มได้อย่างเดียว เคลมที่เกินวงเงินส่งให้เจ้าหน้าที่พร้อมข้อมูลครบ

## เล่าต่อ
- **ถาม (เข้าใจ):** ต่างจากการใส่ guardrail ใน prompt ยังไง → **ตอบ:** guardrail ใน prompt ขอให้โมเดลทำตาม แต่ตัวกลางนี้ทำให้โมเดลทำอย่างอื่นไม่ได้ เพราะสิทธิ์อยู่นอกโมเดล
- **ถาม (ท้าทาย):** ผ่านด่านเยอะแบบนี้ไม่ช้าเหรอ → **ตอบ:** ช้าลงหลักร้อยมิลลิวินาทีถึงวินาที สำหรับงานที่เปลี่ยนเงินหรือสัญญาคุ้ม ส่วนงานอ่านอย่างเดียวไม่ต้องผ่านครบทุก plane
- **ถาม (เริ่มยังไง):** ไม่มีทีมใหญ่ทำได้ไหม → **ตอบ:** ได้ เริ่มจากฟังก์ชันกลางตาม pseudo code หนึ่งตัว ใช้ IAM และ policy engine ที่มีอยู่ และเก็บ log แบบเพิ่มได้อย่างเดียว ก่อนขยายเป็น 4 planes

## ทบทวนความจำ
1. EAGA ปกป้องอะไรเป็นศูนย์กลาง → Protected enterprise state: operational, informational, strategic, financial, human, assets
2. 6 governance domains มีอะไรบ้าง → Governance, Identity, Context governance, Coordination, Execution, Assurance
3. 4 runtime planes คืออะไร → Decision (governance), Coordination (orchestration), Execution, Evidence (assurance)
4. Invariant ข้อ 1 และ 2 คืออะไร → Governance ข้ามไม่ได้ · enterprise state เปลี่ยนผ่าน governed transitions เท่านั้น
5. EAGA เป็นมาตรฐานสาธารณะไหม → ไม่พบในการค้นหา น่าจะเป็นกรอบของผู้ทำภาพ แนวคิดใกล้เคียง PDP/PEP ของ NIST

## เชื่อมโยง
- [[2026-11-16-ai-agent-reference-architecture]] — หลัก "โมเดลเสนอ policy นอกโมเดลอนุญาต" คือแกนเดียวกับ Decision runtime แยกจาก Execution runtime
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — decision rights ในเส้น traceability ต้องมีเจ้าของตาม RACI
- [[2026-11-12-ai-agent-context-types]] — context governance domain คือการคุม context แบบ "รู้" ให้สดและเชื่อถือได้
- [[2026-11-17-integration-to-autonomous-orchestration]] — orchestration fabric ในภาพนั้นต้องมีชั้น governance แบบนี้ครอบ
- [[2026-11-17-traditional-vs-agentic-development]] — security shift "governing autonomous decisions" ถูกขยายเป็นสถาปัตยกรรมเต็มในภาพนี้
- [[2026-11-17-enterprise-ai-orchestration-engine]] — EAGA บอกว่าต้องคุมอะไร ภาพนี้บอกว่าชั้น runtime ทำงานอย่างไรทีละคำขอ
- [[2026-11-17-ai-replayability]] — evidence runtime และ immutable evidence store ของ EAGA คือที่เก็บ replay package
- [[2026-11-17-digital-workforce-system-challenges]] — "Secure & governed" ในภาพ ต้องมีโครงแบบ EAGA จึงจะเป็นจริง
- [[2026-11-17-enterprise-ai-data-leak-points]] — context governance domain (classification & sensitivity) คุมข้อ 4–5 และ execution domain คุมข้อ 11
- [[2026-11-18-retail-decision-authority-engineering]] — หลักเดียวกันในงานสถาปัตยกรรม: กฎที่ระบบบังคับใช้ และบันทึกตรวจย้อนได้
- [[2026-11-18-six-layers-ai-governance]] — ชั้น 3 และ 6 ในรูปด่านที่ agent ต้องผ่านพร้อมหลักฐาน
- [[2026-11-18-ai-agent-operating-foundation]] — governance gate ในรูปด่านที่ต้องมีหลักฐาน
- [[2026-11-18-ai-governance-architecture-discipline]] — governance ที่ฝังในสถาปัตยกรรมเป็นด่านและหลักฐาน
- [[2026-11-19-ai-governance-map-6-layers]] — ด่านที่ agent ต้องผ่านพร้อมหลักฐาน
- [[2026-12-13-architecture-governance-folklore-to-living-map]] — governance ที่ฝังในสถาปัตยกรรม

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** infographic แนวนอน มุมซ้ายบนเป็นโลโก้รูปเสาวิหาร "EAGA — Enterprise Autonomous Governance Architecture" ไม่มีชื่อผู้เขียน · ผู้ใช้แนบคำอธิบายภาษาไทยมาด้วย
**หัวเรื่อง:** EAGA Constitutional Reference Implementation v1.0 · Govern autonomous work. Protect enterprise state. Earn trust. Deliver value. · กล่องขวาบน "Protected constitutional object": enterprise state คือวัตถุตามธรรมนูญ ทุก domain มีไว้เพื่อกำกับ ปกป้อง และเสริมมัน (เรียบเรียง)
**WHY (constitution & outcomes):** Mission — กำกับงานอัตโนมัติที่อาจกระทบสถานะองค์กร (เรียบเรียง) · Enterprise outcomes: Trusted autonomous operations · Faster decision cycles · Continuous compliance · Risk-aware execution · Explainable AI & automation · Enterprise resilience · Lower operational cost · Regulatory readiness · Human-AI collaboration · Sustainable governance
**Constitutional traceability:** Constitutional principles → Obligations → Decision rights → Guarantees → Constitutional contracts → Capabilities → Runtimes & components → Evidence → Enterprise state impact · "Every implementation element is derived from constitutional principles"
**Principles:** Enterprise sovereignty (state คือสิ่งที่ปกป้อง) · Accountability (ทุกการตัดสินใจระบุผู้รับผิดได้) · Transparency (explainability ต่อรองไม่ได้) · Integrity (ข้อมูล บริบท การตัดสินใจ เชื่อถือได้และเห็นร่องรอยการแก้) · Security & privacy · Reliability & resilience · Fairness & ethics · Continuous governance (เรียบเรียง)
**WHAT — governance domains (constitutional authorities):** 1 Governance (intent & policy, decision rights & authority, risk & compliance, continuous governance — guarantee: authorized, compliant, accountable) · 2 Identity (identity lifecycle, authentication & attestation, trust anchors — unique, valid, continuous, revocable) · 3 Context governance (provenance & lineage, classification & sensitivity, freshness & quality — trusted, relevant, valid context) · 4 Coordination (workflow orchestration, dependency management, human-in-the-loop, long-running processes — ordered, consistent, aligned) · 5 Execution (controlled execution, tool & service invocation, external system interaction, autonomous work — governed, bounded, evidence-backed) · 6 Assurance (evidence & observability, audit & accountability, trust evaluation, explainability — traceable, explainable, auditable) · วงกลางมีป้าย "Constitutional interaction model (CIM)" · ศูนย์กลาง: Protected enterprise state — Operational · Informational · Strategic · Financial · Human · Assets
**Artifacts:** Decision right · Guarantee (qualified) · Contract · Pre/post conditions · Evidence · Failure semantics · Resilience semantics · Temporal validity · Version & traceability
**HOW — runtime architecture (four runtime planes):** 1 Decision runtime (governance plane): Intent → Policy decide → Authorize → Contract bind — policy engine, rule engine, decision service · 2 Coordination runtime (orchestration plane): Plan → Orchestrate → Assign → Monitor — workflow engine, scheduler, event orchestrator · 3 Execution runtime: Select tool → Invoke → Execute → Result — agent runtime, tools, connectors, sandboxing · 4 Evidence runtime (assurance plane): Capture → Validate → Store → Index — telemetry, audit, evidence service, immutable log
**Knowledge & data:** Operational systems (ERP, CRM, HRMS, PLM, SCM, finance, IoT) → Semantic knowledge graph (entities, relationships, rules, business ontology) → Retrieval / vector index (embeddings, similarity search, context retrieval) → Evidence store (immutable: append-only, cryptographically verifiable, tamper-proof)
**Integration & connectivity:** API gateway · Event bus (Kafka / Pulsar) · Streams · GraphQL · gRPC · REST · WebSockets · EDI / B2B · File / batch
**Deployment & infrastructure (technology-neutral):** Modes: Cloud · Hybrid · Private (Kubernetes / OpenShift) · Edge · Sovereign (air-gapped / regulated) · Infra: compute, storage, network, service mesh, load balancer, DNS & DHCP, secrets management, backup & DR · Security: IAM/SSO, KMS/HSM, WAF, DLP, SIEM/SOC, vulnerability mgmt, compliance automation
**Runtime constitutional invariants:** 1 Governance cannot be bypassed · 2 Enterprise state changes only through governed transitions · 3 Every execution produces evidence · 4 Every decision remains attributable · 5 Every identity remains valid throughout execution · 6 Every contract is version-controlled · 7 Every interaction is constitutionally traceable · 8 Every governance decision remains explainable · 9 Every failure triggers resilience behavior · 10 Every constitutional guarantee is continuously monitored
**Constitutional consensus:** เมื่อ domain เห็นต่าง ใช้กฎ consensus ตัดสินจาก policy, identity, context, authority, evidence และ risk (เรียบเรียง)
**Resilience semantics (lifecycle):** Detect → Degrade gracefully → Contain → Compensate → Recover → Restore → Learn · "resilience is proactive, layered, and continuous"
**Pseudo code — constitutional flow:** ReceiveIntent → Identity.attest(actor) → Context.resolve → Governance.authorize(actor, intent, context) → ถ้าไม่ผ่าน Reject(reason) → ConstitutionalContract.bind(decision) → ExecutionRuntime.execute(contract) → Assurance.capture(result) → EnterpriseState.transition(result, evidence) → Assurance.evaluate → Governance.learn(evidence) → return result (เรียบเรียงจาก 21 บรรทัด)
**Constitutional trust boundaries:** Identity established → Authority delegated → Policy evaluated → Contract bound → Execution authorized → Evidence captured → Record immutable
**Legend & ท้ายภาพ:** WHY (ส้ม) · WHAT (น้ำเงิน) · HOW (เขียว) · governance domain · runtime plane · data / knowledge layer · flow · trust boundary · external system · "Architecture is a constitution. Implementation is a responsibility."
**โครงสร้างภาพ:** สามแถบซ้อนตามแนวตั้ง WHY (ส้ม) → WHAT (น้ำเงิน) → HOW (เขียว) ตามด้วย deployment · ตรงกลาง WHAT เป็นวงกลม state ล้อมด้วย 6 domain และลูกศรสองทาง · คอลัมน์ขวาเป็นกฎ: invariants, consensus, resilience, pseudo code, trust boundaries · ข้อความหลักอยู่วงกลางและ invariant ข้อ 1–2
**สิ่งที่ภาพเพิ่มจากข้อความ:** วาง state ไว้กลางและให้ทุกอย่างหันเข้าหา ทำให้เห็นว่า governance มีไว้ปกป้องข้อมูลองค์กร ไม่ใช่ปกป้องตัว AI

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| EAGA เป็น reference architecture v1.0 | ⚠️ ไม่พบในการค้นหา — ไม่มีแหล่งสาธารณะใช้ชื่อนี้ มีกรอบใกล้เคียงในงานวิจัยปี 2026 เช่น UPA, AGL-1 ภายใต้ชื่ออื่น | ค้นหาเว็บ: [UPA (arXiv)](https://arxiv.org/pdf/2609.06543) · [AGL-1 (alphaXiv)](https://www.alphaxiv.org/abs/2607.03516) |
| การแยก "ตัดสิน" (decision runtime) ออกจาก "บังคับใช้/ลงมือ" | ✅ แนวคิดสอดคล้องกับ PDP/PEP ของ NIST: PDP คำนวณการตัดสินจาก policy, PEP บังคับใช้ตอนมีคำขอเข้าถึง | ต้นทาง: [NIST CSRC — PEP](https://csrc.nist.gov/glossary/term/policy_enforcement_point) · [NIST ZTA glossary](https://pages.nist.gov/zero-trust-architecture/glossary.html) |
| "ควบคุมความเสี่ยงได้ 100%" (คำอธิบายที่แนบ) | ❌ เกินจริง — กรอบนี้ทำให้ตรวจสอบและจำกัดขอบเขตได้ ไม่มีกรอบใดทำให้ความเสี่ยงเป็นศูนย์ (ความเห็น) | — |

### แหล่งอ้างอิง
- infographic ต้นฉบับและคำอธิบายภาษาไทยที่ผู้ใช้แนบมา
- [NIST CSRC glossary — Policy Enforcement Point](https://csrc.nist.gov/glossary/term/policy_enforcement_point)
- [NIST Zero Trust Architecture glossary](https://pages.nist.gov/zero-trust-architecture/glossary.html)
