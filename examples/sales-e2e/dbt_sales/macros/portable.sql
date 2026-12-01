{# ---------- macro ที่ทำให้ SQL เดียวกันรันได้ทั้ง DuckDB (dev) และ Fabric Warehouse (T-SQL) ---------- #}

{# hash ข้อมูลส่วนบุคคลพร้อม salt; ค่าว่างต้องได้ NULL ไม่อย่างนั้นทุกค่าว่างจะ hash เป็นค่าเดียวกันแล้วจับคู่ผิดคน #}
{% macro hash_pii(col) -%}
    case when {{ col }} is null or trim(cast({{ col }} as {{ dbt.type_string() }})) = '' then null
         else {{ adapter.dispatch('hash_pii_expr', 'sales')(col) }} end
{%- endmacro %}
{% macro default__hash_pii_expr(col) -%}
    substr(sha256(concat('{{ var("pii_salt") }}', lower(trim(cast({{ col }} as {{ dbt.type_string() }}))))), 1, 16)
{%- endmacro %}
{% macro fabric__hash_pii_expr(col) -%}
    lower(left(convert(varchar(64), hashbytes('SHA2_256', concat('{{ var("pii_salt") }}', lower(trim(cast({{ col }} as varchar(256)))))), 2), 16))
{%- endmacro %}

{# แปลงข้อความ ISO 8601 แบบ UTC (2026-10-31T18:30:00Z) เป็นเวลาไทย #}
{% macro utc_iso_to_th(col) -%}
    {{ dbt.dateadd('hour', 7, "cast(replace(replace(" ~ col ~ ", 'T', ' '), 'Z', '') as " ~ dbt.type_timestamp() ~ ")") }}
{%- endmacro %}

{# ปี-เดือน เช่น 2026-11 #}
{% macro year_month(d) -%}{{ adapter.dispatch('year_month', 'sales')(d) }}{%- endmacro %}
{% macro default__year_month(d) -%}strftime({{ d }}, '%Y-%m'){%- endmacro %}
{% macro fabric__year_month(d) -%}convert(char(7), {{ d }}, 126){%- endmacro %}

{# ตารางวันที่ตั้งแต่ calendar_start ถึง calendar_end #}
{% macro calendar_days() -%}{{ adapter.dispatch('calendar_days', 'sales')() }}{%- endmacro %}
{% macro default__calendar_days() -%}
    select cast(d as date) as date_day
    from range(cast('{{ var("calendar_start") }}' as date), cast('{{ var("calendar_end") }}' as date) + interval 1 day, interval 1 day) t(d)
{%- endmacro %}
{% macro fabric__calendar_days() -%}
    select dateadd(day, value, cast('{{ var("calendar_start") }}' as date)) as date_day
    from generate_series(0, datediff(day, cast('{{ var("calendar_start") }}' as date), cast('{{ var("calendar_end") }}' as date)))
{%- endmacro %}

{# Bronze: ในเครื่องอ่านจาก seed (ref ทำให้ dbt รู้ลำดับ) — บน Fabric อ่านจาก source ที่ Data Factory ดึงเข้า #}
{% macro bronze(name) -%}
    {%- if target.type == 'duckdb' -%}{{ ref(name) }}{%- else -%}{{ source('bronze', name) }}{%- endif -%}
{%- endmacro %}
