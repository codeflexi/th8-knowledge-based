---
title: Hub — Banking
type: hub
updated: 2026-12-15
tags: [#hub, #banking]
---

# Hub — Banking

**Thought Machine Vault · EA + System architecture:** [2026-12-08-thought-machine-vault-architecture.html](../assets/2026-12-08-thought-machine-vault-architecture.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/2026-12-08-thought-machine-vault-architecture.html)

**หัวข้อนี้คืออะไร:** ธนาคารทำงานยังไง ทั้งเงิน กฎ คน และระบบ ใช้เตรียมสัมภาษณ์และคุยงานกับลูกค้าธนาคาร

**Infographic:** [banking-infographic.html](../assets/banking-infographic.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

**Capability map ธนาคารในเอเชีย L1–L4:** [asia-bank-capability-map-l1-l4.html](../assets/asia-bank-capability-map-l1-l4.html) · [CSV](../assets/asia-bank-capability-map-l1-l4.csv) · [JSON](../assets/asia-bank-capability-map-l1-l4.json) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/asia-bank-capability-map-l1-l4.html) — ร่างของเราเอง (ตัวอย่าง) 8 L1 · 34 L2 · 90 L3 · 287 L4 · ป้ายช่องทาง Mobile / Open API / Ops Portal / AI Agent / Thought Machine Vault · ป้าย BOT + ตารางเกณฑ์ ธปท. 18 เรื่อง (อัปเดต 2026-12-04)

## ภาพรวมจากทุกโน้ตในหัวข้อนี้
```
เงิน (ส่วนต่าง) → กฎ (ทุน + สภาพคล่อง + พฤติกรรม) → ระบบและคน (core banking + three lines)
```
**คำช่วยจำของทั้งหัวข้อ:** "ส่วนต่าง · กันพังสองทาง · ระบบห้ามล่ม"

## ลำดับการอ่านที่แนะนำ
1. [[2026-11-11-how-a-bank-works-interview]] — แผนที่ธนาคารทั้งภาพ พร้อมตารางเทียบคำอินเดีย/สากลกับไทย และคำถามสัมภาษณ์
2. [[2026-11-11-integration-architecture-design-for-failure]] — payments และ core banking ต้องออกแบบทางพัง: idempotency, reconciliation
3. [[2026-11-12-ai-governance-raci-who-owns-ai]] — AI ในธนาคาร: RACI + three lines + แนวทาง AI ของ ธปท.
- [[2026-12-02-agentic-banking-8-layers-skills-vs-mcp]] — แปดชั้นของ agent ในธนาคาร และ Skills สอน MCP เชื่อม (ตัวอย่างสไลด์พอร์ต SME)
- [[2026-12-03-core-banking-to-ai-first-banking]] — จาก Core Banking สู่ AI-First Banking: ห้าขั้น monolith → API-first → microservices → event-driven → AI-first โดย ledger ยังเป็นตัวจริง
- [[2026-12-14-probabilistic-ai-deterministic-world]] — AI คิด กติกาคุม core banking ทำ: สามชั้นสำหรับงานเงิน
- [[2026-12-15-core-banking-ea-strategy]] — Core banking modernization ผ่าน EA — อะไรอยู่ใน core อะไรย้ายออก
- [[2026-12-15-banking-api-platform]] — Banking API platform — ข้างหลัง gateway มีอะไร และพร้อมให้ agent เรียกไหม

## ศัพท์หลักของหัวข้อนี้
[[glossary#Basel III / CET1 ratio]] · [[glossary#Risk-weighted assets (RWA)]] · [[glossary#LCR / NSFR]] · [[glossary#Net interest income (NII)]] · [[glossary#ALCO / ALM]] · [[glossary#Three lines model]] · [[glossary#Core banking system]] · [[glossary#KYC / AML]]

## คำถามที่ยังค้าง
- กฎ virtual bank ของไทยต่างจากธนาคารพาณิชย์ตรงไหน
- ธปท. มีแนวทางการใช้ AI ในสถาบันการเงินอย่างไร

## หัวข้อที่เกี่ยวข้อง
[[hub-enterprise-architecture]] · [[hub-ai-adoption]] · [[hub-my-positioning]]
- [Thought Machine Vault · แผนที่ interactive](../assets/thought-machine-vault-architecture-map.html) — กดดูแต่ละชั้น ไล่โอนพร้อมเพย์ ฿500 ผ่าน Vault (2026-12-08) · [ลิงก์](https://codeflexi.github.io/th8-knowledge-based/assets/thought-machine-vault-architecture-map.html)
