select
    customer_id,
    name,
    province,
    segment,
    cast(created_at as date) as created_at
from {{ source('bronze', 'customers') }}
