{# ใช้ชื่อ schema ตรงตามที่ตั้ง (bronze / silver / gold) แทนการต่อท้ายชื่อ target #}
{% macro generate_schema_name(custom_schema_name, node) -%}
    {%- if custom_schema_name is none -%}{{ target.schema }}{%- else -%}{{ custom_schema_name | trim }}{%- endif -%}
{%- endmacro %}
