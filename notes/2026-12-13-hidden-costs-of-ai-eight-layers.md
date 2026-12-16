---
title: ต้นทุนซ่อนของ AI แปดชั้น — บิล token คือส่วนที่เห็น ที่เหลือซ้อนอยู่ข้างใต้ (Inference Paradox)
source: "The Hidden Costs of AI" — oolooroo (oolooroo.io / oolooroo.substack.com) — LinkedIn post + infographic (แนบโดยผู้ใช้)
captured: 2026-12-13
type: infographic
tags: [#AI-cost, #TCO, #agentic-AI, #evals, #observability, #ai-adoption]
related: [[2026-11-24-ai-build-order-pilot-production-scale]], [[2026-11-23-nine-ai-concepts-before-buying]], [[2026-12-08-agent-devops-eight-stages]], [[2026-12-01-controlling-hallucinations-agentic-ai]], [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-13-right-ai-for-the-right-problem]], [[2026-12-14-atlas-ai-fde-architecture]], [[2026-12-14-total-cost-of-ai-ownership]], [[2026-12-16-agentic-ai-workflow-verified-result]]
---

# ต้นทุนซ่อนของ AI แปดชั้น — งบ AI ที่ตั้งจากบิล token จะขาดเสมอ

**Replica TH8 theme:** [2026-12-13-hidden-costs-ai-th8.html](../assets/2026-12-13-hidden-costs-ai-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-hidden-costs-ai-th8.html)

**Infographic:** [2026-12-13-hidden-costs-ai-infographic.html](../assets/2026-12-13-hidden-costs-ai-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-hidden-costs-ai-infographic.html)

## คำถาม
ราคา token ลดลงทุกปี แต่ทำไมงบโครงการ AI ที่ขึ้นระบบจริงกลับบานปลาย และควรตั้งงบด้วยตัวเลขอะไร

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทประกันแห่งหนึ่งทำ AI ช่วยตรวจเอกสารเคลม ตอน demo ค่า token ราว **15,000 บาทต่อเดือน** สำหรับเคลม 4,000 เรื่อง ผู้บริหารอนุมัติงบตามตัวเลขนั้น พอขึ้นระบบจริง มีค่าต่อระบบ SSO และ core system, agent ที่วนเรียกเครื่องมือหลายรอบ, การ re-embed เอกสารเมื่อกรมธรรม์แบบใหม่ออก, guardrail กันข้อมูลส่วนบุคคล, eval ทุกครั้งที่แก้ prompt, เจ้าหน้าที่ตรวจเคสที่ AI ไม่มั่นใจ, ระบบติดตาม และการย้ายโมเดลเมื่อรุ่นเดิมถูกปลด ค่าใช้จ่ายรวมทั้งระบบจึงสูงกว่าบิล token หลายเท่า

**แก่น:** token คือรายการเดียวที่เห็นในบิล ตามคำขอหนึ่งครั้งลงไปจะเจอต้นทุนอีกแปดชั้น ราคา token ถูกลงแต่ workflow แบบ agent ใช้ token มากขึ้นและมีงานรอบข้างมากขึ้น จึงควร **ตั้งงบทั้ง operating model และวัดต้นทุนต่องานที่สำเร็จ แทนต้นทุนต่อ token**

