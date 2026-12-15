---
title: Agent Policy Decision Point (PDP) — agent เสนอ PDP ตัดสิน PEP บังคับ
source: "Agent Policy Decision Point (PDP)" (ภาพสองฉบับ + โพสต์ LinkedIn สองฉบับ, Enterprise Architecture Practitioner Series) — ผู้เขียนไม่ระบุ — ลิงก์ไม่ระบุ
source_date: unknown
captured: 2026-12-03
type: infographic
tags: [#AI-governance, #authorization, #policy-as-code, #agentic-AI, #CloudOps]
related: [[2026-12-03-agent-delegation-architecture]], [[2026-12-03-digital-twin-simulation-agent]], [[2026-12-03-enterprise-ready-ai-agent]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-12-02-agent-evolution-mcp-api-identity]], [[2026-11-18-ai-governance-architecture-discipline]], [[2026-11-30-ledger-core-erp-thought-machine]], [[2026-12-03-gcc-tech-opportunities-2027]], [[2026-12-03-data-governance-to-ai-governance]], [[2026-12-03-ai-agent-security-control-map]], [[2026-12-03-shared-enterprise-ontology-agents]], [[2026-12-04-workflow-vs-agent-refund]], [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]], [[2026-12-08-context-graph-what-how-why]], [[2026-12-08-pre-bill-readiness-six-dimensions]], [[2026-12-08-data-cleaning-eight-steps]], [[2026-12-08-ontology-guardrails-agent-loop]]
---

# Agent Policy Decision Point (PDP) — agent เสนอ PDP ตัดสิน PEP บังคับ

**Infographic:** [agent-pdp-infographic.html](../assets/agent-pdp-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/1sjQ9EhrFX5ciW8zrv2aN7) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [agent-pdp-replica.html](../assets/agent-pdp-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/5xySvsTntHhHz82rXYGKqK) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica ฉบับ 2:** [agent-pdp-v2-replica.html](../assets/agent-pdp-v2-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/SSUw9ShSbTFnXcQLbprtZH) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

> **คำถามที่เรื่องนี้ตอบ:** agent รู้วิธี restart ระบบหรือลบฐานข้อมูลได้ แล้วใครเป็นคนตัดสินว่ามันทำได้จริงหรือไม่ ก่อนที่มันจะลงมือ

## เข้าใจใน 2 นาที
คืนแคมเปญเดียวกันของร้านค้าออนไลน์ agent ฝั่ง CloudOps วิเคราะห์แล้วเสนอสามอย่าง: ดู metrics ของ cluster, restart ระบบชำระเงินใน production และ export log ที่มีข้อมูลลูกค้าไปให้ทีมภายนอกดู ทั้งสามอย่าง agent รู้วิธีทำ และเครื่องมือก็ต่อไว้แล้ว ถ้าไม่มีใครขวาง มันจะทำทั้งหมดทันที (ตัวอย่างสมมติ)

แก่นของภาพคือ รู้วิธีทำไม่เท่ากับมีสิทธิ์ทำ ต้องมีชั้นตัดสินสิทธิ์ที่แยกจากโมเดล โมเดลสร้างแค่ "ความตั้งใจ" ส่วน PDP (บริการกลางที่ตัดสินสิทธิ์) เทียบคำขอกับ policy และบริบท แล้ว PEP (ด่านบังคับที่ tool gateway) ทำตามคำตัดสินนั้น เหมือน รปภ. หน้าห้องเซิร์ฟเวอร์ที่โทรถามฝ่ายอาคารทุกครั้งก่อนเปิดประตู ฝ่ายอาคารดูระเบียบ ระดับบัตร และตารางงาน แล้วตอบว่า เข้าได้ ห้ามเข้า หรือรอหัวหน้าเซ็น

