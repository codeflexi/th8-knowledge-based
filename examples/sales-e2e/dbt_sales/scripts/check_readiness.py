"""ตัวตรวจความพร้อมของ domain การขาย (เวอร์ชัน dbt) — ใช้เป็นประตูใน CI

อ่านผลจาก dbt ไม่ต่อฐานข้อมูลเอง จึงใช้ได้ทั้ง DuckDB (dev) และ Fabric:
  target/manifest.json     — model, คำอธิบาย, meta (owner / certified), test
  target/catalog.json      — คอลัมน์จริงในฐานข้อมูล (จาก `dbt docs generate`)
  target/run_results.json  — ผล `dbt build` ล่าสุด
  semantic/sales_metrics.yaml, context/sales_context.yaml

รัน:  dbt build && dbt docs generate && python scripts/check_readiness.py
ออก:  exit code 1 ถ้ามีช่องที่ขาด (CI จะล้ม) + เขียน target/readiness_report.md
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
T = ROOT / "target"
manifest = json.loads((T / "manifest.json").read_text())
catalog = json.loads((T / "catalog.json").read_text())
run_results = json.loads((T / "run_results.json").read_text())
metrics_spec = yaml.safe_load((ROOT / "semantic/sales_metrics.yaml").read_text())
context = yaml.safe_load((ROOT / "context/sales_context.yaml").read_text())

results: list[tuple[int, str, str, bool, str]] = []


def check(layer: int, area: str, name: str, ok: bool, detail: str = "") -> None:
    results.append((layer, area, name, bool(ok), detail))


models = {n["name"]: n for n in manifest["nodes"].values() if n["resource_type"] == "model"}
tests = [n for n in manifest["nodes"].values() if n["resource_type"] == "test"]
status = {r["unique_id"]: r["status"] for r in run_results["results"]}
cat_cols = {n["metadata"]["name"]: set(n["columns"]) for n in catalog["nodes"].values()}


def model_tests(model_name: str) -> list[dict]:
    uid = models[model_name]["unique_id"]
    return [t for t in tests if uid in t["depends_on"]["nodes"]]


def tests_pass(model_name: str) -> tuple[bool, str]:
    ts = model_tests(model_name)
    bad = [t["name"] for t in ts if status.get(t["unique_id"]) not in ("pass", "warn")]
    return (bool(ts) and not bad), (", ".join(bad) if bad else f"{len(ts)} test")


def meta(model_name: str) -> dict:
    m = models[model_name]
    return m.get("config", {}).get("meta") or m.get("meta") or {}


# ---------------- 1. Silver ----------------
S = "1. Silver entity"
for name in ["store", "product", "customer_tier_history", "customer", "orders", "order_line", "return_line"]:
    check(1, S, f"มี silver.{name}", name in models)
    if name in models:
        ok, d = tests_pass(name)
        check(1, S, f"silver.{name}: มี test และผ่านทั้งหมด", ok, d)
pii = [f"{t}.{c}" for t, cols in cat_cols.items() if t in models and models[t]["schema"] == "silver"
       for c in cols if re.search(r"phone|email", c, re.I) and "hash" not in c.lower()]
check(1, S, "ไม่มีเบอร์โทร/อีเมลดิบใน Silver", not pii, ", ".join(pii))

# ---------------- 2. Gold ----------------
G = "2. Gold sales star"
gold = ["fact_sales", "fact_returns", "dim_date", "dim_customer", "dim_product", "dim_store"]
for name in gold:
    check(2, G, f"มี gold.{name}", name in models)
    if name in models:
        ok, d = tests_pass(name)
        check(2, G, f"gold.{name}: มี test และผ่านทั้งหมด", ok, d)
for fact in ["fact_sales", "fact_returns"]:
    rel = {t["test_metadata"]["kwargs"].get("to", "") for t in model_tests(fact)
           if t.get("test_metadata", {}).get("name") == "relationships"}
    for dim in ["dim_date", "dim_customer", "dim_product", "dim_store"]:
        check(2, G, f"{fact} มี relationships test ไป {dim} (conformed)", any(dim in r for r in rel))
    check(2, G, f"{fact}: ประกาศ grain ใน meta", bool(meta(fact).get("grain")))
singular = {t["name"]: status.get(t["unique_id"]) for t in tests if not t.get("test_metadata")}
for name in ["assert_no_cancelled_in_fact_sales", "assert_scd2_no_overlap", "assert_net_sales_reconciles_with_gl"]:
    check(2, G, f"{name} ผ่าน", singular.get(name) == "pass", singular.get(name) or "ไม่พบ")

# ---------------- 3. Metric ----------------
M = "3. Metric + เจ้าของ"
mlist = metrics_spec["metrics"]
names = {m["name"] for m in mlist}
check(3, M, "มี metric ครบ 10 ตัว", len(mlist) == 10, f"{len(mlist)} ตัว")
alias = {"fs": "fact_sales", "fr": "fact_returns", "dc": "dim_customer"}
for m in mlist:
    owner = (m.get("owner") or "").strip()
    check(3, M, f"{m['name']}: มีเจ้าของ", owner not in ("", "TBD"), owner or "ว่าง")
    check(3, M, f"{m['name']}: มีคำอธิบาย", bool((m.get("description") or "").strip()))
    missing = []
    for a, col in re.findall(r"\b(fs|fr|dc)\.(\w+)", m.get("expr", "")):
        if col not in cat_cols.get(alias[a], set()):
            missing.append(f"{alias[a]}.{col}")
    refs = [w for w in re.findall(r"\b[a-z_]+\b", m.get("expr", "")) if w in names and w != m["name"]]
    check(3, M, f"{m['name']}: สูตรอ้างคอลัมน์หรือ metric ที่มีจริง",
          not missing and (refs or re.search(r"\b(fs|fr|dc)\.", m.get("expr", ""))), ", ".join(missing))
dup = []
# นับเป็นสูตรซ้ำเมื่อบรรทัดที่ตั้งชื่อเป็น metric มีการรวมค่า (sum/count/avg) หรือการหาร
# คอลัมน์ระดับบรรทัดที่บังเอิญชื่อเหมือน metric (เช่น fact_sales.discount_amount) ไม่นับ
agg = re.compile(r"\b(sum|count|avg|min|max)\s*\(|/", re.I)
for f in (ROOT / "models").rglob("*.sql"):
    for line in f.read_text().splitlines():
        for n in names:
            if re.search(rf"\bas\s+{n}\b", line, re.I) and agg.search(line):
                dup.append(f"{n} ใน {f.relative_to(ROOT)}")
check(3, M, "ไม่มีสูตร metric ใน model (สูตรอยู่ที่ semantic layer ที่เดียว)", not dup, "; ".join(dup))

# ---------------- 4. Catalog ----------------
C = "4. Catalog ที่ AI อ่านได้"
ctx = context.get("context", {})
check(4, C, "มีนโยบายการใช้ของ AI", bool(ctx.get("ai_usage_policy")))
check(4, C, "ระบุปฏิทินและ VAT", bool(ctx.get("calendar")) and bool(ctx.get("vat")))
for g in ctx.get("glossary", []):
    check(4, C, f"glossary '{g['term']}' มีความหมาย", bool(g.get("meaning") or g.get("meaning_by_audience")))
    for aud, mname in (g.get("meaning_by_audience") or {}).items():
        check(4, C, f"glossary '{g['term']}' ({aud}) ชี้ไป metric ที่มีจริง", mname in names, mname)
onto = " ".join(context.get("ontology", []))
for ent in ["customer", "order", "order_line", "product", "store", "return"]:
    check(4, C, f"ontology ครอบคลุม {ent}", re.search(rf"\b{ent}\b", onto) is not None)
for name in gold:
    if name not in models:
        continue
    md = models[name]
    check(4, C, f"gold.{name}: มีคำอธิบาย", bool(md.get("description", "").strip()))
    check(4, C, f"gold.{name}: มีเจ้าของ (meta.owner)", bool(meta(name).get("owner")))
    check(4, C, f"gold.{name}: certified ให้ AI ใช้", meta(name).get("certified") is True)
    documented = {c for c, v in md["columns"].items() if v.get("description", "").strip()}
    undocumented = sorted(cat_cols.get(name, set()) - documented)
    check(4, C, f"gold.{name}: ทุกคอลัมน์มีคำอธิบาย", not undocumented, ", ".join(undocumented))

# ---------------- report ----------------
areas = [S, G, M, C]
gaps = sorted([r for r in results if not r[3]], key=lambda r: r[0])
out = ["# รายงานความพร้อม — domain การขาย (dbt)", "", "| ส่วน | ผ่าน | ทั้งหมด |", "|---|---|---|"]
for a in areas:
    rs = [r for r in results if r[1] == a]
    out.append(f"| {a} | {sum(r[3] for r in rs)} | {len(rs)} |")
out += ["", "## ช่องที่ขาด (ทำตามลำดับ ชั้นล่างก่อน)", ""]
out += [f"{i}. [{r[1]}] {r[2]}" + (f" — {r[4]}" if r[4] else "") for i, r in enumerate(gaps, 1)] or ["ไม่มีช่องที่ขาด"]
for a in areas:
    out += ["", f"## {a}", ""] + [f"- {'✅' if ok else '❌'} {n}" + (f" — {d}" if d else "")
                                  for _, aa, n, ok, d in results if aa == a]
(T / "readiness_report.md").write_text("\n".join(out) + "\n")

print(f"ผ่าน {len(results) - len(gaps)}/{len(results)} รายการ")
for a in areas:
    rs = [r for r in results if r[1] == a]
    print(f"  {a}: {sum(r[3] for r in rs)}/{len(rs)}")
for i, r in enumerate(gaps, 1):
    print(f"  ขาด {i}. [{r[1]}] {r[2]}" + (f" — {r[4]}" if r[4] else ""))
sys.exit(1 if gaps else 0)