### 3 เรื่องที่ต้องจำ
1. **Inference Paradox** — token ถูกลงเร็ว (Epoch AI: ความสามารถระดับเดิมถูกลงราว 13 เท่าต่อปี) แต่ Gartner (ส.ค. 2026) คาดว่าต้นทุน inference ต่อ agentic workflow จะเพิ่มกว่า 5 เท่าถึงปี 2028 เพราะ token ที่ถูกลงถูกใช้ไปกับ workflow ที่หนักขึ้น ในฉาก: ค่า token ต่อหน่วยลด แต่ agent อ่านเอกสารหลายรอบต่อเคลม
2. **แปดชั้นแบ่งตามเส้นทางของคำขอ** — แอป (Integration) → โมเดล (Agent loops) → การค้นคืน (Data prep) → เครื่องมือ (Guardrails) → ผลลัพธ์ (Evals, Human review) → การติดตาม (Observability, Migration) หลายชั้นเป็น **ค่าคน** ไม่ใช่ค่าเครื่อง เช่น คนเขียน glue code คนตรวจเคส คนเวร 24/7
3. **ตัววัดที่ถูกคือต้นทุนต่องานที่สำเร็จ** — ในฉาก ถ้าต้นทุนทั้งระบบ 180,000 บาทต่อเดือน และเคลมที่ปิดได้ถูกต้อง 4,000 เรื่อง ต้นทุนคือ **45 บาทต่อเคลม** เทียบกับคนทำเองได้ ส่วนค่า token อย่างเดียวคือ 3.75 บาทต่อเคลม ซึ่งทำให้ตัดสินใจผิด (ตัวเลขสมมติ)

### ระวัง
ตัวเลข 5–30 เท่าของ token ต่องานเมื่อเทียบ chatbot เป็นของผู้เขียน ยืนยันกับแหล่งหลักไม่ได้ และตัวเลข 5 เท่าของ Gartner คือต้นทุน inference ต่อ workflow ไม่ใช่งบ AI ทั้งหมด

### เล่าต่อใน 1 นาที
"ราคา token ลดลงทุกปี แต่โครงการ AI ที่ขึ้นระบบจริงกลับแพงกว่าที่คิด เพราะบิล token เป็นแค่ยอดภูเขาน้ำแข็ง ใต้ลงไปมีค่าต่อระบบ agent ที่วนหลายรอบ การเตรียมข้อมูลซ้ำ guardrail การทดสอบทุกครั้งที่แก้ คนตรวจเคสที่ AI ไม่แน่ใจ ระบบติดตาม และการย้ายโมเดลเมื่อรุ่นเก่าถูกปลด Gartner เรียกว่า Inference Paradox token ถูกลง แต่ workflow แพงขึ้น วิธีตั้งงบที่ถูกคือดูต้นทุนต่องานที่สำเร็จ ไม่ใช่ต้นทุนต่อ token"

### ทำพรุ่งนี้
หยิบโครงการ AI หนึ่งตัวที่ขอหรือได้งบแล้ว เขียนแปดชั้นเป็นแปดบรรทัด แล้วใส่ว่าใครจ่าย จ่ายเท่าไร ชั้นไหนยังไม่มีใครรับ

## เจาะลึก

### โครงของต้นฉบับ
- หัว "AI BUDGETS · 2026" · "1 REQUEST · 8 HIDDEN COSTS" · ชื่อ "The Hidden Costs of AI" · คำโปรย "Tokens are the line item you see. Follow one request down."
- แปดแถบ แต่ละแถบมีคำถามหนึ่งข้อและภาพย่อ: Integration (Who wires it in?) · Agent loops (Why did tokens spike? ×1 vs ×30) · Data prep (Is the data ready?) · Guardrails (Is it safe to act?) · Evals (Did quality drop? 19/20 golden set, v6 blocked) · Human review (conf < 0.80 → a person, queue 2, on-call 24/7) · Observability (What did that cost? trace, $/task alert) · Migration (Model retired? re-run evals, re-tune prompts, retrain the team)
- คอลัมน์ขวา "THE BILL (illustrative)" ซ้อน 1–8 บน "API tokens"
- กล่องล่าง "THE INFERENCE PARADOX · GARTNER, AUG 2026" กราฟ $/token ลง $/workflow ขึ้น 5×+ ปี 2025–2028

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The demo only ever showed you the tokens | ใบเสนองบที่มาจาก demo มักขาดชั้น 1, 6, 8 (ความเห็น) |
| Budget the whole operating model | งบต้องมีค่าคนและค่าดูแลรายปี ไม่ใช่แค่ค่า license (อนุมาน) |
| cost per successful task | ต้องนิยามคำว่า "สำเร็จ" ให้ตรวจได้ก่อน มิฉะนั้นวัดไม่ได้ (ความเห็น) |
| Models get retired | สัญญากับผู้ให้บริการควรมีระยะแจ้งเลิกรุ่น และงบสำหรับ re-test (ความเห็น) |

