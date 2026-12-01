# dbt_sales — domain การขาย (Silver → Gold) พร้อมย้ายขึ้น Microsoft Fabric

โปรเจกต์ dbt จากตัวอย่าง `../` (sales-e2e) รันในเครื่องด้วย DuckDB ได้ทันที และออกแบบให้เปลี่ยนไป Fabric Warehouse ได้โดยแก้ target ไม่ต้องแก้ model

## รันในเครื่อง
```bash
uv run --no-project --with dbt-duckdb dbt build --profiles-dir .
uv run --no-project --with dbt-duckdb dbt docs generate --profiles-dir .
uv run --no-project --with pyyaml python scripts/check_readiness.py
```
ผลตอนสร้าง (2026-11-12): dbt build PASS 66 · ตัวตรวจผ่าน 109/109
ตัวตรวจอ่านผลจาก `target/` จึงต้องรันหลัง `dbt build` เต็มชุด (ถ้ารัน `dbt test` แค่บางตัว ผลจะไม่ครบ)

ดูเอกสาร model: `uv run --no-project --with dbt-duckdb dbt docs serve --profiles-dir .`

## โครงสร้าง
| ที่ | คืออะไร | บน Fabric |
|---|---|---|
| `seeds/bronze/` | ข้อมูลดิบตัวอย่าง (tag `bronze_sample`) | ไม่ใช้ — Data Factory ดึงเข้า schema `bronze` แทน |
| `seeds/reference/sap_gl_net_revenue_monthly.csv` | รายได้สุทธิตามบัญชี ใช้กระทบยอด | แทนด้วยตารางจาก SAP |
| `models/sources.yml` | ประกาศตาราง Bronze | ชี้ไปตารางที่ Data Factory สร้าง |
| `macros/portable.sql` | macro ให้ SQL รันได้ทั้ง DuckDB และ T-SQL (hash PII, เวลา UTC→ไทย, ปี-เดือน, ปฏิทิน, bronze()) | ใช้ได้เลย ⚠️ ส่วน fabric ยังไม่ได้ทดสอบกับ Fabric จริง |
| `models/silver/` | entity 7 ตัว + intermediate 3 ตัว (ephemeral) | ตารางใน schema `silver` |
| `models/gold/` | sales star 6 ตาราง + exposure ของ Power BI semantic model | ตารางใน schema `gold` ที่ semantic model อ่านแบบ Direct Lake |
| `models/*/_*.yml` | คำอธิบาย, meta (owner / certified / grain / pii), test | dbt docs; ส่งต่อให้ Purview |
| `tests/` | singular test: ไม่มีออร์เดอร์ยกเลิก, SCD2 ไม่ซ้อน, กระทบยอดกับ GL, อัตราผูกสมาชิก (warn); `sample_data/` ใช้กับข้อมูลตัวอย่างเท่านั้น | exclude `tag:sample_data` |
| `semantic/sales_metrics.yaml` | สเปก metric 10 ตัว + เจ้าของ | สเปกของ Power BI semantic model (TMDL) — ที่เดียวที่คำนวณ metric |
| `context/sales_context.yaml` | glossary, ปฏิทิน, VAT, ข้อควรรู้, นโยบาย AI, ontology | glossary → Purview, ontology → relationship ใน semantic model |
| `scripts/check_readiness.py` | ประตูใน CI: ล้มถ้า test ไม่ผ่าน ไม่มีเจ้าของ ไม่มีคำอธิบาย หรือมีสูตร metric ใน model | ใช้ได้เลย |
| `.github/workflows/dbt_ci.yml` | ตัวอย่าง CI บน GitHub (Azure DevOps ใช้ขั้นตอนเดียวกัน) | — |

## ย้ายขึ้น Fabric (PoC)
1. ให้ Data Factory ดึงข้อมูลเข้า schema `bronze` ด้วยชื่อตารางตาม `models/sources.yml` (POS ต้องแตกเป็นบรรทัดก่อน)
2. ติดตั้ง adapter และ ODBC Driver 18: `uv run --no-project --with dbt-fabric dbt debug --profiles-dir . --target fabric`
3. ตั้ง env var: `FABRIC_SQL_ENDPOINT`, `FABRIC_WAREHOUSE`, `AZURE_TENANT_ID`, `AZURE_CLIENT_ID`, `AZURE_CLIENT_SECRET`, `PII_SALT`
4. `dbt build --profiles-dir . --target fabric --exclude tag:bronze_sample tag:sample_data`
5. สร้าง Power BI semantic model บน `gold.*` ตาม `semantic/sales_metrics.yaml` เก็บเป็น TMDL ใน Git

**ต้องตรวจใน PoC:** macro ฝั่ง fabric (`hashbytes`, `generate_series`, `convert(char(7), …, 126)`) ยังไม่ได้รันกับ Fabric จริง · ความพร้อมของ adapter `dbt-fabric` · ขนาด capacity

## กติกาที่ทำให้ดูแลง่าย
- metric คำนวณที่ semantic layer ที่เดียว — model ห้ามมี `sum(...) as <ชื่อ metric>` (ตัวตรวจจับให้)
- ทุกตาราง Gold ต้องมี owner, certified และคำอธิบายทุกคอลัมน์ก่อน merge
- เปลี่ยนสูตร `net_sales` ต้องแก้ test กระทบยอดด้วย (`tests/assert_net_sales_reconciles_with_gl.sql`)
- secret และ salt มาจาก env var เท่านั้น
