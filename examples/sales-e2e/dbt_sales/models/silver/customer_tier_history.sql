-- หนึ่งแถวต่อช่วงเวลาของระดับสมาชิก (ใช้ทำ SCD2 ใน Gold)
with t as (
    select member_id, tier, cast(valid_from as date) as valid_from
    from {{ bronze('crm_members') }}
)
select
    member_id,
    tier,
    valid_from,
    coalesce(
        cast({{ dbt.dateadd('day', -1, 'lead(valid_from) over (partition by member_id order by valid_from)') }} as date),
        cast('9999-12-31' as date)
    ) as valid_to
from t
