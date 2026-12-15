---
title: Levi Strauss — 17 agents ใน SDLC เดียว ออกแบบ process ใหม่ก่อนใส่มอเตอร์ใหม่
source: "17 agents, one SDLC: How Levi Strauss reimagined development on GitHub" — Jenny Patchen (Sr. Director, Shared Platforms & Services, Levi Strauss & Co.) — GitHub Universe 2026 — https://www.youtube.com/watch?v=-GpxKKgoWWg
source_date: 2026-11-08
captured: 2026-11-16
type: video
tags: [#AI-agent, #agentic-SDLC, #developer-productivity, #change-management, #value-stream-mapping, #MCP, #GitHub-Copilot]
related: [[2026-11-16-value-stream-mapping-thai-organizations]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-16-newsroom-multi-agent-architecture]], [[2026-11-11-multi-agent-orchestration-vs-swarm]], [[2026-11-11-ai-enterprise-pilot-to-value-gap]], [[2026-11-12-ai-governance-raci-who-owns-ai]], [[2026-11-13-ea-enterprise-operating-system]], [[2026-11-16-claude-code-data-engineer]], [[2026-11-17-traditional-vs-agentic-development]], [[2026-12-04-sdlc-to-adlc-artifact-chain]], [[2026-12-08-ai-dlc-why-it-matters]]
---

# Levi Strauss — 17 agents ใน SDLC เดียว ออกแบบ process ใหม่ก่อนใส่มอเตอร์ใหม่

**Infographic:** [levi-strauss-agentic-sdlc-infographic.html](../assets/levi-strauss-agentic-sdlc-infographic.html) (เปิดในเบราว์เซอร์) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**ภาพประกอบโพสต์ LinkedIn (1080×1350):** [post-levi-agentic-sdlc.png](../assets/post-levi-agentic-sdlc.png) · [HTML](../assets/post-levi-agentic-sdlc.html)

<!-- ═══ ชั้น 1: สรุปหน้าเดียว (~40 บรรทัด) ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** Levi Strauss ไม่ได้เอา AI agent ไปเร่งขั้นตอนเดิม แต่ใช้ workshop 3 วันวาด current state ของ SDLC เห็นว่างานส่วนใหญ่คือ "การรอ" แล้วออกแบบใหม่ให้ agents ทำงานลงมือ ส่วนคนเป็นคนตัดสินใจ ได้แอปใหม่ใน 2.5 เดือนแทน 9 เดือน

**ภาพเปรียบ:** เหมือนโรงงานยุคแรกที่มีไฟฟ้า เอามอเตอร์ไฟฟ้าไปแทนเครื่องจักรไอน้ำตัวเดียวกลางโรงงาน แต่ผังโรงงานยังเหมือนเดิม ผลผลิตจึงไม่เพิ่มอยู่หลายสิบปี จนกระทั่งออกแบบผังโรงงานใหม่รอบไฟฟ้า (Paul David) — agent ก็คือมอเตอร์ใหม่ ถ้า process ยังเป็นแบบเดิมก็ได้ผลแบบเดิม

**จำ 3 ข้อ**
1. **ออกแบบ process ก่อน สร้าง agent ทีหลัง** — workshop 3 วัน: current state (12 handoffs, 6 บทบาท) → future state → enablers · คำถามเปลี่ยนจาก "ทำให้คนเร็วขึ้น" เป็น "หยุดการรอ"
2. **Agent ลงมือ คนตัดสินใจ** — แบ่งทุกขั้นเป็น outcome → AI does → Human does → Human decides · คนเข้ามาแค่ 2 จุด: อนุมัติ spec และอนุมัติ merge PR
3. **มาตรฐานฝังในระบบ ไม่ใช่ติดทีหลัง** — quality gates รันทุกครั้งตามลำดับ (test → accessibility → performance → code review → security ท้ายสุด) · agent เป็น markdown file ผ่าน PR · บันทึกทุกการกระทำ

**คำช่วยจำ:** "วาดก่อน · แบ่งคนกับ agent · ฝังมาตรฐาน" หรือประโยคปิดของผู้พูด: "อย่าใส่มอเตอร์ใหม่ในโรงงานเก่า"

**ภาพรวมเป็นขั้นตอน:** Ticket → Requirements agent (spec แบบ EARS, ถามเมื่อไม่ชัด) → **คนอนุมัติ spec** → Copilot cloud agent สร้างโค้ดและเปิด PR → specialists (เลือกใช้) → quality gates (test → a11y → performance → code review → security) → observability agent → deployment agent (แนะนำ) → **คนรีวิวและ merge** → production + New Relic

**Think on Your Feet (60–90 วินาที)** — โครง: Problem → Cause → Solution
> หลายองค์กรเอา AI coding มาใช้แล้วแต่ส่งของได้เร็วขึ้นไม่มาก มีสามเรื่อง… **ปัญหา:** งานเขียน user story ใช้ 2–4 สัปดาห์ และ QA ใช้อีก 3 สัปดาห์ท้ายสุด ซึ่งเป็นการรอ ไม่ใช่การเขียนโค้ด **สาเหตุ:** เราใส่ AI เข้าไปในขั้นตอนเดิม เหมือนเปลี่ยนมอเตอร์แต่ไม่เปลี่ยนผังโรงงาน **ทางแก้:** Levi Strauss นั่งรวมกันสามวันวาด process เดิมให้เห็น แล้วแบ่งทุกขั้นว่า agent ทำอะไร คนทำอะไร และคนตัดสินอะไร ได้ agents 17 ตัวที่คนอนุมัติแค่สองจุด ผลคือแอปใหม่ใช้เวลา 2.5 เดือนจากเดิม 9 เดือน — ใน process ของคุณ เวลาส่วนใหญ่หายไปกับการทำ หรือการรอ?

