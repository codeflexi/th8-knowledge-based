---
title: ตัวอย่าง end-to-end การขาย — จาก Bronze ถึงคำถามของ AI และตัวตรวจความพร้อม
source: ตัวอย่างที่สร้างในคลัง — ../examples/sales-e2e/ (ข้อมูลสมมติ, DuckDB)
source_date: 2026-11-12
captured: 2026-11-12
type: example
tags: [#data-architecture, #example, #medallion, #star-schema, #semantic-layer, #AI-ready-data]
related: [[2026-11-12-modern-data-platform-meaning-layers]], [[2026-11-11-medallion-gold-layer-use-case]], [[2026-11-12-context-ontology-semantic-layer]], [[2026-11-12-ai-agent-context-types]], [[2026-11-12-databricks-medallion-architecture-guide]], [[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]], [[2026-11-17-self-service-data-platform-ai-agents]], [[2026-11-17-medallion-architecture-three-infographics]]
---

# ตัวอย่าง end-to-end การขาย — จาก Bronze ถึงคำถามของ AI และตัวตรวจความพร้อม

<!-- ═══ ชั้น 1: สรุปหน้าเดียว ═══ -->
## สรุปหน้าเดียว

**แก่นในประโยคเดียว:** ตัวอย่างเชนค้าปลีกสมมติที่ขายผ่านหน้าร้าน เว็บ และ marketplace ถูกสร้างครบทุกชั้นแล้วตรวจด้วยสคริปต์ รอบแรก Silver และ Gold ผ่านหมด แต่ขาด 11 จุดที่เจ้าของ metric, สูตรเก่าใน dashboard และ catalog รอบสองเติมครบจนผ่าน 99/99 — สิ่งที่ต้องทำเพิ่มคือการตัดสินใจของคน ไม่ใช่การเขียนโค้ด

**ผลตรวจ ก่อนและหลังเติม (ข้อมูลตัวอย่าง)**
| ส่วน | รอบแรก | หลังเติม |
|---|---|---|
| 1. Silver entity | 12/12 | 12/12 |
| 2. Gold sales star | 17/17 | 17/17 |
| 3. Metric + เจ้าของ | 28/33 | 33/33 |
| 4. Catalog ที่ AI อ่านได้ | 31/37 | 37/37 |
| **รวม** | **88/99** | **99/99** |

**สิ่งที่เติม (เรียงตามลำดับที่ควรทำ — ชั้นบนพึ่งชั้นล่าง)**
| # | ช่องที่ขาด | เติมอย่างไร | ใครต้องตัดสิน (ในองค์กรจริง) |
|---|---|---|---|
| 1 | metric 3 ตัวไม่มีเจ้าของ, `return_rate` ไม่มีนิยาม | `active_customers` → Head of CRM, `gross_margin_pct` → CFO, `return_rate` → Head of Customer Service; นิยาม return_rate = ชิ้นที่คืน ÷ ชิ้นที่ขาย นับตามวันที่คืน | ผู้บริหารเจ้าของตัวเลข |
| 2 | สูตร AOV เก่าใน dashboard (550.91 vs 459.35) | ย้ายสูตรเก่าไป `legacy/retired/` ให้ dashboard ดึง metric จาก semantic layer | BI lead + ต้องแจ้งผู้ใช้ dashboard ว่าตัวเลขจะเปลี่ยน |
| 3 | glossary "ลูกค้า" ไม่มีความหมาย | ลูกค้า = ทุกคนที่มีออร์เดอร์ชำระแล้ว รวม guest และผู้ซื้อ marketplace; walk-in ไม่แจ้งเบอร์นับเป็นรายเดียว (ตัวเลขจึงต่ำกว่าจริง) | Head of CRM + Sales Ops |
| 4 | catalog ของ `fact_returns` และคอลัมน์ `dim_customer` | เติมคำอธิบาย เจ้าของ certified และคำอธิบายทุกคอลัมน์ | เจ้าของตาราง |

การตัดสินใจในตารางเป็นตัวอย่างสมมติ (บันทึกไว้ในช่อง `decided` ของ metric YAML) ในองค์กรจริงต้องมาจากการประชุมของเจ้าของ

**คำช่วยจำ:** "ข้อมูลผ่านครบ ไม่ได้แปลว่าพร้อม — ที่ขาดมักเป็นเจ้าของและความหมาย และต้องแก้ด้วยการตัดสินใจของคน"

**⚠️ ข้อควรระวัง:** ข้อมูลเป็นตัวอย่างสมมติ 13 บรรทัดขาย ช่องว่างรอบแรกถูกตั้งใจใส่ไว้เพื่อสาธิต แต่เป็นแบบที่เจอบ่อยในองค์กรจริง · ผ่าน 99/99 หมายถึงโครงสร้างครบ ไม่ได้หมายความว่านิยามธุรกิจถูกต้อง ตัวตรวจใช้ได้เป็นแม่แบบ ต้องปรับชื่อตารางและเกณฑ์ให้ตรงกับระบบจริง

<!-- ═══ ชั้น 2: ศึกษาให้เข้าใจ ═══ -->
## ไฟล์ในตัวอย่าง
| ไฟล์ | ชั้น | ทำอะไร |
|---|---|---|
| [bronze/](../examples/sales-e2e/bronze/) | Bronze | ข้อมูลดิบ 7 ไฟล์: POS (JSON), เว็บ, marketplace, การคืน, SAP สินค้าและสาขา, CRM สมาชิก |
| [sql/10_silver.sql](../examples/sales-e2e/sql/10_silver.sql) | Silver | entity: customer, orders, order_line, product, store, return_line, customer_tier_history |
| [sql/20_gold.sql](../examples/sales-e2e/sql/20_gold.sql) | Gold | sales star: fact_sales, fact_returns, dim_date, dim_customer (SCD2), dim_product, dim_store |
| [semantic/sales_metrics.yaml](../examples/sales-e2e/semantic/sales_metrics.yaml) | Semantic layer | metric 10 ตัว พร้อมเจ้าของ คำอธิบาย และสูตร |
| [catalog/sales_catalog.yaml](../examples/sales-e2e/catalog/sales_catalog.yaml) | Context + ontology | glossary, ปฏิทิน, VAT, ข้อควรรู้, นโยบาย AI, ontology, คำอธิบายตารางและคอลัมน์ |
| [legacy/dashboard_sales_overview.sql](../examples/sales-e2e/legacy/dashboard_sales_overview.sql) | Dashboard | หลังเติม: ดึง metric จาก semantic layer ไม่นิยามสูตรเอง |
| [legacy/retired/dashboard_sales_overview.sql.retired](../examples/sales-e2e/legacy/retired/dashboard_sales_overview.sql.retired) | (เก็บไว้ตรวจย้อนหลัง) | สูตร AOV เก่า ตัวอย่างของ semantic drift |
| [check_readiness.py](../examples/sales-e2e/check_readiness.py) | ตัวตรวจ | รันทุกชั้นแล้วตรวจ 99 รายการ (ตอนนี้ผ่านครบ) เขียน [report.md](../examples/sales-e2e/report.md) |

รัน (ในโฟลเดอร์ `examples/sales-e2e`): `uv run --no-project --with duckdb --with pyyaml python check_readiness.py`

## ตามลูกค้าหนึ่งคนผ่านทุกชั้น — สมาชิก M001
**Bronze — ข้อมูลอยู่คนละระบบ ไม่รู้ว่าเป็นคนเดียวกัน**
- POS: ใบเสร็จ R1001 (3 ต.ค.) และ R1004 (2 พ.ย.) แจ้งเบอร์ 081-111-1111
- เว็บ: ออร์เดอร์ W2001 (10 ต.ค.) ใช้อีเมล a@example.com
- CRM: M001 มีทั้งเบอร์และอีเมลนี้ เป็น Silver ก่อน แล้วเลื่อนเป็น Gold วันที่ 15 ต.ค.
- การคืน: RT1 คืนแก้ว 1 ใบจาก R1004

**Silver — รวมตัวตน และ mask ข้อมูลส่วนบุคคล**
- เบอร์และอีเมลถูกแปลงเป็น hash แล้วจับคู่กับ CRM → ทั้งสามออร์เดอร์เป็น `customer_key = M001`
- ราคาใน Bronze รวม VAT 7% → Silver เก็บทั้งรวมและไม่รวม VAT

**Gold — ระดับสมาชิก ณ วันที่ซื้อ (SCD2)**
| ออร์เดอร์ | ช่องทาง | วันที่ | ระดับ ณ วันซื้อ | สินค้า | ชิ้น | ยอดสุทธิ (ไม่รวม VAT) |
|---|---|---|---|---|---|---|
| R1001 | store | 2026-10-03 | Silver | กาแฟคั่วบด 250g | 2 | 467.29 |
| R1001 | store | 2026-10-03 | Silver | คุกกี้เนยสด | 1 | 140.19 |
| W2001 | web | 2026-10-10 | Silver | ชาเขียวมัทฉะ 100g | 2 | 560.75 |
| R1004 | store | 2026-11-02 | Gold | แก้วเก็บความเย็น | 2 | 841.12 |

ถ้าไม่มี SCD2 ยอดเดือน ต.ค. ของ M001 จะถูกนับเป็นระดับ Gold ทั้งที่ตอนซื้อยังเป็น Silver

**Semantic layer — นับยังไง**
- `net_sales` ของ M001 = ยอดสุทธิทุกบรรทัด − มูลค่าการคืน (RT1 = 420.56, RT2 = 280.38)
- การคืนคำนวณจาก `fact_returns` แยกจาก `fact_sales` ก่อนรวม ไม่อย่างนั้น join แล้วนับซ้ำ

**Context — คำถามของ AI**
"ยอดขายเดือน พ.ย. ภาคไหนดีที่สุด" (ผู้ถามเป็นผู้บริหาร)
- glossary: "ยอดขาย" ของผู้บริหาร = `net_sales`
- calendar: ใช้เวลาไทย → ออร์เดอร์เว็บ W2002 ที่เวลา UTC เป็น 31 ต.ค. นับเป็น พ.ย.
- ontology: store → region · semantic layer: `net_sales` ตาม `year_month × region`
- คำตอบจากตัวตรวจ: ออนไลน์ 1,261.68 · เหนือ 700.93 · กลาง 420.56 (กลางเหลือน้อยเพราะหักการคืน RT1)
- ข้อควรรู้จาก catalog: ผู้ซื้อ marketplace ผูกกับสมาชิกไม่ได้

## กับดักที่ตัวอย่างนี้จัดการไว้
| กับดัก | อยู่ที่ | แก้ที่ชั้น |
|---|---|---|
| ใบเสร็จ POS ส่งซ้ำ (R1002 สองครั้ง) | Bronze | Silver: ตัดรายการซ้ำ |
| ราคารวม VAT | ทุกช่องทาง | Silver: เก็บแบบไม่รวม VAT, catalog ประกาศกติกา |
| เวลา UTC ข้ามเดือน (W2002) | เว็บ | Silver: แปลงเป็นเวลาไทย, catalog ประกาศปฏิทิน |
| ลูกค้าคนเดียวหลายช่องทาง | POS + เว็บ | Silver: identity map ด้วย hash |
| ออร์เดอร์ยกเลิก (W2003) | เว็บ | Gold: fact_sales เฉพาะ paid |
| ระดับสมาชิกเปลี่ยนกลางเดือน | CRM | Gold: dim_customer SCD2 |
| การคืนทำให้นับซ้ำเมื่อ join | การคืน | Semantic: คำนวณแยกแล้วรวม |
| สูตร AOV คนละที่ | dashboard เก่า | Semantic: นิยามเดียว + ตัวตรวจหาสูตรซ้ำ |

## ตัวตรวจตรวจอะไรบ้าง
| ส่วน | ตรวจ |
|---|---|
| Silver | entity ครบ 7 ตัว · order_id ไม่ซ้ำ · ทุกออร์เดอร์มีสาขาและลูกค้า · ไม่มีเบอร์/อีเมลดิบ · % ออร์เดอร์ที่ผูกกับสมาชิก · เวลาเป็นเวลาไทย |
| Gold | ตารางครบ 6 ตัว · grain ไม่ซ้ำ · ไม่มีแถวกำพร้าทั้งสอง fact (conformed) · ไม่มีออร์เดอร์ยกเลิก · SCD2 ไม่ซ้อน |
| Metric | ครบ 10 ตัว · ทุกตัวมีเจ้าของและคำอธิบาย · คำนวณได้จริง · AOV สอดคล้องกันเอง · หาสูตรซ้ำนอก semantic layer |
| Catalog | นโยบาย AI · ปฏิทินและ VAT · glossary มีความหมายและชี้ metric ที่มีจริง · ontology ครอบคลุม entity · ทุกตาราง Gold มีคำอธิบาย เจ้าของ certified และทุกคอลัมน์มีคำอธิบาย |

## นำไปใช้กับองค์กรจริง
| การตัดสินใจ | ผู้รับผิดชอบ (DRI) | ความเสี่ยง | ตัวชี้วัด (baseline) |
|---|---|---|---|
| เปลี่ยน Bronze ตัวอย่างเป็น extract จริง 1 สัปดาห์ แล้วรันตัวตรวจ | Data engineer | ข้อมูลจริงมี PII → ทำใน environment ที่ปลอดภัย | จำนวนรายการที่ผ่าน (ครั้งแรก = baseline) |
| ประชุมตั้งเจ้าของ metric ที่ว่าง | CFO + Head of Sales Ops | ตกลงกันไม่ได้ | metric ที่มีเจ้าของ / 10 |
| ไล่หาสูตรเก่าใน dashboard และ notebook | BI lead | ผู้ใช้ติดตัวเลขเดิม | จำนวนสูตรต่อ metric |
| ให้ตัวตรวจรันใน CI ทุกครั้งที่แก้ SQL หรือ YAML | Platform lead | ล้มบ่อยช่วงแรก | % การแก้ที่ผ่านตัวตรวจ |

**ข้อควรรู้เมื่อใช้จริง:** ตัวตรวจนี้ตรวจโครงสร้างและความครบ ไม่ได้ตรวจว่านิยามธุรกิจถูก นิยามยังต้องให้เจ้าของรับรอง และควรเพิ่มการกระทบยอดกับ SAP (เช่น net_sales รายเดือนต้องตรงกับรายได้ในบัญชีภายในเกณฑ์ที่ตกลง)

## เวอร์ชัน dbt — พร้อมย้ายขึ้น Fabric
โปรเจกต์ [dbt_sales](../examples/sales-e2e/dbt_sales/README.md) แปลงตัวอย่างนี้เป็น dbt ตาม stack ที่เลือก (Fabric + dbt + Git + Power BI semantic model) รันในเครื่องด้วย DuckDB แล้วเปลี่ยน target เป็น Fabric ได้โดยไม่แก้ model

| ส่วน | ใน dbt | ผลตอนสร้าง (2026-11-12) |
|---|---|---|
| Bronze | seed (tag `bronze_sample`) — บน Fabric ใช้ตารางจาก Data Factory | — |
| Silver | 7 model + 3 intermediate, test unique / not_null / relationships / accepted_values | ผ่าน |
| Gold | 6 model + test grain, conformed relationships, SCD2 ไม่ซ้อน, ไม่มีออร์เดอร์ยกเลิก | ผ่าน |
| กระทบยอด | test เทียบ net_sales รายเดือนกับ SAP GL (ยอมต่างได้ 1 บาท) | ผ่าน |
| Catalog | คำอธิบาย + meta owner / certified / grain ใน YAML | ครบ |
| ประตู CI | `scripts/check_readiness.py` อ่าน manifest / catalog / run_results | 109/109 · ลองลบเจ้าของ metric หนึ่งตัว → ล้มตามที่ควร |
| dbt build | — | PASS 66 |

**สิ่งที่เพิ่มจากเวอร์ชันแรก**
- **macro ให้รันได้สองที่:** hash PII ต่างกันระหว่าง DuckDB กับ T-SQL และค่าว่างต้องได้ NULL ไม่อย่างนั้นทุกค่าว่างจะ hash เป็นค่าเดียวกันแล้วจับคู่ลูกค้าผิดคน
- **salt มาจาก env var:** ตัวอย่างแรกใช้ md5 ไม่มี salt ซึ่งใช้ได้แค่สาธิต
- **test กระทบยอดกับบัญชี:** เพิ่มเข้ามา ซึ่งเวอร์ชันแรกไม่มี
- **ตัวตรวจฉลาดขึ้น:** คอลัมน์ `fact_sales.discount_amount` ชื่อตรงกับ metric แต่ไม่ใช่สูตร ตัวตรวจจึงนับเป็นสูตรซ้ำเฉพาะเมื่อมีการรวมค่าหรือหาร

**⚠️ ยังไม่ได้ทดสอบกับ Fabric จริง:** macro ฝั่ง T-SQL (`hashbytes`, `generate_series`, `convert(…, 126)`) และ adapter `dbt-fabric` ต้องตรวจใน PoC

## ทบทวนความจำ
ทบทวนวันที่ 1, 3, 7, 30 — ปิดคำตอบแล้วลองตอบเอง (คำถามชุดนี้ถูกคัดลอกไปที่ [[review]] ด้วย)
1. ถาม: ในตัวอย่าง รอบแรกส่วนไหนผ่านครบ ส่วนไหนขาด และแก้ยังไง → ตอบ: Silver และ Gold ผ่านครบ ขาดที่เจ้าของ metric, สูตรซ้ำใน dashboard และ catalog แก้ด้วยการตัดสินใจของเจ้าของ ไม่ใช่การเขียนโค้ด
2. ถาม: ทำไมต้องแก้ตามลำดับชั้นล่างขึ้นบน → ตอบ: ชั้นบนพึ่งชั้นล่าง metric ผิดถ้า Gold ผิด และ catalog ไร้ประโยชน์ถ้า metric ไม่มีเจ้าของ
3. ถาม: ทำไม AOV เก่ากับใหม่ต่างกัน 20% → ตอบ: สูตรเก่ารวม VAT ใช้ยอดก่อนส่วนลด และนับออร์เดอร์ยกเลิก
4. ถาม: SCD2 เปลี่ยนคำตอบยังไงในตัวอย่าง → ตอบ: ยอด ต.ค. ของ M001 นับเป็นระดับ Silver ตามวันที่ซื้อ ไม่ใช่ Gold ตามระดับปัจจุบัน
5. ถาม: ทำไมคำนวณการคืนแยกจากยอดขายก่อนรวม → ตอบ: ถ้า join fact_sales กับ fact_returns ตรง ๆ บรรทัดจะคูณกันและนับซ้ำ

## เชื่อมโยง
- [[2026-11-12-modern-data-platform-meaning-layers]] — โน้ตสรุปห้าชั้นที่ตัวอย่างนี้ทำให้เห็นจริง
- [[2026-11-11-medallion-gold-layer-use-case]] — สูตร AOV เก่าในตัวอย่างนี้คือปัญหาแบบเดียวกับ dashboard Shopify ในโน้ตนั้น
- [[2026-11-12-context-ontology-semantic-layer]] — glossary, ontology และ metric YAML ในตัวอย่างคือสามชั้นความหมาย
- [[2026-11-12-ai-agent-context-types]] — `ai_usage_policy` และ `certified` ใน catalog คือการจำกัด context ของ agent
- **[[2026-11-12-databricks-medallion-architecture-guide]]:** ตรวจกับคู่มือ Databricks เจอ 3 ช่องว่าง: metadata ที่มา, quarantine, ข้อมูลมาช้า
- **[[2026-11-13-thai-5b-enterprise-ops-systems-ai-readiness]]:** ตัวอย่างนี้ใช้เป็น process แรกในแผน 90 วันขององค์กรขนาด 5 พันล้าน
- [[2026-11-17-self-service-data-platform-ai-agents]] — ตัวอย่างที่รันได้ของ data product ที่มีเจ้าของ contract และตัวตรวจคุณภาพ ตามภาพ self-service
- [[2026-11-17-medallion-architecture-three-infographics]] — ตัวอย่างที่รันได้ของการไล่ข้อมูลผ่านทุกชั้น

<!-- ═══ ชั้น 3: ภาคผนวก ═══ -->
## ภาคผนวก
### ผลเต็มของตัวตรวจ
ดู [report.md](../examples/sales-e2e/report.md) (สร้างใหม่ทุกครั้งที่รัน)

### ตรวจข้อเท็จจริง
| ข้ออ้าง | สถานะ | แหล่ง |
|---|---|---|
| ตัวเลขทุกตัวในโน้ตนี้ | ✅ คำนวณจากการรันตัวตรวจกับข้อมูลตัวอย่าง (DuckDB 2.0.0) เมื่อ 2026-11-12 ทั้งรอบแรก (88/99) และหลังเติม (99/99) | report.md |
| ข้อมูลเป็นข้อมูลจริงขององค์กรใด | ❌ ไม่ใช่ — เป็นข้อมูลสมมติ | — |
