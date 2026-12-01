-- identity map ของสมาชิก: เก็บเฉพาะ hash ของเบอร์และอีเมล
select distinct
    member_id,
    {{ hash_pii('phone') }} as phone_hash,
    {{ hash_pii('email') }} as email_hash
from {{ bronze('crm_members') }}
