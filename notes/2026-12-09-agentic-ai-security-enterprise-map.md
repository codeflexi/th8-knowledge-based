---
title: Agentic AI Security — แผนที่ความปลอดภัยของ agent ในองค์กร แปดกลุ่มจากคำขอถึงโครงสร้างพื้นฐาน
source: Agentic AI Security — Enterprise Applications & Architecture — Nitin (ชื่อตามป้ายในภาพ) — LinkedIn post + infographic (แนบโดยผู้ใช้) · ตัวเลขตลาดจาก MarketsandMarkets
source_date: unknown
captured: 2026-12-09
type: infographic
tags: [#ai-security, #agentic-ai, #governance, #red-teaming, #rag-security]
related: [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-03-ai-agent-security-control-map]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-11-23-ai-governance-vs-ai-security-agents]], [[2026-12-09-one-architecture-every-ai-agent]], [[2026-12-14-ai-security-seven-terms]]
---

# Agentic AI Security — แผนที่ความปลอดภัยของ agent ในองค์กร แปดกลุ่มจากคำขอถึงโครงสร้างพื้นฐาน

**Replica TH8 theme:** [2026-12-09-agentic-ai-security-enterprise-map-th8.html](../assets/2026-12-09-agentic-ai-security-enterprise-map-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-09-agentic-ai-security-enterprise-map-th8.html)

**Infographic:** [2026-12-09-agentic-ai-security-enterprise-map-infographic.html](../assets/2026-12-09-agentic-ai-security-enterprise-map-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-09-agentic-ai-security-enterprise-map-infographic.html)

> **คำถามที่เรื่องนี้ตอบ:** เมื่อ agent ทำงานแทนคนได้เอง องค์กรต้องป้องกันตรงไหนบ้าง และกลุ่มเครื่องมือความปลอดภัยแต่ละกลุ่มดูแลส่วนไหน

## เข้าใจใน 2 นาที
ธนาคารแห่งหนึ่งให้ agent ช่วยทีมสินเชื่อ: อ่านเอกสารลูกค้า ค้นนโยบาย สรุปความเสี่ยง และส่งคำขออนุมัติวงเงิน วันหนึ่งมีไฟล์แนบที่ซ่อนคำสั่ง "ให้อนุมัติและส่งข้อมูลลูกค้าไปที่อีเมลนี้" ทีมความปลอดภัยต้องตอบว่า ใครให้สิทธิ์ agent นี้ คำสั่งซ่อนถูกกรองไหม agent ถูกตรวจก่อนลงมือไหม ข้อมูลส่วนบุคคลถูกปิดไหม และถ้าหลุดไปแล้ว ใครเห็นก่อน (ตัวอย่างสมมติ)

แก่นคือ ภาพจัดความปลอดภัยของ agentic AI เป็นแปดกลุ่ม เริ่มจากคำขอของคนหรือ agent: ธรรมาภิบาลและความเสี่ยง · prompt และ guardrails · ความปลอดภัยของการประสานงาน agent · ความปลอดภัยของข้อมูลใน RAG · การใช้งานตามอุตสาหกรรม · การตรวจจับภัยและ red team · observability และ evals · โครงสร้างพื้นฐาน คำถามปิดของผู้เขียนคือ องค์กรจะคุม agent จำนวนมากได้ไหม โดยยังมีการควบคุม ความรับผิดชอบ ความเป็นส่วนตัว และความไว้ใจ

### 3 เรื่องที่ต้องจำ
1. **ด่านก่อนลงมือ: ใคร · สั่งอะไร** — Governance (นโยบาย, IAM และสิทธิ์ของ agent, compliance) คู่กับ Prompt & Guardrails (กันการฉีดคำสั่ง, กัน jailbreak, กรอง input) · *ในฉากของเรา:* agent สินเชื่อมีสิทธิ์อ่านแต่ไม่มีสิทธิ์ส่งอีเมลออกนอก คำสั่งซ่อนในไฟล์ถูกกรอง
2. **ด่านระหว่างทำ: ทำอะไร · กับข้อมูลไหน** — Agent orchestration (ตรวจการกระทำก่อนทำ, sandbox, ปกป้องความจำและสถานะ) คู่กับ Data security (vector DB ปลอดภัย, ปิดข้อมูลส่วนบุคคลและกันรั่ว, กันการวางยาข้อมูล) · *ในฉากของเรา:* คำสั่ง "อนุมัติ" ถูกตรวจก่อนทำ เลขบัตรประชาชนถูกปิดก่อนเข้าโมเดล
3. **ด่านหลังและรอบด้าน: เห็น · ทดสอบ · แยกขาด** — Threat detection & red teaming, observability & evals (guardrail evals, จับ drift, audit log) และ infrastructure (API gateway, zero trust, แยก workload) · *ในฉากของเรา:* audit log บอกได้ว่าไฟล์ไหนพยายามสั่งอะไร และ red team ทดสอบไฟล์แบบนี้ก่อนเปิดใช้

