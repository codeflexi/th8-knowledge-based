---
title: DevOps ของ Agentic AI — หนึ่ง release ผ่าน 8 ขั้น
source: "DevOps in Agentic AI Applications" (ภาพ + โพสต์ LinkedIn) — oolooroo (oolooroo.io / oolooroo.substack.com) — ลิงก์ไม่ระบุ
source_date: November 2026 (ตามหัวภาพ)
captured: 2026-12-08
type: infographic
tags: [#LLMOps, #agentic-AI, #evals, #observability, #DevOps]
related: [[2026-11-20-enterprise-agentops-security-observability-governance]], [[2026-11-23-ai-quality-engineering-lifecycle]], [[2026-12-08-production-agentic-reference-architecture]], [[2026-12-08-ai-security-eight-checkpoints]], [[2026-12-08-where-agent-memory-lives]], [[2026-12-08-ten-ai-product-decision-frameworks]], [[2026-12-08-nine-ways-grade-ai-agent]], [[2026-12-08-debug-ai-agent-ten-logs]], [[2026-12-09-agent-durability-eleven-concepts]], [[2026-12-13-hidden-costs-of-ai-eight-layers]], [[2026-12-13-should-this-task-be-an-ai-agent]], [[2026-12-13-ai-sdlc-15-concepts]], [[2026-12-14-ai-pilot-vs-actual-implementation]]
---

# DevOps ของ Agentic AI — หนึ่ง release ผ่าน 8 ขั้น

**Replica TH8 theme:** [2026-12-08-agent-devops-eight-stages-th8.html](../assets/2026-12-08-agent-devops-eight-stages-th8.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-agent-devops-eight-stages-th8.html)

> **คำถามที่เรื่องนี้ตอบ:** ทำไม agent ที่ผ่าน test ในเครื่องทีม ปล่อยขึ้นจริงแล้วพัง ทั้งที่มี dashboard ดูอยู่

## เข้าใจใน 2 นาที
ทีม digital ของบริษัทประกันแก้ prompt ของ agent ตอบเรื่องเคลมเล็กน้อย และเปลี่ยนชื่อฟิลด์ในเครื่องมือดึงสถานะเคลม โค้ดไม่เปลี่ยนเลย CI ผ่านหมด ปล่อยขึ้นทั้งหมดทันที สองวันต่อมา agent ตอบลูกค้าว่า "ไม่พบเคลม" หนึ่งในห้าครั้ง dashboard เห็นว่าเรียกเครื่องมือพลาดเพิ่ม แต่ไม่มีใครรู้ว่าเวอร์ชันไหนทำ และย้อนกลับไม่ได้ (ตัวอย่างสมมติ)

แก่นคือ agent เปลี่ยนพฤติกรรมได้จากหลายอย่างนอกโค้ด: prompt, โมเดล, tool schema (รูปแบบข้อมูลที่เครื่องมือรับ) และการตั้งค่า RAG ทุกอย่างจึงต้องมีเวอร์ชัน มีการทดสอบ และมีทางถอยเหมือนโค้ด ตามสำรวจของ LangChain ทีมส่วนใหญ่มี observability (เครื่องมือดูว่าเกิดอะไรขึ้น) แต่ราวครึ่งเท่านั้นที่รัน eval (ชุดทดสอบให้คะแนนพฤติกรรม) ช่องว่างนี้คือเหตุที่ release พัง: เห็นว่าพัง แต่ไม่ได้กันก่อนพัง

### 3 เรื่องที่ต้องจำ
1. **รวมทุกอย่างที่เปลี่ยนพฤติกรรมไว้ใน release เดียว** — code, prompt, model, tools, graph, RAG config, policy, evals ผูกใน release manifest (ใบระบุของทุกชิ้นในเวอร์ชันนี้) ย้อนได้ด้วยคำสั่งเดียว · *ในฉากของเรา:* prompt ใหม่กับ tool schema ใหม่ต้องอยู่ในเวอร์ชันเดียวกัน ไม่ใช่แก้ในหน้าเว็บ
2. **มีประตูก่อนปล่อย: CI gate และ offline eval** — ตรวจสัญญาของเครื่องมือ ตรวจ prompt regression แล้วให้ชุดงานตัวอย่างให้คะแนน เวอร์ชันใหม่ต้องผ่านเกณฑ์ ไม่อย่างนั้นห้ามรวม · *ในฉากของเรา:* test สัญญาเครื่องมือจะจับได้ว่าฟิลด์หาย ก่อนลูกค้าเห็น
3. **ปล่อยทีละน้อย เฝ้าดู แล้วเอาความพังกลับมาเป็น test** — staging → shadow → 5% → 25% → 100% ถอยอัตโนมัติถ้า error เกินเกณฑ์ งานที่เสี่ยงให้คนอนุมัติ ทุกความล้มเหลวกลายเป็น eval case ใหม่ · *ในฉากของเรา:* ถ้าปล่อย 5% ก่อน ความพังจะกระทบลูกค้าส่วนน้อยและถอยเองได้

**คำช่วยจำ:** ผูกทุกชิ้นเป็นเวอร์ชันเดียว · ประตูก่อนปล่อย · ปล่อยทีละน้อยแล้ววนกลับ

### ระวัง
- ตัวเลขในแผง (91%, 97%, ₹1.6, 3.8 s) เป็นตัวอย่างที่ผู้เขียนจำลอง มีแค่สถิติสำรวจที่มาจากแหล่งจริง
- ตัวเลขสำรวจคือ "มี offline eval" ไม่ได้แปลว่าอีกครึ่งไม่ทดสอบเลย

### เล่าต่อใน 1 นาที
> ปล่อย agent ไม่ใช่แค่ CI/CD ของโค้ด ลองนึกถึงทีมที่แก้ prompt กับชื่อฟิลด์ของเครื่องมือ โค้ดไม่เปลี่ยน CI ผ่าน ปล่อยทั้งหมด แล้ว agent ตอบลูกค้าว่าไม่พบเคลม เรื่องแรก prompt โมเดล เครื่องมือ และ RAG ต้องมีเวอร์ชันเดียวกับโค้ด เรื่องที่สอง ต้องมีประตูทดสอบพฤติกรรมก่อนปล่อย เรื่องสุดท้าย ปล่อยทีละน้อย ถอยได้เอง และเอาทุกความพังกลับมาเป็น test pipeline ของคุณขาดขั้นไหน

### ทำพรุ่งนี้
หัวหน้าทีม AI เขียนรายการสิ่งที่เปลี่ยนพฤติกรรม agent ได้ทั้งหมด แล้วติ๊กว่าตัวไหนยังไม่อยู่ใน git

---

## เจาะลึก
### โครงของต้นฉบับ
1 DevOps Loop (idea → git → build → package → deploy → observe → improve) · 2 Version Everything · 3 CI Quality Gates · 4 Offline Evals · 5 Safe Rollout · 6 Agent Runtime · 7 Observability · 8 Watch-outs → แถบล่าง "Production-ready if… 5/5 checks" — ป้ายเต็มดูที่ถ้อยคำจากต้นฉบับ

### ต้นฉบับพูด vs เราตีความ
| ต้นฉบับ | เราตีความ |
|---|---|
| Catches hidden prompt edits | การแก้ prompt ในหน้า console โดยไม่ผ่าน git คือความเสี่ยงอันดับต้น (อนุมาน) |
| shadow | เวอร์ชันใหม่รันคู่ของจริงแต่ไม่ตอบลูกค้า ใช้เทียบผล |
| silent model swap → pin the model version | ผู้ให้บริการอัปเดตโมเดลใต้ชื่อเดิมได้ ต้องล็อกรุ่น |
| refund > ₹10,000 → a human approves | เพดานเงินเป็นตัวตัดว่าเมื่อไรต้องมีคน ตรงกับโน้ต AI security |

### มุมวิพากษ์
- แปดขั้นเหมาะกับทีมที่มี agent ใน production แล้ว ทีมที่ยังทำ pilot อาจเริ่มแค่ขั้น 2, 4, 7
- ชื่อเครื่องมือในภาพ (GitHub Actions, MLflow, promptfoo, Braintrust, LangSmith, Argo, LangGraph, OpenTelemetry, Vault, OPA) เป็นตัวอย่าง ควรตรวจ freshness ก่อนเลือก
- ไม่ได้พูดถึงค่าใช้จ่ายของการรัน eval ทุก PR ซึ่งเพิ่มขึ้นตามขนาดชุดทดสอบ (ความเห็น)

### นำไปใช้
- หัวหน้าทีม AI · ตัดสินว่าอะไรอยู่ใน release manifest · วัดสัดส่วนการเปลี่ยนที่ผ่าน git (ต้องวัดก่อน)
- เจ้าของ use case · ตัดสินเกณฑ์ eval ที่ต้องผ่าน · วัด task success บนชุดงานตัวอย่าง (baseline จากเวอร์ชันปัจจุบัน)
- ทีม platform · ตัดสินขั้นของ canary และเกณฑ์ถอย · วัดจำนวนครั้งที่ถอยอัตโนมัติ

### คนฟังอาจถาม
- **มี observability แล้ว ไม่พอเหรอ** — มันบอกว่าพังแล้ว eval บอกก่อนปล่อยว่าจะพังไหม
- **ชุดงานตัวอย่างเอามาจากไหน** — จากเคสจริงที่เคยผิดและเคสที่สำคัญต่อธุรกิจ เริ่มหลักสิบก็ได้
- **เริ่มยังไง** — เอา prompt เข้า git และล็อกรุ่นโมเดลก่อน สองอย่างนี้ทำได้ในวันเดียว

## อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | ความหมายเชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Release manifest | ใบระบุเวอร์ชันของทุกชิ้นที่ประกอบเป็น agent หนึ่งรุ่น | ใบสูตรอาหารที่ระบุยี่ห้อวัตถุดิบ | ย้อนกลับหรือทำซ้ำได้เมื่อมีปัญหา | release v2.4 = prompt v17 + tools schema v3 + model pinned | ไม่ใส่ RAG index ทำให้ย้อนไม่ครบ |
| Offline eval | ทดสอบพฤติกรรม agent กับชุดงานตัวอย่างก่อนปล่อย | ข้อสอบก่อนขึ้นทำงานจริง | กัน regression ก่อนถึงลูกค้า | 240 งาน เกณฑ์ผ่าน 90% | ชุดทดสอบเก่า ไม่สะท้อนงานจริง |
| Canary rollout | ปล่อยเวอร์ชันใหม่ให้ผู้ใช้ส่วนน้อยก่อน | ชิมก่อนเสิร์ฟทั้งร้าน | จำกัดวงความเสียหาย | 5% → 25% → 100% | ไม่มีเกณฑ์ถอยอัตโนมัติ |
| Prompt drift | prompt ถูกแก้ทีละน้อยจนพฤติกรรมเปลี่ยนโดยไม่มีใครรู้ | สูตรเพี้ยนเพราะพ่อครัวปรับเองทุกวัน | คุณภาพลดโดยไม่มีสัญญาณ | แก้คำใน console ไม่ผ่าน review | ไม่มี registry ดูประวัติ |
**คำที่มีอยู่แล้ว:** observability, evals — ดู [[2026-11-20-enterprise-agentops-security-observability-governance]]

## ทบทวนความจำ
1. ทำไม CI/CD ของโค้ดไม่พอสำหรับ agent → prompt โมเดล tool schema และ RAG เปลี่ยนพฤติกรรมได้โดยโค้ดไม่เปลี่ยน
2. release manifest ใส่อะไรบ้าง → code · prompt · model · tools · graph · RAG config · policy · evals
3. offline eval ต่างจาก observability ยังไง → eval กันก่อนปล่อย observability เห็นหลังปล่อย
4. safe rollout มีขั้นอะไร → staging · shadow · 5% · 25% · 100% + ถอยอัตโนมัติ
5. ความล้มเหลวใน production ควรกลายเป็นอะไร → eval case ใหม่

## เชื่อมโยง
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — AgentOps มุมองค์กร ภาพนี้คือขั้นตอนปฏิบัติ
- [[2026-11-23-ai-quality-engineering-lifecycle]] — วงจรคุณภาพ AI ที่ eval เป็นแกน
- [[2026-12-08-production-agentic-reference-architecture]] — ขั้น 6 runtime ตรงกับสถาปัตยกรรมอ้างอิง
- [[2026-12-08-ai-security-eight-checkpoints]] — safety gate และการอนุมัติเงินของคน
- [[2026-12-08-where-agent-memory-lives]] — stale RAG index คือความจำชั้น vector ที่ไม่ได้อัปเดต
- [[2026-12-08-ten-ai-product-decision-frameworks]] — data flywheel ต่อกับวง observe → improve
- [[2026-12-08-nine-ways-grade-ai-agent]] — เก้าข้อนี้คือเนื้อของขั้น offline eval และ observability
- [[2026-12-08-debug-ai-agent-ten-logs]] — ขั้น observability ในวงจร Agent DevOps ใช้รายการสิบอย่างนี้ได้ตรง
- [[2026-12-09-agent-durability-eleven-concepts]] — งาน ops ของ agent ทั้งวงจร
- [[2026-12-13-hidden-costs-of-ai-eight-layers]] — eval gate และ observability ในวงจร agent
- [[2026-12-13-should-this-task-be-an-ai-agent]] — eval, canary และ release ของ agent
- [[2026-12-13-ai-sdlc-15-concepts]] — eval และ release ของ agent
- [[2026-12-14-ai-pilot-vs-actual-implementation]] — LLMOps: version, CI gate, eval, canary

## ภาคผนวก
### โครงสร้างภาพ
พื้นขาวลายจุด หัวเรื่องน้ำเงินเข้ม + ส้ม แถบสถิติดำ แปดแผงกรอบเส้นประสองคอลัมน์ คนละสี (น้ำเงิน ม่วง เขียวน้ำทะเล ส้ม เขียว เหลือง แดง ส้มแดง) แต่ละแผงมี "MEASURE", ภาพย่อ, บรรทัด "Catches …" และ "Try …" แถบล่างห้าช่อง Production-ready
### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง (ประเภท + ลิงก์) |
|---|---|---|
| 89% ของทีมมี observability | ✅ ยืนยัน | รายงาน LangChain + สรุปรอง ([langchain.com](https://langchain.com/state-of-agent-engineering), [KDnuggets](https://www.kdnuggets.com/the-state-of-agent-engineering-report-overview)) |
| 52% รัน evals | ✅ ยืนยัน (52.4% คือ offline eval; online eval 37.3%) | สรุปรายงาน ([KDnuggets](https://www.kdnuggets.com/the-state-of-agent-engineering-report-overview)) |
| ผู้ตอบ 1,340 คน พ.ย.–ธ.ค. 2025 | ⚠️ LangChain เขียน "1,300+" ตัวเลข 1,340 พบในแหล่งรอง | [langchain.com](https://langchain.com/state-of-agent-engineering) |
| ตัวเลข release และแผง | ⚠️ ผู้เขียนระบุว่าจำลอง | ภาพต้นฉบับ |
### แหล่งอ้างอิง
- ภาพ "DevOps in Agentic AI Applications" — oolooroo.io
- LangChain, State of Agent Engineering — https://langchain.com/state-of-agent-engineering

## ถ้อยคำจากต้นฉบับ
**คำ ป้าย และตัวเลขตรงตัว:**
- หัว: AGENTIC AI · NOVEMBER 2026 · 8 STAGES · 1 RELEASE · One release through every panel: UPI refund agent v2.4, new prompt + new tool schema. · 89% of agent teams have observability. Only 52% run evals.
- 1 DevOps Loop (MEASURE lead time · MTTR): idea · git · build · package · deploy · observe · improve · Catches one-way releases · Try GitHub Actions
- 2 Version Everything (reproducible build): code · prompt · model · tools · graph · RAG cfg · policy · evals · git tag → one-command rollback · Catches hidden prompt edits · Try MLflow prompts
- 3 CI Quality Gates (gates green): lint · unit · prompt regress · tool schema · RAG quality · safety · load p95 · human review · Catches broken tool contracts · Try promptfoo · pytest
- 4 Offline Evals (task success ≥ 90%): 240 GOLD TASKS · task 91% · tools 97% · grounded 93% · safety 99% · gate 90% · cost/task ₹1.9 → ₹1.6 · verdict PASS → ship · Catches silent regressions · Try Braintrust · LangSmith
- 5 Safe Rollout (canary error < 1%): staging · shadow · 5% · 25% · 100% · feature flag refund_v2 · auto-rollback if err >1% for 2m · Catches big-bang releases · Try Argo Rollouts
- 6 Agent Runtime (p95 latency): channels · gateway · planner · LLM · tools·MCP · vector DB · SQL · cache · queue · approve · refund > ₹10,000 → a human approves the tool call · Catches runaway actions · Try LangGraph · MCP
- 7 Observability (SLOs + cost/task): task success 94% · tool calls ok 97% · p95 latency 3.8 s · cost/task ₹1.6 · groundedness 7 days alert < 0.85 · Catches silent drift · Try OpenTelemetry
- 8 Watch-outs (risks closed 6/6): prompt drift → prompt registry + evals · broken tool contract → schema tests in CI · stale RAG index → re-index + freshness SLO · silent model swap → pin the model version · no rollback plan → flags + canary + tags · leaked secrets → vault + scoped keys · Catches repeat incidents · Try Vault · OPA
- ล่าง: PRODUCTION-READY IF… 5/5 checks · REPRODUCIBLE · TESTED · OBSERVABLE · SECURE · RELEASABLE · survey: LangChain, Dec 2025 · release + metrics simulated

**ข้อความสำคัญ (ใกล้ต้นฉบับ):**
1. `Shipping an agent is not just CI/CD` — ปล่อย agent ไม่ใช่แค่ CI/CD
2. `all of them need versioning, testing and a way back` — ทุกชิ้นต้องมีเวอร์ชัน การทดสอบ และทางถอย
3. `every failure comes back as a new eval case` — ทุกความล้มเหลวกลับมาเป็น eval case

**อ้างตรง:** "That gap is why agent releases break in production."
**อ้างอิง:** oolooroo · DevOps in Agentic AI Applications · oolooroo.io · November 2026
