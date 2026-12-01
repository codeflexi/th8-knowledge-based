# client-data — ชุดเริ่มต้น Data + AI สำหรับลูกค้า

ดึงไฟล์/ระบบ → ตรวจ → เก็บเป็นชั้น Bronze · Silver · Gold → รายงาน → ถามด้วยภาษาไทยผ่าน AI
เราวางโครงนี้ให้ ลูกค้าต่อยอดเองได้ตามหัวข้อ "วิธีเพิ่ม…" ด้านล่าง ข้อมูลใน `data/raw/` เป็น **ข้อมูลตัวอย่าง**

```
ไฟล์ / API ──dlt──► bronze ──dbt──► silver ──dbt──► gold ──► Streamlit · AI agent
        (pandera ตรวจก่อนโหลด)        (dbt tests ตรวจทุกชั้น)
```

## เริ่มใช้ (ครั้งแรก)
1. ติดตั้ง [uv](https://docs.astral.sh/uv/) หนึ่งครั้งต่อเครื่อง
2. `cp .env.example .env` แล้วกรอกค่าที่ต้องใช้ (ไฟล์ .env ไม่ขึ้น git)
3. `uv sync` (ถ้าจะใช้ AI agent: `uv sync --extra ai`)
4. `uv run run_all.py` — ตรวจไฟล์ → โหลด → สร้างตาราง → รัน test → สรุปยอด
5. `uv run streamlit run app/Home.py` — เปิดรายงานในเบราว์เซอร์

รันซ้ำได้เสมอ ข้อมูลไม่ซ้ำ (dlt merge ตาม primary key) ถ้าขั้นไหนล้ม คำสั่งจะหยุดและตาราง gold จะไม่ถูกเขียนทับด้วยข้อมูลผิด

## โครงโฟลเดอร์
| โฟลเดอร์ / ไฟล์ | ทำอะไร | ใครแก้ |
|---|---|---|
| `settings.py`, `.env` | ที่อยู่ฐานข้อมูล, key | เรา (ครั้งแรก) |
| `checks/raw_checks.py` | กฎตรวจไฟล์ดิบ (pandera) | ลูกค้าเพิ่มกฎได้ |
| `pipelines/` | ดึงข้อมูลเข้า bronze (dlt) หนึ่งไฟล์ต่อแหล่ง | ลูกค้าเพิ่มแหล่งแบบเดิมได้ |
| `transform/models/silver/` | ทำความสะอาด หนึ่งแถวต่อหนึ่งสิ่ง (dbt SQL) | เรา / ลูกค้าที่รู้ SQL |
| `transform/models/gold/` | ตารางที่รายงานและ AI ใช้ | **ลูกค้าเพิ่มได้** |
| `app/` | หน้ารายงาน Streamlit หน้าละไฟล์ | **ลูกค้าเพิ่มได้** |
| `agents/` | AI ตอบคำถามจาก gold (Pydantic AI) | ลูกค้าแก้ prompt ได้ |
| `notebooks/` | สำรวจข้อมูล (marimo) | ใครก็ได้ |
| `run_all.py` | รันทุกขั้นตามลำดับ | เรา |
| `.github/workflows/daily.yml` | ตั้งเวลารันทุกวัน | เรา |

## วิธีเพิ่ม…

### ตาราง / metric ใหม่ (รู้ SQL พื้นฐาน)
1. สร้างไฟล์ `transform/models/gold/<ชื่อ>.sql` เขียน `select` จาก `{{ ref('stg_orders') }}` หรือ `{{ ref('stg_customers') }}`
2. ใส่คำอธิบายและ test ใน `transform/models/gold/schema.yml` (ดูตัวอย่าง `fct_daily_sales`)
3. `uv run run_all.py --skip-load` แล้วดูว่า test ผ่าน

### หน้ารายงานใหม่ (Python เบื้องต้น)
1. คัดลอก `app/pages/1_ลูกค้า.py` เป็น `app/pages/2_<ชื่อ>.py` (ตัวเลขคือลำดับในเมนู)
2. เปลี่ยน SQL ให้อ่านตาราง gold ที่ต้องการ เปลี่ยนชื่อหัวข้อ
3. รีเฟรชหน้า Streamlit

### กฎตรวจข้อมูล
- ตรวจไฟล์ดิบ: เพิ่ม `pa.Check...` ที่คอลัมน์ใน `checks/raw_checks.py` เช่น `pa.Check.le(100000)` ให้ราคาไม่เกินแสน
- ตรวจตาราง: เพิ่ม `tests:` ใน `schema.yml` เช่น `unique`, `not_null`, `accepted_values`

### แหล่งข้อมูลแบบไฟล์เดิม (CSV/Excel อีกไฟล์)
1. วางไฟล์ใน `data/raw/`
2. คัดลอกบล็อก `@dlt.resource` ใน `pipelines/files_to_bronze.py` เปลี่ยนชื่อและ primary key แล้วเพิ่มลงใน `pipeline.run([...])`
3. เพิ่ม schema ชื่อเดียวกันใน `checks/raw_checks.py` และ source ใน `transform/models/silver/sources.yml`

### ปรับวิธีตอบของ AI
แก้ `agents/prompts/system.md` เป็นภาษาไทย ไม่ต้องแก้โค้ด · ทุกคำถามและคำตอบถูกบันทึกในตาราง `ops.agent_log` ให้คนตรวจย้อนหลัง
ทดสอบโดยไม่ใช้ API: `AGENT_MODEL=test uv run python agents/ask_data.py "คำถาม"`

### งานที่ควรให้เราทำ (ต้องออกแบบ)
แหล่งข้อมูลแบบ API ใหม่ (`pipelines/api_template.py` เป็นจุดเริ่ม) · ย้ายที่เก็บข้อมูล · ให้ agent เขียนข้อมูลหรือเรียกระบบอื่น · สิทธิ์รายคน

## โตขึ้นแล้วเปลี่ยนอะไร
| ขนาด | ที่เก็บ (`DUCKDB_PATH`) | ตั้งเวลา | รายงาน |
|---|---|---|---|
| เจ้าของคนเดียว | ไฟล์ `data/warehouse.duckdb` | cron / Task Scheduler เรียก `uv run run_all.py` | Streamlit ในเครื่อง |
| SME เล็ก (หลายคนใช้) | MotherDuck `md:client_data` (+ `MOTHERDUCK_TOKEN`) | GitHub Actions (`daily.yml`) | Streamlit บนเครื่องภายใน |
| SME กลาง | Postgres / BigQuery: เพิ่ม output ใน `transform/profiles.yml` และเปลี่ยน destination ใน dlt | Prefect / Dagster | Streamlit + Power BI |
SQL ใน `transform/models/` ใช้ต่อได้เกือบทั้งหมดเมื่อย้ายที่เก็บ (อาจต้องแก้ฟังก์ชันวันที่บางตัว)

## ข้อควรระวัง
- ไฟล์ `.duckdb` เขียนได้ทีละโปรเซส: ปิดหน้า Streamlit/agent ที่เขียนอยู่ก่อนรัน `run_all.py` หรือย้ายไป MotherDuck
- ข้อมูลลูกค้าเป็นข้อมูลส่วนบุคคล (PDPA): อย่า commit ไฟล์ข้อมูล อย่าส่งทั้งตารางให้ LLM · agent อ่านได้เฉพาะ gold และเฉพาะ SELECT
- เวอร์ชันถูกล็อกใน `uv.lock` อัปเกรดด้วย `uv lock --upgrade` แล้วรัน `run_all.py` ให้ test ผ่านก่อน commit

## เวอร์ชันที่ทดสอบ (17 พ.ย. 2026, Python 3.12)
duckdb 1.5.6 · pandas 3.1.1 · dlt 1.32.0 · dbt-core 1.12.7 + dbt-duckdb 1.11.1 · pandera 0.36.0 · streamlit 1.67.0 · pydantic-ai-slim 2.69.0 · marimo 0.25.2