### 3 เรื่องที่ต้องจำ
1. **ทุกการเรียกเครื่องมือผ่านด่าน** — PEP ดักคำขอที่ tool gateway เช่น MCP หรือ API proxy จัดรูปแบบให้เป็นมาตรฐาน แล้วส่งให้ PDP ตัดสิน agent ห้ามข้ามด่านไปเรียกเครื่องมือตรง · *ในฉากของเรา:* คำสั่ง restart ไม่ได้ไปถึง Kubernetes ตรง แต่ถูกดักที่ gateway ก่อน
2. **สี่บทบาทแยกกัน** — PAP (จุดเขียนและอนุมัติ policy) เก็บ policy เป็นเวอร์ชันแบบโค้ด, PIP (จุดให้ข้อมูลบริบท) บอกตัวตน ขอบเขตที่ได้รับมอบ ระดับความลับของทรัพยากร สภาพแวดล้อม ความเสี่ยง และช่วงเวลาที่อนุญาตให้เปลี่ยนระบบ, PDP ตัดสิน, PEP บังคับ · *ในฉากของเรา:* PIP บอกว่าเป็น production ช่วงห้ามเปลี่ยนระบบ PDP จึงตอบว่าต้องมีใบอนุมัติ
3. **สามคำตอบ และหลักฐานทุกครั้ง** — ALLOW ทำได้ในขอบเขต, DENY บล็อกและบันทึกเหตุผล, REQUIRE APPROVAL ส่งคนอนุมัติแล้วประเมินใหม่ก่อนทำ ค่าตั้งต้นคือปฏิเสธ ถ้าระบบตัดสินล่มให้ปิดไว้ก่อนสำหรับงานอ่อนไหว · *ในฉากของเรา:* ดู metrics ผ่าน, restart รอใบอนุมัติ, export log ถูกปิดข้อมูลลูกค้าก่อนหรือถูกปฏิเสธ

**คำช่วยจำ:** ผ่านด่านทุกครั้ง · เขียน ให้ข้อมูล ตัดสิน บังคับ แยกกัน · ผ่าน ห้าม รออนุมัติ พร้อมหลักฐาน

### ระวัง
- PDP ตั้งเป็นศูนย์กลางในเชิงตรรกะได้ แต่ตอนรันจริงควรกระจายไปใกล้ gateway เพื่อไม่ให้ช้าหรือเป็นจุดล่มจุดเดียว
- ตัวอย่าง policy ในภาพ (GKE, restart, delete) เป็นตัวอย่าง CloudOps ไม่ใช่ policy มาตรฐาน

### เล่าต่อใน 1 นาที
> agent รู้วิธีทำ ไม่ได้แปลว่ามีสิทธิ์ทำครับ คืนที่ระบบชำระเงินช้า agent เสนอทั้งดู metrics, restart production และ export log ลูกค้า เรื่องแรก ทุกคำขอต้องผ่านด่านที่ gateway ห้ามเรียกเครื่องมือตรง เรื่องที่สอง แยกคนเขียนกฎ คนให้ข้อมูลบริบท คนตัดสิน และคนบังคับ ออกจากกัน เรื่องสุดท้าย คำตอบมีสามแบบ ผ่าน ห้าม หรือรออนุมัติ และทุกคำตอบเก็บหลักฐานไว้ agent เสนอ PDP ตัดสิน PEP บังคับ

### ทำพรุ่งนี้
ทีม platform เลือกเครื่องมือที่อันตรายที่สุดหนึ่งตัวที่ agent เรียกได้ แล้วเขียน policy สามบรรทัด: กรณีผ่าน กรณีห้าม กรณีรออนุมัติ พร้อมผู้อนุมัติ

---

## เจาะลึก
### โครงของต้นฉบับ
หกส่วน: 1 Policy governance plane (PAP → Versioned policy repository → PDP ← PIP) · 2 Runtime authorization (User → AI Agent → PEP ⇄ PDP แล้วบังคับไปที่ MCP tools · Cloud APIs · ITSM) · 3 Decision outcomes · 4 CloudOps policy examples · 5 Production guardrails หกข้อ · 6 Decision evidence หกช่อง

| การกระทำของ agent | คำตัดสินในภาพ |
|---|---|
| Read GKE metrics | Allow |
| Restart production workload | Approved change required |
| Delete protected database | Deny |
| Export sensitive logs | Deny or redact based on policy |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| PAP · PIP · PDP · PEP | ใช้แบบแผนเดียวกับสถาปัตยกรรม XACML ที่มีมานาน นำมาใช้กับ agent **(อนุมาน)** |
| The same agent can receive different decisions… | สิทธิ์ขึ้นกับบริบท ไม่ได้ผูกตายกับตัว agent **(เรียบเรียง)** |
| Re-evaluation when approval or context changes | ใบอนุมัติไม่ใช่เช็คเปล่า ต้องตรวจใหม่ก่อนลงมือ **(เรียบเรียง)** |
| Agents propose. PDP decides. PEP enforces. | หลักเดียวกับ "agent เสนอ business contract ตัดสิน" ในโน้ต ledger-core ERP **(ความเห็น)** |

