---
title: Cards capability (ละเอียด) และ mapping กับ Thought Machine Vault (ร่าง · ตัวอย่าง)
industry: Banking — ธุรกิจบัตรของธนาคารพาณิชย์ไทย (เครดิต เดบิต พรีเพด)
created: 2026-12-03
status: draft (ตัวอย่าง) — capability ร่างเอง · mapping อิงหน้าเว็บสาธารณะของ Thought Machine ยังไม่ได้ยืนยันกับผู้ขาย
tags: [#capability-map, #banking, #cards, #core-banking, #thought-machine]
---

# Cards — capability ละเอียด และ mapping กับ Thought Machine

**Infographic:** [banking-cards-thought-machine-infographic.html](../../assets/banking-cards-thought-machine-infographic.html) (เปิดในเบราว์เซอร์) · [เวอร์ชันออนไลน์](https://codeflexi.github.io/th8-knowledge-based/assets/banking-cards-thought-machine-infographic.html)

> ขยาย **C3 Card Management** ใน [banking-l1-l3.md](banking-l1-l3.md) ให้ลึกถึงระดับกิจกรรม แล้วเทียบว่า Thought Machine (Vault Core และ Vault Payments) ครอบคลุมตรงไหน และตรงไหนต้องใช้ระบบอื่น พื้นหลังเรื่องแนวคิด ledger + smart contract อยู่ในโน้ต [[2026-11-30-ledger-core-erp-thought-machine]]

**สรุปสั้น:** Vault Core ทำหน้าที่เป็น **สมุดบัญชีและกติกาของผลิตภัณฑ์บัตร** ได้ดี ได้แก่ ยอดแยกตามประเภท ดอกเบี้ย รอบบัญชี statement และลำดับตัดชำระ ส่วน Vault Payments ทำ **การออกบัตรและประมวลผล** บนเครือข่าย Mastercard (ยุโรป สหรัฐ) และ Visa debit (สหรัฐ) ตามที่หน้าเว็บระบุ งานบัตรที่เหลือ เช่น อนุมัติวงเงิน ตรวจทุจริต ข้อโต้แย้งรายการ คะแนนสะสม และติดตามหนี้ ยังต้องใช้ระบบอื่นหรือพาร์ทเนอร์ **สำหรับธนาคารไทย ยังไม่พบหลักฐานว่า Vault Payments เชื่อมเครือข่ายในไทยได้** จึงน่าจะต้องใช้ Vault Core คู่กับ issuer processor เดิม (อนุมาน)

## 1. ขอบเขตและกติกา
- **ครอบคลุม:** บัตรเครดิต บัตรเดบิต บัตรพรีเพด บัตรเสมือน บัตรผ่อน (BNPL หรือแบ่งจ่าย)
- **ไม่รวม:** การรับบัตรที่ร้านค้า (E4 Merchant Acquiring) เพราะเป็นอีกฝั่งของธุรกรรม
- **ใช้ร่วมกับ L2 อื่น:** อ้างอิงด้วยรหัสเดิม ไม่สร้างซ้ำ
  - D1 Loan Origination — อนุมัติบัตรเครดิตและวงเงิน
  - B4.3 Dispute & chargeback handling — ข้อโต้แย้งรายการ
  - G2.3 Fraud & mule account detection — ทุจริตบัตร
  - D4 Collections & Recovery — ติดตามหนี้บัตร
  - E2 Clearing & Settlement — ชำระดุลกับเครือข่ายบัตร
- **รหัส:** L3 ใช้ C3.n (C3.1–C3.5 มีอยู่แล้ว เพิ่ม C3.6–C3.11) และ L4 ใช้ C3.n.m

## 2. Capability ของบัตร: L3 → L4
| L3 | Capability | ชื่อไทย | L4 (กิจกรรม) |
|---|---|---|---|
| C3.6 | Card Product & Pricing Definition | กำหนดผลิตภัณฑ์และราคาบัตร | C3.6.1 Product parameter setup (ประเภทยอด อัตรา ค่าธรรมเนียม) · C3.6.2 Promotional rate setup (เช่น 0% แบ่งจ่าย) · C3.6.3 Product version & change control · C3.6.4 Product simulation before launch |
| C3.1 | Card Issuance & Lifecycle | ออกบัตรและวงจรชีวิตบัตร | C3.1.1 Card programme & BIN management · C3.1.2 Card personalisation & delivery · C3.1.3 Activation & PIN management · C3.1.4 Renewal, replacement & reissue · C3.1.5 Card closure |
| C3.10 | Tokenisation & Digital Wallets | บัตรบนมือถือและ token | C3.10.1 Virtual card issuance · C3.10.2 Network tokenisation · C3.10.3 Wallet provisioning (Apple Pay, Google Pay) · C3.10.4 Token lifecycle |
| C3.11 | Card Controls | ให้ลูกค้าคุมบัตรเอง | C3.11.1 Freeze / unfreeze · C3.11.2 Spending limits by channel · C3.11.3 Channel toggles (ต่างประเทศ ออนไลน์ ATM) · C3.11.4 Transaction alerts |
| C3.2 | Card Authorisation | อนุมัติรายการบัตร | C3.2.1 Authorisation decision (ยอดพอ วงเงินพอ บัตรใช้ได้) · C3.2.2 Authorisation hold & release · C3.2.3 Stand-in processing เมื่อระบบหลักล่ม · C3.2.4 Strong customer authentication (3-D Secure) |
| C3.7 | Transaction Posting & Balance Buckets | ลงรายการและแยกยอดตามประเภท | C3.7.1 Clearing match to authorisation · C3.7.2 Balance bucket posting (ซื้อของ เบิกเงินสด โอนยอด แบ่งจ่าย) · C3.7.3 Instalment plan conversion · C3.7.4 Foreign currency conversion & markup |
| C3.3 | Credit Limit Management | บริหารวงเงิน | C3.3.1 Initial limit (ผลจาก D1) · C3.3.2 Temporary limit increase · C3.3.3 Limit review (ขึ้นหรือลดวงเงิน) · C3.3.4 Over-limit handling |
| C3.5 | Card Billing & Statement | รอบบัญชีและใบแจ้งยอด | C3.5.1 Billing cycle & due date · C3.5.2 Interest calculation by bucket & grace period · C3.5.3 Fee assessment (ค่าธรรมเนียมรายปี ล่าช้า เบิกเงินสด) · C3.5.4 Minimum payment calculation · C3.5.5 Statement generation & delivery |
| C3.8 | Card Repayment & Allocation | รับชำระและตัดยอด | C3.8.1 Repayment receipt (ตัดบัญชีอัตโนมัติ PromptPay เคาน์เตอร์) · C3.8.2 Payment allocation hierarchy · C3.8.3 Overpayment & refund handling |
| C3.4 | Card Rewards | คะแนนและสิทธิประโยชน์ | C3.4.1 Earn rule management · C3.4.2 Points ledger · C3.4.3 Redemption & partner settlement · C3.4.4 Cashback posting |
| C3.9 | Scheme Clearing & Settlement | ชำระดุลกับเครือข่ายบัตร | C3.9.1 Clearing file processing · C3.9.2 Interchange & scheme fee calculation · C3.9.3 Scheme settlement reconciliation · C3.9.4 Network compliance & certification |
| (B4.3) | Card Disputes & Chargebacks | ข้อโต้แย้งรายการบัตร | ใช้ B4.3 · L4: dispute intake · provisional credit · chargeback filing · representment & arbitration |
| (G2.3) | Card Fraud Management | ป้องกันทุจริตบัตร | ใช้ G2.3 · L4: real-time fraud scoring at authorisation · case review · card block & reissue |
| (D4) | Card Collections | ติดตามหนี้บัตร | ใช้ D4 · L4: delinquency bucket (30/60/90 วัน) · card blocking on delinquency · debt restructuring · charge-off |

รวมเป็น 11 L3 ใน C3 และ L3 จาก L2 อื่นอีก 3 รายการ L4 ทุกรายการเป็น **(ตัวอย่าง)**

## 3. Mapping กับ Thought Machine
**สัญลักษณ์:**
- ● หน้าเว็บระบุว่าทำได้
- ◐ ทำได้ด้วยการเขียน smart contract หรือตั้งค่าเอง (อนุมาน) หน้าเว็บไม่ได้ระบุตรง ๆ
- ○ ไม่อยู่ใน Vault ต้องใช้ระบบอื่น
- ? หน้าเว็บไม่ได้พูดถึง ต้องถามผู้ขาย

| Capability | Vault Core | Vault Payments | ระบบอื่นที่ต้องมี | หลักฐาน |
|---|---|---|---|---|
| C3.6 Product & pricing | ● smart contract มีเวอร์ชัน · ◐ จำลองก่อนออก | – | – | หน้า credit cards · [ledger-core note](../../notes/2026-11-30-ledger-core-erp-thought-machine.md) |
| C3.6.2 Promotional rate | ● "promotional interest rates" | – | – | หน้า credit cards |
| C3.1 Issuance & lifecycle | – | ● programme, BIN, renewal, replacement · ○ ผลิตบัตรใช้ "personalisation bureau" ภายนอก | โรงพิมพ์และจัดส่งบัตร | หน้า card issuing |
| C3.1.3 PIN | – | ? | HSM และระบบ PIN | ไม่พบในแหล่ง |
| C3.10 Tokenisation & wallets | – | ● network token, Apple Pay, Google Pay | – | หน้า card issuing |
| C3.11 Card controls | – | ● freeze/unfreeze, spend limit, channel toggle | – | หน้า card issuing |
| C3.2 Authorisation | ● ledger รับ authorisation และ hold แบบ real-time | ● บนเครือข่ายที่รองรับ · ? stand-in | issuer processor (ถ้าไม่ใช้ Vault Payments) | หน้า credit cards · หน้า card issuing |
| C3.2.4 3-D Secure | – | ● "natively enable 3D Secure" | – | blog ก.ย. 2025 |
| C3.7 Posting & buckets | ● cash advance, balance transfer, ยอดแยกตามประเภท | – | – | หน้า credit cards |
| C3.7.3 Instalment / BNPL | ● "multi-loan architecture" แบ่งจ่ายเป็นบัญชีย่อย | ● BNPL ผูกกับ ledger | – | หน้า credit cards · หน้า card issuing |
| C3.3 Credit limit | ◐ เขียนใน contract | ● dynamic spend limit | D1 ระบบพิจารณาสินเชื่อ + NCB | หน้าเว็บไม่ระบุคำว่า credit limit ตรง ๆ |
| C3.5.1–2 Billing, interest, grace | ● billing cycle, grace period | – | – | หน้า credit cards |
| C3.5.3–4 Fees, minimum payment | ◐ เขียนใน contract | – | ต้องตั้งตามกติกา ธปท. ล่าสุด | ไม่พบในหน้าเว็บ |
| C3.5.5 Statement | ● "automated statement generation" (สร้างข้อมูล) | – | ระบบจัดรูปแบบและส่ง e-statement (อนุมาน) | หน้า credit cards |
| C3.8.2 Payment allocation | ● "granular payback priority rules" | – | – | หน้า credit cards |
| C3.8.1 Repayment receipt | ● รับ posting | ◐ payments hub | ช่องทางรับชำระในไทย (PromptPay, bill payment) | อนุมาน |
| C3.4 Rewards | ◐ ledger คะแนนเขียนเป็น contract ได้ (อนุมาน) | – | loyalty engine และ catalogue ของรางวัล | ไม่พบในแหล่ง |
| C3.9 Scheme clearing & settlement | ● ลงยอด | ? | ระบบ reconcile กับเครือข่าย | ไม่พบในแหล่ง |
| B4.3 Disputes & chargebacks | ◐ ลง provisional credit | ? | ระบบจัดการ dispute | ไม่พบในแหล่ง |
| G2.3 Card fraud | – | ○ blog บอกว่าเชื่อมกับ "AML or fraud vendors" ภายนอก | ระบบตรวจทุจริต real-time | blog ก.ย. 2025 |
| D4 Collections | ◐ delinquency bucket ใน contract | – | ระบบติดตามหนี้ · ทีม collection | ไม่พบในแหล่ง |
| D1 Credit decision | ○ | ○ | ระบบพิจารณาสินเชื่อ + NCB | – |

## 4. สองแบบที่ธนาคารไทยน่าจะเลือก (อนุมาน)
**แบบ A — Vault Core เป็นสมุดบัญชีบัตร + issuer processor เดิม** (ใกล้ความจริงกว่าสำหรับไทย)
- issuer processor เดิมรับ authorisation จากเครือข่าย แล้วส่ง posting เข้า Vault Core
- Vault Core เก็บยอด คิดดอกเบี้ย ออก statement และตัดชำระ ตามกติกาใน smart contract
- เปลี่ยนเฉพาะส่วนที่มักติดที่สุดของบัตรเครดิตเดิม คือกติกาผลิตภัณฑ์และโปรโมชัน
- ต้องออกแบบ reconciliation ระหว่าง processor กับ ledger ให้ชัด (โยงกับโน้ต [[2026-11-11-integration-architecture-design-for-failure]])

**แบบ B — Vault Core + Vault Payments ทั้งชุด**
- ใช้ได้เมื่อเครือข่ายที่ต้องใช้อยู่ในรายการที่รองรับ หน้าเว็บระบุเพียง Mastercard ในยุโรปและสหรัฐ กับ Visa Debit Processing Services ในสหรัฐ
- ยังไม่พบการรองรับเครือข่ายที่ใช้มากในไทย เช่น บัตรเดบิตในประเทศ UnionPay หรือ JCB ⚠️ ต้องถาม Thought Machine โดยตรง

**ตัวอย่างลูกค้าที่เปิดเผย:** Curve Credit ใช้ Vault Core ทำผลิตภัณฑ์สินเชื่อ ([case study](https://thoughtmachine.net/case-studies/curve-credit)) และ Payset ใช้ทั้ง Vault Core และ Vault Payments ออกบัตรเสมือน (จากรายงานวิจัย ledger core) ทั้งสองรายไม่ใช่ธนาคารในเอเชีย

## 5. ได้อะไรจากแนวคิด ledger + contract ในธุรกิจบัตร (ความเห็น)
- **โปรโมชันออกเร็วและตรวจย้อนได้:** โปร 0% แบ่งจ่าย หรือดอกเบี้ยพิเศษเป็น contract เวอร์ชันใหม่ ไม่ต้องแก้ core และยอดในอดีตไม่ถูกแตะ
- **ลำดับตัดชำระและดอกเบี้ยแยกตามประเภทยอด** ซึ่งเป็นจุดที่ข้อร้องเรียนเรื่องบัตรเกิดบ่อย เขียนเป็นกติกาเดียวที่ทดสอบได้
- **Agent เสนอ contract ตัดสิน:** agent ช่วยเสนอวงเงินชั่วคราวหรือแผนผ่อนให้ลูกค้าได้ แต่ contract เป็นตัวตรวจว่าเกินเพดานหรือขัดกติกาไหม ถ้าจะให้ agent ทำเอง ต้องทำ agent-control-design ก่อน

## 6. ต้องถาม Thought Machine
1. รองรับเครือข่ายบัตรและบัตรเดบิตในประเทศของไทยไหม และมีแผนในเอเชียตะวันออกเฉียงใต้เมื่อไร
2. มี contract สำเร็จรูปสำหรับบัตรเครดิต (ค่าธรรมเนียม ขั้นต่ำ ค้างชำระ ตัดหนี้สูญ) หรือต้องเขียนเองทั้งหมด
3. Vault Payments ทำ stand-in processing, PIN, chargeback และ scheme reconciliation เองไหม
4. มีธนาคารใดในเอเชียที่ใช้ Vault ทำบัตรเครดิตแล้วบ้าง
5. แนวทาง integration กับ issuer processor เดิม (แบบ A)

## 7. ต้องตรวจในบริบทไทย
- กติกาบัตรเครดิตของ ธปท. ล่าสุด ได้แก่ เพดานดอกเบี้ย ขั้นต่ำการชำระ และเกณฑ์รายได้ ร่างนี้ไม่ใส่ตัวเลข เพราะยังไม่ได้ตรวจฉบับล่าสุด
- เครือข่ายบัตรในประเทศ และข้อกำหนดการประมวลผลรายการในประเทศ
- การใช้ cloud ของธนาคารตามแนวทางของ ธปท.

## แหล่ง (อ่านเมื่อ 2026-12-03)
- Thought Machine, [Vault Core — credit cards and BNPL](https://www.thoughtmachine.net/vault-core/credit-cards-and-bnpl) (ไม่ระบุวันที่)
- Thought Machine, [Vault Payments — card issuing and processing](https://www.thoughtmachine.net/vault-payments/card-issuing-and-processing) (ไม่ระบุวันที่)
- Thought Machine blog, [The modern payments platform engineered for efficiency](https://www.thoughtmachine.net/blog/the-modern-payments-platform-engineered-for-efficiency) (11 ก.ย. 2025)
- Thought Machine, [Vault Payments launch](https://www.thoughtmachine.net/press-releases/vault-payments) (มิ.ย. 2022) · Mastercard, [Mastercard and Thought Machine](https://newsroom.mastercard.com/news/europe/en/newsroom/press-releases/en/2024/mastercard-thought-machine) (2024)
- Thought Machine, [Curve Credit case study](https://thoughtmachine.net/case-studies/curve-credit)
- รายงานในเครื่อง: `reports/ERP แบบ ledger core ในตลาด.md` (โปรเจกต์ langchain-update)
- ทั้งหมดเป็นข้อมูลจากผู้ขาย เอกสารนักพัฒนาตัวจริงเปิดเฉพาะ partner
