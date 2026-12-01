"""Run everything in order: raw checks + load (dlt) -> models + tests (dbt) -> short summary.

    uv run run_all.py            # full run
    uv run run_all.py --skip-load  # rebuild models only (after editing SQL)

Exit code is non-zero if any step fails, so a scheduler (cron, GitHub Actions) shows the run as failed.
"""
import os
import sys
from pathlib import Path

import duckdb
from dbt.cli.main import dbtRunner

from settings import DUCKDB_PATH
from pipelines import files_to_bronze

ROOT = Path(__file__).resolve().parent


def build_models():
    os.environ["DUCKDB_PATH"] = DUCKDB_PATH  # profiles.yml reads it
    res = dbtRunner().invoke(["build", "--project-dir", str(ROOT / "transform"), "--profiles-dir", str(ROOT / "transform")])
    if not res.success:
        sys.exit("dbt build failed: see the messages above (a failing test stops the gold tables from updating).")


def summary():
    # same process as dbt, so open with the same (default) config
    with duckdb.connect(DUCKDB_PATH) as con:
        rows = con.sql("select channel, sum(orders) orders, sum(revenue) revenue from gold.fct_daily_sales group by 1 order by 3 desc").fetchall()
    print("\nยอดขายตามช่องทาง (gold.fct_daily_sales)")
    for ch, n, rev in rows:
        print(f"  {ch:<10} {n:>4} orders  {rev:>12,.2f} บาท")


if __name__ == "__main__":
    if "--skip-load" not in sys.argv:
        files_to_bronze.run()
    build_models()
    summary()
