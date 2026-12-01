select store_key, store_name, region, channel from {{ ref('store') }}
