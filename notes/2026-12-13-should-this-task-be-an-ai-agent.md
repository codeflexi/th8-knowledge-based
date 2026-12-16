---
title: งานนี้ควรเป็น AI agent ไหม — ตรวจก่อนสร้าง แล้วสร้างเป็นวง (Anthropic, สรุปภาพโดย Hanane Dupouy)
source: Infographic "Should this task be an AI agent?" — Hanane Dupouy (สรุปจาก Anthropic, "How Anthropic's engineers turn ideas into AI agents", claude.com/resources/articles, 7 ธ.ค. 2026) + โพสต์ LinkedIn ของผู้ทำภาพ (แนบโดยผู้ใช้)
captured: 2026-12-13
type: infographic
tags: [#agentic-AI, #ai-adoption, #evals, #use-case-selection]
related: [[2026-12-08-nine-ways-grade-ai-agent]], [[2026-12-08-agent-devops-eight-stages]], [[2026-12-13-hidden-costs-of-ai-eight-layers]], [[2026-12-13-governed-autonomy-agent-orchestration-manager]], [[2026-12-13-ai-sdlc-15-concepts]], [[2026-12-13-right-ai-for-the-right-problem]], [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]], [[2026-12-13-eval-engineering-101]], [[2026-12-13-openai-azure-agentic-architecture]], [[2026-12-13-nine-agentic-concepts-leaders]], [[2026-12-15-agentic-orchestration-when-not-to]]
---

# งานนี้ควรเป็น AI agent ไหม — ตรวจก่อนสร้าง แล้วสร้างเป็นวง

**Replica TH8 theme + สรุปบทความ:** [2026-12-13-agent-or-not-th8.html](../assets/2026-12-13-agent-or-not-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-or-not-th8.html)

**Infographic:** [2026-12-13-agent-or-not-infographic.html](../assets/2026-12-13-agent-or-not-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-13-agent-or-not-infographic.html)

## คำถาม
ทีมกำลังจะสร้าง agent ให้งานหนึ่ง จะรู้ได้อย่างไรว่างานนั้นต้องใช้ agent จริง ไม่ใช่แค่โค้ดธรรมดาหรือเรียกโมเดลครั้งเดียว และถ้าต้องใช้ จะสร้างอย่างไรให้ขึ้น production ได้

## เข้าใจใน 2 นาที
**ฉาก (ตัวอย่างสมมติ):** บริษัทค้าปลีกแห่งหนึ่งได้รับคำขอเคลมสินค้าเสียหายจากร้านค้าส่งเดือนละ 1,200 เรื่อง ทีมอยากให้ agent ทำทั้งหมด แต่เมื่อแตกงานทีละขั้น พบว่าครึ่งหนึ่งเป็นกฎล้วน ๆ: ดึงใบสั่งซื้อ เช็กว่ายื่นภายใน 7 วัน คำนวณยอดคืน ส่วนที่ต้องใช้วิจารณญาณจริงมีแค่ดูรูปว่าเสียหายจากขนส่งหรือจากร้าน และตัดสินกรณีที่นโยบายเขียนไว้ไม่ชัด ทีมจึงเขียนโค้ดสำหรับส่วนที่เป็นกฎ และใช้ agent เฉพาะส่วนที่ต้องตัดสิน ก่อนเริ่มสร้าง ทีมตกลงกับฝ่ายบัญชีว่า agent ต้องตัดสินตรงกับผู้ตรวจอย่างน้อย 85% ของชุดทดสอบ (ตัวอย่างสมมติ) เวอร์ชันแรกได้ราว 50% แล้วค่อย ๆ ไต่ขึ้นทีละรอบ

