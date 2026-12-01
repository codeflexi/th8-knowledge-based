select
    cast(store_code as {{ dbt.type_string() }}) as store_key,
    store_name,
    region,
    channel_type as channel
from {{ bronze('sap_stores') }}