### มุมวิพากษ์
- ภาพไม่บอกว่าใครเป็นเจ้าของ policy ฝั่งธุรกิจ ถ้า IT เขียนเองหมด policy จะไม่ตรงกับความเสี่ยงที่ธุรกิจยอมรับ **(ความเห็น)**
- การจัดรูปแบบคำขอ (normalize) เป็นงานยาก เครื่องมือแต่ละตัวพูดคนละภาษา ถ้าทำไม่ครบ policy จะมีช่องโหว่ **(อนุมาน)**
- ไม่ได้พูดถึงผลด้านความหน่วงและต้นทุนเมื่อต้องตัดสินทุกการเรียก
- โพสต์ไม่มีตัวเลขหรือกรณีจริงที่ตรวจได้

### นำไปใช้
- **Risk + เจ้าของระบบ** · ตัดสินว่า action ไหน allow / deny / require approval ในแต่ละสภาพแวดล้อม · วัดสัดส่วนคำขอแต่ละแบบ และเวลารออนุมัติ (ต้องวัดก่อน)
- **ทีม platform** · ตัดสินว่าเครื่องมือไหนต้องผ่าน PEP · วัดจำนวนการเรียกเครื่องมือที่ไม่ผ่าน gateway (เป้าศูนย์)
- **Audit** · ตัดสินช่องหลักฐานขั้นต่ำ · วัดสัดส่วนคำตัดสินที่มี policy version และ trace ID ครบ (เป้า 100%)

### คนฟังอาจถาม
- **"ใส่กฎไว้ใน system prompt ไม่พอหรือ"** — ไม่พอ โมเดลอาจถูกหลอกหรือเข้าใจผิด กฎต้องอยู่ในระบบที่โมเดลแก้ไม่ได้
- **"PDP ล่มแล้วงานหยุดหมดไหม"** — งานอ่อนไหวควรหยุดไว้ก่อน (fail closed) ส่วนงานอ่านอย่างเดียวออกแบบให้มี cache หรือ PDP สำรองใกล้ gateway
- **"เริ่มยังไง"** — ตั้ง default deny ที่ gateway กับเครื่องมือเสี่ยงตัวเดียว เขียน policy สามแบบ แล้วเก็บหลักฐานทุกคำตัดสิน

### ฉบับที่สอง: แปดมิติ และ Conditional ไม่ใช่ใบอนุญาต
ผู้เขียนเดียวกัน (อนุมาน จากชื่อซีรีส์) ทำภาพและโพสต์ฉบับที่สอง เนื้อเดิมยังอยู่ แต่เพิ่มสี่เรื่อง:

1. **สาย agent ยาวขึ้น** — User → Supervisor Agent → Specialist Agent → PEP คำขอที่มาถึงด่านอาจผ่าน agent มาหลายทอด PDP จึงต้องตรวจว่าการมอบสิทธิ์ทุกทอดถูกต้องและไม่มีการยกระดับสิทธิ์ (เชื่อมกับโน้ต delegation)
2. **PDP ดูแปดมิติ** — ในฉากคืนแคมเปญ คำขอ export log ลูกค้าโดนมิติที่ 4 และ 8 ก่อนเพื่อน
   1. ตัวตนของ agent และการยืนยันตัวตน
   2. สิทธิ์ของผู้ใช้และขอบเขตที่มอบให้
   3. เครื่องมือและคำสั่งที่ขอ
   4. ทรัพยากรเป้าหมายและระดับความลับ
   5. ขอบเขต tenant และสภาพแวดล้อม
   6. ผลกระทบทางธุรกิจและวงความเสียหาย (blast radius)
   7. ช่วงเวลาเปลี่ยนระบบและสถานะการอนุมัติ
   8. งบประมาณและข้อกำหนดด้าน compliance
