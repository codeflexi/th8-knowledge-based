"""ตรวจความพร้อมของ domain การขาย: Silver entity · Gold sales star · metric 10 ตัว + เจ้าของ · catalog ที่ AI อ่านได้

รัน:  uv run --no-project --with duckdb --with pyyaml python check_readiness.py
ผล:   report.md (รายงาน) + พิมพ์สรุปบนหน้าจอ
"""
from __future__ import annotations

import pathlib
import re

import duckdb
import yaml

HERE = pathlib.Path(__file__).parent
con = duckdb.connect()
for f in ["sql/10_silver.sql", "sql/20_gold.sql"]:
    con.execute((HERE / f).read_text())

metrics_def = yaml.safe_load((HERE / "semantic/sales_metrics.yaml").read_text())
catalog = yaml.safe_load((HERE / "catalog/sales_catalog.yaml").read_text())

results: list[tuple[int, str, str, bool, str]] = []  # (layer, area, check, ok, detail)


def check(layer: int, area: str, name: str, ok: bool, detail: str = "") -> None:
    results.append((layer, area, name, bool(ok), detail))


def q1(sql: str):
    return con.execute(sql).fetchone()[0]


def tables(schema: str) -> set[str]:
    return {r[0] for r in con.execute(
        "select table_name from information_schema.tables where table_schema = ?", [schema]).fetchall()}


# ---------------- 1. Silver ----------------
S = "1. Silver entity"
required_silver = {"customer", "orders", "order_line", "product", "store", "return_line", "customer_tier_history"}
have = tables("silver")
for t in sorted(required_silver):
    check(1, S, f"มี silver.{t}", t in have)
check(1, S, "order_id ไม่ซ้ำ (ตัดใบเสร็จที่ส่งซ้ำแล้ว)",
      q1("select count(*) - count(distinct order_id) from silver.orders") == 0)
check(1, S, "ทุกออร์เดอร์มีสาขาและลูกค้า",
      q1("select count(*) from silver.orders where store_key is null or customer_key is null") == 0)
pii_cols = [r[0] for r in con.execute(
    "select table_name||'.'||column_name from information_schema.columns where table_schema='silver' "
    "and (column_name ilike '%phone%' or column_name ilike '%email%') and column_name not ilike '%hash%'").fetchall()]
check(1, S, "ไม่มีเบอร์โทร/อีเมลดิบใน Silver", not pii_cols, ", ".join(pii_cols))
linked = q1("select count(*) filter (where customer_key like 'M%') * 100.0 / count(*) from silver.orders where status='paid'")
check(1, S, "ออร์เดอร์ที่ผูกกับสมาชิกได้ ≥ 50%", linked >= 50, f"{linked:.0f}% (marketplace และ walk-in ผูกไม่ได้)")
check(1, S, "เวลาเป็นเวลาไทย (W2002 ต้องเป็น 1 พ.ย.)",
      q1("select order_date from silver.orders where order_id='W2002'").isoformat() == "2026-11-01")

# ---------------- 2. Gold star ----------------
G = "2. Gold sales star"
need_gold = {"fact_sales", "fact_returns", "dim_date", "dim_customer", "dim_product", "dim_store"}
have = tables("gold")
for t in sorted(need_gold):
    check(2, G, f"มี gold.{t}", t in have)
check(2, G, "grain ของ fact_sales ไม่ซ้ำ (order_id + line_no)",
      q1("select count(*) - count(distinct (order_id, line_no)) from gold.fact_sales") == 0)
for dim, key in [("dim_date", "date_key"), ("dim_product", "product_key"), ("dim_store", "store_key"), ("dim_customer", "customer_sk")]:
    for fact in ["fact_sales", "fact_returns"]:
        orphans = q1(f"select count(*) from gold.{fact} f left join gold.{dim} d using ({key}) where d.{key} is null")
        check(2, G, f"{fact} → {dim} ไม่มีแถวกำพร้า (conformed)", orphans == 0, f"{orphans} แถว")
check(2, G, "ไม่มีออร์เดอร์ยกเลิกใน fact_sales",
      q1("select count(*) from gold.fact_sales f join silver.orders o using(order_id) where o.status <> 'paid'") == 0)
check(2, G, "SCD2: ช่วงเวลาของลูกค้าไม่ซ้อนกัน",
      q1("select count(*) from gold.dim_customer a join gold.dim_customer b on a.customer_key=b.customer_key "
         "and a.customer_sk<b.customer_sk and a.valid_from<=b.valid_to and b.valid_from<=a.valid_to") == 0)

