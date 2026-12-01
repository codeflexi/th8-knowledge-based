-- ตัดบรรทัดที่ถูกส่งซ้ำทั้งใบ (R1002)
-- ข้อจำกัด: ถ้าใบเสร็จเดียวมีสองบรรทัดที่เหมือนกันทุกช่องจริง ๆ จะถูกรวมเป็นบรรทัดเดียว — ของจริงควรได้ line_no จากต้นทาง
select distinct
    receipt_no, store_code, ts, member_phone, sku,
    cast(qty as int) as qty,
    cast(unit_price as decimal(12,2)) as unit_price,
    cast(discount as decimal(12,2)) as discount
from {{ bronze('pos_receipt_lines') }}
