---
title: AI Guardrails ทำงานอย่างไร — 6 ด่านจาก prompt เสี่ยงถึงคำตอบที่ปลอดภัย และเทคนิค 4 แบบ
date: 2026-12-01
source: ภาพ "The Working of AI Guardrails — From a risky raw prompt to a safe, trusted response" และโพสต์ประกอบ โดย Raju Dandigam (@raju-dandigam)
type: framework
tags: [#AI-governance, #guardrails, #AI-security, #agentic-AI, #LLMOps]
---

# AI Guardrails ทำงานอย่างไร — 6 ด่านจาก prompt เสี่ยงถึงคำตอบที่ปลอดภัย และเทคนิค 4 แบบ

**Infographic:** [ai-guardrails-infographic.html](../assets/ai-guardrails-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/VcCEijGetMhSuWLfzxKs5Q) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [ai-guardrails-replica.html](../assets/ai-guardrails-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/AGgiwCbxAb7jbErggV17Rt) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** guardrail ไม่ใช่ตัวกรองตัวเดียว แต่เป็นด่านหลายชั้นตลอดทาง ตรวจสิ่งที่เข้า (input) กำกับโมเดล (policy) คุมการกระทำ (action) ตรวจสิ่งที่ออก (output) แล้วเอาบันทึกและเคสที่ถูกจับกลับมาปรับกติกา (monitoring) โดยเลือกความเข้มให้เหมาะกับความเสี่ยง เพราะทุกด่านเพิ่มเวลาตอบ

**ภาพเปรียบ:** เหมือนสายพานในโรงงานอาหาร มีเครื่องคัดวัตถุดิบตอนเข้า สูตรมาตรฐานตอนปรุง คนเซ็นอนุมัติก่อนใช้วัตถุดิบราคาแพง เครื่องตรวจสิ่งแปลกปลอมก่อนบรรจุ และฝ่ายคุณภาพที่เอาข้อร้องเรียนกลับมาปรับทั้งสาย

**จำ 3 ข้อ**
1. **ตรวจทั้งขาเข้าและขาออก:** ขาเข้ากัน jailbreak, prompt injection, ข้อมูลส่วนบุคคล และเนื้อหาอันตราย ขาออกกัน hallucination ข้อมูลรั่ว เนื้อหาไม่เหมาะ และรูปแบบผิด
2. **คุมการกระทำ ไม่ใช่แค่คำพูด:** เมื่อ AI เรียกเครื่องมือได้ ต้องมีรายการเครื่องมือที่อนุญาต สิทธิ์น้อยที่สุด และคนอนุมัติการกระทำเสี่ยง
3. **เลือกเทคนิคตามความเสี่ยง และเรียนรู้ต่อ:** เริ่มจากกติกาแบบถูกและเร็ว เพิ่ม classifier และ LLM-as-a-Judge เฉพาะจุดเสี่ยงสูง แล้วใช้ log, เคสที่ถูกจับ, red team และรายงานผู้ใช้ปรับกติกาตลอด

**คำช่วยจำ:** "เข้า · คิด · ทำ · ออก · ส่ง · เรียนรู้"

**ภาพรวมเป็นขั้นตอน:** prompt ทั้งหมด → 01 Input guardrails → 02 Model + policies → 03 Action guardrails (คนอนุมัติการกระทำเสี่ยง) → 04 Output guardrails → 05 Safe response · 06 Monitoring & feedback วนกลับไปปรับทุกด่าน · ถูกบล็อกตอนเข้า หรือถูกบล็อก/ปิดบังตอนออก

**Think on Your Feet (60–90 วินาที)**
> สร้างแอป AI ทำได้ง่ายแล้ว แต่ทำให้ปลอดภัยตอนใช้งานจริงยังยาก guardrail ไม่ใช่ตัวกรองตัวเดียว แต่เป็นด่านหลายชั้น **ด่านแรก** ตรวจขาเข้า กันคนพยายามหลอกโมเดลหรือแอบใส่คำสั่ง และกันข้อมูลส่วนบุคคล **ด่านกลาง** กำกับโมเดลด้วย system prompt และนโยบาย แล้วคุมการกระทำ ถ้า AI จะเรียกเครื่องมือ ต้องเป็นเครื่องมือที่อนุญาต สิทธิ์น้อยที่สุด และงานเสี่ยงต้องมีคนอนุมัติ **ด่านท้าย** ตรวจคำตอบก่อนส่ง กันข้อมูลรั่วและคำตอบที่แต่งขึ้น แล้วเอาทุกเคสที่ถูกจับกลับมาปรับกติกา ข้อสำคัญคือทุกด่านเพิ่มเวลา จึงต้องเลือกความเข้มให้เหมาะกับความเสี่ยง

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** เลือกแอป AI หนึ่งตัวที่ใช้อยู่ แล้วเขียน 6 บรรทัดตามด่านในภาพ ว่าแต่ละด่านมีอะไรอยู่แล้ว ด่านที่เขียนว่า "ไม่มี" และแอปเรียกเครื่องมือหรือแตะข้อมูลลูกค้าได้ คือจุดเสี่ยงแรก

**⚠️ ข้อควรระวัง**
- guardrail ลดความเสี่ยงได้ แต่ไม่ได้ทำให้ปลอดภัย 100% prompt injection ยังเป็นความเสี่ยงอันดับหนึ่งใน OWASP Top 10 for LLM 2025 เพราะโมเดลอ่านคำสั่งและข้อมูลในบริบทเดียวกัน
- ชุดเครื่องมือในภาพเปลี่ยนเร็ว ตรวจสถานะก่อนเลือก (ดูตารางตรวจข้อเท็จจริง) เช่น แพ็กเกจ guardrails-ai เคยมีเวอร์ชันถูกเจาะเผยแพร่

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
จะพา prompt ดิบที่มีความเสี่ยงไปสู่คำตอบที่ปลอดภัยและเชื่อถือได้อย่างไร และเทคนิคแต่ละแบบเหมาะกับด่านไหน

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| สร้างแอป AI ง่าย ทำให้ปลอดภัยใน production ยาก | ต้นทุนจริงอยู่ที่การคุม ไม่ใช่ที่การสร้าง |
| guardrail คือหลายชั้นระหว่างขาเข้า การตัดสินใจของโมเดล และคำตอบ | defense in depth แบบเดียวกับงาน security ทั่วไป |
| Action guardrails: ตรวจ tool call จำกัดสิทธิ์ คนอนุมัติงานเสี่ยง | ตรงกับ decision rights และ "agent เสนอ กติกาตัดสิน" |
| เทคนิคแต่ละแบบใช้ที่ด่านเดียว ไม่ใช่ทั้งระบบ | ไม่มีเครื่องมือตัวเดียวที่ครอบทุกด่าน |
| ทุกการตรวจเพิ่ม latency จึงต้องปรับความเข้มตามความเสี่ยง | ตรงกับ risk-adaptive autonomy ในโน้ต control plane |
| monitoring ทำให้ guardrail เรียนรู้และดีขึ้น | guardrail เป็นกระบวนการที่วิ่งอยู่ ไม่ใช่การตั้งค่าครั้งเดียว |

### 6 ด่าน (จากภาพ)
| # | ด่าน | ทำอะไร | ตัวอย่างสิ่งที่ตรวจ | ถ้าไม่ผ่าน |
|---|---|---|---|---|
| 01 | Input Guardrails | screen the prompt | jailbreak, prompt injection, PII, toxicity | Blocked |
| 02 | Model + Policies | LLM ร่างคำตอบ | system prompt และ usage policy เป็นตัวกำกับ | — |
| 03 | Action Guardrails | check tool calls | allow-listed tools, least privilege | คนอนุมัติการกระทำเสี่ยง |
| 04 | Output Guardrails | check the answer | hallucination, ข้อมูลรั่ว, toxicity, รูปแบบผิด | Blocked or Redacted |
| 05 | Safe Response | สิ่งที่ผู้ใช้เห็น | Safe & Helpful | — |
| 06 | Monitoring & Feedback | วนกลับ | log, flagged cases, red-team tests, user reports ปรับกติกาและ classifier | — |

### เทคนิค 4 แบบ (จากภาพ)
| เทคนิค | ทำอะไร | เหมาะกับ | ข้อดี / ข้อเสีย (ความเห็น) |
|---|---|---|---|
| Rule-based filters | regex, keyword, allow/deny list (เช่น เลขบัตร) | Fast & cheap | เร็ว ตรวจสอบได้ แต่หลบง่าย |
| ML classifiers | โมเดลเล็กให้คะแนน toxicity, PII, injection | Input + Output | แม่นกว่ากติกา ต้องเทรนและวัดผล |
| LLM-as-a-Judge | โมเดลที่สองตรวจความเกี่ยวข้อง การอ้างอิง และนโยบาย | High-risk cases | ยืดหยุ่น แต่ช้า แพง และพลาดได้เอง |
| Schema & tool limits | ตรวจ JSON, allow-list เครื่องมือ, จำกัดสิทธิ์ | Agents & APIs | ตัดสินแบบแน่นอน ตรวจย้อนได้ |

หลักในภาพ: ส่วนใหญ่ใช้หลายแบบซ้อนกัน เริ่มจากกติกาที่ถูก แล้วใช้การตรวจที่ฉลาดแต่ช้ากว่าเฉพาะจุดที่เสี่ยงสูง

### ชุดเครื่องมือที่ภาพยกตัวอย่าง
NeMo Guardrails (NVIDIA) · Guardrails AI · Llama Guard (Meta) · สถานะอยู่ในตารางตรวจข้อเท็จจริง

### ห้าเลนส์
**Business**
- ความเสียหายจาก AI ที่ตอบผิดหรือทำผิดคือความเสี่ยงทางชื่อเสียงและกฎหมาย (PDPA)
- ความเข้มของ guardrail คือการแลกระหว่างความปลอดภัยกับความเร็วและต้นทุน
- ถ้าทำได้ จะเห็นอะไรเปลี่ยน: กล้าเปิด AI ให้ลูกค้าใช้ เพราะรู้ว่ามีด่านอะไรบ้าง

**Process**
- การกระทำเสี่ยงต้องมีคนอนุมัติ และมีเกณฑ์ว่าอะไรคือเสี่ยง
- เคสที่ถูกจับต้องมีเจ้าของมาทบทวนและปรับกติกา
- ถ้าทำได้: กติกาดีขึ้นทุกเดือน ไม่ใช่ตั้งครั้งเดียว

**People**
- ต้องมีคนดูแล guardrail: เขียนกติกา ทบทวนเคส ทำ red team
- คนอนุมัติต้องเข้าใจว่ากำลังอนุมัติอะไร ไม่ใช่กดผ่านทุกครั้ง
- ถ้าทำได้: ทีมรู้ว่าเมื่อ AI ถูกบล็อก ต้องทำอะไรต่อ

**Technology**
- input/output guardrail อยู่รอบโมเดล action guardrail อยู่ระหว่าง agent กับระบบ
- schema validation และ allow-list เป็นส่วนที่ตัดสินแบบแน่นอน ควรใช้ก่อน LLM-as-a-Judge
- ถ้าทำได้: ทุกการบล็อกมี log และเหตุผล ตรวจย้อนได้

**Life**
- เหมือนกรองน้ำหลายชั้น ไม่มีไส้กรองไหนกรองได้ทุกอย่าง
- ถ้าทำได้: รู้ว่าแต่ละชั้นกันอะไร และชั้นไหนต้องเปลี่ยนบ่อย

### ศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | เชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Action guardrail | ด่านที่ตรวจการเรียกเครื่องมือของ AI ก่อนลงมือ: เครื่องมือที่อนุญาต สิทธิ์ และคนอนุมัติ | ยามตรวจบัตรก่อนเข้าห้องเซิร์ฟเวอร์ | กันความเสียหายจาก agent ที่ทำเกินหน้าที่ | agent ขอคืนเงินเกินเพดาน ต้องรอคนอนุมัติ | ตรวจแค่คำพูด ไม่ตรวจการกระทำ |
| Redaction | การปิดบังข้อมูลอ่อนไหวในคำตอบก่อนส่ง แทนการบล็อกทั้งคำตอบ | ใช้ปากกาดำทับเลขบัตรในเอกสาร | ตอบได้ต่อโดยไม่รั่ว | เลขบัตรประชาชนเหลือ x-xxxx-xxxxx-xx-3 | ปิดไม่ครบรูปแบบ เช่น เลขที่มีขีดหรือเว้นวรรค |

ศัพท์ที่มีอยู่แล้ว: [[glossary#Guardrail]] · [[glossary#Prompt guardrail]] · [[glossary#Prompt injection]] (เพิ่ม: OWASP LLM Top 10 2025 อันดับ 1) · [[glossary#Jailbreak]] · [[glossary#Critic agent / LLM-as-a-judge]] · [[glossary#Excessive agency]] (เพิ่ม: action guardrail คือทางแก้หลัก)

### ตรวจข้อเท็จจริง
| ข้อความ | ผล | หลักฐาน |
|---|---|---|
| NeMo Guardrails เป็นชุดเครื่องมือที่ยังพัฒนาอยู่ | ✅ repo บน GitHub ระบุเวอร์ชันล่าสุด 0.23.0 · ⚠️ แยกให้ออกจาก NeMo microservices (container) ที่ NGC catalog ระบุว่า sunset ตั้งแต่ 1 ต.ค. 2026 | [GitHub NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) · [NGC catalog](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo-microservices/containers/guardrails?version=25.09) |
| Llama Guard เป็นโมเดลตรวจ prompt และคำตอบของ Meta | ✅ Llama Guard 4 (12B, multimodal) ออกราว 29–30 เม.ย. 2025 | [Meta developer docs](https://developer.meta.com/ai/docs/model-cards-and-prompt-formats/llama-guard-4/) · [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-4-12B) |
| Guardrails AI เป็นชุดเครื่องมือ open source | ⚠️ ยังไม่ได้ยืนยันเวอร์ชันล่าสุด · Snyk บันทึกว่าแพ็กเกจ guardrails-ai เคยมีเวอร์ชันที่ถูกเจาะเผยแพร่ ต้องตรวจเวอร์ชันก่อนติดตั้ง | [Snyk](https://security.snyk.io/package/pip/guardrails-ai) |
| prompt injection และการให้อำนาจ AI มากเกินเป็นความเสี่ยงหลัก | ✅ OWASP Top 10 for LLM 2025: LLM01 Prompt Injection · Excessive Agency อยู่ในรายการ (LLM06 ฉบับ 2025) ฉบับ 2026 รายงานว่าขยับขึ้นเป็นอันดับ 3 (ผ่าน CSA) | [HackerOne](https://www.hackerone.com/ai/owasp-top-10-llms-2025) · [Cloud Security Alliance](https://cloudsecurityalliance.org/articles/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters) |

### มุมวิพากษ์
- **ภาพดูเป็นเส้นตรง แต่ agent ทำงานเป็นวง:** agent เรียกเครื่องมือหลายรอบ ด่าน 03 และ 04 ต้องทำงานทุกรอบ ไม่ใช่ครั้งเดียวต่อคำถาม
- **indirect prompt injection ไม่ได้มาจากผู้ใช้:** คำสั่งที่แฝงในเอกสาร เว็บ หรืออีเมลที่ agent อ่าน ต้องตรวจตอนดึงข้อมูลด้วย ภาพเน้นแค่ prompt ของผู้ใช้
- **ไม่มี evals:** ภาพบอกว่ามี monitoring แต่ไม่บอกว่าวัดอย่างไรว่า guardrail บล็อกถูกหรือบล็อกเกิน (false positive ทำให้คนเลิกใช้)
- **ข้อโต้แย้งที่แรงที่สุด:** guardrail ที่อยู่ในแอปแต่ละตัวทำให้แต่ละทีมทำซ้ำและมาตรฐานไม่เท่ากัน ควรรวมด่านที่ใช้ร่วมไว้ที่ control plane หรือ AI gateway กลาง (ความเห็น)

### AI fit
**สั้น ๆ:** จำเป็นสำหรับทุกแอป AI ที่ผู้ใช้จริงใช้ ความเข้มขึ้นกับว่าแอปแตะเงิน ลูกค้า หรือข้อมูลส่วนบุคคลไหม (ความเห็น)

| ระดับความเสี่ยง | ด่านขั้นต่ำ (ความเห็น) |
|---|---|
| ใช้ภายใน อ่านอย่างเดียว | 01 กติกา PII · 04 ตรวจรูปแบบ · 06 log |
| ตอบลูกค้า | + classifier ขาเข้าและขาออก · redaction · red team ก่อนเปิด |
| เรียกเครื่องมือหรือแตะเงิน | + 03 allow-list, least privilege, คนอนุมัติ · LLM-as-a-Judge เฉพาะการกระทำเสี่ยง · evals |

**สัญญาณเตือน:** ไม่มีใครดูเคสที่ถูกบล็อก · agent ใช้สิทธิ์ของผู้ดูแลระบบ · ไม่รู้ว่า guardrail บล็อกเกินกี่ %

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| ทำตาราง 6 ด่านให้ทุกแอป AI ที่ใช้งานจริง | AI platform lead | ถ้าไม่ทำ ไม่รู้ว่าแอปไหนไม่มีด่าน | % แอปที่มีตาราง |
| ทุก agent ที่เรียกเครื่องมือต้องมี allow-list และสิทธิ์น้อยที่สุด | Security + เจ้าของ agent | ถ้าไม่ทำ excessive agency | จำนวนเครื่องมือที่ agent เรียกได้เทียบที่ต้องใช้ |
| ตั้งคนทบทวนเคสที่ถูกบล็อกทุกสัปดาห์ | เจ้าของแอป | ถ้าไม่ทำ กติกาไม่ดีขึ้น และบล็อกเกินโดยไม่รู้ | อัตราบล็อกเกิน (ต้องวัด baseline ก่อน) |
| red team ก่อนเปิดให้ลูกค้าใช้ | Security | ถ้าไม่ทำ เจอช่องโหว่หลังเปิด | จำนวนช่องโหว่ที่พบก่อนเปิด |

### คำถามสำหรับประชุมพรุ่งนี้
1. แอป AI ที่เราใช้อยู่ มีด่านไหนบ้างในหกด่าน
2. agent ตัวไหนเรียกเครื่องมือได้ และใช้สิทธิ์ของใคร
3. ใครดูเคสที่ guardrail บล็อก และบล็อกเกินบ่อยแค่ไหน
4. ข้อมูลที่ agent ดึงจากเอกสารหรือเว็บ ถูกตรวจ injection ไหม
5. ถ้า guardrail เพิ่มเวลาตอบ 1 วินาที ผู้ใช้รับได้ไหม

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
ร้านค้าออนไลน์ใช้ AI ตอบแชตลูกค้าและสร้างคำขอคืนเงิน
- **01 ขาเข้า:** กติกาจับเลขบัตรและเลขบัตรประชาชน · classifier จับข้อความหยาบและพยายามหลอกโมเดล
- **02 นโยบาย:** system prompt ระบุว่าตอบเฉพาะเรื่องคำสั่งซื้อ และไม่สัญญาเรื่องที่นโยบายไม่ได้ให้
- **03 การกระทำ:** agent เรียกได้แค่ "ดูสถานะคำสั่งซื้อ" และ "สร้างคำขอคืนเงิน" คืนเงินเกิน 2,000 บาทต้องให้คนอนุมัติ
- **04 ขาออก:** ตรวจว่าตอบตรงกับข้อมูลคำสั่งซื้อจริง ปิดเลขโทรศัพท์ลูกค้าคนอื่น
- **06 วนกลับ:** ทุกวันศุกร์ทีม CS ทบทวนเคสที่ถูกบล็อกและปรับกติกา
ทั้งหมดเป็นตัวอย่างสมมติ

### เล่าต่อ
- **คนในครอบครัว:** AI ที่ดีต้องมีด่านตรวจหลายชั้น ตรวจสิ่งที่ถามเข้ามา ตรวจสิ่งที่มันจะทำ และตรวจคำตอบก่อนส่ง
- **ทีม:** ก่อนเปิดแอป AI ทำตารางหกด่าน และเริ่มจากกติกาที่ถูกก่อน
- **ผู้บริหาร:** guardrail คือค่าประกันของ AI เลือกความเข้มตามความเสี่ยง และต้องมีคนดูแลต่อเนื่อง

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **ซื้อเครื่องมือ guardrail ตัวเดียวพอไหม** — ไม่พอ แต่ละเครื่องมือเด่นคนละด่าน ภาพเองบอกว่าเทคนิคแต่ละแบบใช้ที่ด่านเดียว
2. **LLM-as-a-Judge ไว้ใจได้ไหม** — ช่วยได้ในเคสเสี่ยงสูง แต่พลาดได้และแพง ควรใช้หลังกติกาที่แน่นอน
3. **guardrail ทำให้ช้าไหม** — ช้าขึ้นทุกด่าน จึงใช้ด่านถูก ๆ กับทุกคำขอ และด่านแพงเฉพาะคำขอเสี่ยง
4. **ต่างกับ control plane อย่างไร** — guardrail คือด่านตรวจ control plane คือที่รวมด่านเหล่านี้ไว้ตรงกลางพร้อมตัวตน สิทธิ์ และ audit ของทุกคำขอ

## ทบทวนความจำ
1. หกด่านมีอะไรบ้าง → Input · Model + Policies · Action · Output · Safe Response · Monitoring & Feedback
2. Action guardrail ตรวจอะไร → tool call: เครื่องมือที่อนุญาต สิทธิ์น้อยที่สุด และคนอนุมัติงานเสี่ยง
3. เทคนิคสี่แบบคือ → rule-based filters · ML classifiers · LLM-as-a-Judge · schema & tool limits
4. ทำไมต้องปรับความเข้มตามความเสี่ยง → ทุกด่านเพิ่ม latency และต้นทุน
5. ชุดเครื่องมือที่ภาพยกตัวอย่าง → NeMo Guardrails · Guardrails AI · Llama Guard

## เชื่อมโยง
- [[2026-11-19-ai-governance-map-6-layers]] — guardrail เข้า/ออก เป็นชั้นหนึ่งในแผนที่ AI governance
- [[2026-11-30-ai-governance-vs-ai-control-plane]] — control plane คือที่รวมด่านเหล่านี้ไว้ตรงกลาง
- [[2026-11-16-ai-agent-reference-architecture]] — policy นอกโมเดล ลงมือแบบย้อนได้
- [[2026-12-01-assess-before-building-ai-agent]] — Governance และ Verification คือสองในห้าความสามารถที่ต้องประเมิน
- [[2026-12-01-supply-chain-agentic-architecture]] — ตัวอย่าง output check แบบกระทบยอดตัวเลข
- [[2026-11-23-nine-ai-concepts-before-buying]] — guardrails เป็นหนึ่งในคำที่ต้องรู้ก่อนซื้อ

---
- [[2026-12-01-agentic-sandbox-pattern]] — guardrail คือด่านกันไม่ให้พลาด sandbox คือกล่องจำกัดผลเมื่อพลาด action guardrail กับวงหกขั้นคือเรื่องเดียวกัน
- [[2026-12-01-what-is-agentic-ai-loop]] — guardrails ข้างวงคือ action guardrail ในหกด่าน
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — 6 ด่าน guardrail ซ้อนกับชั้นที่ 4 และวง monitoring
- [[2026-12-01-data-engineering-vs-ai-engineering]] — guardrails ฝั่ง AI controls
- [[2026-12-02-agentic-memory-short-long-term]] — guardrails และ approval ใน harness
- [[2026-12-02-agentic-harness-case-study]] — guardrails เป็นชิ้นหนึ่งใน harness
- [[2026-12-02-judgement-work-agent-governance-controls]] — ด่านความปลอดภัยของ agent แบบละเอียด
- [[2026-12-02-reference-master-data-ai-standards-guardrails-privacy]] — guardrails ทำงานอย่างไรในแต่ละด่าน
- [[2026-12-08-production-agentic-reference-architecture]] — ขยายด่าน input/output เป็นหกด่าน
- [[2026-12-08-ai-security-eight-checkpoints]] — guardrail แต่ละชั้นทำงานอย่างไร
- [[2026-12-08-pre-bill-readiness-six-dimensions]] — pre-bill validation คือด่านก่อนส่ง (output guardrail) ในงานบัญชี
- [[2026-12-08-ontology-guardrails-agent-loop]] — ตัวตรวจ ontology อยู่ในด่าน "การกระทำ" ของ guardrails หกด่าน
- [[2026-12-14-ai-security-seven-terms]] — guardrails เป็นชั้น

## ภาคผนวก

### ข้อความจากภาพ
**ชื่อ:** The Working of **AI Guardrails** (ไฮไลต์สีเหลือง) · **คำรอง:** From a **risky** raw prompt to a **safe**, trusted response · **ผู้เขียน:** Raju Dandigam @raju-dandigam

**สายพาน (ซ้ายไปขวา):** ไอคอนเอกสารและป้ายเตือน → กรวย "All User Prompts" → เครื่องสีน้ำเงิน (โล่) → สีเขียว (สมอง) → สีม่วง (กุญแจ) → สีส้ม (แว่นขยาย) → โทรศัพท์ "Safe & Helpful"
| ป้าย | หัวข้อ | คำอธิบาย |
|---|---|---|
| 01 | Input Guardrails | Screen the Prompt · Jailbreaks, prompt injection, PII, toxicity |
| 02 | Model + Policies | LLM Drafts a Reply · Steered by system prompt & usage policy |
| 03 | Action Guardrails | Check Tool Calls · Allow-listed tools, least privilege |
| 04 | Output Guardrails | Check the Answer · Hallucinations, leaks, toxicity, bad format |
| 05 | Safe Response | What the User Finally Sees |

**ใต้สายพาน:** ถังขยะ "Blocked" (ใต้ด่าน 01) · คน "Human approves risky actions" (ใต้ด่าน 03) · ถังขยะ "Blocked or Redacted" (ใต้ด่าน 04)
**06 Monitoring & Feedback:** Logs, flagged cases, red-team tests & user reports update the rules and classifiers · เส้นประวนจากปลายทางกลับไปต้นทาง

**Where Do the Techniques Fit?** These techniques power individual checkpoints, not the entire system.
| เทคนิค | คำอธิบาย | ป้าย |
|---|---|---|
| Rule-Based Filters | Regex, keyword and allow/deny lists (e.g., block card numbers) | Fast & Cheap |
| ML Classifiers | Small models score text for toxicity, PII or injection risk | Input + Output |
| LLM-as-a-Judge | A second model checks relevance, grounding & policy | High-Risk Cases |
| Schema & Tool Limits | Validate JSON, allow-list tools, cap permissions | Agents & APIs |
แถบเหลือง: Most teams layer them: cheap rules first, smarter (slower) checks only where the risk is higher. · **Popular Toolkits:** NeMo Guardrails · Guardrails AI · Llama Guard

**Key Takeaway:** Guardrails are **layers of checks**, not one single filter. · Check **what goes in** and **what comes out** of the model. · Every check adds latency, so **match strictness to risk**. · Monitoring helps guardrails **learn and improve** over time.

### โครงสร้างภาพ
- **ประเภท:** สายพานโรงงาน (process line) ซ้ายไปขวา มีเครื่องจักร 4 สีแทนด่าน 01–04 และปลายทางเป็นโทรศัพท์
- **วงย้อนกลับ:** เส้นประสีแดงจากปลายทางลงไปที่กล่อง 06 แล้วกลับไปต้นทาง
- **ล่างซ้าย:** ตารางเทคนิค 4 แบบพร้อมป้ายว่าใช้ที่ไหน · **ล่างขวา:** key takeaway 4 ข้อ
- **สิ่งที่ภาพเพิ่มจากโพสต์:** ตำแหน่งที่ถูกบล็อก/ปิดบัง และคนอนุมัติ ปรากฏเป็นภาพชัดใต้สายพาน และป้ายว่าเทคนิคเหมาะกับอะไร

### โพสต์ประกอบ (เรียบเรียง)
ผู้เขียนบอกว่าสร้างแอป AI ง่าย แต่ทำให้ปลอดภัยใน production ยาก guardrail คือหลายชั้นระหว่างขาเข้า การตัดสินใจของโมเดล และคำตอบ อธิบายหกด่านตามภาพ เทคนิคสี่แบบ และชุดเครื่องมือสามตัว ปิดว่า guardrail ไม่ใช่ตัวกรองความปลอดภัยตัวเดียว แต่เป็นการป้องกันหลายชั้นตลอดวงจรของ AI