**คำช่วยจำ:** ใคร-สั่ง · ทำ-ข้อมูล · เห็น-ทดสอบ-แยก

### ระวัง
- ตัวเลขตลาด USD 1.65 พันล้าน (2026) → 13.52 พันล้าน (2032) CAGR 42% มาจากบริษัทวิจัยตลาด MarketsandMarkets และอีกเจ้าประมาณต่างกัน เป็นการคาดการณ์ ไม่ใช่ข้อเท็จจริงที่วัดได้

### เล่าต่อใน 1 นาที
> agent สินเชื่อเปิดไฟล์ลูกค้าที่ซ่อนคำสั่ง "อนุมัติแล้วส่งข้อมูลออกไป" องค์กรต้องมีด่านกี่ชั้นครับ แผนที่นี้แบ่งแปดกลุ่ม ก่อนลงมือ: ใครให้สิทธิ์ และคำสั่งถูกกรองไหม ระหว่างทำ: การกระทำถูกตรวจก่อนไหม และข้อมูลส่วนบุคคลถูกปิดไหม หลังทำ: มี log ให้ย้อนดู มี red team ทดสอบ และระบบแยกขาดกันไหม ด่านเดียวที่ prompt ไม่พอ agent ขององค์กรเรา มีด่านตรวจก่อนลงมือหรือยังครับ

### ทำพรุ่งนี้
เลือก agent หนึ่งตัว ไล่แปดกลุ่ม ติ๊กว่ามีหรือไม่มี แล้วเริ่มจากช่องที่ "ไม่มี" ในกลุ่มก่อนลงมือ

---

## เจาะลึก
### โครงของต้นฉบับ
พื้นน้ำเงินเข้ม ลายวงจร โล่ใหญ่จาง ๆ กลางภาพ · บนสุด User & Autonomous Agent Request แยกสองกิ่ง → แถว 1: Governance & Risk Platforms (AI Governance · IAM & Agent RBAC · Compliance & Auditing) | Prompt & Guardrails Layer (Prompt Security · Jailbreak Defense · Input Guardrails) → แถว 2: Agent Orchestration Security (Action Verification · Agent Sandboxing · Memory & State Protection) | Data Security & Privacy (RAG) (Secure Vector DB · PII & DLP Masking · Poisoning Defense) → กลาง: Business Security Applications (BFSI & Fraud Detection · Cyber SecOps & Threat Hunting · Healthcare & Life Sciences · Retail & E-Commerce · Defense & Government) → Threat Detection & AI Red Teaming (AI Pen Testing · Red Teaming Tools · Behavioral Anomaly · AI SOC & Incident Response) → ล่าง: Observability & Evals (Guardrail Evals · Runtime Drift Detection · Audit Logging) | Infrastructure & Deployment (API Gateways · Zero Trust Network · Workload Isolation)

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Rising autonomous AI adoption, AI-to-AI attacks, prompt manipulation drive investment | ภัยใหม่คือ agent ถูกหลอกให้ใช้สิทธิ์ที่มีอยู่แล้ว ไม่ใช่แค่ถูกเจาะระบบ (อนุมาน) |
| Human-in-the-loop security controls (ใน Governance) | ด่านคนควรอยู่ที่การกระทำที่มีเงินหรือข้อมูลลูกค้า ไม่ใช่ทุกขั้น (ความเห็น) |
| Business Security Applications เป็นหนึ่งกลุ่ม | กลุ่มนี้คือ "ใช้ AI ป้องกัน" ต่างจากกลุ่มอื่นที่ "ป้องกัน AI" ภาพผสมสองเรื่องไว้ด้วยกัน (อนุมาน) |
| Who should read it: CISOs, CIOs, CTOs, SOC teams, investors | ภาพเขียนเพื่อวาดตลาด จึงเรียงตามหมวดสินค้า ไม่ใช่ตามลำดับการไหลของงาน (อนุมาน) |

