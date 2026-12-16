---
title: ใช้ AI เฝ้าความปลอดภัย OT โดยไม่ต้องเปลี่ยนเครื่องจักร — ฟังแบบ passive ห้าชั้น และสถาปัตยกรรมอ้างอิง Industrial AI
source: ภาพ "Conceptual Reference Architecture for Industrial AI & OT Cybersecurity" + โพสต์ "Can AI Secure Manufacturing Without Replacing Existing Industrial Equipment?" (แนวคิด OT Guardian AI) — ผู้เขียนไม่ระบุในที่แนบ — แนบโดยผู้ใช้
source_date: unknown
captured: 2026-12-16
type: infographic
tags: [#OT-security, #industrial-ai, #IEC-62443, #anomaly-detection, #manufacturing, #passive-monitoring]
related: [[2026-12-16-industrial-ai-four-levels-build-from-bottom]], [[2026-12-02-ea-reference-model-smart-manufacturing]], [[2026-11-24-ai-use-case-to-enterprise-architecture-steel-oee]], [[2026-11-17-medallion-architecture-three-infographics]]
---

# ใช้ AI เฝ้าความปลอดภัย OT โดยไม่ต้องเปลี่ยนเครื่องจักร — ฟังแบบ passive ห้าชั้น และสถาปัตยกรรมอ้างอิง Industrial AI

**Infographic:** [2026-12-16-ot-security-ai-infographic.html](../assets/2026-12-16-ot-security-ai-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-ot-security-ai-infographic.html)

**Replica TH8 theme:** [2026-12-16-industrial-ai-ot-architecture-th8.html](../assets/2026-12-16-industrial-ai-ot-architecture-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-16-industrial-ai-ot-architecture-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** โรงงานที่มี PLC และ SCADA อายุสิบกว่าปี จะยกระดับความปลอดภัยไซเบอร์ได้อย่างไร โดยไม่หยุดสายการผลิตและไม่ต้องซื้อเครื่องใหม่

## เข้าใจใน 2 นาที
โรงงานอาหารแห่งหนึ่งมี PLC 120 ตัวและ SCADA ที่ใช้มา 15 ปี ทีมไอทีไม่รู้ว่าในเครือข่ายโรงงานมีอุปกรณ์อะไรบ้าง วันหนึ่งพบว่ามีแล็ปท็อปของผู้รับเหมาเชื่อมเข้ามาคุยกับ PLC สายบรรจุตอนตีสอง ไม่มีใครเห็น เพราะไม่มีระบบเฝ้าดู และไม่มีใครกล้าติดตั้งซอฟต์แวร์บน PLC กลัวสายการผลิตหยุด (ตัวอย่างสมมติ)

แก่นคือ **ฟังการสื่อสารในเครือข่ายโรงงานแบบ passive (สำเนาข้อมูลจาก switch โดยไม่แตะเครื่องจักร) แล้วให้ AI เรียนรู้ว่าปกติคืออะไร ชี้สิ่งผิดปกติ จับคู่กับช่องโหว่ที่รู้แล้ว และจัดลำดับความเสี่ยงตามความสำคัญต่อการผลิต** โพสต์เสนอแนวคิดชื่อ OT Guardian AI ห้าชั้น ส่วนภาพเป็นสถาปัตยกรรมอ้างอิงที่กว้างกว่า คือข้อมูลโรงงานไหลขึ้นผ่าน backbone กลางไปเป็นข้อมูลพร้อมใช้สำหรับ AI โดยมี IEC 62443 กำกับความปลอดภัยด้านล่าง

### 3 เรื่องที่ต้องจำ
1. **ฟังแบบ passive ไม่แตะเครื่องจักร** — ใช้ SPAN port, TAP, firewall และ log ที่มีอยู่ ทำสำเนาการสื่อสาร แล้วค้นหาอุปกรณ์ (PLC, SCADA, HMI, เครื่องวิศวกร, อุปกรณ์ไม่รู้จัก) · *ในฉากของเรา:* แค่เปิด SPAN port ที่ switch หลักก็เห็นแล็ปท็อปที่ไม่รู้จัก
2. **AI หกงาน** — ค้นหาสินทรัพย์ · ตรวจความผิดปกติจากรูปแบบการสื่อสารปกติ · จับคู่ช่องโหว่กับ CVE และรายการช่องโหว่ที่ถูกใช้โจมตีจริงของ CISA · map พฤติกรรมกับ MITRE ATT&CK for ICS · จัดลำดับความเสี่ยงตามช่องโหว่ การเปิดเผย และความสำคัญต่อการผลิต · copilot ให้ถามเป็นภาษาคน เช่น "PLC ตัวไหนคุยกับอุปกรณ์ที่ไม่รู้จัก" · *ในฉากของเรา:* PLC สายบรรจุถูกจัดเป็นความเสี่ยงสูง เพราะหยุดแล้วทั้งโรงงานหยุด
3. **เริ่มโรงงานเดียว ตรวจผล แล้วขยาย** — สถาปัตยกรรมห้าชั้น: โครงสร้าง OT เดิม → ฟังแบบ passive → รวมและปรับข้อมูล → AI วิเคราะห์ → dashboard และการจัดการเหตุ · ภาพเพิ่มมุมว่าทั้งหมดต้องอยู่ใต้กรอบ segmentation, access control, zero trust และ lifecycle governance ตาม IEC 62443 · *ในฉากของเรา:* ทดลองที่โรงงานหนึ่งสามเดือน ก่อนขยายไปอีกสี่โรงงาน

**คำช่วยจำ:** ฟังก่อน ไม่แตะ · รู้ว่ามีอะไร → รู้ว่าอะไรผิดปกติ → รู้ว่าอะไรสำคัญ

### ระวัง
- "ไม่มี CAPEX ใหม่" มีเงื่อนไขตามที่โพสต์เขียนเอง คือขึ้นกับโครงสร้างและ license ที่มีอยู่ ยังมีค่าคน ค่าดูแล และค่าเวลาของทีมโรงงาน (อนุมาน)
- ส่งข้อมูล OT ไปให้ LLM บนคลาวด์ (เช่น Azure OpenAI) เป็นความเสี่ยงด้านขอบเขตข้อมูลเอง ต้องตัดสินกับทีมความปลอดภัย (ความเห็น)
- การเปิด SPAN port ในเครือข่ายโรงงานต้องวางแผนกับทีม OT เพราะ switch เก่าบางรุ่นมีข้อจำกัด
- ภาพกับโพสต์เป็นสองโครงที่ต่างกัน: โพสต์เน้นความปลอดภัยห้าชั้น ภาพเน้นข้อมูลอุตสาหกรรมสำหรับ AI โดยมีความปลอดภัยเป็นฐาน

### เล่าต่อใน 1 นาที
> โรงงานมี PLC เก่า 120 ตัว ไม่มีใครรู้ว่าแล็ปท็อปผู้รับเหมาคุยกับ PLC ตอนตีสอง แนวคิดนี้บอกว่าไม่ต้องเปลี่ยนเครื่อง ให้สำเนาการสื่อสารจาก switch แบบ passive แล้วให้ AI รู้ว่ามีอุปกรณ์อะไร เรียนรู้ว่าปกติคุยกันอย่างไร ชี้สิ่งผิดปกติ จับคู่กับช่องโหว่ที่ถูกใช้โจมตีจริง และจัดลำดับตามผลต่อการผลิต แล้วให้ทีมถามเป็นภาษาคนได้ เริ่มโรงงานเดียว ตรวจผล แล้วค่อยขยาย ภาพสถาปัตยกรรมเสริมว่าข้อมูลโรงงานทั้งหมดควรผ่าน backbone กลางเป็น raw silver gold และอยู่ใต้กรอบ IEC 62443

### ทำพรุ่งนี้
หัวหน้าวิศวกรรมโรงงานกับ CISO นั่งด้วยกันหนึ่งชั่วโมง ตอบว่า switch ตัวไหนในโรงงานเปิด SPAN port ได้โดยไม่กระทบการผลิต และมีรายชื่อ PLC ล่าสุดเมื่อไร

---

## เจาะลึก
### โครงของภาพ (จากล่างขึ้นบน)
| ชั้น | สาระ |
|---|---|
| Physical & Behavior Governance | Identity · Integrity · Lifecycle · Fallback |
| Governance & Security (IEC 62443) | Segmentation · Access Control · Zero Trust Continuous Monitoring · Lifecycle Governance |
| Industrial Data Sources | Machines & PLCs · SCADA / DCS · MES / Quality · Enterprise Systems · Third-party Systems |
| Unified Data Backbone | UNS / Data Contract · Data Mapping · Contextualization · Normalization |
| Data Processing & AI Enablement | RAW (Unprocessed) → SILVER (Cleaned) → GOLD (Enriched) · Time-Aligned Raw Data · Cleaned Contextualized Data · AI-ready Datasets |
| AI & Application Consumption | หน้าจอ AI Insights, Threat Detection |
| ท้ายภาพ | Conceptual reference architecture – technology and vendor agnostic |

### โครงของโพสต์ (OT Guardian AI)
| ชั้น | สาระ |
|---|---|
| 1 Existing OT infrastructure | PLC, SCADA, DCS, HMI, เครือข่ายอุตสาหกรรม |
| 2 Passive monitoring | SPAN, TAP, firewall, security log ที่มีอยู่ |
| 3 Data integration | รับ event, normalise, เติมข้อมูลสินทรัพย์ |
| 4 AI intelligence | ค้นหาสินทรัพย์, ตรวจความผิดปกติ, ช่องโหว่, คะแนนความเสี่ยง |
| 5 Enterprise intelligence | AI copilot, dashboard, incident management |
| เทคโนโลยีที่เป็นไปได้ | Zeek · Suricata · Python · Scikit-learn · PostgreSQL · CISA/NVD · MITRE ATT&CK for ICS · Azure OpenAI (ถ้ามีอยู่แล้ว) · Power BI |

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับพูด | เราตีความ |
|---|---|
| จัดลำดับความเสี่ยงตามความสำคัญต่อการผลิต | ต้องมีคนโรงงานบอกว่าเครื่องไหนสำคัญ AI เดาเองไม่ได้ (อนุมาน) |
| Zero new CAPEX | ในไทย งบความปลอดภัย OT มักไม่มีเจ้าของชัดระหว่างไอทีกับโรงงาน ทำให้ข้อเสนอที่ไม่ต้องซื้อของเริ่มได้ง่ายกว่า (ความเห็น) |
| ภาพ: UNS / data contract → raw silver gold | ชั้นข้อมูลเดียวกันใช้ได้ทั้งงานความปลอดภัยและงาน AI การผลิต ดู [[2026-12-16-industrial-ai-four-levels-build-from-bottom]] |

### มุมวิพากษ์
- ตลาดมีผลิตภัณฑ์เชิงพาณิชย์ด้านเฝ้าดู OT แบบ passive อยู่แล้ว โพสต์ไม่ได้เทียบว่าทำเองคุ้มกว่าหรือไม่
- anomaly detection ในโรงงานมีสัญญาณเตือนผิดสูงช่วงแรก ต้องมีคนคัดกรอง
- ภาพเป็นภาพ AI สร้าง ไม่มีชื่อผู้เขียน และไม่ได้บอกว่าแต่ละชั้นใครเป็นเจ้าของ

### นำไปใช้
- **หัวหน้าวิศวกรรมโรงงาน** · ตัดสินว่าจุดไหนเปิด SPAN ได้และเครื่องไหนสำคัญ · วัดสัดส่วนอุปกรณ์ที่อยู่ในทะเบียน (ต้องวัดก่อน)
- **CISO** · ตัดสินว่าข้อมูล OT ไปคลาวด์ได้หรือไม่ · วัดเวลาจากเหตุผิดปกติถึงมีคนเห็น (ต้องวัดก่อน)
- **ผู้จัดการโรงงาน** · ตัดสินเกณฑ์หยุดหรือไปต่อของการทดลอง · วัดเหตุที่กระทบการผลิตระหว่างทดลอง (เป้า: 0)

### คนฟังอาจถาม
- **passive แปลว่าอะไร** → ฟังสำเนาข้อมูล ไม่ส่งคำสั่งหรือติดตั้งอะไรบนเครื่องจักร
- **ทำไมต้องจับคู่กับ known exploited vulnerabilities** → เพราะช่องโหว่ที่ถูกใช้โจมตีจริงควรแก้ก่อนช่องโหว่ทั่วไป
- **IEC 62443 คืออะไร** → ชุดมาตรฐานความปลอดภัยของระบบควบคุมอุตสาหกรรม

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Passive OT monitoring | เฝ้าดูการสื่อสารในเครือข่ายโรงงานจากสำเนาข้อมูล โดยไม่แตะอุปกรณ์ | ฟังอย่างเดียว ไม่พูด | ไม่เสี่ยงหยุดการผลิต | SPAN port ที่ switch หลัก | ลืมว่า traffic ข้ามเซกเมนต์ไม่ผ่านจุดฟัง |
| SPAN port / TAP | จุดทำสำเนา traffic บน switch หรืออุปกรณ์ดักสาย | สายแยกส่งสำเนา | ได้ข้อมูลโดยไม่ซื้อเครื่องใหม่ | สำเนา traffic สายบรรจุ | switch เก่าทำ SPAN ไม่ได้ทุกพอร์ต |
| MITRE ATT&CK for ICS | ฐานความรู้เทคนิคการโจมตีระบบควบคุมอุตสาหกรรม | แผนที่วิธีที่ผู้โจมตีใช้ | สื่อสารเหตุด้วยภาษาเดียวกัน | Program Download | map แล้วไม่มีคนตอบสนอง |
| UNS (Unified Namespace) | โครงสร้างข้อมูลกลางที่ทุกระบบในโรงงานเผยแพร่และอ่านข้อมูลร่วมกัน | กระดานข้อมูลกลางของโรงงาน | เชื่อมข้อมูลครั้งเดียวใช้หลายงาน | สถานะเครื่องจักรทุกตัวในชื่อเดียวกัน | ไม่มีเจ้าของการตั้งชื่อ |

**คำที่มีอยู่แล้ว:** [[glossary#IEC 62443]] · [[glossary#IT–OT convergence]] · [[glossary#Purdue model / IDMZ]] · [[glossary#Zero Trust]] · [[glossary#Medallion architecture]] · [[glossary#Data contract]]

## ทบทวนความจำ
1. ห้าชั้นของ OT Guardian AI → OT เดิม · ฟังแบบ passive · รวมข้อมูล · AI วิเคราะห์ · ข้อมูลระดับองค์กร
2. AI จัดลำดับความเสี่ยงจากอะไร → ช่องโหว่ · การเปิดเผย · ความสำคัญต่อการผลิต
3. สี่ด้านของ IEC 62443 ในภาพ → segmentation · access control · zero trust monitoring · lifecycle governance
4. ข้อมูลไหลขึ้นในภาพอย่างไร → แหล่งข้อมูลโรงงาน → UNS/data contract → raw · silver · gold → แอปและ AI
5. เริ่มอย่างไร → โรงงานเดียว ตรวจผล แล้วขยาย

## เชื่อมโยง
- [[2026-12-16-industrial-ai-four-levels-build-from-bottom]] — Industrial AI สี่ระดับ
- [[2026-12-02-ea-reference-model-smart-manufacturing]] — EA reference model โรงงานอัจฉริยะ
- [[2026-11-24-ai-use-case-to-enterprise-architecture-steel-oee]] — use case AI โรงงานเหล็ก
- [[2026-11-17-medallion-architecture-three-infographics]] — medallion architecture

## ภาคผนวก
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Zeek ใช้ตรวจพฤติกรรมตาม MITRE ATT&CK for ICS ได้ | ✅ ยืนยัน: CISA มีโครงการ ACID ที่ใช้ Zeek แจ้งเตือนตามเทคนิค ATT&CK for ICS | หน่วยงานรัฐ (โค้ด): [github.com/cisagov/ACID](https://github.com/cisagov/ACID) |
| ควรจัดลำดับตาม CISA Known Exploited Vulnerabilities และติดตาม TTP ด้วย ATT&CK for ICS | ✅ สอดคล้องกับคำแนะนำของ EPA สำหรับภาคน้ำ | หน่วยงานรัฐ: [epa.gov (PDF)](https://www.epa.gov/system/files/documents/2024-07/keep-a-list.pdf) |
| Zero new CAPEX | ⚠️ ข้ออ้างของผู้เขียน มีเงื่อนไขเรื่อง license | — |
| IEC 62443 เป็นมาตรฐานความปลอดภัยระบบอุตสาหกรรม | ⚠️ ไม่ได้ตรวจในรอบนี้ (มีในอภิธานศัพท์แล้ว) | — |

### แหล่งอ้างอิง
- ภาพ "Conceptual Reference Architecture for Industrial AI & OT Cybersecurity" และโพสต์ "Can AI Secure Manufacturing Without Replacing Existing Industrial Equipment?" — ไม่ปรากฏชื่อผู้เขียนในที่แนบ

## คำแปลโพสต์ (อังกฤษคู่ไทย)
> แปลจากโพสต์ที่แนบ · แต่ละบรรทัดอังกฤษตามด้วยคำแปลไทย

Can AI Secure Manufacturing Without Replacing Existing Industrial Equipment?
AI จะทำให้โรงงานปลอดภัยขึ้นได้ไหม โดยไม่ต้องเปลี่ยนอุปกรณ์อุตสาหกรรมที่มีอยู่

What if we could strengthen OT cybersecurity across an entire manufacturing organisation without replacing a single PLC, SCADA, DCS or HMI?
ถ้าเราเสริมความปลอดภัยไซเบอร์ของ OT ได้ทั้งองค์กรการผลิต โดยไม่เปลี่ยน PLC, SCADA, DCS หรือ HMI สักตัวล่ะ

Manufacturing plants operate with legacy industrial equipment that cannot easily be replaced.
โรงงานผลิตทำงานด้วยอุปกรณ์อุตสาหกรรมรุ่นเก่าที่เปลี่ยนได้ยาก

However, these systems face increasing cybersecurity risks, including unauthorised access, vulnerable firmware, network attacks and suspicious industrial communication.
แต่ระบบเหล่านี้เผชิญความเสี่ยงไซเบอร์ที่เพิ่มขึ้น ทั้งการเข้าถึงโดยไม่ได้รับอนุญาต firmware ที่มีช่องโหว่ การโจมตีเครือข่าย และการสื่อสารในระบบอุตสาหกรรมที่น่าสงสัย

Replacing equipment is expensive. So, why not make existing infrastructure more intelligent?
การเปลี่ยนอุปกรณ์มีราคาแพง ทำไมไม่ทำให้โครงสร้างที่มีอยู่ฉลาดขึ้นล่ะ

Introducing a concept: OT Guardian AI – An AI-Powered OT Security Intelligence Platform.
ขอเสนอแนวคิด: OT Guardian AI — แพลตฟอร์มข่าวกรองความปลอดภัย OT ที่ขับเคลื่อนด้วย AI

The vision is simple: Improve industrial cybersecurity through AI, passive monitoring and existing infrastructure, with zero new CAPEX.
วิสัยทัศน์ง่าย ๆ: ยกระดับความปลอดภัยไซเบอร์อุตสาหกรรมด้วย AI การเฝ้าดูแบบ passive และโครงสร้างที่มีอยู่ โดยไม่มีเงินลงทุนใหม่ (CAPEX)

### 1. What can AI do? · AI ทำอะไรได้บ้าง
🔹 OT Asset Discovery: Identify PLCs, SCADA, HMIs, engineering workstations and unknown network devices.
🔹 ค้นหาสินทรัพย์ OT: ระบุ PLC, SCADA, HMI, เครื่องของวิศวกร และอุปกรณ์เครือข่ายที่ไม่รู้จัก

🔹 AI Anomaly Detection: Learn normal industrial communication patterns and identify unusual behaviour, suspicious PLC communication and unexpected access.
🔹 ตรวจความผิดปกติด้วย AI: เรียนรู้รูปแบบการสื่อสารปกติในระบบอุตสาหกรรม แล้วระบุพฤติกรรมผิดปกติ การสื่อสารของ PLC ที่น่าสงสัย และการเข้าถึงที่ไม่คาดคิด

🔹 Vulnerability Intelligence: Correlate asset information with CVEs, CISA advisories and known exploited vulnerabilities.
🔹 ข่าวกรองช่องโหว่: จับคู่ข้อมูลสินทรัพย์กับ CVE ประกาศของ CISA และช่องโหว่ที่รู้ว่าถูกใช้โจมตีจริง

🔹 Threat Intelligence: Map suspicious activities against MITRE ATT&CK for ICS and correlate security events across factories.
🔹 ข่าวกรองภัยคุกคาม: map กิจกรรมน่าสงสัยกับ MITRE ATT&CK for ICS และเชื่อมโยงเหตุความปลอดภัยข้ามโรงงาน

🔹 Risk Prioritisation: Identify high-risk assets based on vulnerability, exposure and production criticality.
🔹 จัดลำดับความเสี่ยง: ระบุสินทรัพย์ความเสี่ยงสูงจากช่องโหว่ การเปิดเผย และความสำคัญต่อการผลิต

🔹 AI Security Copilot: Ask questions such as:
🔹 AI Security Copilot: ถามคำถามเช่น:
• Which PLCs communicated with unknown devices?
• PLC ตัวไหนสื่อสารกับอุปกรณ์ที่ไม่รู้จัก
• Which factory has the highest OT security risk?
• โรงงานไหนมีความเสี่ยงความปลอดภัย OT สูงสุด
• Which assets have known exploited vulnerabilities?
• สินทรัพย์ไหนมีช่องโหว่ที่รู้ว่าถูกใช้โจมตีจริง

### 2. Proposed architecture · สถาปัตยกรรมที่เสนอ
A reusable five-layer enterprise architecture:
สถาปัตยกรรมองค์กรห้าชั้นที่ใช้ซ้ำได้:

1. Existing OT infrastructure – PLCs, SCADA, DCS, HMIs and industrial networks.
1. โครงสร้าง OT ที่มีอยู่ — PLC, SCADA, DCS, HMI และเครือข่ายอุตสาหกรรม

2. Passive monitoring – Existing SPAN ports, TAPs, firewalls and security logs.
2. การเฝ้าดูแบบ passive — SPAN port, TAP, firewall และ log ความปลอดภัยที่มีอยู่

3. Data integration – Event ingestion, normalisation and asset enrichment.
3. การรวมข้อมูล — รับ event ปรับรูปแบบให้เป็นมาตรฐาน และเติมข้อมูลสินทรัพย์

4. AI intelligence – Asset discovery, anomaly detection, vulnerability intelligence and risk scoring.
4. ความฉลาดของ AI — ค้นหาสินทรัพย์ ตรวจความผิดปกติ ข่าวกรองช่องโหว่ และให้คะแนนความเสี่ยง

5. Enterprise intelligence – AI Copilot, dashboards and incident management.
5. ข่าวกรองระดับองค์กร — AI Copilot, dashboard และการจัดการเหตุ

### 3. Technology possibilities · เทคโนโลยีที่เป็นไปได้
Zeek | Suricata | Python | Scikit-learn | PostgreSQL | CISA/NVD | MITRE ATT&CK for ICS | Azure OpenAI (if already available) | Power BI.
Zeek | Suricata | Python | Scikit-learn | PostgreSQL | CISA/NVD | MITRE ATT&CK for ICS | Azure OpenAI (ถ้ามีอยู่แล้ว) | Power BI

Start with one factory, validate, then scale.
เริ่มจากโรงงานเดียว ตรวจผล แล้วขยาย

### 4. Expected business value · คุณค่าทางธุรกิจที่คาดหวัง
✓ Better OT asset visibility
✓ มองเห็นสินทรัพย์ OT ได้ดีขึ้น
✓ Earlier identification of suspicious behaviour
✓ พบพฤติกรรมน่าสงสัยได้เร็วขึ้น
✓ Improved vulnerability prioritisation
✓ จัดลำดับช่องโหว่ได้ดีขึ้น
✓ Faster security investigations
✓ สืบสวนเหตุความปลอดภัยได้เร็วขึ้น
✓ Enterprise-wide risk visibility
✓ เห็นความเสี่ยงทั้งองค์กร
✓ No planned production disruption
✓ ไม่มีแผนที่ต้องหยุดการผลิต
✓ Zero new CAPEX, subject to existing infrastructure and licence availability
✓ ไม่มี CAPEX ใหม่ ขึ้นกับโครงสร้างและ license ที่มีอยู่

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว (ภาพ):**
- หัว: CONCEPTUAL REFERENCE ARCHITECTURE FOR INDUSTRIAL AI & OT CYBERSECURITY
- บนสุด: หน้าจอหลายจอ (AI Insights, Threat Detection) · AI & APPLICATION CONSUMPTION
- DATA PROCESSING & AI ENABLEMENT: RAW (Unprocessed) → SILVER (Cleaned) → GOLD (Enriched) · Time-Aligned Raw Data • Cleaned Contextualized Data • AI-ready Datasets
- UNIFIED DATA BACKBONE: UNS / Data Contract · Data Mapping • Contextualization • Normalization (ภาพข้อต่อกลไก)
- INDUSTRIAL DATA SOURCES: Machines & PLCs · SCADA / DCS · MES / Quality · Enterprise Systems · Third-party Systems
- GOVERNANCE & SECURITY (IEC 62443): Segmentation · Access Control · Zero Trust Continuous Monitoring · Lifecycle Governance (กรอบเขียว)
- PHYSICAL & BEHAVIOR GOVERNANCE: Identity · Integrity · Lifecycle · Fallback
- ลูกศรขึ้นด้านซ้ายสองเส้น · ท้ายภาพ: Conceptual reference architecture – technology and vendor agnostic

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `without replacing a single PLC, SCADA, DCS or HMI` — แปล: ไม่เปลี่ยนอุปกรณ์สักตัว
2. `Learn normal industrial communication patterns` — แปล: เรียนรู้รูปแบบการสื่อสารปกติ
3. `Start with one factory, validate, then scale` — แปล: เริ่มโรงงานเดียว ตรวจผล แล้วขยาย

**อ้างตรง:** "Start with one factory, validate, then scale."

**อ้างอิง:** ไม่ระบุผู้เขียน · OT Guardian AI (แนวคิด) และ Conceptual Reference Architecture for Industrial AI & OT Cybersecurity · โพสต์ (ไม่มีลิงก์ในที่แนบ) · ไม่ระบุวันที่