### เทียบให้เห็นในฉากเดียว (ตัวอย่างสมมติ)
| ชั้น | ในฉากเคลมประกัน | ใครจ่าย |
|---|---|---|
| 1 Integration | ต่อ SSO, core claims, ระบบเอกสาร | ทีม IT / vendor |
| 2 Agent loops | อ่านเอกสาร เรียกเครื่องมือ ตรวจซ้ำ หลายรอบต่อเคลม | ค่า token |
| 3 Data prep | re-embed เมื่อกรมธรรม์แบบใหม่ออก | ทีม data |
| 4 Guardrails | ปิดเลขบัตรประชาชน กัน prompt injection ในเอกสารแนบ | ทีม security |
| 5 Evals | ชุดเคลมเฉลย 200 เรื่อง รันทุกครั้งที่แก้ | ทีม AI + ผู้เชี่ยวชาญเคลม |
| 6 Human review | เคสความมั่นใจต่ำส่งเจ้าหน้าที่ | ฝ่ายเคลม |
| 7 Observability | trace ต่อเคลม ต้นทุนต่อเคลม alert | ทีม platform |
| 8 Migration | โมเดลรุ่นเดิมถูกปลด ต้องทดสอบใหม่ทั้งหมด | ทุกทีมข้างบน |

### มุมวิพากษ์
- **ภาพไม่ได้ให้สัดส่วนจริงของแต่ละชั้น** — คอลัมน์ "THE BILL" เขียนว่า illustrative ความสูงแต่ละแถบไม่ใช่ข้อมูล
- **บางชั้นมีอยู่แล้วในองค์กร** — SSO, monitoring, security อาจใช้ของเดิมร่วมได้ ต้นทุนส่วนเพิ่มจึงน้อยกว่าที่ภาพชวนให้คิด
- **ขาดด้านรายได้** — ภาพพูดแต่ต้นทุน การตัดสินต้องเทียบกับต้นทุนเดิมของงานนั้นและคุณค่าที่ได้
- **ข้อดี** — เปลี่ยนคำถามในห้องงบจาก "token ราคาเท่าไร" เป็น "งานหนึ่งชิ้นที่สำเร็จราคาเท่าไร"

### นำไปใช้
- **CFO / ฝ่ายงบประมาณ** · ตัดสินว่าใบขออนุมัติต้องมีครบแปดชั้น · วัดต้นทุนต่องานที่สำเร็จเทียบ baseline เดิม (ต้องวัดก่อน)
- **หัวหน้าทีม AI** · ตัดสิน model routing และขอบความมั่นใจที่ส่งคน · วัด token ต่องานและสัดส่วนเคสที่ส่งคน
- **เจ้าของกระบวนการ** · ตัดสินนิยาม "สำเร็จ" และชุดเฉลย · วัดอัตราผ่าน golden set ทุกเวอร์ชัน

