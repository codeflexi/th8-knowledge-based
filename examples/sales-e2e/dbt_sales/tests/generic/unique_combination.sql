{# test: คอลัมน์ชุดนี้รวมกันต้องไม่ซ้ำ (ใช้ตรวจ grain) — เขียนเองแทน dbt_utils เพื่อไม่ต้องพึ่ง package #}
{% test unique_combination(model, columns) %}
select {{ columns | join(', ') }}, count(*) as n
from {{ model }}
group by {{ columns | join(', ') }}
having count(*) > 1
{% endtest %}
