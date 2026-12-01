---
title: Supply-chain-centric agentic architecture — ทำ AI S&OP ให้ถึง production ด้วยสูตรล็อก ข้อมูลหลัก และด่านกระทบยอด
date: 2026-12-01
source: ภาพ "Supply-chain-centric agentic architecture" (Enterprise S&OP Blueprint · Audited Agentic Reference Architecture) และโพสต์ประกอบ โดย Nguyen Tran · Supply Chain AI (ภาพระบุ 2026)
type: framework
tags: [#supply-chain, #S&OP, #agentic-AI, #MCP, #AI-governance, #reference-architecture]
---

# Supply-chain-centric agentic architecture — ทำ AI S&OP ให้ถึง production ด้วยสูตรล็อก ข้อมูลหลัก และด่านกระทบยอด

**Infographic:** [supply-chain-agentic-infographic.html](../assets/supply-chain-agentic-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [supply-chain-agentic-replica.html](../assets/supply-chain-agentic-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** pilot AI ซัพพลายเชนส่วนใหญ่ติดเพราะเอาแชตไปต่อกับไฟล์ export จาก ERP ตรง ๆ ทางออกคือมีสถาปัตยกรรมสี่ชั้น ได้แก่ หน้าที่คนใช้ แกน agent ที่แยกตรรกะธุรกิจออกจากกลไกทำงาน การเชื่อมระบบผ่าน API/MCP gateway และชั้นกำกับที่กระทบยอดตัวเลขทุกครั้ง

**ภาพเปรียบ:** เหมือนจ้างผู้ช่วยวางแผนการผลิตที่เก่งมาก แต่ให้ใช้สูตรคำนวณที่ฝ่ายวางแผนล็อกไว้ ให้ดึงข้อมูลจากทะเบียนสินค้าที่ถูกต้องเท่านั้น และทุกตัวเลขที่ส่งต้องบวกลบกับสต็อกแล้วลงตัว ถ้าข้อมูลไหนขาด ต้องแจ้ง ห้ามเดาเป็นศูนย์

**จำ 3 ข้อ**
1. **ตรรกะธุรกิจล็อกไว้ AI ไม่คิดเลขเอง:** สูตร DIO, WAPE, OTIF เก็บเป็น SKILL.md ที่ตรวจแล้ว และให้โค้ด Python/SQL คิดเลข ไม่ให้โมเดลคิดเอง
2. **ต่อระบบผ่านประตูเดียว:** ERP, APS, WMS, TMS ต่อผ่าน API/MCP gateway และ tool catalog ที่ตรวจแล้ว โดยมีข้อมูลหลัก (SKU, BOM, lead time) ที่สะอาดรองรับ
3. **ด่านกระทบยอดก่อนทุกอย่าง:** ยอดยกมา + รับ − ส่ง = ยอดยกไป ต้องลงตัว ข้อมูลขาดต้องกักไว้ และ PO ต้องผ่านเพดานวงเงินตามอำนาจอนุมัติ

**คำช่วยจำ:** "สูตรล็อก · ประตูเดียว · ยอดต้องลงตัว"

**ภาพรวมเป็นขั้นตอน:** ผู้ใช้ (planner, buyer, agent ของ supplier) → experience layer (control tower, การ์ดอนุมัติใน Slack/Teams) → agentic platform (SCOR domains + execution framework) → integration + API/MCP gateway → enterprise platforms และ data sources · ใต้ทั้งหมด: control plane 5 ด่าน

**Think on Your Feet (60–90 วินาที)**
> ทำไม pilot AI ด้านซัพพลายเชนส่วนใหญ่ไปไม่ถึงการใช้งานจริง เพราะหลายทีมเอาแชตไปต่อกับไฟล์ export จาก ERP แล้วหวังว่าจะได้แผน S&OP ภาพนี้เสนอสามเรื่อง **เรื่องแรก** ตรรกะธุรกิจต้องล็อก สูตรอย่าง DIO หรือ OTIF เก็บเป็น skill ที่ตรวจแล้ว และให้โค้ดคิดเลข ไม่ให้โมเดลคิดเอง **เรื่องที่สอง** ต่อระบบผ่านประตูเดียว ERP, WMS, TMS เข้าผ่าน API หรือ MCP gateway และใช้ข้อมูลหลักที่สะอาด **เรื่องที่สาม** มีด่านกระทบยอด ยอดยกมาบวกรับลบส่งต้องเท่ายอดยกไป ข้อมูลขาดต้องกักไว้ ไม่เดาเป็นศูนย์ และ PO ต้องผ่านเพดานวงเงิน สรุปคือ AI ในซัพพลายเชนต้องถูกออกแบบให้ตัวเลขเชื่อถือได้ก่อน แล้วค่อยให้ฉลาด

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เลือก KPI ซัพพลายเชนที่ใช้ในการประชุม S&OP หนึ่งตัว เช่น OTIF แล้วถามสามฝ่ายว่าคิดสูตรอย่างไร ถ้าได้คำตอบไม่ตรงกัน คือจุดแรกที่ต้องล็อกเป็น skill ก่อนให้ AI ใช้

**⚠️ ข้อควรระวัง**
- ตัวเลข "80% ของ pilot ติด" ไม่มีแหล่งในโพสต์ ที่ใกล้ที่สุดคือ Gartner (2026) ซึ่งรายงานว่ามีเพียง 17% ของ pilot AI ซัพพลายเชนที่ขยายผลได้สำเร็จ (ผ่านสื่อการค้า)
- สูตรกระทบยอดในภาพย่อเกินจริง: สต็อกจริงมีการปรับยอด ของเสีย การโอน และ in-transit ถ้าไม่ใส่ ด่านจะเตือนผิดตลอด

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
ทำไม pilot AI ซัพพลายเชนจึงค้างก่อนถึง S&OP จริง และสถาปัตยกรรมแบบไหนทำให้ agent ใช้กับงานวางแผนและจัดซื้อได้อย่างปลอดภัย

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| pilot ติดเพราะต่อแชตกับ ERP export โดยไม่มีสถาปัตยกรรม การยึดข้อมูลหลัก และด่านกระทบยอด | ปัญหาไม่ใช่โมเดลไม่ฉลาด แต่ไม่มีโครงที่ทำให้ตัวเลขเชื่อได้ |
| planner ไม่อยากได้ dashboard อีกตัว อยากได้ exception brief และการ์ดอนุมัติ | AI ควรมาหาคนตรงจุดที่ต้องตัดสิน ไม่ใช่ให้คนไปเฝ้า |
| แยกตรรกะโดเมน (demand, inventory, sourcing, logistics) ออกจาก execution framework | ตรงกับหลัก "แยกกติกาออกจากเครื่องมือ" ในโน้ต ERP แกนกลาง |
| SKILL.md ที่ตรวจแล้วล็อกสูตร KPI และโค้ดคิดเลขแทนโมเดล | ความถูกต้องของตัวเลขมาจากโค้ดที่ทดสอบได้ ไม่ใช่จาก prompt |
| ด่านกระทบยอด กักข้อมูลขาด และเพดานวงเงิน PO คือฐานที่ต่อรองไม่ได้ | ตรงกับ control plane ในโน้ต governance vs control plane |

### สี่ชั้นในโพสต์ vs กล่องในภาพ
| ชั้น (โพสต์) | กล่องในภาพ | ทำอะไร |
|---|---|---|
| 1 Experience layer | Agentic S&OP experience layer · supply chain actors | control tower, การ์ดอนุมัติใน Slack/Teams, copilot ใน ERP/MRP, HTML brief · ผู้ใช้คือ planner, buyer/3PL และ agent ของ supplier |
| 2 Agentic platform | Core SCOR operational domains · Agentic execution framework · Automation services | ตรรกะโดเมน (inventory/DIO, demand bias, supplier OTIF, BOM/capacity, ค่าขนส่ง, executive pre-read) แยกจากกลไก (skill library, orchestration, RAG สัญญาและ BOM, deterministic math, memory ข้ามรอบ, คนเซ็น) และงานอัตโนมัติเดิม (scheduled runs, PO workflow, EDI 850/856, RPA, alert) |
| 3 Integration + gateway | Integration services · API/MCP gateway · Enterprise platforms · Enterprise data sources | ERP/WMS API, ASN/IoT event, connector, tool catalog, MCP, iPaaS · ERP, APS/IBP, WMS, TMS, SRM, FP&A, BI · lakehouse, MDM, ledger สต็อกและ PO, สัญญาและอัตราค่าขนส่ง |
| 4 Governance & control plane | Agentic governance & reconciliation guardrails | 5 ด่าน: อำนาจตาม role/DOA · ทะเบียนเวอร์ชัน skill · tie-out observability · กักข้อมูลขาด · เพดาน safety stock และ PO |

### ห้าเลนส์
**Business**
- เป้าคือ service level กับ working capital ที่สมดุล (multi-agent trade-off)
- ตัวเลขในห้อง S&OP เชื่อได้ เพราะสูตรเดียวกันทุกฝ่าย
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: ประชุม S&OP เถียงเรื่องการตัดสินใจ ไม่เถียงเรื่องตัวเลข

**Process**
- agent เตรียม pre-read และ exception ก่อนประชุม คนตัดสินในการ์ดอนุมัติ
- PO และการโอนสต็อกต้องมีคนเซ็นตามเพดานวงเงิน
- ถ้าทำได้: รอบ S&OP สั้นลง และทุกการตัดสินมีร่องรอย

**People**
- planner ไม่ต้องเฝ้า dashboard แต่ต้องอ่าน exception และตัดสินให้เร็ว
- เจ้าของ skill (สูตร KPI) ต้องเป็นทีมวางแผนหรือการเงิน ไม่ใช่ทีม AI
- ถ้าทำได้: เวลาของ planner ย้ายจากรวบรวมข้อมูลไปตัดสินใจ

**Technology**
- MCP เป็นมาตรฐานเปิดที่ Anthropic ออกปลาย 2024 และบริจาคให้ Linux Foundation ธ.ค. 2025
- deterministic code runner และ tie-out gate ทำให้ทดสอบได้
- ถ้าทำได้: เปลี่ยนโมเดลได้โดยตัวเลขไม่เปลี่ยน

**Life**
- เหมือนให้คนรู้จักช่วยทำบัญชีบ้าน ให้ช่วยจัดหมวดได้ แต่ยอดเงินต้องตรงกับสมุดธนาคารทุกบาท
- ถ้าทำได้: ไว้ใจผู้ช่วยได้เพราะตรวจได้ ไม่ใช่เพราะเชื่อ

### ศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | เชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Tie-out gate | ด่านที่ตรวจว่าตัวเลขกระทบยอดกันลงตัวก่อนปล่อยผล | เหมือนนับเงินในลิ้นชักตอนปิดร้านให้ตรงกับยอดขาย | กันแผนที่ตัวเลขไม่ลงตัวไปถึงการตัดสินใจ | ยอดยกมา + รับ − ส่ง ± ปรับยอด = ยอดยกไป | สูตรย่อเกินไปจนเตือนผิดตลอด |
| Missing-data quarantine | กักข้อมูลที่ขาดหรือผิดรูปไว้ ไม่ให้ระบบเดาค่าแทน | ถ้าใบสั่งซื้อไม่มีวันส่ง อย่าเดาว่าส่งวันนี้ | กัน lead time = 0 ที่ทำให้สั่งของช้า | SKU ไม่มี lead time ถูกกักและแจ้งเจ้าของข้อมูล | กักแล้วไม่มีใครแก้ งานค้าง |
| WAPE | Weighted Absolute Percentage Error: ผลรวมค่าคลาดเคลื่อนสัมบูรณ์หารผลรวมยอดจริง | วัดว่าพยากรณ์พลาดไปกี่ % ของยอดขายทั้งหมด | วัดความแม่นยำพยากรณ์ที่ SKU ขายน้อยไม่บิดผล | WAPE 20% = พลาดรวม 20% ของยอดจริง | เทียบข้ามระดับรวม (SKU vs กลุ่ม) |

ศัพท์ที่มีอยู่แล้ว: [[glossary#S&OP]] · [[glossary#DIO]] · [[glossary#OTIF (On-time in-full)]] (เพิ่ม: "Strict OTIF" นับเฉพาะส่งตรงวันและครบจำนวนเท่านั้น) · [[glossary#MCP (Model Context Protocol)]] · [[glossary#Master data (ข้อมูลหลัก)]] · [[glossary#Deterministic execution]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#AI control plane]] · [[glossary#Claude Code skill]]

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| "80% ของ pilot AI ซัพพลายเชนติดก่อนถึง production" | ⚠️ ไม่มีแหล่งในโพสต์ · ใกล้เคียงกับ Gartner (2026) ที่รายงานว่ามีเพียง 17% ของ pilot ที่ขยายผลได้ (อ้างผ่านสื่อการค้า ตัวอย่างสำรวจระบุไม่ตรงกัน) | [Gartner newsroom 2026-04-29](https://www.gartner.com/en/newsroom/press-releases/2026-04-29-gartner-survey-finds-technology-integration-and-talent-perceived-as-key-roadblocks-to-scaling-ai-in-supply-chain) · [Supply Chain 24/7](https://www.supplychain247.com/article/gartner-ai-supply-chain-operating-models-survey/erp) |
| MCP เป็นมาตรฐานเปิดสำหรับต่อ agent กับเครื่องมือ | ✅ Anthropic ออก MCP พ.ย. 2024 และบริจาคให้ Agentic AI Foundation ภายใต้ Linux Foundation 9 ธ.ค. 2025 | [Anthropic](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) · [Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) |
| มีเพียงส่วนน้อยของฝ่ายซัพพลายเชนที่มีกลยุทธ์ AI | ℹ️ บริบท: Gartner (มิ.ย. 2025) 23% มีกลยุทธ์ AI อย่างเป็นทางการ | [Gartner 2025-06-11](https://www.gartner.com/en/newsroom/2025-06-11-gartner-survey-shows-just-23-percent-of-supply-chain-organizations-have-a-formal-ai-strategy) |
| ยอดยกมา + รับ − ส่ง = ยอดยกไป | ⚠️ ถูกในหลัก แต่ไม่ครบ: งานจริงต้องมีการปรับยอด ของเสีย โอนระหว่างคลัง และ in-transit | ความเห็นจากหลักบัญชีสต็อก |
| SCOR เป็นกรอบมาตรฐานด้านซัพพลายเชน | ℹ️ ภาพใช้คำว่า "Core SCOR operational domains" แต่โดเมนในภาพ (inventory, demand, supplier, MRP, logistics, executive pre-read) ไม่ได้ตรงกับหมวดของ SCOR model โดยตรง | ยังไม่ได้เทียบกับเอกสาร ASCM ในรอบนี้ |

### มุมวิพากษ์
- **ภาพไม่มีตัววัดผล:** บอกโครงครบ แต่ไม่บอกว่าวัดความสำเร็จของ agent อย่างไร (WAPE ดีขึ้นเท่าไร, OTIF, เวลา S&OP) และไม่มี evals ของ agent ในชั้น control plane
- **External supplier AI agents เป็นผู้ใช้:** น่าสนใจแต่เสี่ยง ต้องมี identity และสิทธิ์แยกจาก agent ภายใน ภาพยังไม่ระบุ
- **โพสต์ติดแท็ก #Claude:** ผู้เขียนใช้ภาษาของเครื่องมือหนึ่ง (SKILL.md, MCP) แนวคิดใช้กับแพลตฟอร์มอื่นได้ แต่ควรระวังการล็อกผู้ขาย (ความเห็น)
- **ข้อโต้แย้งที่แรงที่สุด:** องค์กรไทยหลายแห่งยังไม่มี MDM และ lakehouse ที่สะอาด สถาปัตยกรรมนี้จะติดที่ชั้นข้อมูลก่อน AI ทางที่สมจริงคือเริ่มจาก exception brief ตัวเดียวที่อ่านอย่างเดียว แล้วค่อยเพิ่มสิทธิ์เขียน (ความเห็น)

### AI fit
**สั้น ๆ:** จำเป็น เพราะเป็นสถาปัตยกรรมสำหรับ AI โดยตรง แต่คุณค่าอยู่ที่ชั้นที่ไม่ใช่ AI: สูตรที่ล็อก ข้อมูลหลัก และด่านกระทบยอด

| คำถาม | คำตอบ |
|---|---|
| งานนี้ต้องใช้วิจารณญาณหรือไม่ | ใช่ในการ trade-off service vs working capital แต่การคิดเลขต้องเป็นโค้ด |
| ผิดแล้วเสียหายแค่ไหน | สูง: PO ผิด สต็อกขาดหรือล้น เงินจม |
| ข้อมูลพร้อมไหม | มักไม่พร้อม: lead time, BOM, master data ต้องแก้ก่อน |
| เริ่มที่ไหน | exception brief และ executive pre-read (อ่านอย่างเดียว) ก่อน PO อัตโนมัติ |

**สัญญาณเตือน:** agent สร้าง PO ได้ก่อนมี tie-out gate และเพดานวงเงิน · ไม่มีใครเป็นเจ้าของ SKILL.md

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ล็อกสูตร KPI หลัก (OTIF, DIO, WAPE) เป็น skill ที่มีเจ้าของและเวอร์ชัน | หัวหน้า S&OP + Finance | ถ้าไม่ทำ แต่ละรายงานคิดไม่ตรงกัน AI ยิ่งทำให้สับสน | % KPI ในห้อง S&OP ที่ใช้สูตรล็อก |
| สร้าง tie-out gate สำหรับสต็อกและ PO ก่อนให้ agent เสนอแผน | Supply chain systems lead | ถ้าไม่ทำ แผนที่ตัวเลขไม่ลงตัวหลุดถึงการสั่งซื้อ | จำนวนครั้งที่ gate จับได้ต่อรอบ |
| ตั้งกฎกักข้อมูลขาด (lead time, BOM) และเจ้าของที่ต้องแก้ใน X วัน | Master data owner | ถ้าไม่ทำ ระบบเดาค่าเป็นศูนย์โดยไม่มีใครรู้ | จำนวน SKU ถูกกัก และเวลาแก้เฉลี่ย (ต้องวัด baseline ก่อน) |
| เริ่ม agent ที่อ่านอย่างเดียว (exception brief) ก่อน agent ที่เขียน PO | CIO + หัวหน้าจัดซื้อ | ถ้าข้ามขั้น เสี่ยงซื้อผิดและเสียความเชื่อใจ | เวลาเตรียม S&OP pre-read |

### คำถามสำหรับประชุมพรุ่งนี้
1. OTIF ที่ใช้ในห้อง S&OP คิดแบบเดียวกันทุกฝ่ายไหม
2. SKU ที่ไม่มี lead time ในระบบมีกี่ตัว และระบบทำอะไรกับมัน
3. ถ้า agent เสนอ PO ใครอนุมัติ ตามเพดานเท่าไร
4. ยอดสต็อกในรายงานกับใน ERP กระทบกันลงตัวไหม ทุกสัปดาห์
5. AI pilot ที่ทำอยู่ ต่อกับข้อมูลผ่าน export หรือผ่าน API

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
ผู้ผลิตเครื่องดื่มที่ขายผ่านผู้จัดจำหน่ายหลายราย (คล้ายเคส AB Food ในคลัง) อยากให้ AI ช่วยเตรียม S&OP รายเดือน
- **สูตรล็อก:** ฝ่ายวางแผนกับการเงินตกลงสูตร OTIF และ DIO แล้วเก็บเป็น skill ที่มีเวอร์ชัน
- **ประตูเดียว:** agent อ่านยอดขายจาก SAP และ sell-out จากผู้จัดจำหน่ายผ่าน API ไม่ใช้ไฟล์ Excel ที่ส่งทางอีเมล
- **ยอดต้องลงตัว:** ก่อนส่ง pre-read ระบบกระทบยอดสต็อกทุกคลังและกัก SKU ที่ไม่มี lead time
- **คนเซ็น:** agent เสนอการโอนสต็อกระหว่างคลัง หัวหน้าวางแผนอนุมัติในการ์ดบน Teams
ทั้งหมดเป็นตัวอย่างสมมติ

### เล่าต่อ
- **คนในครอบครัว:** ใช้ AI ช่วยวางแผนสั่งของได้ แต่ต้องให้มันใช้เครื่องคิดเลขที่ตรวจแล้ว และนับสต็อกให้ตรงก่อนเสนอ
- **ทีม:** ก่อนทำ AI pilot รอบหน้า ล็อกสูตร KPI และทำด่านกระทบยอดก่อน แล้วค่อยต่อโมเดล
- **ผู้บริหาร:** pilot ส่วนน้อยที่ขยายผลได้ มักมีโครงเรื่องข้อมูลและการกำกับ ไม่ใช่โมเดลที่ดีกว่า

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **ต้องใช้ Claude หรือ MCP ไหม** — ไม่จำเป็น MCP เป็นมาตรฐานเปิดที่หลายค่ายรองรับ แต่หลักการคือมีประตูและ catalog เครื่องมือที่ตรวจแล้ว จะใช้ API แบบอื่นก็ได้
2. **SKILL.md ต่างจาก prompt อย่างไร** — เป็นไฟล์คำสั่งและสูตรที่มีเวอร์ชัน มีคนตรวจ และทดสอบได้ ไม่ใช่ข้อความที่แต่ละคนพิมพ์เอง
3. **ถ้า MDM ยังไม่พร้อม ทำได้ไหม** — เริ่มได้กับ use case อ่านอย่างเดียว และใช้ quarantine ช่วยหาข้อมูลที่ต้องแก้ ยังไม่ควรให้ agent สร้าง PO
4. **80% ติดจริงไหม** — โพสต์ไม่มีแหล่ง Gartner รายงานว่า 17% ขยายผลได้ ซึ่งทิศทางเดียวกัน แต่เป็นคนละนิยาม

## ทบทวนความจำ
1. สี่ชั้นในโพสต์มีอะไร → experience · agentic platform · integration + API/MCP gateway · governance & control plane
2. ทำไมต้องมี deterministic code runner → ให้โค้ดคิดเลข ไม่ให้โมเดลคิดเลขเอง ตัวเลขจึงทดสอบได้
3. ด่าน control plane มีห้าด่านอะไร → อำนาจ role/DOA · ทะเบียน skill · tie-out · กักข้อมูลขาด · เพดาน safety stock และ PO
4. Missing-data quarantine กันอะไร → กันระบบเดาค่า เช่น lead time เป็นศูนย์
5. ควรเริ่มที่ use case ไหน → exception brief หรือ executive pre-read ที่อ่านอย่างเดียว

## เชื่อมโยง
- [[2026-12-01-ai-theater-10-20-70-ai-native]] — กรอบ agent 4 ระบบ (Scheduling · Sandbox · Keycard · Supervisor) จาก session คุณกระทิง
- [[2026-11-20-supply-chain-ai-three-tiers]] — AI ซัพพลายเชนสามระดับ โน้ตนี้คือสถาปัตยกรรมของระดับ agentic
- [[2026-11-16-ai-agent-reference-architecture]] — โครง agent ระดับองค์กรแบบทั่วไป: โมเดลเสนอ policy นอกโมเดลอนุญาต
- [[2026-11-30-ai-governance-vs-ai-control-plane]] — ชั้นล่างของภาพคือ control plane ที่ทำงานทุกคำขอ
- [[2026-11-30-ledger-core-erp-thought-machine]] — "agent เสนอ กติกาตัดสิน" และ ledger เดียว ตรงกับ tie-out และ SKILL.md
- [[2026-11-30-ontology-driven-ai-reference-architecture]] — MDM และความหมายของ SKU/BOM คือชั้นความหมายที่ agent ต้องใช้
- [[2026-11-30-agentic-ai-complete-course]] — พื้นฐาน MCP, multi-agent และ guardrails
- [[2026-12-01-ea-bpm-principles-in-ai-era]] — ห้าเรื่องที่กรอบเดิมขาด ภาพนี้เติมครบสามเรื่อง: agent เป็นผู้ทำงาน, runtime control, ชั้นความหมาย แต่ยังขาด evals

---

## ภาคผนวก

### ข้อความจากภาพ
**มุมบนซ้าย:** Enterprise S&OP Blueprint · Audited Agentic Reference Architecture · **มุมบนขวา:** Nguyen Tran · Supply Chain AI

**ชื่อ:** Supply-chain-centric agentic architecture

**คำอธิบายสัญลักษณ์:** Core components (เขียวเข้ม) · Logical grouping (กรอบส้ม) · Transactional & data flow (ลูกศร) · Governance & MCP gateway (ส้ม)

**Agentic S&OP experience layer:** UI Control Tower & planner workbenches · SLK Slack / Teams exception approval cards · COP Embedded ERP & MRP copilots · HTM Self-contained interactive HTML briefs

**Supply chain actors:** PLN S&OP & demand planners · BUY Buyers & 3PL partners · AGT External supplier AI agents → (API / MCP connector) → Integration services

**Enterprise platforms:** ERP ERP (SAP S/4, Oracle, NetSuite) · APS APS / IBP (Kinaxis, o9, OMP) · WMS Warehouse management (WMS) · TMS Transportation & freight (TMS) · SRM Supplier portals & e-sourcing · FPA Finance, COGS & working capital · BI Enterprise BI & analytics

**Automation services:** CRN Scheduled S&OP runs · BPA PO & transfer workflows · EDI EDI 850 / 856 ASN parsers · RPA Legacy portal bots · ALT Threshold alert routers

**Agentic supply chain platform → Core SCOR operational domains:** INV Inventory & DIO roll-forward · DMD Demand plan & bias bridge · SRC Strict supplier OTIF & SLA · MRP Pegged BOM & capacity · LOG 3PL & freight rate audit · SOP Executive S&OP pre-reads

**Agentic execution framework:** SKL Audited SKILL.md library · ORC Multi-agent S&OP orchestration · RAG Contract, SOP & BOM grounding · PY Deterministic Python / SQL math · MEM Cycle-over-cycle state memory · HIL Human-in-the-loop sign-off

**Integration services:** API ERP / WMS REST APIs · EVT ASN & IoT shipment events · CON Pre-built ERP connectors · CAT Verified tool catalogs · MCP Model Context Protocol · BUS Enterprise iPaaS / ETL → **API / MCP GATEWAY** (แถบส้มแนวตั้ง)

**Enterprise data sources:** LKH Supply chain lakehouse (Snowflake/Databricks) · MDM SKU, BOM & lead-time MDM · LED Historical stock & PO ledgers · DOC Supplier MSAs, tariffs & rate cards

**Agentic governance & reconciliation guardrails → Supply Chain Agent Control Plane:** IAM Role & DOA spend authorization · REG Audited SKILL.md version registry · TIE Zero-tolerance tie-out observability · QRN Missing-data quarantine engine · GRD Safety-stock & PO spend guardrails

**แถบล่าง:** Nguyen Tran · Supply Chain & S&OP AI Architecture · Adapted for Enterprise Supply Chain, S&OP & Procurement Operations (2026) · ปุ่ม "Save & Repost for Your S&OP Team"

### โครงสร้างภาพ
- **ประเภท:** แผนผังสถาปัตยกรรมแบบกล่องและลูกศร
- **การจัดวาง:** แถวบน (experience · actors · enterprise platforms) → กลาง (automation · agentic platform สองกล่อง · integration · gateway แนวตั้ง · data sources) → ล่าง (control plane ห้าด่าน)
- **ลูกศร:** experience ลงไป automation และ platform · actors ไป integration ผ่าน API/MCP connector · platform ⇄ integration ⇄ gateway ⇄ data sources · enterprise platforms ลงไป data sources · data sources วนกลับมาที่ platform · platform ⇄ control plane
- **จุดเน้น:** gateway สีส้มอยู่กลางภาพ และ control plane ล่างสุดกว้างเต็มภาพ แปลว่าทุกอย่างวางบนชั้นกำกับ
- **สิ่งที่ภาพเพิ่มจากโพสต์:** โค้ดสามตัวอักษรของแต่ละกล่อง ชื่อผู้ขายตัวอย่าง และ external supplier AI agents เป็นผู้ใช้ ส่วนโพสต์เพิ่มสูตรตัวอย่าง (DIO, WAPE, Strict OTIF) และสูตรกระทบยอด

### โพสต์ประกอบ (เรียบเรียง)
ผู้เขียนถามว่าทำไม pilot AI ซัพพลายเชนส่วนใหญ่ค้างก่อนถึง S&OP จริง และตอบว่าเพราะต่อแชตกับ ERP export โดยไม่มีสถาปัตยกรรม การยึดข้อมูลหลัก และด่านกระทบยอด จากนั้นอธิบายสี่ชั้นตามภาพ เน้นว่า SKILL.md ล็อกสูตร KPI โค้ดคิดเลขแทนโมเดล คนเซ็น PO และการโอนสต็อก และชั้นกำกับมีด่านกระทบยอดแบบไม่ยอมให้คลาด การกักข้อมูลขาด และเพดานวงเงิน PO ปิดด้วยคำถามว่าคอขวดอยู่ที่ MDM, การเชื่อม ERP/MCP หรือด่านกระทบยอด
