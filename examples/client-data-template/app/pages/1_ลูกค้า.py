"""Customers page — the example to copy when adding a page."""
import sys
from pathlib import Path

import duckdb
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[2]))
from settings import DUCKDB_PATH  # noqa: E402

st.title("ลูกค้า")

with duckdb.connect(DUCKDB_PATH, read_only=True) as con:
    df = con.sql("""
        select name as ลูกค้า, province as จังหวัด, segment as กลุ่ม,
               lifetime_revenue as ยอดซื้อสะสม, paid_orders as จำนวน_order, last_order_date as ซื้อล่าสุด
        from gold.dim_customer order by lifetime_revenue desc
    """).df()

st.bar_chart(df.set_index("ลูกค้า")["ยอดซื้อสะสม"])
st.dataframe(df, hide_index=True, width="stretch")
st.caption("ที่มา: gold.dim_customer · ข้อมูลตัวอย่าง")