**แก่น:** ภาพสรุปบทความของ Anthropic เป็นหกภาพ ใจความคือ ตรวจให้แน่ใจก่อนว่างานนี้ต้องใช้ agent เพราะความผิดพลาดที่ทีม Anthropic เห็นบ่อยที่สุดคือสร้าง agent ให้งานที่พอเขียนกฎออกมาแล้วกลายเป็นกฎล้วน ถ้าผ่านแล้ว ให้ตกลงเกณฑ์ผ่านตั้งแต่ตอนออกแบบ และปรับปรุงเป็นวง: รันทั้งชุด → อ่าน trace → จัดกลุ่มความล้มเหลว → แก้ส่วนที่พังบ่อยที่สุดก่อน

### 3 เรื่องที่ต้องจำ
1. **ตัดตัวเลือกที่ง่ายกว่าออกก่อน** — โค้ดธรรมดา (ทุกขั้นตามกฎ) · เรียกโมเดลครั้งเดียว (จัดหมวดหรือสรุปในรอบเดียว) · ML แบบดั้งเดิม (ทำนายตัวเลขหรือหมวด) · solver (วางแผน จัดตาราง จัดสรร) ค่อยสร้าง agent ถ้างานผ่านเกือบทุกข้อ: หลายขั้นข้ามระบบ · ต้องใช้วิจารณญาณ · มีคู่มือหรือเขียนได้ในไม่กี่วัน · ผลลัพธ์ตรวจได้ · จุดเริ่มและจุดจบชัด ในฉาก: ครึ่งหนึ่งของงานเคลมเป็นโค้ดธรรมดา
2. **ตรวจสองชั้น แล้วดูสองแกน** — ชั้นแรก "เป็นงานแบบ agent ไหม" ชั้นสอง "พร้อมสร้างไหม" ผลมีสี่ทาง: สร้าง · เลื่อน (รอช่องว่างปิด) · ส่งไปเครื่องมืออื่น · เก็บไว้ใน backlog จากนั้นวางบนตารางความเหมาะทางเทคนิค × ความคุ้มทางธุรกิจ เริ่มจากงานที่สูงทั้งสองแกน ในฉาก: เคลมสินค้ามีปริมาณสูงและมีส่วนที่ต้องตัดสินจริง จึงอยู่มุมขวาบน
3. **ตกลงเกณฑ์ก่อน แล้วไต่เป็นวง** — ถ้าตั้งเกณฑ์หลังเห็นผล ผู้อนุมัติจะขยับเกณฑ์ไปเรื่อย ๆ ถ้าตกลงตอนออกแบบ วันขึ้นระบบจะเหลือแค่ "ผ่าน" หรือ "ไม่ผ่าน" วงปรับปรุงคือรันทุกเคสหลายรอบ → อ่าน trace หาขั้นที่ผิด → จัดกลุ่ม → แก้ prompt เครื่องมือ หรือ skill ที่เป็นต้นเหตุร่วม ในฉาก: 50% → ราว 90% ใน v5 โดย 10% สุดท้ายยากที่สุด

### เล่าต่อใน 1 นาที
"ก่อนสร้าง agent ให้ถามก่อนว่างานนี้ต้องใช้จริงไหม ความผิดพลาดที่พบบ่อยคือสร้าง agent ให้งานที่จริง ๆ เป็นกฎล้วน ตัวอย่างคืองานตรวจเคลมสินค้าเสียหายเดือนละ 1,200 เรื่อง พอแตกทีละขั้น ครึ่งหนึ่งเป็นกฎ เขียนโค้ดได้เลย agent ใช้เฉพาะส่วนดูรูปและตีความนโยบาย แล้วตกลงกับฝ่ายบัญชีตั้งแต่ต้นว่าต้องตรงกับผู้ตรวจ 85% จากนั้นไต่ทีละรอบ: รันทั้งชุด อ่าน trace จัดกลุ่มความผิด แก้ที่พังบ่อยที่สุดก่อน"

