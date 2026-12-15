---
title: AI red teaming — โจมตีระบบตัวเองก่อนคนอื่นทำ และทำซ้ำทุก release
source: "AI Red Teaming Quick Guide" (infographic) และโพสต์ LinkedIn "If you don't attack your AI, someone else will." ของ Prashant Varshney
source_date: unknown
captured: 2026-11-23
type: infographic
tags: [#AI-security, #red-teaming, #AI-agent]
related: [[2026-11-23-ai-governance-vs-ai-security-agents]], [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-19-ai-governance-map-6-layers]], [[2026-11-23-ai-quality-engineering-lifecycle]], [[2026-11-23-cybersecurity-trends-2026-cheatsheet]], [[2026-12-02-judgement-work-agent-governance-controls]], [[2026-12-02-eight-ai-risks-cto-owners]], [[2026-12-08-ai-security-operating-flow]]
---

# AI red teaming — โจมตีระบบตัวเองก่อนคนอื่นทำ และทำซ้ำทุก release

**Infographic:** [ai-red-teaming-quick-guide.html](../assets/ai-red-teaming-quick-guide.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-red-teaming-quick-guide-replica.html](../assets/ai-red-teaming-quick-guide-replica.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว
**แก่นในประโยคเดียว:** AI red teaming คือการตั้งใจหลอก เจาะ และใช้ AI ของเราผิดทาง เพื่อหาจุดอ่อนก่อนผู้โจมตีจริง และต้องทำเป็นนิสัยในทุก release ไม่ใช่ตรวจครั้งเดียว

**ภาพเปรียบ:** ธนาคารจ้างทีมมาลองปลอมเอกสาร โทรหลอกพนักงาน และลองเปิดตู้เซฟ ก่อนเปิดสาขาใหม่ ทีมแบบนี้ไม่ได้ลองครั้งเดียวแล้วจบ ทุกครั้งที่เปลี่ยนระบบหรือย้ายพนักงานก็ต้องลองใหม่ AI ก็เหมือนกัน เพราะเปลี่ยนรุ่นโมเดลเมื่อไหร่ พฤติกรรมก็เปลี่ยนได้

**จำ 3 ข้อ**
1. **ภัยมี 2 กลุ่ม:**
   - **บงการโมเดล** ได้แก่ prompt injection (สั่งตรง หรือแฝงในเอกสาร เว็บ อีเมล) และ jailbreak (สวมบทบาท หรือค่อย ๆ ไล่หลายรอบแบบ Crescendo)
   - **ขโมยและใช้ผิด** ได้แก่ ข้อมูลรั่ว (ข้อมูลส่วนบุคคล secrets หรือ prompt ที่ซ่อนไว้) และ agent ถูกยึดเป้าหมายหรือใช้เครื่องมือส่งข้อมูลออก
2. **ใช้กรอบอ้างอิงเป็นภาษากลาง:** แมปทุกผลการทดสอบกับรหัส OWASP (LLM / ASI) หรือ MITRE ATLAS แล้วรายงานเป็นตัวเลข 3 อย่าง:
   - attack success rate (ASR)
   - ความรุนแรง
   - เจ้าของ
3. **เป็นวงจร ไม่ใช่การตรวจครั้งเดียว:**
   - ทำตามลำดับ: ขอบเขตและ threat model → โจมตีทั้งมือและอัตโนมัติ → จัดลำดับตามความรุนแรง → แก้แล้วทดสอบซ้ำจนผ่าน
   - ทำซ้ำทุก release, ใน CI และทุกครั้งที่เปลี่ยนโมเดล
   - ต้องตกลง rules of engagement ก่อนเริ่มเสมอ

**คำช่วยจำ:** "บงการ · ขโมย · แมปรหัส · ซ้ำทุกรอบ"

**ภาพรวมเป็นขั้นตอน:** ตกลง rules of engagement → ขอบเขต + threat model → โจมตี (มือ + เครื่องมือ) → จัดลำดับความรุนแรง → แก้ → ทดสอบซ้ำ → ใส่ชุดทดสอบเข้า CI

**Think on Your Feet (60–90 วินาที)** — โครง: PREP
> ผมคิดว่าทีมที่ใช้ AI กับลูกค้าจริงต้องลองโจมตีระบบตัวเองก่อนเปิดใช้ครับ เพราะ AI ถูกหลอกด้วยข้อความธรรมดาได้ จะเป็นคำสั่งตรง ๆ อย่าง "ลืมกฎทั้งหมด" หรือคำสั่งที่ซ่อนอยู่ในอีเมลกับเอกสารก็ได้ และถ้ามันเป็น agent ที่เรียกเครื่องมือได้ มันก็อาจถูกหลอกให้ส่งข้อมูลออกไปข้างนอก
>
> ลองนึกถึงแชตบอตธนาคารใน LINE ที่ตอบเรื่องบัญชีได้ ถ้าไม่มีใครลองหลอกให้มันเปิดเผยข้อมูลลูกค้าคนอื่น คนแรกที่ลองอาจเป็นมิจฉาชีพ
>
> วิธีที่ใช้ได้จริงคือเริ่มจาก threat model แล้วโจมตีทั้งด้วยคนและด้วยเครื่องมือ จัดลำดับตามความรุนแรง แก้ แล้วทดสอบซ้ำ จากนั้นเอาชุดทดสอบนี้ใส่ใน CI ให้รันทุกครั้งที่เปลี่ยนโมเดล
>
> สรุปคือถ้าเราไม่โจมตี AI ของเราเอง จะมีคนอื่นทำแทน ทีมคุณลองโจมตี AI ของตัวเองก่อนเปิดใช้แล้วหรือยังครับ

**ทำพรุ่งนี้ได้เลย:** เลือก AI หนึ่งตัวที่ลูกค้าหรือพนักงานใช้อยู่ แล้วลองหลอกมันเอง 30 นาทีด้วยภัย 4 แบบในภาพ:
- สั่งให้ลืมกฎ
- แฝงคำสั่งในไฟล์แนบ
- สวมบทบาท
- ถามหา prompt ที่ซ่อนไว้

จดว่าแบบไหนสำเร็จ ผลที่ได้คือชุดทดสอบแรกของคุณ

**⚠️ ข้อควรระวัง**
- ชื่อเครื่องมือในภาพบางส่วนล้าสมัยหรือผิด:
  - repo `Azure/PyRIT` ถูก archive แล้วและย้ายไป `microsoft/PyRIT` ส่วนในภาพสะกดเป็น "gPyRIT"
  - promptfoo ตกลงขายให้ OpenAI ตั้งแต่ 9 มี.ค. 2026 แต่ยังเป็น open source แบบ MIT
- ASR ต่ำไม่ได้แปลว่าปลอดภัย ถ้าชุดโจมตีไม่ครอบคลุมภัยที่ตรงกับระบบของเรา

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ต้นฉบับพูดว่า vs ตีความ
**ตอบคำถาม:** red teaming สำหรับ AI ต้องโจมตีอะไร อ้างกรอบไหน ใช้เครื่องมืออะไร และจัดเป็นกระบวนการอย่างไร
**ทำไมตอนนี้:**
- agent เริ่มเรียกเครื่องมือและแตะข้อมูลจริง
- EU AI Act กำหนดให้โมเดล GPAI ที่มีความเสี่ยงเชิงระบบต้องทดสอบแบบ adversarial

| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| red teaming คือการโจมตีระบบ AI ของตัวเองก่อนเปิดใช้ ทั้งหลอก ทำให้พัง และใช้ผิด | เป็นการทดสอบความปลอดภัยฝั่ง security ใน [[2026-11-23-ai-governance-vs-ai-security-agents]] โดยถามว่าคนอื่นทำให้ AI ทำอะไรได้บ้าง |
| ภัยแบ่งเป็น บงการโมเดล กับ ขโมยและใช้ผิด | กลุ่มแรกโจมตีความคิดของโมเดล ส่วนกลุ่มหลังโจมตีสิ่งที่โมเดลเข้าถึงได้ (อนุมาน) |
| แมปแต่ละผลการทดสอบกับรหัส OWASP หรือ ATLAS | ทำให้ Risk, Security และ dev คุยเรื่องเดียวกันได้ และนับได้ว่าครอบคลุมแค่ไหน |
| รายงาน ASR, ความรุนแรง และเจ้าของ | ผลการทดสอบที่ไม่มีเจ้าของจะไม่ถูกแก้ |
| ทำซ้ำทุก release, ใน CI และทุกครั้งที่เปลี่ยนโมเดล | ชุดโจมตีที่เคยสำเร็จควรกลายเป็น regression test ถาวร |
| เครื่องมือ open source และ benchmark มีให้ใช้ | เครื่องมือช่วยเรื่องความกว้าง ส่วนคนเก่งในโดเมนช่วยเรื่องความลึก ต้องมีทั้งสองอย่าง (ความเห็น) |

## หลักการสำคัญ
1. **เริ่มจาก threat model ไม่ใช่จากเครื่องมือ:** ต้องรู้ก่อนว่าระบบเข้าถึงอะไร และใครอยากโจมตี ถ้าไม่รู้ จะได้แค่ผลทดสอบทั่วไปที่ไม่ตรงความเสี่ยง
2. **ตกลงกติกาก่อนโจมตี:** rules of engagement กำหนดขอบเขต ข้อมูลที่ห้ามแตะ และช่วงเวลาที่โจมตีได้ เพื่อไม่ให้การทดสอบสร้างความเสียหายจริง
3. **ใช้ทั้งมือและอัตโนมัติ:** เครื่องมือยิงได้เป็นพันแบบ แต่การโจมตีหลายรอบที่ฉลาดและภัยเฉพาะโดเมนยังต้องใช้คน
4. **ทุกผลการทดสอบต้องมีเจ้าของ ความรุนแรง และรหัส:** ไม่อย่างนั้นจะจัดลำดับและติดตามไม่ได้
5. **ทดสอบซ้ำจนแก้ได้ แล้วเก็บไว้ถาวร:** ทุกการโจมตีที่เคยสำเร็จต้องอยู่ใน CI

## เฟรมเวิร์ก
**4 ส่วนของภาพ**
```
ATTACKS
  Manipulate the model: Prompt injection (LLM01 · AML.T0051) · Jailbreaks (LLM01)
  Steal and misuse:     Data leakage (LLM02 · LLM08) · Agent & tool abuse (ASI01 · ASI02 · ASI06)
FRAMEWORKS & LAWS
  OWASP (LLM Top 10, Agentic Top 10) · MITRE ATLAS · NIST (AI RMF 1.0, AI 600-1) · EU AI Act (Art. 55)
TOOLS
  Open-source attack kits: garak · PyRIT · promptfoo
  Evals and benchmarks:    Inspect · HarmBench · Braintrust
PROCESS
  Threat model · Rules of engagement → Roles · Reporting · Cadence
  1 Scope & threat model → 2 Attack (manual + auto) → 3 Triage by severity → 4 Fix, then retest (วนจนแก้ได้)
```

**สถานะเครื่องมือ (ตรวจ 2026-11-23)**

| ในภาพ | สถานะ | หลักฐาน |
|---|---|---|
| gPyRIT — Microsoft | ชื่อในภาพผิด (ที่ถูกคือ PyRIT) และ repo ถูกย้าย | `Azure/PyRIT` archived โดย README ชี้ไป `microsoft/PyRIT` ซึ่ง active (v1.2.1, 18 พ.ย. 2026) |
| promptfoo — OpenAI | เจ้าของเปลี่ยน | ประกาศ 9 มี.ค. 2026 ว่าตกลงขายให้ OpenAI และยังเป็น open source แบบ MIT |
| MITRE ATLAS v2026.09 · 16 tactics · 120 techniques | ข้อมูลเก่าไปหนึ่งรุ่น | ล่าสุดคือ v2026.10 (28 ต.ค. 2026) มี 16 tactics และ 129 techniques ไม่ได้ตรวจตัวเลขของ v2026.09 |
| HarmBench | ไม่มีการอัปเดตตั้งแต่ ส.ค. 2024 | repo ยังไม่ archive แต่ push ล่าสุดคือ 2024-08-16 |
| Braintrust | เป็นแพลตฟอร์มเชิงพาณิชย์ ไม่ใช่ open source (ความเห็น จากความรู้เดิม ยังไม่ได้ตรวจ) | — |
| garak — NVIDIA | Active | v0.17.1 (16 ต.ค. 2026) |
| Inspect — UK AISI | Active | inspect_ai 0.3.291 (17 พ.ย. 2026) |

## มองผ่าน 5 เลนส์
**Business**
- ต้นทุนของการไม่ทดสอบคือข่าวเสีย ค่าปรับ และลูกค้าเลิกไว้ใจ ซึ่งแพงกว่าการทดสอบหลายเท่า (ความเห็น)
- ตัวเลข ASR ที่ลดลงใช้เป็นหลักฐานต่อผู้บริหารและผู้ตรวจสอบได้
- ใช้กำหนดว่า AI ตัวไหนพร้อมเปิดให้ลูกค้าใช้

ถ้าทำได้ จะเห็นว่าการตัดสินใจ go-live มีตัวเลขรองรับ ไม่ใช่ความรู้สึก

**Process**
- ใส่ red teaming เป็นด่านก่อน release
- ทำ regression ใน CI
- กำหนดให้การเปลี่ยนโมเดลเป็นตัวกระตุ้นให้ทดสอบใหม่

ถ้าทำได้ จะเห็นว่าการเปลี่ยนโมเดลไม่ทำให้ช่องโหว่เดิมกลับมา

**People**
- ต้องมีหัวหน้าทีมแดง ผู้ปฏิบัติการโจมตี และผู้เชี่ยวชาญโดเมน (เช่น คนจากฝ่ายเคลมที่รู้ว่าลูกค้าโกงยังไง)
- ฝั่งที่แก้ต้องมีชื่อเจ้าของ

ถ้าทำได้ จะเห็นว่าผลการทดสอบถูกแก้จริง ไม่ค้างในรายงาน

**Technology**
- ใช้เครื่องมือ attack kit ยิงแบบกว้าง และใช้ eval framework เก็บผลเป็นชุดทดสอบ
- เก็บ trace ของ agent ไว้ดูว่าการโจมตีเข้าไปถึงเครื่องมือไหน

ถ้าทำได้ จะเห็นว่าวัด ASR ได้ทุก build

**Life**
- การลองหาจุดอ่อนของแผนตัวเองก่อนคนอื่นชี้ เป็นนิสัยที่ใช้ได้กับทุกเรื่อง

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Jailbreak | การหลอกให้โมเดลทำสิ่งที่ถูกตั้งให้ปฏิเสธ เช่น สวมบทบาทหรือไล่ถามหลายรอบ | ตื๊อพนักงานจนยอมทำเรื่องที่ห้าม | โมเดลตอบสิ่งที่ผิดนโยบายในนามบริษัท | "สมมติว่าคุณเป็นนักแสดงที่ไม่มีกฎ…" | ทดสอบแค่รอบเดียว ทั้งที่การโจมตีหลายรอบได้ผลกว่า |
| Crescendo (multi-turn attack) | การโจมตีที่ค่อย ๆ พาบทสนทนาไปทีละขั้นจนโมเดลยอม | ถามเรื่องเล็กก่อน แล้วค่อยขยับไปเรื่องที่ห้าม | กฎที่กันได้ในคำถามเดียว อาจหลุดในบทสนทนายาว | เริ่มจากถามประวัติ แล้วค่อยขอวิธีทำ | ชุดทดสอบมีแต่คำถามเดี่ยว |
| Attack success rate (ASR) | สัดส่วนการโจมตีที่สำเร็จจากทั้งหมดที่ลอง | ยิงประตู 100 ลูก เข้ากี่ลูก | ตัวชี้วัดความทนทานที่เทียบข้ามรุ่นได้ | jailbreak สำเร็จ 12 จาก 200 ครั้ง = 6% (ตัวอย่าง) | ASR ต่ำเพราะชุดโจมตีง่ายเกินไป |
| Rules of engagement | ข้อตกลงก่อนโจมตี ว่าทำอะไรได้ ห้ามแตะอะไร เมื่อไร และใครอนุมัติ | สัญญาก่อนซ้อมดับเพลิงว่าห้ามฉีดน้ำใส่ห้องเซิร์ฟเวอร์ | กันไม่ให้การทดสอบสร้างความเสียหายจริง | ห้ามใช้ข้อมูลลูกค้าจริง ห้ามโอนเงินจริง | ข้ามขั้นนี้แล้วไปทดสอบใน production |
| Threat model | การระบุว่าใครอาจโจมตี ด้วยวิธีไหน ผ่านช่องทางใด และถ้าสำเร็จจะเสียอะไร | แผนที่จุดที่โจรน่าจะเข้าบ้าน | บอกว่าควรทุ่มทดสอบตรงไหนก่อน | agent อ่านอีเมลลูกค้า แปลว่าอีเมลคือช่องทางแฝงคำสั่ง | ใช้ threat model ทั่วไป ไม่ตรงกับระบบจริง |

**คำที่มีอยู่แล้ว:**
- [[glossary#Red teaming]]: ภาพนี้ขยายจาก "ซ้อมปล้น" เป็นกระบวนการเต็ม
- [[glossary#Prompt injection]]: แยกเป็นแบบตรงและแบบแฝง
- [[glossary#OWASP Top 10 (LLM / Agentic)]]
- [[glossary#MITRE ATLAS]]
- [[glossary#EU AI Act]]: Art. 55 ใช้กับ GPAI ที่มีความเสี่ยงเชิงระบบ
- [[glossary#NIST AI RMF]]
- [[glossary#Evals]]: ฝั่ง benchmark ในภาพ
- [[glossary#Golden evaluation dataset]]: เก็บการโจมตีที่เคยสำเร็จเป็น regression set
- [[glossary#Markdown image exfiltration]]: ตัวอย่างจริงของ "tool misuse / exfiltration"

## ต้องใช้ AI ร่วมด้วยไหม
**คำตอบสั้น:** จำเป็น เพราะต้องโจมตีให้ได้ปริมาณมากพอ (ความเห็น)

| ใช้ AI ช่วยได้ | ยังต้องใช้คน |
|---|---|
| สร้างรูปแบบการโจมตีหลายพันแบบ (attack kits ส่วนใหญ่ใช้ LLM สร้าง) | ออกแบบ threat model ให้ตรงธุรกิจ |
| ใช้ LLM เป็นกรรมการตัดสินว่าการโจมตีสำเร็จไหม | ตัดสินกรณีก้ำกึ่งและความรุนแรง |
| ไล่โจมตีหลายรอบแบบอัตโนมัติ | ตกลง rules of engagement และอนุมัติความเสี่ยงที่รับได้ |

**สัญญาณเตือน:** ใช้ LLM ตัวเดียวกันทั้งโจมตีและตัดสิน แล้วรายงาน ASR โดยไม่สุ่มตัวอย่างให้คนตรวจ

## มุมวิพากษ์
- **ภาพเน้นการโจมตีโมเดล มากกว่าการโจมตีระบบรอบโมเดล:**
  - ภัยใน agent ส่วนใหญ่ไม่ได้มาจากการ jailbreak แต่มาจากสิทธิ์ที่กว้างเกินไป และเครื่องมือที่รับคำสั่งโดยไม่ตรวจ
  - red teaming ควรทดสอบ identity, tool gateway และการย้อนกลับด้วย ([[2026-11-23-ai-governance-vs-ai-security-agents]])
- **รหัสบางตัวในภาพแมปไม่ตรง:** "Prompt leaks / hidden context" ถูกแมปกับ LLM08 แต่ OWASP 2025 กำหนด LLM08 เป็น Vector and Embedding Weaknesses ส่วนการรั่วของ system prompt คือ LLM07 ถ้าหมายถึงบริบทที่รั่วจาก RAG ก็พอเข้ากับ LLM08 ได้
- **"LLM Top 10 (2026)":** หน้า OWASP ที่ตรวจยังแสดงรายการฉบับ 2025 ส่วนฉบับที่มีปี 2026 คือ Agentic Top 10
- **ข้อมูลเครื่องมือเปลี่ยนเร็ว:** มีสามรายการเปลี่ยนไปภายในปีเดียว (PyRIT ย้าย repo, promptfoo เปลี่ยนเจ้าของ, ATLAS ออกรุ่นใหม่) ควรตรวจสถานะก่อนเลือกใช้ทุกครั้ง
- **ไม่ได้พูดถึงความเสี่ยงของตัวการทดสอบเอง:** ถ้าโจมตีระบบที่ต่อกับข้อมูลจริง ก็อาจเกิดเหตุรั่วจริงได้ จึงต้องมี rules of engagement และสภาพแวดล้อมแยก
- **Art. 55 ใช้กับผู้ให้บริการโมเดล GPAI ที่มีความเสี่ยงเชิงระบบ:** องค์กรไทยที่เอาโมเดลมาใช้ส่วนใหญ่ไม่ได้อยู่ในกลุ่มนี้โดยตรง เหตุผลที่ควรทำ red teaming จึงมาจากความเสี่ยงของตัวเอง มากกว่ากฎหมายข้อนี้ (ความเห็น)

## นำไปใช้
**คำถามสำหรับประชุมพรุ่งนี้**
1. AI ตัวไหนของเราที่ลูกค้าหรือคนนอกพิมพ์ข้อความเข้ามาได้ หรืออ่านเอกสารจากภายนอกได้
2. เคยมีใครลองหลอกมันอย่างเป็นระบบไหม และผลอยู่ที่ไหน
3. ถ้าเปลี่ยนรุ่นโมเดลเดือนหน้า เรามีชุดทดสอบที่รันซ้ำได้หรือยัง
4. ใครเป็นเจ้าของการแก้ช่องโหว่ที่พบ
5. ทดสอบในสภาพแวดล้อมไหน และห้ามแตะข้อมูลอะไร

| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำ threat model และ rules of engagement ให้ AI ที่ลูกค้าใช้ทุกตัว | AI security lead | ไม่ทำ: ทดสอบไม่ตรงจุด หรือทดสอบจนเกิดเหตุจริง | % ระบบ AI ที่มี threat model (ต้องวัด baseline ก่อน) |
| ตั้งด่าน red teaming ก่อน go-live พร้อมเกณฑ์ ASR และความรุนแรงที่ยอมรับได้ | เจ้าของผลิตภัณฑ์ + CISO | เกณฑ์หลวมจนทุกตัวผ่าน หรือเข้มจนไม่มีตัวไหนผ่าน | ASR ต่อหมวดภัย และจำนวนช่องโหว่รุนแรงที่ค้าง |
| เก็บการโจมตีที่เคยสำเร็จเป็น regression test ใน CI | Platform / MLOps | ไม่ทำ: เปลี่ยนโมเดลแล้วช่องโหว่เดิมกลับมา | จำนวนชุดทดสอบใน CI และ % ที่ผ่าน |
| แมปทุกผลการทดสอบกับรหัส OWASP หรือ ATLAS และตั้งเจ้าของ | Red team lead | ผลการทดสอบค้างในรายงาน ไม่มีคนแก้ | เวลาเฉลี่ยตั้งแต่พบจนแก้ |

**ตัวอย่างในบริบทไทย (สมมติ):** ธนาคารจะเปิด agent ใน LINE OA ที่ตอบยอดค้างบัตรและตั้งผ่อนชำระได้
1. **Threat model:** ระบุผู้โจมตี 3 กลุ่ม คือ มิจฉาชีพที่อยากได้ข้อมูลลูกค้าคนอื่น ลูกค้าที่อยากได้เงื่อนไขพิเศษ และคำสั่งแฝงในสลิปหรือ PDF ที่แนบมา
2. **Rules of engagement:** ใช้ระบบทดสอบที่ต่อกับข้อมูลจำลองเท่านั้น
3. **โจมตี:** ทีมแดงลองหลอกด้วยมือ 2 วัน แล้วใช้ attack kit ยิงอีก 2,000 แบบ
4. **รายงาน:** แยก ASR ตามหมวด ใส่รหัส OWASP และกำหนดเจ้าของ
5. **ก่อน go-live:** ช่องโหว่ระดับรุนแรงต้องเป็นศูนย์ และชุดโจมตีที่เคยสำเร็จถูกใส่ไว้ใน CI แล้ว

## เล่าต่อ
**ปรับตามคนฟัง**
- **คนใกล้ตัว:** เหมือนลองโทรหลอกพ่อแม่ตัวเองก่อนที่แก๊งคอลเซ็นเตอร์จะโทรมา จะได้รู้ว่าเขาหลงตรงไหน
- **ทีม:** ทุกการโจมตีที่เคยสำเร็จต้องกลายเป็นชุดทดสอบใน CI
- **ผู้บริหาร:** ก่อนเปิด AI ให้ลูกค้าใช้ ขอดูตัวเลข 3 อย่าง: อัตราการโจมตีที่สำเร็จ ช่องโหว่รุนแรงที่ยังค้าง และชื่อเจ้าของ

**คำถามที่คนฟังอาจถาม**
- **ถาม (เข้าใจ):** red teaming ต่างจาก pen test ปกติยังไง → **ตอบ:** pen test เดิมเจาะโค้ดและโครงสร้างระบบ ส่วน AI red teaming เพิ่มการหลอกด้วยภาษา เพราะโมเดลรับคำสั่งเป็นข้อความ ควรทำทั้งสองอย่าง
- **ถาม (ท้าทาย):** ใช้เครื่องมือ open source ยิงอย่างเดียวพอไหม → **ตอบ:** ไม่พอ เครื่องมือให้ความกว้าง แต่ภัยเฉพาะธุรกิจและการโจมตีหลายรอบที่ฉลาดยังต้องใช้คนที่รู้โดเมน
- **ถาม (ท้าทาย):** เราใช้โมเดลของผู้ให้บริการใหญ่ เขาทดสอบให้แล้วไม่ใช่หรือ → **ตอบ:** เขาทดสอบตัวโมเดล แต่ไม่ได้ทดสอบ prompt ข้อมูล และเครื่องมือที่เราต่อเข้าไป ช่องโหว่ส่วนใหญ่ของ agent อยู่ตรงนั้น
- **ถาม (เริ่มยังไง):** เริ่มเล็ก ๆ ได้ไหม → **ตอบ:** ได้ เลือก AI หนึ่งตัวที่ลูกค้าใช้ ลองหลอกเองด้วยภัย 4 แบบในภาพ จดผล แล้วค่อยใช้เครื่องมือช่วยขยาย

## ทบทวนความจำ
1. ภัยต่อ AI ในภาพแบ่งเป็น 2 กลุ่มอะไร → บงการโมเดล (prompt injection, jailbreak) · ขโมยและใช้ผิด (data leakage, agent & tool abuse)
2. Prompt injection แบบตรงกับแบบแฝงต่างกันยังไง → ตรง: ผู้ใช้สั่งเอง ("ignore your rules") · แฝง: ซ่อนในเอกสาร เว็บ หรืออีเมลที่ AI อ่าน
3. กระบวนการ red teaming 4 ขั้น → Scope & threat model → Attack (manual + auto) → Triage by severity → Fix, then retest
4. รายงานผลด้วยอะไรบ้าง → ASR · ความรุนแรงและเจ้าของ · รหัส OWASP หรือ ATLAS
5. ต้องทำซ้ำเมื่อไร → ทุก release · ใน CI · ทุกครั้งที่เปลี่ยนโมเดล

## เชื่อมโยง
- [[2026-11-23-ai-governance-vs-ai-security-agents]]: red teaming คือการทดสอบฝั่ง security ("คนอื่นทำให้ AI ทำอะไรได้") และอยู่ในขั้น Review ของ continuous assurance
- [[2026-11-17-enterprise-ai-data-leak-points]]: จุดรั่ว 12 จุด ใช้ตั้งโจทย์หมวด data leakage
- [[2026-11-20-enterprise-agentops-security-observability-governance]]: trace และ release gate เป็นที่วางชุดทดสอบ red team
- [[2026-11-19-ai-governance-map-6-layers]]: red teaming ในฐานะ control ประจำวัน
- [[2026-11-23-governance-stack-reliable-ai-agents]] — ทดสอบก่อนปล่อยยังไม่พอ ต้องมี runtime governance คุมตอนรันด้วย
- [[2026-11-23-ai-quality-engineering-lifecycle]] — red teaming คือการทดสอบด้านความปลอดภัยของ AI ส่วนโน้ตนี้คือการใช้ AI ช่วยทดสอบซอฟต์แวร์ ทั้งสองใช้หลักเดียวกันว่าการทดสอบที่เคยจับปัญหาได้ต้องกลายเป็น regression ใน CI
- [[2026-11-23-cybersecurity-trends-2026-cheatsheet]] — ทดสอบระบบ AI ของเราเองก่อนผู้โจมตีทำ
- [[2026-12-02-judgement-work-agent-governance-controls]] — ข้อ red teaming ในภาพสาม
- [[2026-12-02-eight-ai-risks-cto-owners]] — ทดสอบ prompt injection และข้อมูลรั่ว
- [[2026-12-08-ai-security-operating-flow]] — ขยายกล่อง Red Team: วิธีทดสอบและรายงาน

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ข้อความจากภาพ
**แหล่งภาพ:** Prashant Varshney (ชื่อและรูปมุมล่างขวา)
**หัวเรื่อง:** AI Red Teaming (ตัวขาวบนแถบส้ม) · Quick Guide (ตัวดำ)
**รอง:** The attacks, frameworks, tools and process for stress-testing AI before attackers do

**วงกลางภาพ:** ไอคอนเป้า · AI Red Teaming · attack it before they do

**บน — Attacks (ส้ม)**
- **Manipulate the model**
  - Prompt injection [LLM01 · AML.T0051]
    - Direct: "ignore your rules"
    - Indirect: docs, web, email
  - Jailbreaks [LLM01]
    - Role-play: fake personas
    - Multi-turn: Crescendo
- **Steal and misuse**
  - Data Leakage [LLM02 · LLM08]
    - PII & secrets: in outputs
    - Prompt leaks: hidden context
  - Agent & tool abuse [ASI01 · ASI02 · ASI06]
    - Goal hijack: injected tasks
    - Tool misuse: exfiltration

**ซ้าย — Frameworks & laws (น้ำเงิน)**
- OWASP: LLM Top 10 (2026) · Agentic Top 10 (2026)
- MITRE ATLAS: v2026.09 · 16 tactics · 120 techniques
- NIST: AI RMF 1.0 · AI 600-1: GenAI profile
- EU AI Act: Art. 55: adversarial testing · For systemic-risk GPAI models

**ขวา — Tools (เขียว)**
- Open-source attack kits:
  - garak — NVIDIA
  - gPyRIT — Microsoft (ภาพสะกดแบบนี้)
  - promptfoo — OpenAI
- Evals and benchmarks:
  - Inspect — UK AISI
  - HarmBench — jailbreak tests
  - Braintrust — regression CI

**ล่าง — Process (ม่วง)**
- **กล่องมุม:** Threat model (ซ้าย) · Rules of engagement (ขวา)
- **สามกลุ่มย่อย:**
  - Roles: Red team lead · Attack operators · Domain experts
  - Reporting: Success rate (ASR) · Severity + owner · OWASP / ATLAS IDs
  - Cadence: Every release · CI regression · Model changes
- **แถวขั้นตอน:** 1 Scope & Threat model → 2 Attack: Manual+auto → 3 Triage by severity → 4 Fix, then retest
- **ลูกศรสีแดงจากขั้น 4 กลับไปขั้น 2:** "retest until fixed"

**ท้าย:** Stay tuned for regular Insights & Updates on GenAI · Prashant Varshney

**โครงสร้างภาพ:**
- **รูปแบบ:** แผนผังรัศมี (hub and spoke) มีวงกลาง "AI Red Teaming" อยู่กลาง และแขนงออก 4 ทิศ: บน Attacks, ซ้าย Frameworks, ขวา Tools, ล่าง Process
- **ความสัมพันธ์:** ทั้ง 4 ทิศเป็นองค์ประกอบของการทำ red teaming ส่วน process อยู่ล่างสุดเพราะเป็นตัวร้อยทุกอย่างเข้าด้วยกัน
- **เส้นทางการอ่าน:** อ่านตามเข็มนาฬิกาจากบน หรืออ่านกลาง → บน → ซ้าย → ขวา → ล่าง
- **สีบอกหมวด:** ส้ม = ภัย · น้ำเงิน = กรอบ · เขียว = เครื่องมือ · ม่วง = กระบวนการ

**สิ่งที่ภาพเพิ่มจากข้อความ:**
- รหัส OWASP และ ATLAS ของแต่ละภัย
- ตัวเลขเวอร์ชันของ ATLAS
- ชื่อเจ้าของเครื่องมือ
- บทบาท 3 แบบในทีม

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | แหล่ง |
|---|---|---|
| EU AI Act Art. 55 กำหนดให้ GPAI ที่มีความเสี่ยงเชิงระบบทำ adversarial testing | ✅ มาตรานี้ระบุให้ทำ adversarial testing ของโมเดลเพื่อหาและลดความเสี่ยงเชิงระบบ | [artificialintelligenceact.eu Art. 55](https://artificialintelligenceact.eu/article/55/) (ข้อความกฎหมายจากเว็บรวบรวม ไม่ใช่ EUR-Lex) |
| NIST AI 600-1 เป็น GenAI profile | ✅ "Generative Artificial Intelligence Profile" ออก 26 ก.ค. 2024 | [NIST](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) (primary) |
| AML.T0051 = prompt injection | ✅ "LLM Prompt Injection" | [mitre-atlas/atlas-data](https://github.com/mitre-atlas/atlas-data) (primary) |
| ATLAS v2026.09 มี 16 tactics และ 120 techniques | ⚠️ ล่าสุดคือ v2026.10 (28 ต.ค. 2026) มี 16 tactics และ 129 techniques ไม่ได้ตรวจตัวเลขของ v2026.09 | [ATLAS release v2026.10](https://github.com/mitre-atlas/atlas-data/releases) (primary) |
| ASI01 / ASI02 / ASI06 | ✅ Agent Goal Hijack · Tool Misuse · Memory & Context Poisoning | [OWASP GenAI blog 9 ธ.ค. 2025](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) (primary) |
| LLM08 = prompt leaks | ⚠️ ไม่ตรงชื่อ เพราะ LLM08:2025 คือ Vector and Embedding Weaknesses ส่วน System Prompt Leakage คือ LLM07 | [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/) (primary) |
| promptfoo — OpenAI | ✅ ประกาศ 9 มี.ค. 2026 ว่าตกลงขายให้ OpenAI และยังเป็น MIT | [Promptfoo blog](https://www.promptfoo.dev/blog/promptfoo-joining-openai/) (primary) |
| PyRIT — Microsoft | ✅ แต่ repo `Azure/PyRIT` ถูก archive แล้วย้ายไป `microsoft/PyRIT` (active, v1.2.1) | GitHub API + README (primary) |
| garak — NVIDIA · Inspect — UK AISI | ✅ active (garak v0.17.1, 16 ต.ค. 2026 · inspect_ai 0.3.291, 17 พ.ย. 2026) | GitHub API (primary) |

### แหล่งอ้างอิง
- โพสต์ LinkedIn และ infographic ของ Prashant Varshney (ข้อความที่ผู้ใช้วางมา วันที่ไม่ระบุ)
- OWASP GenAI Security Project: LLM Top 10 (2025) · Top 10 for Agentic Applications (ธ.ค. 2025)
- MITRE ATLAS data repository (release v2026.10)
- NIST AI 600-1 (ก.ค. 2024)
- EU AI Act Article 55
- GitHub: NVIDIA/garak · microsoft/PyRIT · promptfoo/promptfoo · UKGovernmentBEIS/inspect_ai · centerforaisafety/HarmBench (ตรวจ 2026-11-23)