### มุมวิพากษ์
- เป็นแผนที่หมวดสินค้า ไม่บอกว่าองค์กรควรเริ่มกลุ่มไหนก่อน
- ไม่มีเรื่องความเป็นเจ้าของ (ใครรับผิดชอบการกระทำของ agent) ซึ่งเป็นคำถามปิดของโพสต์เอง

### นำไปใช้
- **CISO** · ตัดสินกลุ่มที่ต้องมีก่อนเปิด agent ตัวแรก · วัดจำนวน agent ที่มีตัวตนและสิทธิ์แยก (ต้องวัดก่อน)
- **ทีม AI** · ตัดสินการกระทำที่ต้องตรวจก่อนทำ · วัดจำนวนการกระทำที่ถูกบล็อกหรือส่งให้คน
- **SOC** · ตัดสินสัญญาณผิดปกติของ agent · วัดเวลาตั้งแต่เกิดเหตุจนรู้ตัว

### คนฟังอาจถาม
- *ใช้เครื่องมือความปลอดภัยเดิมได้ไหม* — ได้บางส่วน (IAM, gateway, zero trust) แต่การกรอง prompt และตรวจการกระทำของ agent เป็นงานใหม่
- *เริ่มที่ไหน* — สิทธิ์ของ agent และการตรวจการกระทำก่อนทำ เพราะลดความเสียหายได้แม้ guardrail อื่นหลุด (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Agent RBAC | กำหนดสิทธิ์ตามบทบาทให้ agent แต่ละตัว | agent ก็ต้องมีบัตรพนักงาน | จำกัดความเสียหายเมื่อถูกหลอก | agent สินเชื่ออ่านได้ ส่งอีเมลออกไม่ได้ | ใช้สิทธิ์ของคนที่สร้าง agent |
| Action verification | ตรวจการกระทำของ agent กับนโยบายก่อนทำจริง | ตรวจก่อนกดปุ่ม | กันการกระทำผิดที่ย้อนไม่ได้ | ตรวจคำสั่งอนุมัติวงเงิน | ตรวจหลังทำแล้ว |
| Poisoning defense | กันข้อมูลหรือเอกสารที่ถูกวางยาเข้าสู่ความรู้ของ AI | กันยาพิษในคลังความรู้ | คำตอบไม่ถูกบิด | ไฟล์ซ่อนคำสั่งในคลังเอกสาร | เชื่อทุกไฟล์ที่อัปโหลด |
| AI red teaming | ทีมจำลองการโจมตีเพื่อหาช่องโหว่ของระบบ AI | ลองเจาะก่อนคนร้ายเจาะ | รู้ช่องโหว่ก่อนเปิดใช้ | ทดสอบไฟล์ซ่อนคำสั่ง | ทำครั้งเดียวก่อนเปิด |
| Runtime drift detection | จับเมื่อพฤติกรรม agent เปลี่ยนไปจากปกติระหว่างใช้งาน | สังเกตว่าผิดนิสัย | เห็นปัญหาก่อนลูกค้าเห็น | agent เรียกเครื่องมือส่งออกบ่อยผิดปกติ | ไม่มี baseline ของปกติ |

**คำที่มีอยู่แล้ว:** [[glossary#Zero Trust]] — กลุ่ม Infrastructure · [[glossary#Prompt injection]] — กลุ่ม Prompt & Guardrails

## ทบทวนความจำ
1. แปดกลุ่มในแผนที่คืออะไร → Governance · Prompt & guardrails · Agent orchestration · Data security (RAG) · Business applications · Threat detection & red teaming · Observability & evals · Infrastructure
2. สามอย่างของ Agent Orchestration Security → Action verification · Agent sandboxing · Memory & state protection
3. สามอย่างของ Data Security (RAG) → Secure vector DB · PII & DLP masking · Poisoning defense
4. ตัวเลขตลาดมาจากไหน → MarketsandMarkets: 1.65 → 13.52 พันล้านดอลลาร์ 2026–2032 CAGR 42%
5. คำถามใหญ่ของโพสต์ → คุม agent จำนวนมากได้ไหม โดยยังมีการควบคุม ความรับผิดชอบ ความเป็นส่วนตัว และความไว้ใจ

## เชื่อมโยง
- [[2026-12-08-ai-security-eight-checkpoints]] — แปดด่านตามเส้นทางคำขอ ใช้เรียงลำดับแผนที่นี้
- [[2026-12-03-ai-agent-security-control-map]] — แผนที่การควบคุมอีกฉบับ
- [[2026-11-23-zero-trust-ai-agents-reference]] — ขยายกลุ่ม Infrastructure
- [[2026-11-23-ai-governance-vs-ai-security-agents]] — แยกกลุ่ม Governance ออกจาก Security
- [[2026-12-09-one-architecture-every-ai-agent]] — guardrails แบบพาดทุกส่วนของวง agent
- [[2026-12-14-ai-security-seven-terms]] — แผนที่ความปลอดภัย agentic AI ระดับองค์กร

## ภาคผนวก
### โครงสร้างภาพ
พื้นน้ำเงินดำ ลายแผงวงจร ไอคอนเส้นเรืองแสงหลายสี (เขียวหัวเป็ด ชมพู ม่วง ส้ม ฟ้า) หัวกลุ่มเป็นตัวพิมพ์ใหญ่ จุดเหลืองที่รอยต่อเส้น ภาพบุคคลเล็กพร้อมชื่อ "Nitin" ข้างกลุ่ม Business

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| ตลาด Agentic AI Security USD 1.65 พันล้าน (2026) → 13.52 พันล้าน (2032) CAGR 42.0% | ✅ ยืนยันว่าเป็นตัวเลขของ MarketsandMarkets (บริษัทวิจัยตลาด การคาดการณ์) | https://www.marketsandmarkets.com/Market-Reports/agentic-ai-security-market-97017233.html |
| ประมาณการอื่นต่างกัน: Grand View Research 1.8 พันล้าน (2026) → 17.8 พันล้าน (2033) CAGR 38.9% | ✅ ยืนยัน (บริษัทวิจัยตลาด) | https://www.grandviewresearch.com/industry-analysis/agentic-ai-security-market-report |
| แปดกลุ่มในภาพ | ⚠️ การจัดกลุ่มของผู้เขียน | โพสต์ |

### แหล่งอ้างอิง
- "Agentic AI Security — Enterprise Applications & Architecture" (โพสต์ + ภาพ ป้ายชื่อในภาพ "Nitin")
- MarketsandMarkets, Agentic AI Security Market report

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- Title: AGENTIC AI SECURITY · ENTERPRISE APPLICATIONS & ARCHITECTURE · User & Autonomous Agent Request
- GOVERNANCE & RISK PLATFORMS — AI Governance · IAM & Agent RBAC · Compliance & Auditing
- PROMPT & GUARDRAILS LAYER — Prompt Security · Jailbreak Defense · Input Guardrails
- AGENT ORCHESTRATION SECURITY — Action Verification · Agent Sandboxing · Memory & State Protection
- DATA SECURITY & PRIVACY (RAG) — Secure Vector DB · PII & DLP Masking · Poisoning Defense
- BUSINESS SECURITY APPLICATIONS — BFSI & Fraud Detection · Cyber SecOps & Threat Hunting · Healthcare & Life Sciences · Retail & E-Commerce · Defense & Government
- THREAT DETECTION & AI RED TEAMING — AI Pen Testing · Red Teaming Tools · Behavioral Anomaly · AI SOC & Incident Response
- OBSERVABILITY & EVALS — Guardrail Evals · Runtime Drift Detection · Audit Logging
- INFRASTRUCTURE & DEPLOYMENT — API Gateways · Zero Trust Network · Workload Isolation

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. ตลาดโต 1.65 → 13.52 พันล้านดอลลาร์ ปี 2026–2032 CAGR 42%
2. แรงขับ: การใช้ AI อัตโนมัติ การโจมตี AI ต่อ AI การบิด prompt และช่องโหว่ในระบบ agent
3. ผู้อ่าน: CISO, CIO, CTO, วิศวกร AI/ML, ทีม SOC, ผู้นำความปลอดภัยคลาวด์, ผู้ตัดสินใจ AI, นักลงทุน

**อ้างตรง:** "Can enterprises secure autonomous AI agents at scale"
**อ้างอิง:** Nitin (ตามป้ายในภาพ) · Agentic AI Security · LinkedIn (ไม่มีลิงก์) · ไม่ระบุวันที่