### ทำพรุ่งนี้
เอางานที่อยากทำเป็น agent มาแตกเป็นขั้น ติดป้ายแต่ละขั้นว่า "กฎ" หรือ "วิจารณญาณ" ถ้าขั้นวิจารณญาณมีน้อยกว่าหนึ่งในสี่ ลองเขียนเป็นโค้ดก่อน

## เจาะลึก

### หกภาพในต้นฉบับ
1. **13 ขั้นเป็นวง (The path)** — Prioritize (01) → Discover and design (02–05: discover use case · design agent architecture · design agent platform · design acceptance criteria) → Build (06–10: prototype · create evals · hillclimb evals · set up prod environment · run in production shadow mode) → Go live (11 finalize sign-off) → Sustain (12 rollout · 13 maintain) · use case ใหม่เริ่มที่ขั้น 1 บนแพลตฟอร์มเดิม
2. **สองด่านก่อนสร้าง** — Candidate use case → Is it agent-shaped? → Yes: ready? → Build / Delay · No: ready? → Redirect (เครื่องมืออื่น เช่น Claude Code, Cowork, Claude Design) / Backlog
3. **กฎหรือวิจารณญาณ** — Deterministic: ขั้นเดิม ลำดับเดิมทุกครั้ง (รับงาน → ดึงข้อมูล → ใช้กฎ → คำนวณ → ส่งผล) · High judgment: หลายเส้นทางถูกได้ agent เลือกเส้นทางตามสิ่งที่เจอ (อ่านเอกสาร · query ระบบ · เช็กนโยบาย → กระทบยอด · ส่งคนตรวจ · ปรับวิธี → คำตอบพร้อมเหตุผล)
4. **ความเหมาะทางเทคนิค × ความคุ้มทางธุรกิจ** — สูงทั้งคู่ = highest priority · เทคนิคต่ำ ธุรกิจสูง = พิสูจน์ทางเทคนิค (ระวัง over-engineering) · เทคนิคสูง ธุรกิจต่ำ = พิสูจน์ทางธุรกิจ (ระวังเรื่อง human-in-the-loop และความซ้ำได้) · ต่ำทั้งคู่ = deprioritize
5. **ตกลงเกณฑ์ก่อน** — Bar set after results (เป้าขยับ ทีมถูกส่งกลับไปไต่ใหม่ทุกครั้ง) vs Bar agreed at design time (ขั้น 2 เกณฑ์ตกลงกับคนเซ็น · ขั้น 3 เก็บหลักฐานเทียบเกณฑ์ · ขั้น 4 เหลือแค่ go/no-go)
6. **ปรับเป็นวง** — 1 รันทั้งชุด (หลายรอบต่อเคส) → 2 อ่าน trace → 3 จัดกลุ่มความล้มเหลว (แก้ที่พบบ่อยก่อน) → 4 แก้ primitives (system prompt, tools, skills) → รันทั้งชุดใหม่ · กราฟ v0 50% → v5 ~90% กับ acceptance bar และ "the last 10%"

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| The mistake they see most: an agent built for work that turns out to be pure rules | หลายองค์กรเริ่มจาก "อยากมี agent" แทนที่จะเริ่มจากงาน (ความเห็น) |
| Most real processes are both — write code where rules are enough, keep the agent for the judgment | งานจริงเป็นลูกผสม ให้ออกแบบรายขั้น ไม่ใช่ตัดสินทั้งกระบวนการทีเดียว |
| Clustering before patching keeps the agent tuned to the end-to-end workflow | ถ้าแก้ทีละเคส prompt จะบวมและแก้ที่หนึ่งพังอีกที่ (อนุมาน) |
| Each new use case starts again at Step 1, on the same platform | แพลตฟอร์มลงทุนครั้งเดียว use case ถัดไปเร็วขึ้น (อนุมาน) |

