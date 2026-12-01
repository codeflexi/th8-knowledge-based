with d as ({{ calendar_days() }})
select
    date_day as date_key,
    year(date_day)  as year,
    month(date_day) as month,
    {{ year_month('date_day') }} as year_month
from d