### คนฟังอาจถาม
1. ถ้า token ถูกลง 13 เท่าต่อปี ทำไมไม่รอ → ราคาต่อ token ลดก็จริง แต่ workflow แบบ agent ใช้มากขึ้น และอีกเจ็ดชั้นไม่ได้ถูกลงตาม
2. ลดต้นทุนอย่างไร → model routing ใช้โมเดลเล็กกับงานง่าย, จำกัดรอบของ agent, ตั้งขอบความมั่นใจให้เหมาะ (Gartner แนะ routing และ inference tiering)
3. ชั้นไหนคนมักลืมที่สุด → human review และ migration เพราะไม่โผล่ตอน demo (ความเห็น)

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Inference Paradox | ชื่อที่ Gartner ใช้เรียกภาวะ token ถูกลงแต่ต้นทุนต่อ agentic workflow สูงขึ้น | ของถูกลง แต่ใช้เยอะขึ้นจนจ่ายมากขึ้น | งบ AI ต้องคิดต่องาน ไม่ใช่ต่อหน่วย | ต้นทุนต่อ workflow เพิ่มกว่า 5 เท่าถึงปี 2028 | อ่านเป็นงบ AI ทั้งหมดเพิ่ม 5 เท่า |
| Cost per successful task | ต้นทุนทั้งระบบหารด้วยจำนวนงานที่สำเร็จตามนิยาม | ราคาต่อชิ้นงานที่ใช้ได้จริง | เทียบกับต้นทุนคนทำเองได้ตรง ๆ | 45 บาทต่อเคลมที่ปิดถูกต้อง | นับงานที่รันจบแต่ผิด |
| Golden set | ชุดตัวอย่างพร้อมคำตอบที่ถูก ใช้ทดสอบทุกการเปลี่ยนแปลง | ข้อสอบมีเฉลย | กันคุณภาพตกเมื่อแก้ prompt หรือเปลี่ยนโมเดล | เคลมเฉลย 200 เรื่อง | ชุดเล็กหรือเก่าจนไม่สะท้อนงานจริง |
| Model routing | การส่งงานไปโมเดลต่างขนาดตามความยาก | งานง่ายใช้โมเดลเล็ก งานยากใช้โมเดลใหญ่ | ลดต้นทุนโดยคุมคุณภาพ | คัดแยกเอกสารด้วยโมเดลเล็ก ตัดสินเคสซับซ้อนด้วยโมเดลใหญ่ | routing ผิดจนคุณภาพตก |
| Model retirement | ผู้ให้บริการเลิกให้บริการโมเดลรุ่นเดิม | รุ่นเก่าถูกปลด | ต้องมีงบและเวลาทดสอบใหม่ | ย้าย v1 → v2 แล้วรัน eval prompt และอบรมทีมใหม่ | ไม่มีใครรู้ว่าจะถูกปลดเมื่อไร |