### มุมวิพากษ์
- **ภาพเป็นการสรุปของคนที่สาม** — ข้อความในโพสต์ เช่น "4 alternatives and 5 checks" เป็นการจัดของ Hanane Dupouy ต้องเทียบกับบทความต้นฉบับก่อนอ้างตรง
- **ตัวเลขในกราฟเป็นภาพประกอบ** — 50% และ ~90% แสดงรูปแบบการไต่ ไม่ใช่ผลวัดจากลูกค้าจริงที่ระบุ
- **Redirect ชี้ไปผลิตภัณฑ์ของ Anthropic** — ในองค์กรไทยอ่านเป็น "เครื่องมือที่มีอยู่แล้ว" เช่น RPA, workflow tool หรือ copilot (ความเห็น)
- **ข้อดี** — ด่าน "เป็นงานแบบ agent ไหม" และ "ตกลงเกณฑ์ก่อน" ตอบปัญหาที่หลายองค์กรเจอบ่อย คือ pilot ที่ไม่มีวันจบ

### นำไปใช้
- **เจ้าของกระบวนการ** · ตัดสินว่าขั้นไหนเป็นกฎ ขั้นไหนเป็นวิจารณญาณ · วัดสัดส่วนขั้นที่ต้องตัดสิน (ต้องวัดก่อน)
- **ผู้อนุมัติฝั่งธุรกิจ (เช่น ฝ่ายบัญชี)** · ตัดสินเกณฑ์ผ่านตั้งแต่ตอนออกแบบ · วัดความตรงกับผู้ตรวจบนชุดทดสอบ
- **ทีม AI engineering** · ตัดสินว่าจะแก้ prompt เครื่องมือ หรือ skill จากกลุ่มความล้มเหลวที่ใหญ่สุด · วัดคะแนนแต่ละเวอร์ชันบนชุดเต็ม

### คนฟังอาจถาม
1. ถ้างานเป็นกฎทั้งหมด ยังใช้ AI ได้ไหม → ใช้ช่วยเขียนโค้ดหรือเขียนกฎได้ แต่ตัวที่รันงานควรเป็นโค้ด เพราะถูกกว่าและตรวจง่ายกว่า (ความเห็น)
2. Shadow mode คืออะไร → ให้ agent ทำงานคู่กับคนบนงานจริงโดยยังไม่ใช้ผลของมัน แล้วเทียบผลกัน
3. เกณฑ์ผ่านควรเท่าไร → ขึ้นกับความเสี่ยงและความแม่นของคนทำวันนี้ ภาพบอกให้อิงความแม่นของ workflow ปัจจุบัน

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Agent-shaped | งานที่มีหลายขั้นข้ามระบบ ต้องใช้วิจารณญาณ มีคู่มือ ผลตรวจได้ และเริ่ม-จบชัด | งานที่ "ควร" ใช้ agent | ลงทุนกับ agent เฉพาะงานที่คุ้ม | ดูรูปเคลมและตีความนโยบาย | เรียกทุกงานว่า agent |
| Hillclimb (evals) | ปรับ agent ทีละรอบแล้ววัดบนชุดทดสอบเดิม ให้คะแนนไต่ขึ้น | ไต่เขาทีละก้าว | เห็นความคืบหน้าเป็นตัวเลข | v0 50% → v5 ~90% | แก้ทีละเคสจนเสียภาพรวม |
| Shadow mode | agent ทำงานคู่คนบนงานจริงโดยไม่ใช้ผล | ฝึกงานก่อนลงสนาม | พิสูจน์ก่อนให้ทำจริง | เทียบผลเคลม 2 สัปดาห์ | รันนานโดยไม่มีเกณฑ์จบ |
| Acceptance bar | เกณฑ์ผ่านที่ตกลงกับผู้อนุมัติ | เส้นชัย | วันขึ้นระบบเป็น go/no-go | ตรงกับผู้ตรวจ ≥ 85% | ตั้งหลังเห็นผล |
| Failure clustering | จัดกลุ่มความล้มเหลวจาก trace ก่อนแก้ | รวมอาการก่อนจ่ายยา | แก้จุดเดียวได้ผลหลายเคส | 40% ของเคสผิดเพราะอ่านวันที่ในรูปผิด | แก้ทีละเคสตามที่เจอ |

