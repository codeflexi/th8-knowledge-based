---
title: Hub — System Design
type: hub
updated: 2026-12-16
tags: [#hub, #system-design]
---

# Hub — System Design

**หัวข้อนี้คืออะไร:** ออกแบบระบบให้ทำงานถูกต้องตอนที่บางส่วนพัง และเลือกเครื่องมือจากวิธีใช้ข้อมูลจริง

**Infographic:** [system-design-infographic.html](../assets/system-design-infographic.html) · เวอร์ชันออนไลน์ (ลิงก์ artifact ส่วนตัวไม่เผยแพร่)

## ภาพรวมจากทุกโน้ตในหัวข้อนี้
```
เลือกทางเชื่อม / เลือกโครงสร้างจาก access pattern → ออกแบบทางพัง (หาย ซ้ำ พังครึ่งทาง) → ตามรอยได้
```
**คำช่วยจำของทั้งหัวข้อ:** "ถามวิธีใช้ก่อน · ออกแบบทางพัง · ตามรอยได้"

## ลำดับการอ่านที่แนะนำ
1. [[2026-11-11-integration-architecture-design-for-failure]] — เชื่อมระบบ: idempotency, DLQ, saga, correlation ID
2. [[2026-11-11-redis-ten-use-cases]] — Redis 10 งาน และข้อจำกัดของแต่ละงาน
3. [[2026-11-11-multi-agent-orchestration-vs-swarm]] — coordination ของ AI agent: trade-off เดียวกับ orchestration vs choreography
4. [[2026-11-12-ai-agent-context-types]] — ออกแบบ context ของ agent: least privilege, TTL ของความจำ, context rot
5. [[2026-11-16-newsroom-multi-agent-architecture]] — multi-agent แบบกองบรรณาธิการ: guardrail · critic วีโต้ได้ · governor คุมงบและรอบ
6. [[2026-11-16-ai-agent-reference-architecture]] — reference architecture ของ agent: 6 ส่วน 7 ชั้น tool gateway · idempotency · rollback · trace
7. [[2026-11-16-levi-strauss-17-agents-sdlc]] — agentic SDLC: orchestration + 17 specialists + quality gates (security ท้ายสุด) + agent เป็น markdown ผ่าน PR
- [[2026-11-17-event-driven-architecture-tech-lead]] — Event-driven architecture: ลดการพึ่งพา ออกแบบทางพัง และวินัยของ event
- [[2026-11-20-enterprise-ai-gateway-architecture]] — Enterprise AI gateway — control plane กลางของโมเดล และ agent gateway สำหรับเครื่องมือ
- [[2026-11-20-enterprise-agentops-security-observability-governance]] — AgentOps: agent คิดได้กว้าง แต่ลงมือได้เฉพาะในขอบเขตที่ตรวจแล้ว (security · observability · governance)
- [[2026-11-20-ai-agent-cost-context-engineering]] — ต้นทุน agent มาจากบริบทที่ส่งซ้ำทุกรอบ ลดด้วย context engineering 6 ตัว แล้ววัดต่องานที่สำเร็จ
- [[2026-11-23-kafka-llm-event-driven-backbone]] — - [[2026-11-23-kafka-llm-event-driven-backbone]] — Kafka เป็นแกน event-driven ของ AI: partition, consumer group, replay, DLQ, fan-out, event sourcing และเมื่อไรไม่ควรใช้
- [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — - [[2026-11-23-seven-layer-enterprise-ai-agent-architecture]] — สถาปัตยกรรม AI agent 7 ชั้น ตัวอย่าง agent จัดซื้อ และสถานะเครื่องมือที่ตรวจแล้ว
- [[2026-12-04-seven-cloud-native-patterns]] — 7 รูปแบบ cloud native และวิธีเลือกเริ่มจากปัญหาใหญ่สุด
- [[2026-12-13-seven-cloud-architecture-patterns]] — 7 รูปแบบสถาปัตยกรรมคลาวด์ — เลือกตามปัญหา
- [[2026-12-14-eight-caching-strategies]] — Caching แปดแบบ: cache-aside, read-through, refresh-ahead, write-through/back/around, TTL, LRU
- [[2026-12-16-ot-security-ai-without-replacing-equipment]] — OT security ด้วย AI แบบ passive: เริ่มโรงงานเดียว ตรวจผล แล้วขยาย

## ศัพท์หลักของหัวข้อนี้
[[glossary#Idempotency]] · [[glossary#Dead-letter queue (DLQ)]] · [[glossary#Saga / Compensating transaction]] · [[glossary#Correlation ID]] · [[glossary#TTL (Time to live)]] · [[glossary#Distributed lock / Fencing token]] · [[glossary#Redis Streams / Consumer group]]

## คำถามที่ยังค้าง
- เมื่อไหร่ควรใช้ Redis Streams เมื่อไหร่ควรใช้ Kafka หรือ Service Bus
- Redis หรือ Valkey สำหรับองค์กรไทย ต้องดูเรื่องใบอนุญาตและบริการบนคลาวด์

## หัวข้อที่เกี่ยวข้อง
[[hub-data-platform]] · [[hub-enterprise-architecture]] · [[hub-banking]] · [[hub-ai-adoption]] · [[hub-my-positioning]]
