-- กระทบยอด: รายได้สุทธิรายเดือนจาก Gold (ยอดขายหลังส่วนลด − การคืน) ต้องตรงกับ SAP GL ภายในค่าที่ยอมรับได้
-- ใช้สูตรเดียวกับ metric net_sales ใน semantic layer — ถ้าแก้สูตรที่นั่น ต้องแก้ที่นี่ด้วย
with sales as (
    select d.year_month, sum(fs.net_amount) as net
    from {{ ref('fact_sales') }} fs join {{ ref('dim_date') }} d on d.date_key = fs.date_key
    group by d.year_month
), rets as (
    select d.year_month, sum(fr.return_amount) as ret
    from {{ ref('fact_returns') }} fr join {{ ref('dim_date') }} d on d.date_key = fr.date_key
    group by d.year_month
), gold as (
    select s.year_month, s.net - coalesce(r.ret, 0) as net_sales
    from sales s left join rets r on r.year_month = s.year_month
)
select g.year_month, g.net_sales, gl.gl_net_revenue
from gold g
full outer join {{ ref('sap_gl_net_revenue_monthly') }} gl on gl.year_month = g.year_month
where gl.gl_net_revenue is null
   or g.net_sales is null
   or abs(g.net_sales - gl.gl_net_revenue) > {{ var('gl_tolerance') }}