[[glossary#Evals]] · [[glossary#Acceptance criteria (AC)]] · [[glossary#Trace (LLM tracing)]]

## ทบทวนความจำ
1. ทางเลือกที่ง่ายกว่า agent สี่อย่างคืออะไร → โค้ดธรรมดา · เรียกโมเดลครั้งเดียว · ML แบบดั้งเดิม · optimization solver
2. ห้าข้อที่บอกว่างานควรเป็น agent คืออะไร → หลายขั้นข้ามระบบ · ใช้วิจารณญาณ · มีคู่มือหรือเขียนได้ในไม่กี่วัน · ผลลัพธ์ตรวจได้ · จุดเริ่มและจบชัด
3. สองด่านก่อนสร้างคืออะไร และผลมีกี่ทาง → เป็นงานแบบ agent ไหม · พร้อมสร้างไหม → Build · Delay · Redirect · Backlog
4. ทำไมต้องตกลงเกณฑ์ตอนออกแบบ → ถ้าตั้งหลังเห็นผล เป้าจะขยับเรื่อย ๆ ตกลงก่อนทำให้วันขึ้นระบบเป็นแค่ go/no-go
5. วงปรับปรุงสี่ขั้นคืออะไร → รันทั้งชุด → อ่าน trace → จัดกลุ่มความล้มเหลว → แก้ prompt/เครื่องมือ/skill แล้วรันใหม่

## เชื่อมโยง
- [[2026-12-08-nine-ways-grade-ai-agent]] — วิธีให้คะแนน agent
- [[2026-12-08-agent-devops-eight-stages]] — eval, canary และ release ของ agent
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — ต้นทุนซ่อนที่ทำให้ "ใช้โค้ดก่อน" สมเหตุสมผล
- [[2026-12-13-governed-autonomy-agent-orchestration-manager]] — ผ่านเทสต์ไม่ได้แปลว่าไม่มีข้อบกพร่อง
- [[2026-12-13-ai-sdlc-15-concepts]] — ตกลงเกณฑ์ก่อน แล้วไต่คะแนนเป็นวง
- [[2026-12-13-right-ai-for-the-right-problem]] — ตัดทางที่ง่ายกว่าก่อนสร้าง agent
- [[2026-12-13-anatomy-of-an-ai-agent-ten-parts]] — งานนี้ควรเป็น agent ไหม
- [[2026-12-13-eval-engineering-101]] — eval ในการตัดสินว่าควรทำ agent ไหม
- [[2026-12-13-openai-azure-agentic-architecture]] — งานนี้ควรเป็น agent ไหม
- [[2026-12-13-nine-agentic-concepts-leaders]] — งานนี้ควรเป็น agent ไหม
- [[2026-12-15-agentic-orchestration-when-not-to]] — ด่านแรก "งานนี้ควรเป็น agent ไหม"

## ภาคผนวก
### โครงสร้างภาพ
พื้นครีม หัวดำตัวหนา "Should this task be an AI agent?" (คำว่า AI agent สีเขียวเข้ม) · รอง "How Anthropic's engineers take an agent from idea to production, in 6 figures" · หกการ์ดขาวขอบมน มีเลขในวงกลมเขียว ป้ายมุมขวา (THE PATH · BEFORE YOU BUILD · WHILE YOU BUILD) · สีส้มอิฐเป็นจุดเน้น · ท้ายอ้างที่มาของภาพ · แถบเขียวมิ้นต์โฆษณาคอร์สของผู้ทำภาพพร้อมรูปถ่าย (ไม่ทำซ้ำรูป)

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| บทความ Anthropic "How Anthropic's engineers turn ideas into AI agents" (7 ธ.ค. 2026) | ✅ ยืนยันว่ามีอยู่จริง | [claude.com blog](https://claude.com/blog/how-anthropics-engineers-turn-ideas-into-ai-agents) |
| 13 ขั้นในห้าช่วง (prioritize · discover and design · build and evaluate · go live · sustain) | ✅ ยืนยัน (สรุปจากแหล่งรอง) | [ai-tldr.dev](https://ai-tldr.dev/releases/anthropic-fde-idea-to-production-agent-playbook/index.md) · [StartupHub](https://www.startuphub.ai/ai-news/artificial-intelligence/2026/anthropic-s-13-step-agent-playbook-for-enterprises.md) |
| เริ่มด้วยการถามว่าโค้ดธรรมดา ML หรือผลิตภัณฑ์ที่มีอยู่ทำได้ไหม | ✅ ยืนยัน (แหล่งรอง) | [ai-tldr.dev](https://ai-tldr.dev/releases/anthropic-fde-idea-to-production-agent-playbook/index.md) |
| ความล่าช้าส่วนใหญ่มาจาก provisioning, ขอสิทธิ์ และ security review | ✅ ยืนยัน (แหล่งรอง) | [TechBytes](https://techbytes.app/posts/how-anthropics-engineers-turn-ideas-into-ai-agents/) |
| "4 alternatives and 5 checks" และกราฟ 50% → ~90% | ⚠️ การจัดและภาพประกอบของผู้ทำภาพ ยังไม่ได้เทียบกับตัวบทความ | — |

## ถ้อยคำจากต้นฉบับ
- หัว: "Should this task be an AI agent?" · "How Anthropic's engineers take an agent from idea to production, in 6 figures"
- 1 "13 steps, in a loop" (THE PATH): Idea · Prioritize 01 · Discover and design 02–05 · Build 06–10 · Go live 11 · Sustain 12 Rollout, 13 Maintain (ONGOING) · "The build loop — Each new use case starts again at Step 1 on the same platform"
- 2 "Two checks before building" (BEFORE YOU BUILD): Candidate use case (surfaced by customer or pulled from the use case backlog) → Checkpoint "Is it agent-shaped?" → Yes/No → Checkpoint "Is it ready to build?" → Build (continues to Discover & Design) · Delay (stays on the roadmap while gaps close) · Redirect (other tooling e.g., Claude Code, Cowork, Claude Design) · Backlog (revisit as models and readiness change)
- 3 "Rules or judgment?": Deterministic (1 Task arrives · 2 Pull the data · 3 Apply the rules · 4 Compute the result · 5 Deliver output — "Same steps in the same order, every time.") · High judgment (Task arrives → Read the documents · Query the systems · Check policy or precedent → Reconcile the figures · Flag for human review · Revise the approach → Answer, with rationale — "The agent chooses its route based on what it finds.")
- 4 "Technical fit × business fit": Highest priority builds · Agent candidate: prove the tech case (watch out: over-engineering) · Agent candidate: prove the business case (watch out: human-in-the-loop controls, repeatability) · Deprioritize
- 5 "Agree the bar first" (WHILE YOU BUILD): Bar set after the results — "The target keeps shifting" · Bar agreed at design time — Step 2 criteria agreed with the people who sign off · Step 3 evidence gathered against that bar · Step 4 should just be a go/no-go decision
- 6 "Improve in loops": 1 Run the full set · 2 Read the traces · 3 Cluster the failures · 4 Patch the primitives (system prompt, tools or skills) · "Rerun the full set" · Versioned releases v0 50% … v5 ~90% · Acceptance bar · The last 10% · Prototype → Hillclimb
- ท้าย: Figures: Anthropic, "How Anthropic's engineers turn ideas into AI agents" (claude.com/resources/articles, Dec 7, 2026) · Hanane Dupouy · ai-agent-in-finance.com/training
- คำพูดเด่นจากโพสต์: "an agent built for work that turns out to be pure rules once someone writes the rules down"
