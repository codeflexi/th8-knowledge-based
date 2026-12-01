"""Streamlit home page: daily sales. Run:  uv run streamlit run app/Home.py

To add a page: copy app/pages/1_ลูกค้า.py, rename it (the number sets the menu order), change the SQL.
Pages read gold tables only and open the warehouse read-only.
"""
import sys
from pathlib import Path

import duckdb
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parents[1]))
from settings import DUCKDB_PATH  # noqa: E402

st.set_page_config(page_title="ยอดขาย", layout="wide")


@st.cache_data(ttl=600)
def q(sql):
    with duckdb.connect(DUCKDB_PATH, read_only=True) as con:
        return con.sql(sql).df()


st.title("ยอดขายรายวัน")
daily = q("select order_date, channel, orders, revenue from gold.fct_daily_sales order by order_date")

c1, c2, c3 = st.columns(3)
c1.metric("ยอดขายรวม (บาท)", f"{daily.revenue.sum():,.0f}")
c2.metric("จำนวน order", int(daily.orders.sum()))
c3.metric("วันล่าสุด", str(daily.order_date.max())[:10])

st.subheader("แยกตามช่องทาง")
pivot = daily.pivot_table(index="order_date", columns="channel", values="revenue", aggfunc="sum").fillna(0)
st.bar_chart(pivot)
st.dataframe(daily, hide_index=True, width="stretch")
st.caption("ที่มา: gold.fct_daily_sales · ข้อมูลตัวอย่าง")