**ทำพรุ่งนี้ได้เลย:** เลือก process ส่งมอบซอฟต์แวร์หนึ่งเส้น แล้วเขียนตาราง 4 คอลัมน์ต่อทุกขั้น: outcome ที่ต้องการ · AI ทำอะไรได้ · คนต้องทำอะไร · ใครตัดสินใจ

**⚠️ ข้อควรระวัง:** ตัวเลข (เร็วขึ้น 72%, throughput +51%, pass rate 54%) เป็นของทีมเดียว แอปเดียว ช่วงสั้น ๆ และผู้พูดไม่ได้บอกฐานเปรียบเทียบของ throughput และ pass rate · แอปใหม่เป็น MVP เทียบกับแอปเดิมที่สร้างเมื่อหลายปีก่อน ขอบเขตอาจไม่เท่ากัน · เป็นการพูดบนเวทีของ GitHub เรื่องเครื่องมือของ GitHub

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## คำถามที่เรื่องนี้ตอบ และทำไมสำคัญตอนนี้
- องค์กรใหญ่ใช้ AI agents หลายตัวใน SDLC อย่างไรให้เร็วขึ้นจริงโดยคนยังควบคุมอยู่
- ต้องเปลี่ยนอะไรนอกจากเครื่องมือ

**ทำไมตอนนี้:** เครื่องมือ coding agent พร้อมใช้แล้ว (custom agents, MCP) แต่หลายองค์กรได้ผลน้อยเพราะใส่ AI ในขั้นตอนเดิม กรณีนี้เป็นตัวอย่างที่ใช้ value stream mapping ([[2026-11-16-value-stream-mapping-thai-organizations]]) และหลัก "agent ลงมือ คนอนุมัติ" ([[2026-11-16-ai-agent-reference-architecture]]) กับงานพัฒนาซอฟต์แวร์จริง

## ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า | เราตีความว่า |
|---|---|
| ไฟฟ้าเข้าโรงงานแล้วผลผลิตไม่เพิ่มอยู่หลายสิบปี จนกว่าจะออกแบบโรงงานใหม่ (เรียบเรียง) | ROI ของ AI มาจากการออกแบบงานใหม่ ไม่ใช่จากตัวเครื่องมือ — ตรงกับ [[glossary#Productivity J-curve]] |
| process เดิมส่วนใหญ่คือการรอ จึงถามว่า "หยุดการรออย่างไร" (เรียบเรียง) | คือหลักของ VSM: activity ratio ต่ำ คันโยกคือลดเวลารอ ไม่ใช่เร่งคน |
| แยก "human decides" ออกจาก "human does" เพื่อให้ความรับผิดชอบอยู่กับคนเสมอ (เรียบเรียง) | เป็นการเขียน RACI ให้ AI: AI = responsible บางส่วน, คน = accountable |
| context ต้องอยู่ที่ agent เห็นได้: repo และ ticket คงทน แต่ chat ไม่คงทน (เรียบเรียง) | เอกสารที่ทำงานได้ต้องอยู่ใน system of record ไม่ใช่ในแชต — เป็นวินัยด้าน knowledge management |
| คนที่เก่งที่สุดในทีมมักปรับตัวกับ AI ยากที่สุด (อ้าง Korn Ferry) | การบริหารการเปลี่ยนแปลงต้องให้เกียรติความเชี่ยวชาญเดิม และเปลี่ยนบทบาทเป็นผู้ตัดสินและผู้ตรวจ |
| เครื่องมือเป็นส่วนง่าย การบริหารการเปลี่ยนแปลงคืองานหนัก (เรียบเรียง) | งบและเวลาควรไปที่ workshop, coach, training บนโค้ดจริง มากกว่าซื้อ license |

## หลักการสำคัญ
1. **เริ่มจากนิยามความสำเร็จ แล้วทำย้อนกลับ** — เร็วขึ้นถึงมูลค่า คุณภาพสูงขึ้น มาตรฐานฝังในระบบ
2. **Agent ลงมือ คนตัดสินใจ** — ความรับผิดชอบอยู่กับคนที่อนุมัติ spec และ merge
3. **ทุก agent ต้องตอบ 5 ข้อก่อนสร้าง** — trigger, input, action, output, handoff
4. **ให้ agent ถามเมื่อไม่ชัด** — ลด rework ภายหลัง เพราะ agent มักวิ่งไปด้วยความมั่นใจผิดทาง
5. **มาตรฐานเดียวกันสำหรับคนและ agent** — ทุกอย่างผ่าน gate เดียวกัน ไม่มีทางลัด
6. **ตรวจสอบได้เสมอ** — ทุกการกระทำของ agent และทุกครั้งที่คนกลับคำตัดสินถูกบันทึก

## เฟรมเวิร์ก

**แบ่งงานคนกับ agent (ผู้พูดเรียกว่า "revised McKinsey model")**
| ขั้น (เดิม) | Outcome | AI does | Human does | Human decides |
|---|---|---|---|---|
| เขียน requirements | requirements ชัด ทุกฝ่ายเห็นตรงกัน | เขียน requirements ที่ทดสอบได้ จับ dependency | ให้ไอเดีย ตรวจสิ่งที่ agent เขียน | จัดลำดับ อนุมัติ |
| ทั่วไป | — | synthesize, draft, implement, monitor | เติม context, ใช้วิจารณญาณ, จัดการ stakeholder | approve, reject, escalate |

**5 คำถามก่อนสร้าง agent (ตัวอย่าง requirements agent)**
| คำถาม | คำตอบ |
|---|---|
| Trigger | มี feature request เข้ามา |
| Input | ticket + spec template |
| Action | เขียน requirements ที่ทดสอบได้ ถามเมื่อไม่ชัด |
| Output | requirements ที่ทีมสร้างตามได้ |
| Handoff | คน merge PR อนุมัติ spec |

**Workshop สามวัน (จากสไลด์):** DAY 01 current state (12 ขั้น 4 ช่วง: plan → build → verify → release) → DAY 02 four-part grid → DAY 03 one cell, one card (แปลงแต่ละช่องของ AI does เป็นการ์ด agent) · Outcome = "สิ่งที่ต้องเป็นจริงก่อนไปขั้นถัดไป"

**สถาปัตยกรรม:** เครื่องมือที่นักพัฒนาใช้อยู่แล้ว (GitHub, Copilot CLI, VS Code) → orchestration agent → 17 specialist agents (requirements, observability, testing, security, accessibility, …) → MCP ไปยัง Jira, Confluence, New Relic, Playwright, GitHub, Context7, Figma → ทำงานบน Copilot cloud agent → skills สำหรับมาตรฐานที่ใช้ซ้ำ · "เมื่อระบบเปลี่ยน เราเปลี่ยน connection ไม่เปลี่ยน agent"

**Quality gates (รันทุกครั้ง ตามลำดับ):** tests → accessibility (WCAG 2.2 AA ใน browser จริงด้วย Playwright) → performance (Core Web Vitals วัดจริง ไม่ประมาณ) → code review → **security ท้ายสุด** (OWASP, CVE, secret scan) เพื่อเห็นทุกการเปลี่ยนแปลงของ agent อื่น

**กฎที่ทีมใช้ (สั้นพอจำ คมพอยุติข้อถกเถียง):** humans judge, agents execute · context อยู่ที่ agent เห็นได้ · มาตรฐานเดียวกันสำหรับคนและ agent · ตรวจสอบได้เสมอ

## วิเคราะห์ 5 มุม
### Business
- เวลาออกตลาด 9 → 2.5 เดือน (ลด 72%) สำหรับแอปที่ช่วยพนักงานหน้าร้านขาย (Endless Aisle)
- เป้าคือคนหน้าร้านและลูกค้าได้เครื่องมือดีขึ้น "ในไม่กี่เดือน ไม่ใช่หลายปี"
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** งานดิจิทัลของธุรกิจ (เช่น ค้าปลีก) ออกตลาดเร็วขึ้นโดยไม่ลดคุณภาพ

### Process
- current state: 4 ช่วง (plan, build, verify, release) 12 handoffs 6 บทบาท · เวลาหายไปที่เขียน user story (2–4 สัปดาห์) และ QA ท้ายสุด (~3 สัปดาห์)
- spec-driven development ดึงการคุยเรื่องความต้องการมาไว้ต้นทาง · QA กลายเป็น gate อัตโนมัติในทุก PR
- stand-up เปลี่ยนจากรายงานสถานะเป็นคุยเรื่องการตัดสินใจและข้อยกเว้น
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** handoff และการรอลดลง QA ไม่กองอยู่ท้ายสุด

### People
- คนเก่งที่สุดมักปรับตัวยากที่สุด ต้อง unlearn
- ใช้ pre-read, principal engineer ด้าน AI ฝังในทีมแบบ player-coach, training บนโค้ดของทีมเอง, office hours, hackathon
- ทักษะที่สำคัญขึ้น: เขียน spec, ตรวจงาน agent อย่างวิพากษ์, วิจารณญาณและรสนิยม
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** วิศวกรเป็นผู้ตัดสินและผู้ตรวจ มากกว่าผู้พิมพ์โค้ดทุกบรรทัด

### Technology
- agent = markdown file ระดับองค์กร ผ่าน PR มีเวอร์ชัน ใช้ได้ทุก repo · MCP แยก agent ออกจากระบบปลายทาง
- repo templates 10 ชุด (9 ภาษา) มี CI/CD, runbook, agents.md · gate ใน CI: dependency review, test coverage, New Relic preflight · agentic autofix เสนอแก้ CI ให้คนอนุมัติ
- internal marketplace: 24 agents, 19 skills, 15 MCP servers ให้คะแนนโดยผู้ใช้
- **ถ้าทำได้ จะเห็นอะไรเปลี่ยน:** มาตรฐาน security/a11y/observability เกิดอัตโนมัติ ไม่ขึ้นกับว่าใครจำได้

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Agentic SDLC | วงจรพัฒนาซอฟต์แวร์ที่ agent หลายตัวทำงานลงมือในแต่ละขั้น โดยคนอนุมัติที่จุดสำคัญ | ครัวที่ผู้ช่วยเตรียม หั่น ปรุงตามสูตร แต่เชฟชิมและตัดสินก่อนเสิร์ฟ | ส่งมอบเร็วขึ้นโดยความรับผิดชอบยังอยู่กับคน | 17 agents คนอนุมัติ 2 จุด | ใส่ agent ใน process เดิมโดยไม่ออกแบบใหม่ |
| Spec-driven development | เขียน spec ที่ชัดและทดสอบได้ก่อน แล้วให้ agent สร้างโค้ดและเทสต์ตาม spec | สั่งตัดชุดด้วยแบบและขนาดที่ชัด แทนการบอกว่า "เอาแบบสวย ๆ" | ลดความกำกวมและ rework | requirements agent ร่าง spec แล้วคนอนุมัติ | spec ยาวแต่ทดสอบไม่ได้ |
| EARS (Easy Approach to Requirements Syntax) | รูปแบบเขียน requirement ด้วยแม่แบบ "WHILE … WHEN … the system SHALL …" (Mavin, Rolls-Royce, 2009) | กรอกแบบฟอร์มสั่งงานที่มีช่องเงื่อนไขและผลที่ต้องได้ | requirement อ่านง่ายและแปลงเป็นเทสต์ได้ตรง | "WHEN ลูกค้าสแกนบาร์โค้ด the app SHALL แสดงไซซ์ที่มีในคลัง" | ใช้แม่แบบแต่เนื้อหายังกำกวม |
| Custom agent (agent profile) | ไฟล์ markdown ที่บอกบทบาท คำสั่ง เครื่องมือ และ MCP servers ของ agent เก็บใน repo ระดับองค์กร | คู่มือหน้าที่ของพนักงานที่ทุกคนอ่านและเสนอแก้ได้ | agent ถูกควบคุมเหมือนโค้ด: PR, version, audit | requirements agent ที่ต่อ Jira และ Confluence | แก้ agent นอก PR ไม่มีใครตรวจ |
| Quality gate | จุดตรวจอัตโนมัติที่ทุก PR ต้องผ่านก่อนไปต่อ | ด่านตรวจคุณภาพในสายการผลิต | มาตรฐานถูกบังคับทุกครั้ง ไม่ขึ้นกับความจำของคน | test → a11y → performance → review → security | gate เยอะจนคนหาทางเลี่ยง |

**คำที่มีอยู่แล้ว:**
- [[glossary#Productivity J-curve]] — เรื่องไฟฟ้าในโรงงาน (Paul David) คือที่มาของแนวคิดนี้
- [[glossary#Human-in-the-loop / Approval gate]] — ที่นี่คนอนุมัติแค่ 2 จุด: spec และ merge
- [[glossary#Golden path]] · [[glossary#Platform engineering / IDP]] — repo templates และ internal marketplace คือ golden path ของงานที่ใช้ agent
- [[glossary#MCP (Model Context Protocol)]] — เปลี่ยนระบบปลายทางได้โดยไม่ต้องเปลี่ยน agent
- [[glossary#Value stream mapping (VSM)]] — workshop 3 วัน current → future → enablers คือ VSM กับ SDLC
- [[glossary#Shift left / Policy as code]] — มาตรฐาน security/a11y ถูกเลื่อนมาไว้ในทุก PR

## ต้องใช้ AI ร่วมด้วยไหม
- **คำตอบสั้น:** เรื่องนี้คือการใช้ AI เอง คำถามที่ควรถามคือส่วนไหนต้องเป็นคน (ความเห็น)
| ขั้น | ให้ agent ทำ | ต้องเป็นคน |
|---|---|---|
| requirements | ร่าง spec, จับ dependency, ถามเมื่อกำกวม | จัดลำดับ อนุมัติ spec |
| build + gates | เขียนโค้ด เทสต์ แก้ตามผล gate | — |
| review + merge | สรุปการเปลี่ยนแปลงจากทุก agent | ตรวจและ merge |
| deploy | แนะนำวิธี deploy | ตัดสินใจ deploy |
- **สัญญาณว่าใช้ผิดทาง:** วัดแค่จำนวน PR ที่เพิ่มขึ้น ("productivity ไม่ได้เท่ากับ outcome" — ผู้พูดเตือนเอง) · ไม่มีใครอ่านสรุปก่อน merge · agent แก้กันเองจน merge conflict

## มุมวิพากษ์
- **ฐานตัวเลขไม่ชัด** — throughput +51% และ pass rate 54% ไม่ได้บอกว่าวัดอะไร เทียบกับอะไร ช่วงไหน · AI-assisted PR 26% → 69% เป็นตัวชี้วัดการใช้งาน ไม่ใช่ผลลัพธ์
- **เทียบ MVP ใหม่กับแอปเดิม** — 9 → 2.5 เดือน อาจมีผลจากขอบเขต ทีม และประสบการณ์จากแอปเดิม ไม่ได้มาจาก agents อย่างเดียว
- **ทีมเดียว ช่วงสั้น** — ยังไม่เห็นผลด้านการดูแลระบบระยะยาวหรือภาระของคนที่ต้องรีวิว
- **บทเรียนเรื่อง agent ทำงานคู่ขนาน** — ลองให้ agents แก้โค้ดคู่ขนานแล้วเกิด merge conflict จึงเปลี่ยนวิธี ล่าสุดให้ agents แค่คอมเมนต์ แล้ว helper agent ตัวเดียวแก้ตามคอมเมนต์ (ใน transcript มีคำว่า "reverted to … parallel" ซึ่งน่าจะหมายถึงแบบเรียงลำดับ — อนุมาน)
- **workshop ใหญ่** — 3 วันในห้องพร้อมการเตรียมพอ ๆ กัน ผู้พูดบอกว่าย่อเหลือ 3 ชั่วโมงได้สำหรับทีมถัดไป
- **Conflict of interest** — เวที GitHub Universe และเครื่องมือของ GitHub · ชื่อ "revised McKinsey model" ไม่ได้อ้างที่มาที่ตรวจได้

## นำไปใช้
### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| ทำ workshop current/future state กับ SDLC ของทีมนำร่องก่อนซื้อหรือสร้าง agent | Head of Engineering / Developer velocity | เสียเวลา 3 วัน · ถ้าไม่ทำ: agent เร่งขั้นตอนที่ไม่ควรมี | lead time จาก ticket ถึง production (ต้องวัด baseline ก่อน) |
| เขียนตาราง outcome / AI does / human does / human decides ต่อทุกขั้น | Product lead + Tech lead | แบ่งไม่ชัด ความรับผิดชอบหาย · ถ้าไม่ทำ: ไม่รู้ว่าใครรับผิดเมื่อ agent พลาด | จำนวนจุดที่คนต้องอนุมัติ |
| เก็บ agent เป็น markdown ใน repo ระดับองค์กร ผ่าน PR | Platform team | agent ซ้ำซ้อน · ถ้าไม่ทำ: agent กระจัดกระจาย แก้โดยไม่มีใครตรวจ | จำนวน agent ที่ใช้ซ้ำข้ามทีม |
| ตั้ง quality gates อัตโนมัติ (security ท้ายสุด) | Security + QA lead | PR ช้าลง · ถ้าไม่ทำ: มาตรฐานขึ้นกับความจำของคน | pass rate ครั้งแรก, ข้อบกพร่องหลัง release |

**ตัวอย่างในบริบทของเรา (ตัวอย่างประกอบ):** ธนาคารหรือค้าปลีกไทยที่มีทีมแอปมือถือ — ใช้ workshop ครึ่งวันถึงหนึ่งวันวาด current state ตั้งแต่ ticket ถึง production · ตั้ง requirements agent ที่อ่าน Jira แล้วร่าง spec แบบ EARS และถามเมื่อไม่ชัด · คนอนุมัติ spec และ merge เท่านั้น · gate ของ security และ PDPA (ตรวจข้อมูลส่วนบุคคลใน log) รันทุก PR · บันทึกทุกการกระทำของ agent ไว้ให้ audit และ ธปท. ตรวจได้

**คำถามสำหรับที่ประชุม**
1. ตั้งแต่ ticket ถึง production ของเรามีกี่ handoff และเวลาหายไปที่ขั้นไหน
2. ถ้า agent ทำผิด ใครเป็นคนรับผิดชอบในแต่ละขั้น
3. มาตรฐานอะไรที่เรามีแต่ขึ้นกับว่าวิศวกรจำได้หรือไม่

## เล่าต่อ
**ปรับตามคนฟัง**
- คนที่รัก: AI เป็นผู้ช่วยที่ทำงานซ้ำ ๆ ให้ แต่คนยังเป็นคนตัดสินใจทุกเรื่องสำคัญ
- ทีม: ก่อนสร้าง agent มาวาด process ด้วยกันก่อน แล้วแบ่งว่าอะไร agent ทำ อะไรเราทำ อะไรเราตัดสิน
- ผู้บริหาร: เงินที่ได้คืนจาก AI มาจากการออกแบบงานใหม่ Levi Strauss ลดเวลาส่งมอบแอปจาก 9 เหลือ 2.5 เดือน โดยคนยังอนุมัติทุก release

**คำถามที่คนฟังอาจถาม + แนวตอบ**
- ถาม (เข้าใจ): 17 agents ทำงานพร้อมกันทุกครั้งไหม → ตอบ: ไม่ specialist เป็นตัวเลือก แต่ quality gates ห้าตัวรันทุกครั้งตามลำดับ และ security รันท้ายสุด
- ถาม (ท้าทาย): ตัวเลข 72% มาจาก agent จริงหรือ → ตอบ: เป็นการเทียบ MVP ใหม่กับแอปเดิมของทีมเดียว ขอบเขตอาจต่างกัน ควรวัดเองด้วย lead time ของทีมเรา
- ถาม (ท้าทาย): คนอนุมัติแค่สองจุดเสี่ยงไหม → ตอบ: ทุก PR ผ่าน gate เดียวกับที่คนเขียนโค้ดต้องผ่าน มี log ทุกการกระทำ และคนอ่านสรุปจากทุก agent ก่อน merge
- ถาม (เริ่มยังไง): ไม่มี GitHub Copilot ทำได้ไหม → ตอบ: แนวคิดใช้ได้กับเครื่องมืออื่น ส่วนที่ไม่ขึ้นกับเครื่องมือคือ workshop, ตาราง AI does/human decides และ gate

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ review.md ด้วย)
1. ถาม: เรื่องไฟฟ้าในโรงงานของ Paul David สอนอะไรเรื่อง AI → ตอบ: ผลผลิตเพิ่มเมื่อออกแบบ process ใหม่ ไม่ใช่เมื่อเปลี่ยนเครื่องมือ — "อย่าใส่มอเตอร์ใหม่ในโรงงานเก่า"
2. ถาม: สี่คอลัมน์ที่ใช้แบ่งงานคนกับ agent → ตอบ: outcome · AI does · human does · human decides
3. ถาม: 5 คำถามก่อนสร้าง agent → ตอบ: trigger, input, action, output, handoff
4. ถาม: ลำดับ quality gates และทำไม security อยู่ท้ายสุด → ตอบ: test → accessibility → performance → code review → security เพื่อเห็นทุกการเปลี่ยนแปลงของ agent อื่น
5. ถาม: กฎ 4 ข้อของทีม → ตอบ: humans judge / agents execute · context อยู่ที่ agent เห็นได้ · มาตรฐานเดียวกันกับคน · ตรวจสอบได้เสมอ

## เชื่อมโยง
- [[2026-11-16-value-stream-mapping-thai-organizations]] — workshop 3 วัน current → future → plan และคำถาม "หยุดการรอ" คือ VSM กับ SDLC
- [[2026-11-16-ai-agent-reference-architecture]] — "agent ลงมือ คนตัดสินใจ" และ quality gates คือชั้น Policy/Execution/Observability ในงานจริง
- [[2026-11-16-newsroom-multi-agent-architecture]] — helper agent ที่อ่านคอมเมนต์แล้วแก้ คล้าย critic → editor
- [[2026-11-11-multi-agent-orchestration-vs-swarm]] — orchestration agent ส่งงานให้ specialists และบทเรียน merge conflict เมื่อทำคู่ขนาน
- [[2026-11-11-ai-enterprise-pilot-to-value-gap]] — ตัวอย่างที่ข้าม pilot ได้เพราะเปลี่ยน process และบริหารการเปลี่ยนแปลง
- [[2026-11-12-ai-governance-raci-who-owns-ai]] — แยก human decides จาก human does = accountable อยู่กับคน
- [[2026-11-13-ea-enterprise-operating-system]] — internal marketplace ของ agents/skills/MCP คือของกลางขององค์กร
- [[2026-11-16-claude-code-data-engineer]] — แนวคิดเดียวกันฝั่ง data engineering: skill, knowledge log, คนตัดสิน
- [[2026-11-17-traditional-vs-agentic-development]] — กรณีจริงของ agentic SDLC: วาดกระบวนการใหม่ก่อนใส่ agent และคนอนุมัติที่ spec กับ merge
- [[2026-11-23-ai-quality-engineering-lifecycle]] — ตัวอย่างวงจร QA ที่ใช้ AI ช่วยใน SDLC
- [[2026-12-04-sdlc-to-adlc-artifact-chain]] — กรณีจริงที่คนอนุมัติแค่ spec กับ merge ตรงกับขั้น Design และ Deploy ของภาพนี้
- [[2026-12-08-ai-dlc-why-it-matters]] — กรณีวาด SDLC ใหม่ก่อนใส่ agent

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### สรุปตามช่วงเวลา (เรียบเรียงจาก transcript ภาษาอังกฤษ)
- **00:00** เรื่องไฟฟ้าในโรงงาน (Paul David) · แอป Back Pocket ของพนักงานหน้าร้าน (Endless Aisle) · current state เต็มไปด้วย post-it ปัญหา
- **02:00** แอปใหม่ใน 2.5 เดือน เทียบกับแอปเดิม 9 เดือน (เร็วขึ้น 72%) เปิดตัวในเอเชียตะวันออกเฉียงใต้
- **03:00** นิยามความสำเร็จ: เร็วขึ้นถึงมูลค่า · คุณภาพสูงขึ้น (automated testing, spec-driven) · มาตรฐานฝังในระบบ
- **04:20** workshop 3 วัน: วัน 1 current state · วัน 2 future state และ outcomes · วัน 3 enablers · ทีม product, engineering, developer velocity, quality engineering, principal AI
- **05:30** current state: plan → build → verify → release · 12 handoffs 6 บทบาท · user story 2–4 สัปดาห์ · QA/regression ~3 สัปดาห์ท้ายสุด · "เปลี่ยนคำถามจากทำให้คนเร็วขึ้น เป็นหยุดการรอ"
- **06:45** ตาราง outcome / AI does / human does / human decides · ตัวอย่าง requirements
- **09:00** 5 คำถามก่อนสร้าง agent · สถาปัตยกรรม: GitHub, Copilot CLI, VS Code → orchestration → 17 specialists → MCP (Jira, Confluence, New Relic, Playwright, GitHub, Context7, Figma) → Copilot cloud agent → skills
- **11:45** agent = markdown (header + คำสั่งภาษาคน) ในโฟลเดอร์ agents ระดับองค์กร ผ่าน PR
- **13:00** workflow: requirements (EARS) → คนอนุมัติ spec → build → specialists (เลือกใช้) → gates (test, a11y, performance, code review, security ท้ายสุด) → observability → deployment agent → คน merge → production
- **15:30** ตัวอย่าง commit history ของการย้าย Next.js: แต่ละ agent มี commit แก้ที่ติดป้าย + สรุปรวมให้ผู้รีวิว
- **16:40** มาตรฐาน: security (OWASP, CVE, secret scan) · accessibility (WCAG 2.2 AA ด้วย Playwright) · performance (Core Web Vitals วัดจริง) · observability
- **17:30** repo templates 10 ชุด · agents.md + Copilot instructions · CI gates (dependency review, test coverage, New Relic preflight) · agentic autofix · agent ประเมิน repo เดิมแล้วเปิด PR เติมช่องว่าง
- **19:45** internal marketplace: 24 agents, 19 skills, 15 MCP servers ให้คะแนนได้
- **20:30** change management: pre-read (Gartner, McKinsey) · principal engineer ฝังในทีม · training บนโค้ดจริง · office hours · hackathon AI · กฎ 4 ข้อ
- **24:50** Korn Ferry: คนเก่งปรับตัวยาก · stand-up เปลี่ยนเป็นคุยการตัดสินใจ · throughput +51% · pass rate 54% · AI-assisted PR 26% → 69%
- **27:15** บทเรียน: agents คู่ขนานเกิด merge conflict → ล่าสุดให้คอมเมนต์ + helper agent แก้ · ให้ agent ถามเมื่อกำกวม · workshop ย่อเหลือ 3 ชั่วโมงได้
- **29:00** ปิด: "อย่าใส่มอเตอร์ใหม่ในโรงงานเก่า"

**หมายเหตุ transcript:** มาจากคำบรรยาย en-US ของวิดีโอ ชื่อบริษัทบางจุดถอดผิด ("Ellis and Co" = LS&Co) และ "Chad" = chat

### ข้อความจากสไลด์ (แคปจากวิดีโอ)
**แหล่ง:** ภาพจากวิดีโอที่ผู้ใช้แคปมา (5:52–6:27, 7:29, ~9:00, ~11:25, ~14:20) และภาพที่ผมแคปจากเบราว์เซอร์ในแอปที่ 5:53 เพื่ออ่านกล่องที่ผู้พูดยืนบัง

#### DAY 01 / BACKPOCKET CURRENT STATE — "12 handoffs. 6 roles. Months."
- **PLAN:** 01 Plan & prioritize → **02 Write user story** (ไฮไลต์สีเขียว) → 03 Break down story → 04 Size & dependencies
- **BUILD:** 05 Write code & unit test → 06 Open PR & branch → 07 Review code → 08 Build & merge
- **VERIFY:** **09 QA & regression** (ไฮไลต์สีเขียว) → 10 Build acceptance
- **RELEASE:** 11 Retail pilot → 12 Retail rollout
- กล่องสีเขียวสองกล่องคือ "สองเสาหลักที่ยาวที่สุด" ที่ผู้พูดอธิบาย (user story 2–4 สัปดาห์, QA/regression ~3 สัปดาห์)
- ขั้น 11 ถูกผู้พูดบังในภาพที่ผู้ใช้ส่งมา อ่านจากเฟรมก่อนหน้าได้ว่า "Retail pilot" (ความละเอียดต่ำ ค่อนข้างมั่นใจ)

#### DAY 02 / THE FOUR-PART GRID — "Agents take on execution. Humans make the decisions."
| Outcomes | AI does | Human does | Human decides |
|---|---|---|---|
| Must be true before moving on | Synthesize, draft, implement, monitor | Add content [อาจเป็น context ตามคำพูด], judge, manage stakeholders | Approve, reject, escalate |
- ประกอบด้วยภาพถ่ายผนังกระดาษ post-it สี่คอลัมน์จาก workshop จริง: Outcomes (เขียว), AI Does (ฟ้า ซึ่งมีมากที่สุด), Human Does (เหลือง), Human Decides (ชมพู ซึ่งมีน้อยที่สุด)

#### DAY 03 / ONE CELL, ONE CARD — "The requirement agent, on the card."
- แถวบน: Outcomes → **AI does** (ไฮไลต์) → Human does → Human decides · ช่อง AI does แตกเป็นการ์ด agent หนึ่งใบ
- 01 Trigger: A feature request arrives · 02 Input: The request, the ticket, our spec template · 03 Action: Writes testable requirements. Asks when ambiguous · 04 Output: Clear, testable requirements the whole team can build toward · 05 Handoff: A human merges the Spec Approval PR

#### ARCHITECTURE (~11:25) — "One orchestrator, specialist agents + the systems teams already use."
ห้าคอลัมน์จากซ้ายไปขวา เชื่อมด้วยลูกศร:
| Where developers work | Routes requested | 17 specialist agents | MCP | Runs every agent |
|---|---|---|---|---|
| GitHub.com · Copilot CLI · VS Code | Orchestration Agent | Requirements Agent (specs from the ticket) · Observability Agent (instruments and investigates) · Testing Agent (writes and runs the tests) · +14 more specialists (security, accessibility…) | Jira (record of work) · New Relic (telemetry and alerts) · Playwright (drives the browser) · GitHub, Context7, Figma (code, docs, designs) | Copilot Cloud Agent (research, plan, code, and open the PR) |
- คอลัมน์สุดท้ายมีกรอบสีชมพูแยกออกมา หมายถึงทุก agent รันบน Copilot cloud agent ตัวเดียว agent แต่ละตัวจึงเป็นแค่ prompt เฉพาะทาง (ตรงกับที่ผู้พูดอธิบาย)
- **(อนุมาน)** โครงนี้คือ "หนึ่ง engine หลาย persona": เปลี่ยนเครื่องมือปลายทางที่ชั้น MCP ได้โดยไม่ต้องแก้ agent

#### REQUIREMENTS END-TO-END (~14:20) — "From the requirements agent to production + back."
คำอธิบายสี: Agents (ม่วง) · Humans (กรอบขาว) · Signals (ส้ม)
| ขั้น | ใคร | ทำอะไร |
|---|---|---|
| 01 Requirements | Requirements agent | EARS requirements, spec และ test cases จาก ticket · ถามเมื่อ ticket กำกวม |
| — | **คน: Approve spec PR** | สัญญาณ **"Spec merged"** ส่งต่อไปขั้น build |
| 02 Build | Copilot cloud agent | สร้างตามเทสต์ของ spec · เปิด draft PR · สัญญาณ **"PR ready"** |
| 03 Specialists | Specialist agent | เรียกใช้ **ตามไฟล์ที่เปลี่ยน**: Database · API contract · Mobile · Infrastructure |
| 04 Quality gates | — | "Always, in this order": Tests → Accessibility → Performance → Code review → Security (last, sees every fix) |
| 05 Observe | Observability agent | ใส่ instrumentation **ก่อน merge** · New Relic เป็นค่าเริ่มต้น |
| 06 Deploy (กรอบเส้นประ = optional) | Deployment agent | ตรวจหาวิธี deploy ที่ดีที่สุด · สัญญาณ **"Gates green"** |
| — | **คน: Review & merge PR** | → Production (New Relic telemetry) |
| วนกลับ | สัญญาณ | **"Production telemetry › the next requirement"** เส้นจาก production วนกลับไปที่ขั้น 01 |

**สิ่งที่สไลด์นี้เพิ่มจาก transcript (อนุมาน):**
- specialists ไม่ได้ถูกเลือกด้วยมือ แต่ถูกเรียกตามประเภทไฟล์ใน PR (เช่น แก้ schema → database agent)
- งานส่งต่อกันด้วย "สัญญาณ" สามตัว (spec merged, PR ready, gates green) ซึ่งเป็น event ที่ระบบเห็น ไม่ได้รอคนสั่งต่อ
- วงจรปิดด้วยข้อมูลจาก production ที่กลายเป็น requirement ถัดไป ซึ่ง infographic ฉบับปัจจุบันยังไม่ได้วาดเส้นนี้

**สิ่งที่สไลด์เพิ่มจาก transcript (อนุมาน):**
- **workshop สามวันเป็นลำดับเดียวกับ VSM:** วัน 1 current state → วัน 2 ตารางสี่ช่อง (คือ future state) → วัน 3 แปลงช่อง AI does เป็นการ์ด agent ทีละตัว ("one cell, one card")
- **ภาพผนัง post-it:** จำนวน post-it ฟ้า (AI does) มากกว่าชมพู (human decides) หลายเท่า สอดคล้องกับ flow ที่คนอนุมัติแค่สองจุด
- **outcome มีนิยามที่ชัด:** "ต้องเป็นจริงก่อนไปขั้นถัดไป" ซึ่งก็คือ exit criteria ของแต่ละขั้น

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| Paul David: ไฟฟ้าเข้าโรงงานแล้วผลผลิตเพิ่มช้ามาก เพราะต้องออกแบบโรงงานใหม่ | ✅ ยืนยัน — "The Dynamo and the Computer" (1990) ผลต่อผลผลิตการผลิตเห็นช่วงต้นทศวรรษ 1920 หลังเปลี่ยนผังโรงงาน | หลัก: [David 1990 (PDF)](https://Www.Gwern.net/doc/economics/automation/1990-david.pdf) · รอง: [Slate, Harford 2007](https://www.slate.com/articles/arts/the_undercover_economist/2007/06/the_shock_of_the_new.html) |
| EARS = Easy Approach to Requirements Syntax | ✅ ยืนยัน — Mavin และคณะ Rolls-Royce, IEEE RE'09 (2009) | รอง: [Wikipedia](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax) · [Manchester research](https://research.manchester.ac.uk/en/publications/easy-approach-to-requirements-syntax-ears/) |
| custom agent เป็น markdown ระดับองค์กร ระบุ MCP servers ได้ | ✅ ยืนยัน — agent profiles ใน `/agents` ของ repo `.github-private` (หรือ `.github`) ระดับองค์กร มี MCP config ได้ | หลัก: [GitHub Docs — About custom agents](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-custom-agents) |
| Korn Ferry: คนเก่งที่สุดมักปรับตัวกับ AI ยากที่สุด | ⚠️ ใกล้เคียง — พบบทความ Korn Ferry ว่า top performers มัก unlearn ยากที่สุด แต่ไม่พบ white paper ตามที่อ้าง | [Korn Ferry — The New Key to Learning: Unlearn](https://www.kornferry.com/insights/this-week-in-leadership/the-new-key-to-learning-unlearn) |
| เร็วขึ้น 72% (9 → 2.5 เดือน) | ✅ คำนวณถูก (1 − 2.5/9 = 72.2%) · ⚠️ ข้อมูลภายในบริษัท ตรวจจากภายนอกไม่ได้ | วิดีโอ |
| throughput +51%, pass rate 54%, AI-assisted PR 26% → 69% | ⚠️ ไม่ระบุฐานเปรียบเทียบหรือนิยาม ตรวจไม่ได้ | วิดีโอ |
| "revised McKinsey model" | ⚠️ ไม่ได้อ้างที่มาที่ตรวจได้ | วิดีโอ |

### แหล่งอ้างอิง
- วิดีโอ: Jenny Patchen, "17 agents, one SDLC: How Levi Strauss reimagined development on GitHub", GitHub Universe 2026 (อัปโหลด 2026-11-08, 30:07 นาที)
- Paul A. David, "The Dynamo and the Computer" (1990)
- Mavin et al., "Easy Approach to Requirements Syntax (EARS)", IEEE RE'09
- GitHub Docs — About custom agents