# ---------------- 3. Metrics ----------------
M = "3. Metric + เจ้าของ"
mlist = metrics_def["metrics"]
check(3, M, "มี metric ครบ 10 ตัว", len(mlist) == 10, f"{len(mlist)} ตัว")
for m in mlist:
    owner = (m.get("owner") or "").strip()
    check(3, M, f"{m['name']}: มีเจ้าของ", owner not in ("", "TBD"), owner or "ว่าง")
    check(3, M, f"{m['name']}: มีคำอธิบาย", bool((m.get("description") or "").strip()))

DIMS = {"year_month": "dd.year_month", "region": "ds.region", "channel": "ds.channel",
        "tier": "dc.tier", "category": "dp.category", "store_name": "ds.store_name"}


def metric_table(by: list[str]):
    """คำนวณ metric 10 ตัวตาม semantic layer (คำนวณ sales และ returns แยกกันก่อนรวม เพื่อไม่ให้นับซ้ำ)"""
    cols = ", ".join(f"{DIMS[d]} as {d}" for d in by) or "'ทั้งหมด' as total"
    grp = ", ".join(str(i + 1) for i in range(max(len(by), 1)))
    keys = by or ["total"]
    joins = ("join gold.dim_date dd using(date_key) join gold.dim_store ds using(store_key) "
             "join gold.dim_product dp using(product_key) join gold.dim_customer dc using(customer_sk)")
    sales = con.execute(f"""select {cols}, sum(gross_amount), sum(discount_amount), sum(net_amount), sum(cost_amount),
        count(distinct order_id), sum(qty), count(distinct dc.customer_key)
        from gold.fact_sales {joins} group by {grp}""").fetchall()
    rets = {r[:len(keys)]: r[len(keys):] for r in con.execute(f"""select {cols}, sum(return_amount), sum(return_cost), sum(qty)
        from gold.fact_returns {joins} group by {grp}""").fetchall()}
    out = []
    for r in sales:
        k = r[:len(keys)]
        gross, disc, net, cost, orders, units, cust = [float(x) for x in r[len(keys):]]
        ra, rc, rq = [float(x) for x in rets.get(k, (0, 0, 0))]
        net_sales = net - ra
        gm = net_sales - (cost - rc)
        out.append(dict(zip(keys, k)) | {
            "gross_sales": gross, "discount_amount": disc, "net_sales": net_sales, "orders": orders,
            "units_sold": units, "aov": net_sales / orders, "active_customers": cust,
            "gross_margin": gm, "gross_margin_pct": gm / net_sales, "return_rate": rq / units})
    return sorted(out, key=lambda d: tuple(str(d[x]) for x in keys))


total = metric_table([])[0]
implemented = set(total) - {"total"}
for m in mlist:
    check(3, M, f"{m['name']}: คำนวณได้จาก Gold", m["name"] in implemented)
check(3, M, "aov = net_sales / orders (สอดคล้องกันเอง)",
      abs(total["aov"] - total["net_sales"] / total["orders"]) < 0.01)

legacy_hits = []
for f in (HERE / "legacy").glob("*.sql"):
    txt = f.read_text()
    for m in mlist:
        if re.search(rf"\bas\s+{m['name']}\b", txt, re.I):
            legacy_hits.append(f"{m['name']} ใน {f.name}")
detail = "; ".join(legacy_hits)
if legacy_hits:
    # ถ้ายังมีสูตรเก่า ให้รันเพื่อแสดงว่าตัวเลขต่างจาก semantic layer แค่ไหน
    try:
        row = con.execute((HERE / "legacy/dashboard_sales_overview.sql").read_text()).fetchone()
        detail += f" — legacy AOV = {row[2]:,.2f} vs semantic AOV = {total['aov']:,.2f}"
    except Exception:
        pass
check(3, M, "ไม่มีสูตร metric ซ้ำนอก semantic layer", not legacy_hits, detail)

# ---------------- 4. Catalog ----------------
C = "4. Catalog ที่ AI อ่านได้"
ctx = catalog.get("context", {})
check(4, C, "มีนโยบายการใช้ของ AI", bool(ctx.get("ai_usage_policy")))
check(4, C, "ระบุปฏิทินและ VAT", bool(ctx.get("calendar")) and bool(ctx.get("vat")))
for g in ctx.get("glossary", []):
    ok = bool(g.get("meaning") or g.get("meaning_by_audience"))
    check(4, C, f"glossary '{g['term']}' มีความหมาย", ok)
    for aud, metric in (g.get("meaning_by_audience") or {}).items():
        check(4, C, f"glossary '{g['term']}' ({aud}) ชี้ไป metric ที่มีจริง", metric in implemented, metric)