3. **คำตอบเปลี่ยนชื่อเป็น Permit / Conditional / Deny** และ PDP ส่ง "decision + obligations" (เงื่อนไขที่ต้องทำ) กลับมา คำสำคัญคือ Conditional ไม่ใช่ใบอนุญาต ต้องได้ใบอนุมัติหรือทำตามเงื่อนไขก่อน แล้วส่งให้ PDP ประเมินใหม่ ใบอนุมัติต้องผูกกับคำสั่งและทรัพยากรตัวนั้นเท่านั้น
4. **วัดผลหกตัว** — สัดส่วนเครื่องมือที่มี policy คุม, เวลาที่ใช้ตัดสิน, จำนวนคำขอไม่มีสิทธิ์ที่ถูกบล็อก, การทำตามขั้นอนุมัติ, ความพร้อมใช้ของระบบตัดสิน และความครบของหลักฐาน

ต่างจากฉบับแรก: PIP ระบุแหล่งชัด (IAM · CMDB · ITSM · ข้อมูลความเสี่ยง), หลักฐานเพิ่ม delegation chain และ execution evidence, guardrail เพิ่ม least privilege, ตัวอย่าง CloudOps เปลี่ยนเป็น Read pod logs → Permit และตัดแถว export log ออก ประโยคปิดยาวขึ้นเป็นห้าทอด: agent เสนอ · PDP อนุญาต · PEP บังคับ · เครื่องมือทำ · ชั้น audit พิสูจน์

**ในฉากของเรา:** ความมั่นใจของ agent ว่า restart แล้วจะหาย ไม่มีผลต่อคำตัดสินเลย สิ่งที่ตัดสินคือตัวตนที่ยืนยันแล้ว บริบทของทรัพยากร และ policy

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Policy Decision Point (PDP) | บริการที่เทียบคำขอกับ policy และบริบท แล้วตอบคำตัดสินพร้อมเงื่อนไข | ฝ่ายอาคารที่ตัดสินว่าเปิดประตูได้ไหม | แยกอำนาจตัดสินออกจากตัว agent | restart production → ต้องมีใบอนุมัติ | ฝังกฎในโค้ดของ agent แต่ละตัว |
| Policy Enforcement Point (PEP) | จุดที่ดักคำขอ ส่งให้ PDP ตัดสิน และบังคับผล | รปภ. หน้าประตู | ทำให้คำตัดสินมีผลจริง | tool gateway หน้าทุก MCP tool | มีทางลัดเรียกเครื่องมือตรง |
| Policy Administration Point (PAP) | จุดที่เขียน อนุมัติ จัดเวอร์ชัน และเผยแพร่ policy | ฝ่ายร่างระเบียบ | policy เปลี่ยนได้โดยมีการทบทวนและย้อนกลับได้ | policy repo ที่ต้อง review ก่อน merge | แก้ policy ตรงบนระบบจริง |
| Policy Information Point (PIP) | แหล่งข้อมูลบริบทที่เชื่อถือได้ให้ PDP | ตารางเวรและทะเบียนบัตร | คำตัดสินขึ้นกับสภาพจริง | production · ช่วงห้ามเปลี่ยนระบบ · ความเสี่ยงสูง | ข้อมูลบริบทเก่าหรือไม่ยืนยัน |
| Fail closed | เมื่อระบบตัดสินล่ม ให้ปฏิเสธไว้ก่อน | ประตูล็อกเองเมื่อไฟดับ | กันความเสียหายช่วงระบบมีปัญหา | PDP ไม่ตอบ → ไม่ restart | ใช้กับทุกงาน จนงานอ่านก็หยุดหมด |
| Decision evidence | บันทึกของทุกคำตัดสิน: decision ID ตัวตน agent action และทรัพยากร policy version เหตุผล trace ID | ใบเสร็จของการตัดสิน | ตอบ audit ได้ว่าทำไมอนุญาตหรือปฏิเสธ | deny เพราะ policy v12 ข้อ protected-db | เก็บแค่ผลไม่เก็บเหตุผลและเวอร์ชัน |
| Obligation | เงื่อนไขที่ PDP แนบมากับคำตัดสิน ซึ่ง PEP ต้องทำก่อนหรือหลังลงมือ | หมายเหตุท้ายใบอนุญาต | ทำให้คำตอบ "ได้ แต่…" บังคับใช้ได้จริง | ต้องมีใบ change ที่อนุมัติ · ต้องปิดข้อมูลส่วนตัวก่อน export | ถือว่า Conditional คือผ่านแล้วลงมือเลย |
| Blast radius | ขอบเขตความเสียหายถ้าการกระทำนั้นผิดพลาด | ระเบิดลูกนี้กระทบไปไกลแค่ไหน | ใช้แยกงานที่ทำเองได้กับงานที่ต้องมีคนอนุมัติ | restart pod เดียว vs restart ทั้ง cluster | ประเมินจากชื่อคำสั่ง ไม่ดูทรัพยากรเป้าหมาย |

