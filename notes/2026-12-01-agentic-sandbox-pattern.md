---
title: Agentic Design Pattern — Sandbox: จำกัดรัศมีความเสียหายเมื่อ agent รันโค้ด เรียกเครื่องมือ และแตะไฟล์
date: 2026-12-01
captured: 2026-12-01
source: ภาพ "Agentic Design Pattern: Sandbox — Contain the Blast Radius · Explained" และโพสต์ "8 best practices every AI builder should know" โดย Ashish Patel (@ashishpatel2604)
type: framework
tags: [#agentic-AI, #AI-security, #sandbox, #guardrails, #platform-engineering]
related: [[2026-12-01-ai-guardrails-working-layers]], [[2026-11-23-zero-trust-ai-agents-reference]], [[2026-11-16-ai-agent-reference-architecture]], [[2026-11-17-enterprise-ai-data-leak-points]], [[2026-11-30-ai-governance-vs-ai-control-plane]], [[2026-12-01-what-is-agentic-ai-loop]], [[2026-12-02-agentic-memory-short-long-term]], [[2026-12-02-judgement-work-agent-governance-controls]]
---

# Agentic Design Pattern — Sandbox: จำกัดรัศมีความเสียหายเมื่อ agent รันโค้ด เรียกเครื่องมือ และแตะไฟล์

**Infographic:** [agentic-sandbox-infographic.html](../assets/agentic-sandbox-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/SJxVPNVHKXKjQHxUuPNpgS) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

**Replica:** [agentic-sandbox-replica.html](../assets/agentic-sandbox-replica.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://claude.ai/artifact/R4QdNSaZrnh3sg5Ahff4bE) (ส่วนตัว ต้องแชร์ก่อนให้คนอื่นเปิด)

## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** sandbox ไม่ได้ทำให้ agent ฉลาดขึ้น แต่กำหนดว่าความผิดพลาดหนึ่งครั้งจะลามไปได้ไกลแค่ไหน ให้ agent ลงมือในกล่องที่แยกขาด ใช้แล้วทิ้ง และถูกเฝ้าดู โดยความลับอยู่นอกกล่องเสมอ

**ภาพเปรียบ:** ห้องทดลองสารเคมีในโรงเรียน ทดลองในตู้ดูดควัน (fume hood) มีของเท่าที่ใช้ ประตูออกมีคนตรวจ ถ้าระเบิดก็พังแค่ในตู้ ไม่ใช่ทั้งตึก

**จำ 3 ข้อ**
1. **กล่องต้องแยกจริงและเลือกระดับให้ถูก:** container แชร์ kernel กับเครื่องหลัก (เร็ว แต่ขอบเขตอ่อนสุด) · gVisor ดัก system call ใน user space · microVM เช่น Firecracker และ Kata มี kernel ของตัวเอง · เครื่องเฉพาะแข็งแรงสุดแต่ช้าสุด
2. **ในกล่องให้น้อยที่สุด ออกจากกล่องให้ยากที่สุด:** สิทธิ์เท่าที่งานต้องใช้ · ปิดการออกเน็ตเป็นค่าตั้งต้นแล้วอนุญาตเฉพาะปลายทาง · ความลับอยู่ข้างนอกและใช้ token อายุสั้น · จำกัด CPU หน่วยความจำ และเวลา · ไฟล์ใช้แล้วทิ้งพร้อม snapshot ไว้ย้อนกลับ
3. **ทุกการกระทำวนหกขั้นเดิม และเฝ้าดูตลอด:** วางแผน → ตรวจนโยบาย → ลงมือในกล่อง → สังเกตผล → ตรวจผล → ตัดสิน (ปล่อย · บล็อก · ส่งให้คน) โดย log ทุกขั้น และส่งการกระทำที่ย้อนไม่ได้ให้คนอนุมัติ

**คำช่วยจำ:** "แยก · แคบ · ทิ้ง · ดู" (แยกกล่อง · ให้สิทธิ์แคบ · ใช้แล้วทิ้ง · ดูทุกขั้น)

**ภาพรวมเป็นขั้นตอน:** คำขอ → ด่านนโยบายและความเสี่ยง → agent วางแผน → **sandbox** (เครื่องมืออยู่ข้างใน ความลับอยู่ข้างนอก) → ตรวจผลลัพธ์ → ผลที่ปลอดภัย · โดยมี log, alert, audit trail และคนอนุมัติอยู่ข้างทุกขั้น

**Think on Your Feet (60–90 วินาที)**
- **ประเด็น:** ถ้าจะให้ agent รันโค้ดหรือแตะไฟล์ คำถามแรกไม่ใช่ "มันฉลาดพอไหม" แต่คือ "ถ้ามันพลาด จะพังแค่ไหน"
- **ปัญหา:** prompt injection ครั้งเดียว คำสั่งผิดครั้งเดียว หรือ key รั่วครั้งเดียว ก็พอให้ agent ที่ช่วยงานกลายเป็นเหตุการณ์ความปลอดภัย
- **สาเหตุ:** agent ทำงานบนเครื่องจริงด้วยสิทธิ์จริง ความผิดพลาดจึงไปถึงระบบจริงทันที
- **ทางแก้:** ให้ลงมือในกล่องที่แยกขาด สิทธิ์แคบ ออกเน็ตไม่ได้ถ้าไม่อนุญาต ความลับไม่อยู่ในกล่อง และย้อนกลับได้
- **ตัวอย่าง:** agent วิเคราะห์ไฟล์ยอดขาย ถ้ารันในกล่องแล้วโดนหลอกให้ลบไฟล์ ก็ลบแค่สำเนาในกล่อง ไม่ใช่ฐานข้อมูลจริง
- **ปิด:** ไม่มี sandbox ความผิดพลาดไปถึง production มี sandbox มันไปถึงแค่กล่องที่ทิ้งได้

**ทำพรุ่งนี้ได้เลย 1 อย่าง:** ไล่ดู agent หรือ copilot ที่ทีมใช้อยู่ ว่าตัวไหนรันโค้ดหรือคำสั่งบนเครื่องจริง และมี API key อยู่ในเครื่องนั้นหรือไม่

**⚠️ ข้อควรระวัง**
- sandbox ไม่แก้ prompt injection โดยตรง แค่จำกัดผล ยังต้องมีด่านก่อนการกระทำที่ย้อนไม่ได้ และภาพเองก็บอกไว้ในช่อง "What a sandbox won't fix"
- รายชื่อเครื่องมือในภาพเปลี่ยนเร็ว ตรวจแล้วบางส่วน (ดูภาคผนวก) ส่วนตัวอย่างโค้ด Agno ในภาพเป็นแบบย่อ ใช้จริงควรจำกัดเครื่องมือและปิดอินเทอร์เน็ตตามเอกสารของ Agno/E2B

---

## ศึกษาให้เข้าใจ

### คำถามที่ต้นฉบับตอบ
เมื่อ AI agent รันโค้ด เปิดเบราว์เซอร์ เรียก API และแตะไฟล์ได้แล้ว จะปล่อยให้ทำงานอย่างไรโดยไม่ให้ความผิดพลาดครั้งเดียวกลายเป็นเหตุการณ์ใหญ่ เรื่องนี้สำคัญตอนนี้เพราะ coding agent และ agent ที่ใช้เครื่องมือ (MCP, browser, shell) กำลังเข้าองค์กร และหลายตัวรันบนเครื่องพนักงานหรือเซิร์ฟเวอร์ที่มีสิทธิ์จริง

### ต้นฉบับพูดว่า vs ตีความ
| ต้นฉบับพูดว่า (เรียบเรียง) | ตีความ |
|---|---|
| sandbox ไม่ได้ทำให้ agent ฉลาดขึ้น แต่กำหนดว่าความผิดพลาดไปได้ไกลแค่ไหน | ความปลอดภัยของ agent มีสองฝั่ง: ฝั่งกันไม่ให้พลาด (guardrail, eval) กับฝั่งจำกัดผลเมื่อพลาด (sandbox) ต้องมีทั้งสอง |
| ห้ามรันบนเครื่องหลัก ใช้ container, gVisor หรือ microVM | ระดับการแยกคือการตัดสินใจเรื่องความเสี่ยงกับต้นทุน ไม่ใช่เรื่องเทคนิคล้วน |
| ความลับอยู่นอกกล่อง ใช้ token อายุสั้น | สิ่งที่รั่วได้คือสิ่งที่อยู่ในกล่อง ถ้าไม่มีความลับในกล่อง การรั่วก็จำกัด |
| ทุกการกระทำวนหกขั้นเดิม | sandbox เป็นส่วนหนึ่งของวงควบคุม ไม่ใช่กล่องโดดเดี่ยว เชื่อมกับ policy และคนอนุมัติ |
| เป้าหมายคือจำกัดความเสียหาย ไม่ใช่จำกัดสิ่งที่ agent ทำได้ | sandbox ที่ดีทำให้ปล่อย agent ทำงานได้มากขึ้น เพราะความเสี่ยงต่อครั้งต่ำลง |

### 8 แนวปฏิบัติ (จากโพสต์)
| # | แนวปฏิบัติ | ทำอะไร | กันอะไร |
|---|---|---|---|
| 1 | Isolation | รันใน container, gVisor หรือ microVM ไม่ใช่บนเครื่องหลัก | คำสั่งผิดแตะระบบจริง |
| 2 | Pick the right boundary | container แชร์ kernel · microVM (Firecracker, Kata) มี kernel ของตัวเอง | หลุดออกจากกล่องผ่านช่องโหว่ kernel |
| 3 | Least privilege | ให้เครื่องมือ ไฟล์ และ API เท่าที่งานต้องใช้ | agent ทำเกินหน้าที่ (excessive agency) |
| 4 | Default-deny egress | ปิดการออกเน็ต อนุญาตเฉพาะปลายทางที่เชื่อถือ | ข้อมูลถูกส่งออก (exfiltration) |
| 5 | Keep secrets outside | token อายุสั้นและจำกัดขอบเขต ไม่ mount key ไว้ในกล่อง | key รั่ว |
| 6 | Resource limits | จำกัด CPU หน่วยความจำ และเวลา | loop ไม่หยุดจนเผางบ |
| 7 | Snapshots | ไฟล์ใช้แล้วทิ้งเป็นค่าตั้งต้น พร้อมจุดย้อนกลับ | ขั้นที่พลาดทำของเสียถาวร |
| 8 | Observe and gate | log ทุกการกระทำ ตรวจผล ส่งการกระทำที่ย้อนไม่ได้ให้คน | ความผิดพลาดที่ไม่มีใครเห็น |

### วงหกขั้นในกล่อง (จากภาพ)
Plan (agent เลือกเครื่องมือถัดไป) → Check policy (เครื่องมือและปลายทางนี้อนุญาตไหม) → Execute (รันในกล่องด้วยสิทธิ์จำกัด) → Observe (เก็บผลและผลข้างเคียง) → Validate (ตรวจรูปแบบและความปลอดภัย) → Decide: **Allow** ปลอดภัยและอยู่ในนโยบาย ส่งผลกลับ · **Block** หยุด ทิ้ง ย้อนกลับ · **Escalate** เสี่ยงสูงหรือไม่ชัด ถามคน

### ระดับการแยก (จากภาพ)
| ระดับ | ตัวอย่าง | ลักษณะ | แลกกับ |
|---|---|---|---|
| Container | runc | แชร์ kernel กับเครื่องหลัก | เร็ว ขอบเขตอ่อนสุด |
| gVisor | user-space kernel | ดัก system call | ช้าลงบ้าง บาง syscall ไม่รองรับ (อนุมาน) |
| microVM | Firecracker, Kata | kernel ของตัวเอง | เริ่มช้ากว่า container เล็กน้อย |
| Full VM | dedicated host | แยกทั้งเครื่อง | แข็งแรงสุด ช้าสุด แพงสุด |

ยิ่งแยกแข็งแรง ยิ่งมีเวลาเริ่มต้น (cold start) และ overhead มากขึ้น

### สิ่งที่ sandbox ไม่แก้ (จากภาพ) และทางแก้
| ปัญหา | ทางแก้ที่ภาพแนะนำ |
|---|---|
| ความลับถูก mount ไว้ในกล่อง | token อายุสั้นและจำกัดขอบเขต |
| เปิดออกอินเทอร์เน็ตได้หมด | ปิดเป็นค่าตั้งต้น อนุญาตเฉพาะ host |
| Prompt injection | ตั้งด่านก่อนการกระทำที่ย้อนไม่ได้ |
| repo ที่เขียนได้หรือฐานข้อมูล production | mount แบบอ่านอย่างเดียว + snapshot |

### ห้าเลนส์
**Business**
- ลดความเสี่ยงต่อครั้งของ agent ทำให้กล้าให้ agent ทำงานจริงมากขึ้น
- ต้นทุนเพิ่ม (compute ของกล่อง, เวลาเริ่มต้น) ต้องเทียบกับความเสียหายที่กันได้
- ผู้ขายบริการ sandbox เป็นตลาดใหม่ ต้องดูเรื่องข้อมูลข้ามประเทศ (บางบริการมีเฉพาะบาง region)
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: เหตุการณ์จาก agent มีขอบเขตชัด ไม่ลามถึงระบบหลัก

**Process**
- ทุก tool call ผ่านวงหกขั้นเดียวกัน ตรวจย้อนหลังได้
- การกระทำที่ย้อนไม่ได้ (โอนเงิน ลบข้อมูล ส่งอีเมลออก) มีจุดอนุมัติแน่นอน
- snapshot ทำให้ "ลองแล้วย้อน" เป็นขั้นตอนปกติ
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: งานที่เคยต้องให้คนทำเพราะกลัวพลาด ให้ agent ลองก่อนได้

**People**
- ทีม platform/security ต้องเป็นเจ้าของนโยบายกล่อง ไม่ใช่ทีมที่สร้าง agent อย่างเดียว
- นักพัฒนาต้องเลิกนิสัยใส่ API key ไว้ใน environment ที่ agent เห็น
- คนอนุมัติต้องเห็นบริบทพอจะตัดสินใจ ไม่ใช่กดผ่านอัตโนมัติ
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: มีเจ้าของชัดว่าใครกำหนดว่า agent ออกเน็ตไปไหนได้

**Technology**
- เลือกระดับการแยกตามความเชื่อถือของโค้ด: โค้ดจาก LLM หรือผู้ใช้ภายนอกควรใช้ gVisor/microVM ขึ้นไป (ความเห็น)
- egress proxy, secret broker, และ log กลางเป็นส่วนที่มักลืม
- coding agent บนเครื่องพนักงานก็ต้อง sandbox (เช่น OS-level sandbox, Docker Sandboxes)
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: agent หนึ่งตัวพลาด ไม่กระทบตัวอื่นหรือเครื่องหลัก

**Life**
- หลักเดียวกับการให้เด็กทดลองในพื้นที่ปลอดภัย: ให้ลอง แต่จำกัดผล
- ใช้กับการทดลองของตัวเอง: ลองของใหม่ในขอบเขตที่เสียได้
ถ้าทำได้ จะเห็นอะไรเปลี่ยน: กล้าลองมากขึ้นเพราะรู้ว่าพลาดแล้วเสียแค่ไหน

### อภิธานศัพท์
| คำ | ความหมาย | อธิบายแบบง่าย | เชิงธุรกิจ | ตัวอย่าง | กับดัก |
|---|---|---|---|---|---|
| Sandbox (สำหรับ agent) | สภาพแวดล้อมแยกขาด ใช้แล้วทิ้ง และถูกเฝ้าดู ที่ agent รันโค้ดและเรียกเครื่องมือ | ตู้ดูดควันในห้องแล็บ ระเบิดก็พังแค่ในตู้ | ให้ agent ทำงานจริงได้โดยจำกัดความเสียหายต่อครั้ง | agent วิเคราะห์ไฟล์ยอดขายใน microVM แล้วส่งแค่กราฟออกมา | ใส่ key หรือเปิดเน็ตเต็มในกล่อง กล่องก็ไม่ช่วย |
| Blast radius | ขอบเขตความเสียหายเมื่อสิ่งหนึ่งพลาด | ไฟไหม้ห้องเดียวกับไฟไหม้ทั้งตึกเพราะไม่มีประตูกันไฟ | ใช้ตัดสินว่าต้องคุมเข้มแค่ไหน | key ที่ใช้ได้ทุกระบบ = blast radius ทั้งบริษัท | วัดแค่โอกาสพลาด ไม่วัดว่าพลาดแล้วเสียเท่าไร |
| microVM | VM ขนาดเล็กที่เริ่มเร็ว มี kernel ของตัวเอง เช่น Firecracker, Kata | ห้องพักที่มีประตูและกุญแจของตัวเอง ไม่ใช่แค่ฉากกั้น | แยกโค้ดที่ไม่น่าไว้ใจได้แข็งแรงกว่า container | E2B, Vercel Sandbox, AgentCore Code Interpreter ใช้ Firecracker | คิดว่า microVM แก้เรื่องเน็ตและสิทธิ์ให้เอง ซึ่งไม่ใช่ |
| gVisor | kernel แบบ user space ที่ดัก system call ของ container ก่อนถึง kernel จริง | พนักงานต้อนรับที่รับเรื่องแทน ไม่ให้แขกเดินเข้าห้องผู้บริหารเอง | แยกแข็งแรงขึ้นโดยยังใช้รูปแบบ container | GKE Agent Sandbox, Modal Sandboxes | บางโปรแกรมใช้ syscall ที่ไม่รองรับ (อนุมาน) |
| Ephemeral filesystem | ระบบไฟล์ที่ถูกทิ้งเมื่อจบงาน | กระดาษทดที่ทิ้งหลังสอบ | ไม่มีของค้างให้รั่วหรือเสียถาวร | ไฟล์ที่ agent สร้างหายเมื่อปิดกล่อง | ทิ้งผลลัพธ์ที่ต้องเก็บไปด้วย ต้องกำหนดทางส่งออก |
| Default-deny egress | ปิดการออกเครือข่ายทั้งหมดเป็นค่าตั้งต้น แล้วอนุญาตเป็นรายปลายทาง | ห้องสอบที่ห้ามโทรออก ยกเว้นเบอร์กรรมการ | กันข้อมูลถูกส่งออกแม้ agent ถูกหลอก | อนุญาตแค่ pypi และ API ภายใน | allowlist กว้างจนไม่มีความหมาย |

ศัพท์ที่มีอยู่แล้ว: [[glossary#Least privilege (สำหรับ agent)]] · [[glossary#Egress allowlist]] · [[glossary#Prompt injection]] · [[glossary#Excessive agency]] · [[glossary#Human-in-the-loop / Approval gate]] · [[glossary#Guardrail]] (เพิ่ม: sandbox คือฝั่งจำกัดผล guardrail คือฝั่งกันไม่ให้พลาด) · [[glossary#MCP (Model Context Protocol)]] (เพิ่ม: MCP tools ควรรันในกล่อง)

### ตรวจข้อเท็จจริง
สรุป (รายละเอียดในภาคผนวก): ระดับการแยกและเครื่องมือที่ภาพยกตัวอย่างส่วนใหญ่ตรงกับแหล่งของผู้ผลิต ตรวจ 8 รายการ ✅ 7 · ⚠️ 1 ข้อควรรู้: ตัวอย่างโค้ด Agno ในภาพเป็นแบบย่อ ค่าตั้งต้นของ E2BTools เปิดเครื่องมือหลายตัวรวมถึงอินเทอร์เน็ต ซึ่งขัดกับหลักข้อ 3–4 ของโพสต์เอง

### มุมวิพากษ์
- **เมื่อไม่จำเป็น:** agent ที่อ่านอย่างเดียวและไม่รันโค้ด (ถามตอบเอกสาร) ไม่ต้องใช้ microVM แต่ยังต้องคุมสิทธิ์อ่านข้อมูล
- **ข้อโต้แย้งที่แรงที่สุด:** ความเสียหายส่วนใหญ่ขององค์กรมาจาก API ที่ agent เรียกด้วยสิทธิ์จริง (เช่นสั่งโอนเงิน) ไม่ใช่โค้ดที่หลุดออกจากกล่อง sandbox ไม่ช่วยเรื่องนี้ ต้องใช้ decision rights และการอนุมัติ (ความเห็น)
- **ความเห็น vs หลักฐาน:** ลำดับความแข็งแรงของการแยกเป็นที่ยอมรับทั่วไป แต่ตัวเลขประสิทธิภาพ (cold start, overhead) ต่างกันตามผู้ให้บริการ ภาพไม่ได้ให้ตัวเลข
- **ผลประโยชน์ทับซ้อน:** บทความเปรียบเทียบ sandbox จำนวนมากเขียนโดยผู้ขายเอง (Modal, Vercel, Northflank) ระวังเวลาอ้าง

### AI fit
**คำตอบสั้น:** จำเป็น เมื่อ agent รันโค้ด เรียก shell หรือ browser หรือเขียนไฟล์ (ความเห็น)

| คำถาม | ถ้าใช่ |
|---|---|
| agent รันโค้ดที่โมเดลสร้างเองหรือผู้ใช้ส่งมา? | ต้อง sandbox ระดับ gVisor/microVM ขึ้นไป |
| agent ออกอินเทอร์เน็ตได้? | ต้อง default-deny egress |
| มี key หรือ token อยู่ใน environment ที่ agent เห็น? | ย้ายออก ใช้ token อายุสั้นผ่านตัวกลาง |
| การกระทำย้อนไม่ได้? | ต้องมีคนอนุมัติ ไม่ว่าจะมีกล่องหรือไม่ |
| งานต้องเก็บสถานะข้ามรอบ? | ต้องออกแบบ snapshot และทางส่งผลออก |

**สัญญาณเตือน:** agent รันบน laptop ของนักพัฒนาด้วยสิทธิ์เต็ม · log ไม่มีว่า agent เรียกอะไร · ไม่มีใครตอบได้ว่า agent ออกเน็ตไปไหนได้บ้าง

### จากหลักการสู่การปฏิบัติ
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง (รวมการไม่ทำ) | ตัวชี้วัด |
|---|---|---|---|
| กำหนดระดับการแยกตามประเภทงานของ agent | หัวหน้า platform/security | ไม่ทำ: โค้ดจาก LLM รันบนเครื่องจริง · ทำ: ต้นทุนและเวลาเพิ่ม | % ของ tool call ที่รันในกล่อง (ต้องวัด baseline ก่อน) |
| ย้ายความลับออกจาก environment ของ agent | เจ้าของ agent + security | ไม่ทำ: key รั่วครั้งเดียวกระทบทุกระบบ | จำนวน key อายุยาวที่ agent เข้าถึงได้ (ต้องวัด baseline ก่อน) |
| ตั้ง egress allowlist | ทีม network/platform | ไม่ทำ: ข้อมูลถูกส่งออกเมื่อถูกหลอก · ทำ: งานติดเพราะลืมเพิ่มปลายทาง | จำนวนปลายทางที่อนุญาต และจำนวนครั้งที่ถูกบล็อก |
| กำหนดรายการการกระทำที่ต้องให้คนอนุมัติ | เจ้าของกระบวนการธุรกิจ | ไม่ทำ: agent ทำสิ่งที่ย้อนไม่ได้ · ทำมากเกิน: คนกดผ่านโดยไม่อ่าน | เวลาอนุมัติ และ % ที่ถูกปฏิเสธ |

### คำถามสำหรับประชุมพรุ่งนี้
1. agent ตัวไหนของเรารันโค้ดหรือคำสั่งได้ และรันอยู่บนเครื่องอะไร
2. ถ้า agent ตัวนั้นถูก prompt injection ตอนนี้ มันส่งข้อมูลออกไปที่ไหนได้บ้าง
3. มี API key อายุยาวอยู่ในที่ที่ agent อ่านได้หรือไม่
4. การกระทำไหนของ agent ที่ย้อนกลับไม่ได้ และตอนนี้ใครอนุมัติ
5. ถ้าเกิดเหตุ เรามี log พอบอกได้ไหมว่า agent ทำอะไรไปบ้าง

### ตัวอย่างในองค์กรไทย (ตัวอย่างสมมติ)
บริษัทค้าปลีกให้ agent วิเคราะห์ไฟล์ยอดขายรายสาขาแล้วทำกราฟส่งผู้จัดการภาค
- **ก่อน:** agent รันบน VM ของทีม data ที่มี credential ของ data warehouse และออกเน็ตได้ทั้งหมด ไฟล์ CSV ที่มีคำสั่งแฝงอาจทำให้ agent ส่งข้อมูลออกหรือแก้ตารางได้
- **หลัง:** ไฟล์ถูกคัดลอกเข้า microVM แบบอ่านอย่างเดียว ไม่มี credential ในกล่อง ออกเน็ตไม่ได้ จำกัดเวลา 5 นาที ส่งออกได้แค่ไฟล์กราฟผ่านตัวตรวจ ถ้า agent ต้องเขียนกลับ warehouse ต้องผ่านผู้จัดการอนุมัติ
- **สิ่งที่วัด:** จำนวนครั้งที่ถูกบล็อก เวลาต่อรอบ ต้นทุนต่อรอบ เทียบกับก่อนทำ (ต้องวัด baseline ก่อน)

### เล่าต่อ
- **คนที่รัก:** เหมือนให้ลูกทดลองทำอาหารในครัวที่ปิดแก๊สหลักไว้ ให้ลองได้ แต่ไฟไม่ลามทั้งบ้าน
- **ทีม:** ก่อนเพิ่มเครื่องมือให้ agent ถามว่า ถ้ามันใช้เครื่องมือนี้ผิด จะเสียหายแค่ไหน แล้วจำกัดให้เท่านั้น
- **ผู้บริหาร:** sandbox คือประกันที่ทำให้เราให้ agent ทำงานจริงได้มากขึ้นโดยความเสี่ยงต่อครั้งมีเพดาน

### คำถามที่คนฟังอาจถาม + แนวตอบ
1. **container ไม่พอเหรอ?** → พอสำหรับโค้ดที่เราเขียนเองและไว้ใจ แต่โค้ดที่ LLM สร้างหรือผู้ใช้ส่งมา ควรใช้ขอบเขตที่แข็งกว่า เพราะ container แชร์ kernel กับเครื่องหลัก
2. **sandbox กัน prompt injection ได้ไหม?** → ไม่ได้ กันได้แค่ผล ยังต้องมีด่านตรวจและคนอนุมัติก่อนการกระทำที่ย้อนไม่ได้
3. **มันช้าลงและแพงขึ้นไหม?** → ช้าลงตอนเริ่มกล่องและมีค่า compute เพิ่ม ต้องเลือกระดับตามความเสี่ยง ตัวเลขจริงต่างกันตามผู้ให้บริการ ต้องลองวัดเอง
4. **เริ่มจากตรงไหน?** → ย้าย key ออกจาก environment ของ agent และปิดการออกเน็ต สองข้อนี้ลดความเสี่ยงได้มากโดยไม่ต้องเปลี่ยนโครงสร้างใหญ่ (ความเห็น)

## ทบทวนความจำ
1. sandbox ทำอะไร และไม่ทำอะไร → จำกัดว่าความผิดพลาดลามไปได้ไกลแค่ไหน ไม่ได้ทำให้ agent ฉลาดขึ้นและไม่แก้ prompt injection
2. container ต่างจาก microVM อย่างไร → container แชร์ kernel กับเครื่องหลัก microVM (Firecracker, Kata) มี kernel ของตัวเอง
3. วงหกขั้นในกล่องคือ → Plan → Check policy → Execute → Observe → Validate → Decide (Allow · Block · Escalate)
4. ความลับควรอยู่ที่ไหน → นอกกล่อง ใช้ token อายุสั้นที่จำกัดขอบเขต
5. สี่สิ่งที่ sandbox ไม่แก้ → secrets ในกล่อง · egress เปิด · prompt injection · repo/DB ที่เขียนได้

## เชื่อมโยง
- [[2026-12-01-ai-guardrails-working-layers]] — guardrail คือด่านกันไม่ให้พลาด sandbox คือกล่องจำกัดผลเมื่อพลาด action guardrail กับวงหกขั้นคือเรื่องเดียวกัน
- [[2026-11-23-zero-trust-ai-agents-reference]] — least privilege และ token อายุสั้นคือหลัก zero trust ที่ใช้กับ agent
- [[2026-11-16-ai-agent-reference-architecture]] — policy นอกโมเดล และลงมือแบบย้อนได้ ตรงกับ snapshot และ gate
- [[2026-11-17-enterprise-ai-data-leak-points]] — egress allowlist คือทางปิดจุดรั่วข้อมูล
- [[2026-11-30-ai-governance-vs-ai-control-plane]] — sandbox คือส่วน runtime control ของ control plane

---
- [[2026-12-01-what-is-agentic-ai-loop]] — ขั้น Act ที่รันโค้ดควรอยู่ในกล่องแยก
- [[2026-12-02-agentic-memory-short-long-term]] — sandbox ใน harness
- [[2026-12-02-judgement-work-agent-governance-controls]] — ด่านความปลอดภัยของ agent แบบละเอียด

## ภาคผนวก

### ข้อความจากภาพ
**หัว:** CONTAIN THE BLAST RADIUS · EXPLAINED · **Agentic Design Pattern: Sandbox** · How sandboxing lets AI agents run code, call tools and touch files safely.

**01 The end-to-end path** — request in, safe result out
User / App request → Policy & risk gate → AI agent plans → **SANDBOX** (isolated · ephemeral · observed) → Output validation → Safe result
- ในกล่องแถวบน: Isolation · Least privilege · Egress allowlist · Resource caps · Ephemeral FS · Snapshots
- EXECUTION LANE: Code runner · Browser · File system · Scoped APIs · MCP tools · Shell
- ใต้กล่อง: Tools live inside. Secrets stay outside.
- แถบล่าง: Monitoring & oversight (runs beside every step) · Logs & traces · Alerts · Audit trail · Human approval

**02 Inside the sandbox** — the same six checks on every action
1 Plan (Agent picks the next tool.) → 2 Check policy (Is this tool and host allowed?) → 3 Execute (Runs in the box, scoped access.) → 4 Observe (Capture output and side effects.) → 5 Validate (Schema and safety checks.) → 6 Decide (Allow, block or escalate.)
- Allow — Safe and in policy: return the result · Block — Stop, discard, roll back · Escalate — High risk or unclear: ask a human

**03 Pick your isolation level**
| ระดับ | คำอธิบาย | ด้านขวา |
|---|---|---|
| Container | runc, shared kernel | fast, weakest boundary |
| gVisor | user-space kernel | syscalls intercepted |
| microVM | Firecracker, Kata | own guest kernel |
| Full VM | dedicated host | strongest, slowest |
แถบล่าง: stronger isolation → more cold-start and overhead

**04 What a sandbox won't fix**
Secrets mounted inside → Short-lived scoped tokens · Open internet egress → Default-deny, allowlist hosts · Prompt injection → Gate irreversible actions · Writable repo or prod DB → Read-only mounts + snapshots

**05 Try it: Agno agent + E2B sandbox** — `pip install agno e2b-code-interpreter openai`
โค้ด (เรียบเรียง): สร้าง Agent ด้วย OpenAIChat(id="gpt-4o"), tools=[E2BTools(timeout=300)] (คอมเมนต์: code runs in a microVM), instructions ให้รันทุกสคริปต์ในกล่อง แล้วสั่ง "Load sales.csv, plot monthly revenue" · หน้าต่าง terminal · sample run ว่างเปล่า

**06 Tools that do this today**
E2B (Firecracker) · Daytona · Modal Sandboxes (gVisor) · Vercel Sandbox · Cloudflare Sandbox SDK · AWS AgentCore Code Interpreter · Azure dynamic sessions · K8s / GKE Agent Sandbox · Blaxel · Northflank · gVisor · Kata · Firecracker (runtimes) · Anthropic sandbox-runtime · Docker Sandboxes · smolagents · OpenHands · AutoGen (executors)

**ท้าย:** Without a sandbox, a bad tool call hits prod. With one, it hits a disposable box. · @ashishpatel2604

### โครงสร้างภาพ
- ประเภท: เส้นทางขั้นตอน (01) + วงในกล่อง (02) + เปรียบเทียบแบบแกน (03) + ปัญหา→ทางแก้ (04) + ตัวอย่างโค้ด (05) + รายชื่อเครื่องมือ (06)
- เส้นทางอ่าน: บนลงล่าง จากภาพใหญ่ (คำขอถึงผล) → ข้างในกล่อง → เลือกกล่อง → ขีดจำกัด → ลองทำ → เครื่องมือ
- สี: ฟ้า = sandbox/การแยก · เขียว = allow/ปลอดภัย · แดง = block/ปัญหา · ส้ม = escalate/คน · หัวเรื่องไล่สีม่วง-ส้มที่คำว่า Sandbox
- ข้อความหลักอยู่ที่ประโยคท้ายภาพ: พลาดแล้วโดนกล่องที่ทิ้งได้ ไม่ใช่ production
- ภาพเพิ่มจากโพสต์: แผนผังว่า sandbox อยู่ตรงไหนในเส้นทาง และสี่สิ่งที่ sandbox ไม่แก้ ซึ่งโพสต์ไม่ได้พูด

### ตรวจข้อเท็จจริง (ตาราง)
| ข้ออ้าง | ผล | แหล่ง (ประเภท) |
|---|---|---|
| GKE Agent Sandbox มีอยู่จริง สร้างบน gVisor | ✅ ยืนยัน — ประกาศ KubeCon NA 11 พ.ย. 2025 เป็นโปรเจกต์ Kubernetes SIG Apps รองรับ gVisor และ Kata | [GKE docs](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/agent-sandbox) · [Google Cloud blog](https://cloud.google.com/blog/products/containers-kubernetes/agentic-ai-on-kubernetes-and-gke/) (ผู้ผลิต) |
| Anthropic sandbox-runtime | ✅ ยืนยัน — โอเพนซอร์ส ใช้ Seatbelt (macOS) และ bubblewrap (Linux) เป็นการแยกระดับ OS ไม่ใช่ VM สถานะ research preview | [GitHub](https://github.com/anthropic-experimental/sandbox-runtime) · [Claude Code docs](https://code.claude.com/docs/en/sandboxing) (ผู้ผลิต) |
| E2B ใช้ Firecracker | ✅ ยืนยัน (แหล่งเปรียบเทียบหลายแห่ง) | [Vercel KB](https://vercel.com/kb/guide/vercel-sandbox-vs-e2b) (คู่แข่ง) |
| Modal Sandboxes ใช้ gVisor | ✅ ยืนยัน — แต่ Modal เองระบุว่ามี VM sandbox ด้วย | [Modal](https://modal.com/resources/best-microvm-sandboxes-ai-code-execution) (ผู้ผลิต) |
| Vercel Sandbox | ✅ ยืนยัน — แต่ละกล่องเป็น Firecracker microVM | [Vercel](https://vercel.com/i/gvisor-vs-microvms) (ผู้ผลิต) |
| AWS AgentCore Code Interpreter | ✅ ยืนยัน — แต่ละ session ใน microVM แยก AgentCore GA 13 ต.ค. 2025 timeout ตั้งต้น 900 วินาที | [AWS docs](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-session-characteristics.html) · [AWS blog](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-agentcore-is-now-generally-available) (ผู้ผลิต) |
| Azure dynamic sessions | ✅ ยืนยัน — Azure Container Apps dynamic sessions แยกด้วย Hyper-V sandbox ต่อ session | [Microsoft Learn](https://learn.microsoft.com/azure/container-apps/sessions) (ผู้ผลิต) |
| ตัวอย่างโค้ด Agno + E2BTools | ⚠️ ใช้ได้เป็นแนวคิด แต่ย่อเกิน — เอกสาร E2B เตือนว่าถ้าไม่ระบุ E2BTools อาจเปิดเครื่องมือรันโค้ด ไฟล์ คำสั่ง และอินเทอร์เน็ต แนะนำ `include_tools` และ `allow_internet_access: False` พารามิเตอร์ต่างกันระหว่าง v1 กับปัจจุบัน | [E2B docs](https://docs.e2b.dev/agents/agno) · [Agno docs](https://docs.agno.com/tools/toolkits/others/e2b) (ผู้ผลิต) |

เพิ่มเติม: Docker Sandboxes ใช้ microVM ต่อ agent (ประกาศ ม.ค. 2026) และมี Cloud Sandboxes (ก.ย. 2026) ตามข่าวของ Docker เอง ([Docker](https://www.docker.com/blog/docker-sandboxes-run-claude-code-and-other-coding-agents/)) · Daytona, Cloudflare Sandbox SDK, Blaxel, Northflank, smolagents, OpenHands, AutoGen ยังไม่ได้ตรวจสถานะรายตัวในรอบนี้ (⚠️)

### โพสต์ประกอบ (เรียบเรียง)
agent รันโค้ด เข้าไฟล์ เรียก API และเปิดเบราว์เซอร์ได้แล้ว prompt injection ครั้งเดียว คำสั่งผิดครั้งเดียว หรือ key รั่วครั้งเดียวก็พอให้เกิดเหตุ sandbox ไม่ทำให้ agent ฉลาดขึ้น แต่กำหนดว่าความผิดพลาดไปได้ไกลแค่ไหน ผู้เขียนเสนอ 8 แนวปฏิบัติ (ดูตารางด้านบน) และวงหกขั้นต่อทุกการกระทำ ปิดด้วยว่าเป้าหมายคือจำกัดความเสียหาย ไม่ใช่จำกัดสิ่งที่ agent ทำได้ แล้วถามว่าผู้อ่านรันโค้ดของ agent ใน container, gVisor หรือ microVM อยู่
