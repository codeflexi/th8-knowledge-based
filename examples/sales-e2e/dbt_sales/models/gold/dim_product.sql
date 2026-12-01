select product_key, product_name, category, unit_cost_ex_vat from {{ ref('product') }}