**คำที่มีอยู่แล้ว:** [[glossary#Policy-as-code]] — ที่นี่คือ versioned policy repository · [[glossary#Agent identity]] · [[glossary#Approval queue]] — ปลายทางของ REQUIRE APPROVAL

## ทบทวนความจำ
1. ทำไมต้องมี PDP แยกจากโมเดล → โมเดลสร้างความตั้งใจ แต่การอนุญาตต้องตัดสินโดยระบบที่โมเดลแก้ไม่ได้
2. สี่บทบาท PAP PIP PDP PEP ทำอะไร → เขียน policy · ให้บริบท · ตัดสิน · ดักและบังคับ
3. คำตัดสินมีกี่แบบ → ALLOW · DENY · REQUIRE APPROVAL
4. restart production workload ในภาพได้คำตอบอะไร → ต้องมี change ที่อนุมัติแล้ว
5. กับดักที่ทำให้ทั้งระบบไร้ผลคืออะไร → agent เรียกเครื่องมือตรงโดยข้าม PEP
6. คำตอบ Conditional แปลว่าลงมือได้ไหม → ไม่ได้ ต้องได้อนุมัติหรือทำตามเงื่อนไขก่อน แล้วประเมินใหม่
7. PDP ฉบับที่สองดูกี่มิติ → แปด: ตัวตน · สิทธิ์ที่มอบ · เครื่องมือ · ทรัพยากร · tenant/สภาพแวดล้อม · ผลกระทบ · ช่วงเปลี่ยนระบบ · งบและ compliance

## เชื่อมโยง
- [[2026-12-03-agent-delegation-architecture]] — ภาพคู่กันในซีรีส์: policy engine ของ delegation gateway คือ PDP ตัวนี้
- [[2026-12-03-enterprise-ready-ai-agent]] — Action Limits, Audit Trail, Approval Queue ในห้าวงคือผลของ PDP และ PEP
- [[2026-11-16-ai-agent-reference-architecture]] — policy นอกโมเดลอนุญาต แนวคิดเดียวกัน
- [[2026-12-02-agent-evolution-mcp-api-identity]] — Identity → Policy → Tool: PDP คือขั้น Policy
- [[2026-11-18-ai-governance-architecture-discipline]] — governance ต้องฝังในสถาปัตยกรรม PDP คือรูปธรรมหนึ่ง
- [[2026-12-03-digital-twin-simulation-agent]] — ชั้น agent ที่ "คนอนุมัติงานเสี่ยงสูง" คือคำตอบ Conditional ของ PDP
- [[2026-11-30-ledger-core-erp-thought-machine]] — agent เสนอ business contract ตัดสิน หลักเดียวกันฝั่งการเงิน
- [[2026-12-03-gcc-tech-opportunities-2027]] — ข้อ 04 และ 05 (agent governance, audit tools) ต้องใช้ชั้นตัดสินสิทธิ์แบบนี้
- [[2026-12-03-data-governance-to-ai-governance]] — agent guardrails ทำได้จริงด้วย PDP และ PEP
- [[2026-12-03-ai-agent-security-control-map]] — "approval for high-impact actions" และ "restrict tool access" ทำผ่าน PDP และ PEP
- [[2026-12-03-shared-enterprise-ontology-agents]] — ขั้น Policy Evaluation ทำจริงด้วย PDP
- [[2026-12-04-workflow-vs-agent-refund]] — ขั้นจ่ายเงินที่ต้องมีคนอนุมัติคือ REQUIRE APPROVAL ใน PDP
- [[2026-12-07-data-models-to-knowledge-graphs-agentic-ai]] — เติมสิ่งที่ภาพขาด: agent ที่ Execute ต้องผ่านด่านสิทธิ์
- [[2026-12-08-context-graph-what-how-why]] — ที่ที่กฎและ override ถูกบังคับและบันทึก
- [[2026-12-08-pre-bill-readiness-six-dimensions]] — ข้อกำหนดของลูกค้าคือ policy ที่ตรวจก่อนลงมือ แบบเดียวกับ PDP
- [[2026-12-08-data-cleaning-eight-steps]] — สิทธิ์ของ agent (ข้อ 5–6) ตัดสินที่ด่านนโยบาย
- [[2026-12-08-ontology-guardrails-agent-loop]] — ตัวตรวจในวง tool use คือจุดตัดสินนโยบายก่อน agent ลงมือ ตามหลัก "agent เสนอ กฎตัดสิน"

## ภาคผนวก
### โครงสร้างภาพ
ภาพแนวตั้งโทนเขียวหัวเป็ดเข้ม หกแผง หัวแผงเป็นแถบเข้มมีเลขและคำอธิบายด้านขวา แผง 1 flow ซ้ายไปขวา PDP กล่องเข้ม PIP มีรายการจุดเขียว แผง 2 flow มีเส้นเขียว (request) และเส้นประส้ม (evaluation) แผง 3 การ์ดสามสี (เขียว แดง เหลือง) แผง 4 ตารางสองคอลัมน์ แผง 5 การ์ดหกใบ แผง 6 ไอคอนหกช่อง ท้ายเป็นแถบคำขวัญเข้ม

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| PAP, PIP, PDP, PEP เป็นบทบาทในสถาปัตยกรรม XACML: PEP ขอคำตัดสิน PDP ตัดสินจาก policy ของ PAP และ attribute จาก PIP | ✅ ยืนยัน (นิยามจากร่าง OASIS ยุคแรก XACML 3.0 รับรองปี 2013) | มาตรฐาน — [OASIS XACML draft](https://www.oasis-open.org/committees/xacml/repository/draft-xacml-schema-policy-18d.doc) · [สรุป XACML](https://en.wikipedia.org/wiki/XACML) |
| PDP ใน XACML ตอบ Permit / Deny / NotApplicable / Indeterminate | ✅ ยืนยัน · ภาพนี้ใช้ Allow / Deny / Require approval ซึ่งเป็นการออกแบบของผู้เขียน | แหล่งเดียวกัน |
| XACML มี obligations ที่ PDP ส่งมากับคำตัดสินให้ PEP ปฏิบัติ | ✅ ยืนยัน · ชื่อ Conditional เป็นการออกแบบของผู้เขียน | แหล่งเดียวกับข้อบน |
| สามารถรวมศูนย์ PDP เชิงตรรกะแต่กระจายการประเมินได้ | ⚠️ ความเห็นของผู้เขียน | โพสต์ต้นฉบับ |

### แหล่งอ้างอิง
- Agent Policy Decision Point (PDP) (ภาพ + โพสต์ LinkedIn) — ผู้เขียนไม่ระบุ · OASIS XACML

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: ENTERPRISE ERRCHITECTURE PRACTITIONER SERIES (สะกดตามภาพ) · AGENT POLICY DECISION POINT (PDP) · Central policy decision service that evaluates an AI agent's action request against enterprise policies, context, and risk, and returns a decision and conditions for secure, governed execution.
- 1 POLICY GOVERNANCE PLANE (Define, manage, and evaluate policies for agent actions.): Policy Administration Point (PAP) — Author, update, and publish policies → Versioned policy repository — Versioned policies, including agent, tool, resource, and risk rules → PDP Policy Decision Point — Evaluate requests against policies and context to return a decision ← Policy Information Point (PIP) — Supply verified, real-time context for evaluation: Verified identity · Delegation scope · Resource classification · Environment (e.g., dev / test / prod) · Risk (e.g., low / medium / high) · Change window (e.g., open / closed)
- 2 RUNTIME AUTHORIZATION (Authorize each agent action at runtime using policy evaluation and enforcement.): User (Provides goal or request) → AI Agent (Plans and requests a tool action) → PEP (Policy Enforcement Point) At tool gateway (e.g., MCP, API proxy) · ① Normalized action request (what, which resource, context) → PDP · ② Decision + conditions (allow / deny / require approval, with constraints) · ③ Enforce result (apply decision and conditions) → MCP tools (e.g., operational tools) · Cloud APIs (e.g., GKE, compute, storage) · ITSM (e.g., change, incident, request) · Flow legend: Request path · Evaluation path
- 3 DECISION OUTCOMES: ALLOW — Scoped execution · DENY — Block and log · REQUIRE APPROVAL — Human review and re-evaluation
- 4 CLOUDOPS POLICY EXAMPLES: ดูตารางในเจาะลึก
- 5 PRODUCTION GUARDRAILS: Default deny · Short-lived credentials · No direct tool bypass · Recheck before execution · Versioned policy tests · Fail closed on sensitive actions
- 6 DECISION EVIDENCE (Record a complete, auditable trail for every decision.): Decision ID · Agent identity · Action and resource · Policy version · Reason · Trace ID

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `knowing how to perform an action does not mean it has the authority to execute it` — แปล: รู้วิธีทำไม่ได้แปลว่ามีอำนาจทำ
2. `an independent authorization layer that evaluates proposed actions before execution` — แปล: ชั้นตัดสินสิทธิ์อิสระที่ประเมินก่อนลงมือ
3. `The same agent can receive different decisions` — แปล: agent ตัวเดียวกันได้คำตัดสินต่างกันตามบริบท
4. `logically centralized while evaluation is distributed` — แปล: ศูนย์กลางเชิงตรรกะ แต่ประเมินกระจาย
5. `an LLM generates intent` — แปล: LLM สร้างแค่ความตั้งใจ

**อ้างตรง:** "Agents propose. PDP decides. PEP enforces."
**อ้างอิง:** ผู้เขียนไม่ระบุ · Agent Policy Decision Point (PDP) (Enterprise Architecture Practitioner Series) · ลิงก์ไม่ระบุ · บันทึก 2026-12-03

### ฉบับที่สอง (ภาพ 02 + โพสต์)
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: Enterprise Architecture Practitioner Series · AGENT POLICY DECISION POINT (PDP) · Runtime authorization for sensitive agent actions
- 01 CONTROL PLANE: Policy Administration Point (PAP) → Versioned Policy Store → Policy Decision Point (PDP) ← Policy Information Point (PIP): IAM • CMDB • ITSM • Risk context
- 02 RUNTIME AUTHORIZATION: User → Supervisor Agent → Specialist Agent → Policy Enforcement Point (PEP) — Authorization request → PDP · Decision + obligations ← · EVALUATION DIMENSIONS (8): Agent identity · Delegated authority · Tool & action · Target resource · Tenant & environment · Business risk · Change window · Budget & compliance → PERMIT Scoped execution · CONDITIONAL Obtain approval, re-evaluate · DENY Block and log → Governed execution: Cloud APIs • MCP tools • ITSM • Databases
- 03 CLOUDOPS EXAMPLE: Read pod logs — Permit · Restart production workload — Approval required · Delete production database — Deny
- 04 GUARDRAILS & EVIDENCE: Default deny · Least privilege · Short-lived credentials · Fail closed | Decision ID · Policy version · Delegation chain · Execution evidence
- โพสต์: Measure What Matters — policy coverage, decision latency, blocked unauthorized actions, approval compliance, authorization availability, audit completeness

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `A conditional decision is not permission to execute` — แปล: Conditional ไม่ใช่ใบอนุญาตให้ลงมือ
2. `The agent's confidence does not determine authorization` — แปล: ความมั่นใจของ agent ไม่ได้ตัดสินสิทธิ์
3. `Keep policy evaluation independent of LLM reasoning` — แปล: แยกการประเมิน policy ออกจากการคิดของ LLM
4. `Bind approvals to the exact action and resource` — แปล: ผูกใบอนุมัติกับคำสั่งและทรัพยากรนั้นเท่านั้น
5. `not to restrict autonomy… establish the boundaries` — แปล: ไม่ได้จำกัดความเป็นอิสระ แต่กำหนดขอบเขตที่ทำได้อย่างปลอดภัย

**อ้างตรง (ประโยคปิดภาพ 02):** "The agent proposes. The PDP authorizes. The PEP enforces."
