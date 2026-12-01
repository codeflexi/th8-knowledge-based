-- Dashboard "Sales Overview" — ย้ายมาใช้ semantic layer แล้ว (2026-11-12)
-- ไม่นิยาม metric ในไฟล์นี้อีก: ดึง net_sales, orders, aov จาก semantic/sales_metrics.yaml
-- สูตรเดิม (รวม VAT, ก่อนส่วนลด, นับออร์เดอร์ยกเลิก) เก็บไว้ที่ legacy/retired/ เพื่อการตรวจย้อนหลัง
-- ตัวเลขเดิมก่อนย้าย: AOV 550.91 → หลังย้าย 459.35 (ต้องแจ้งผู้ใช้ dashboard ก่อนเปลี่ยน)
-- คำสั่งด้านล่างเป็นรูปแบบสมมติ ของจริงขึ้นกับเครื่องมือ เช่น MEASURE() ใน Databricks metric view
SELECT metric_request('sales', ['net_sales', 'orders', 'aov'], by := ['year_month', 'region']);
