select
    cast(material as {{ dbt.type_string() }}) as product_key,
    material_name as product_name,
    category,
    cast(unit_cost_ex_vat as decimal(12,2))    as unit_cost_ex_vat,
    cast(list_price_incl_vat as decimal(12,2)) as list_price_incl_vat
from {{ bronze('sap_products') }}