[[glossary#Evals]] · [[glossary#Outcome-based funding]]

## ทบทวนความจำ
1. ต้นทุนซ่อนแปดชั้นมีอะไรบ้าง → Integration · Agent loops · Data prep · Guardrails · Evals · Human review · Observability · Migration
2. Inference Paradox คืออะไร → token ถูกลง แต่ต้นทุน inference ต่อ agentic workflow สูงขึ้น (Gartner คาดกว่า 5 เท่าถึงปี 2028)
3. Epoch AI พบว่าความสามารถระดับเดิมถูกลงเร็วแค่ไหน → ราว 13 เท่าต่อปี (ตั้งแต่ปี 2023)
4. ควรตั้งงบ AI ด้วยตัววัดอะไร → ต้นทุนต่องานที่สำเร็จ ไม่ใช่ต้นทุนต่อ token
5. ทำไม Migration เป็นต้นทุน → โมเดลถูกปลด ต้องสลับ ทดสอบ golden set ใหม่ ปรับ prompt และอบรมทีม

## เชื่อมโยง
- [[2026-11-24-ai-build-order-pilot-production-scale]] — ต้นทุนซ่อนคือเวลาคนใน domain
- [[2026-11-23-nine-ai-concepts-before-buying]] — Evals, Logs, Tokens ก่อนซื้อ
- [[2026-12-08-agent-devops-eight-stages]] — eval gate และ observability ในวงจร agent
- [[2026-12-01-controlling-hallucinations-agentic-ai]] — ภาพอีกชิ้นของ oolooroo (คุม hallucination หกชั้น)
- [[2026-12-13-should-this-task-be-an-ai-agent]] — ต้นทุนซ่อนที่ทำให้ "ใช้โค้ดก่อน" สมเหตุสมผล
- [[2026-12-13-right-ai-for-the-right-problem]] — ต้นทุนที่ทำให้ "ใช้กฎก่อน" สมเหตุสมผล
- [[2026-12-14-atlas-ai-fde-architecture]] — ต้นทุนของ guardrail, human review และ observability
- [[2026-12-14-total-cost-of-ai-ownership]] — ต้นทุนแฝงของ AI แปดชั้น
- [[2026-12-16-agentic-ai-workflow-verified-result]] — ต้นทุนของชิ้นรอบโมเดล

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวนวล · แถบสีเขียวมิ้นต์หน้าชื่อเรื่อง · คำว่า "Hidden" ไฮไลต์เหลือง · แปดแถบเส้นประ สีไล่จากแดงเข้ม (1) → แดง → ส้ม → เหลือง → เขียวอ่อน → เขียว → ฟ้า → น้ำเงิน (8) วงกลมเลขต่อด้วยเส้นตั้ง · คอลัมน์บิลขวาซ้อนสีเดียวกัน · กล่องกราฟ Inference Paradox ล่าง · footer oolooroo.io / oolooroo.substack.com

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| Gartner (17 ส.ค. 2026) คาดต้นทุน inference ต่อ agentic workflow เพิ่มกว่า 5 เท่าถึงปี 2028 เรียก "Inference Paradox" | ✅ ยืนยัน (ข่าวประชาสัมพันธ์ Gartner) | [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2026-08-17-gartner-predicts-ai-inference-costs-per-agentic-workflow-will-increase-more-than-fivefold-through-2028) · [Gartner article](https://www.gartner.com/en/articles/agentic-ai-next-hurdle-is-cost) |
| ตัวเลข 5 เท่าคือต้นทุน inference ฝั่งผู้ให้บริการต่อ workflow ไม่ใช่งบ AI ทั้งหมด | ✅ ยืนยัน (บทวิเคราะห์) | [VentureBeat](https://venturebeat.com/ai/gartner-says-agent-costs-will-rise-fivefold-by-2028-even-as-tokens-get-cheaper-here-is-how-to-keep-them-in-check) |
| Epoch AI: ราคาต่อระดับความสามารถลดราว 13 เท่าต่อปีตั้งแต่ 2023 (ช่วง 9–900 เท่าแล้วแต่ benchmark) | ✅ ยืนยัน (Epoch AI) | [Epoch — Plunging price of thought](https://epoch.ai/publications/the-plunging-price-of-thought) · [Epoch — LLM inference price trends](https://epoch.ai/blog/llm-inference-price-trends) |
| agent ใช้ token 5–30 เท่าของ chatbot ต่องาน | ⚠️ ยังไม่ได้ตรวจ — ตัวเลขของผู้เขียน | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "AI BUDGETS · 2026" · "1 REQUEST · 8 HIDDEN COSTS" · "The Hidden Costs of AI" · "Tokens are the line item you see. Follow one request down."
- 1 INTEGRATION — Who wires it in? · SSO · APIs · MCP · your app → SSO·Okta / REST APIs / MCP servers · glue code
- 2 AGENT LOOPS — Why did tokens spike? · 5–30× tokens / task · chatbot ×1 · agent ×30 · plan › call tool › reflect › retry …
- 3 DATA PREP — Is the data ready? · clean · chunk · embed · raw docs → clean → chunk → embed → vector DB · re-embed when sources change
- 4 GUARDRAILS — Is it safe to act? · red-team · filters · inject / jailbreak / PII leak → blocked · input filter · PII masked · audit logged
- 5 EVALS — Did quality drop? · golden set, each change · 19/20 golden set · quality per release v4 v5 v6 (blocked) v7
- 6 HUMAN REVIEW — Who checks risky output? · review queue · 24/7 · 0.94 auto · 0.61 human · 0.88 auto · 0.57 human · conf < 0.80 → a person · review queue 2 · on-call 24/7
- 7 OBSERVABILITY — What did that cost? · traces · alerts · $/task · trace · 1 request (llm, rag, tool, llm) · $ per task alert
- 8 MIGRATION — Model retired? · swap · re-test · retrain · model v1 (retired) → model v2 · re-run evals · re-tune prompts · retrain the team
- THE BILL (illustrative): 1–8 stacked on API tokens
- "THE INFERENCE PARADOX · GARTNER, AUG 2026" · "Tokens keep getting cheaper… …yet agentic workflows cost 5×+ more by 2028." · "Epoch AI: same capability ~13× cheaper a year · chart = trend"
- คำพูดเด่นจากโพสต์: "Your AI bill is not the token bill."