onto = " ".join(catalog.get("ontology", []))
for ent in ["customer", "order", "order_line", "product", "store", "return"]:
    check(4, C, f"ontology ครอบคลุม {ent}", re.search(rf"\b{ent}\b", onto) is not None)
cat_tables = {t["name"]: t for t in catalog.get("tables", [])}
db_cols = con.execute("select table_schema||'.'||table_name, column_name from information_schema.columns "
                      "where table_schema='gold' order by 1, ordinal_position").fetchall()
for t in sorted({c[0] for c in db_cols}):
    meta = cat_tables.get(t)
    if not meta:
        check(4, C, f"{t}: อยู่ใน catalog", False)
        continue
    check(4, C, f"{t}: มีคำอธิบาย", bool((meta.get("description") or "").strip()))
    check(4, C, f"{t}: มีเจ้าของ", bool((meta.get("owner") or "").strip()))
    check(4, C, f"{t}: certified ให้ AI ใช้", meta.get("certified") is True)
    cols = meta.get("columns") or {}
    missing = [c for tt, c in db_cols if tt == t and not (cols.get(c) or "").strip()]
    check(4, C, f"{t}: ทุกคอลัมน์มีคำอธิบาย", not missing, ", ".join(missing))

# ---------------- report ----------------
areas = [S, G, M, C]
lines = ["# รายงานความพร้อม — domain การขาย", "",
         "สร้างโดย `check_readiness.py` จากข้อมูลตัวอย่างใน `bronze/` · ✅ ผ่าน · ❌ ขาด", "",
         "## สรุป", "", "| ส่วน | ผ่าน | ทั้งหมด |", "|---|---|---|"]
for a in areas:
    rs = [r for r in results if r[1] == a]
    lines.append(f"| {a} | {sum(r[3] for r in rs)} | {len(rs)} |")
gaps = [r for r in results if not r[3]]
lines += ["", "## ช่องที่ขาด — ทำตามลำดับนี้", "",
          "เรียงจากชั้นล่างขึ้นบน เพราะชั้นบนพึ่งชั้นล่าง (Silver → Gold → metric → catalog)", ""]
if not gaps:
    lines.append("ไม่มีช่องที่ขาด")
for i, (layer, area, name, _, detail) in enumerate(sorted(gaps, key=lambda r: r[0]), 1):
    lines.append(f"{i}. **[{area}]** {name}" + (f" — {detail}" if detail else ""))
for a in areas:
    lines += ["", f"## {a}", ""]
    for _, _, name, ok, detail in [r for r in results if r[1] == a]:
        lines.append(f"- {'✅' if ok else '❌'} {name}" + (f" — {detail}" if detail else ""))


def table(rows, keys, ms):
    h = "| " + " | ".join(keys + ms) + " |"
    sep = "|" + "---|" * (len(keys) + len(ms))
    body = ["| " + " | ".join([str(r[k]) for k in keys] + [
        f"{r[m]:.1%}" if m.endswith(("pct", "rate")) else f"{r[m]:,.2f}" if isinstance(r[m], float) and m not in ("orders", "units_sold", "active_customers") else f"{r[m]:,.0f}"
        for m in ms]) + " |" for r in rows]
    return [h, sep] + body


allm = ["gross_sales", "discount_amount", "net_sales", "orders", "units_sold", "aov",
        "active_customers", "gross_margin", "gross_margin_pct", "return_rate"]
lines += ["", "## ผลจาก semantic layer (ไม่รวม VAT)", "", "### ทั้งหมด", ""] + table([total], ["total"], allm)
lines += ["", "### ยอดขาย (net_sales) ตามภาค × เดือน", ""] + table(metric_table(["year_month", "region"]), ["year_month", "region"], ["net_sales", "orders", "aov"])
lines += ["", "### ตามระดับสมาชิก ณ วันที่ซื้อ (SCD2)", ""] + table(metric_table(["tier"]), ["tier"], ["net_sales", "orders", "aov", "active_customers"])
(HERE / "report.md").write_text("\n".join(lines) + "\n")

print(f"ผ่าน {len(results) - len(gaps)}/{len(results)} รายการ — ขาด {len(gaps)} รายการ")
for a in areas:
    rs = [r for r in results if r[1] == a]
    print(f"  {a}: {sum(r[3] for r in rs)}/{len(rs)}")
print("ช่องที่ขาด (ทำตามลำดับ):" if gaps else "ไม่มีช่องที่ขาด")
for i, r in enumerate(sorted(gaps, key=lambda r: r[0]), 1):
    print(f"  {i}. [{r[1]}] {r[2]}" + (f" — {r[4]}" if r[4] else ""))
