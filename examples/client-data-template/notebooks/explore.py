"""marimo notebook for exploring the warehouse.  uv run marimo edit notebooks/explore.py"""
import marimo

app = marimo.App()


@app.cell
def _():
    import sys
    from pathlib import Path
    sys.path.append(str(Path(__file__).resolve().parents[1]))
    import duckdb
    import marimo as mo
    from settings import DUCKDB_PATH
    con = duckdb.connect(DUCKDB_PATH, read_only=True)
    return con, mo


@app.cell
def _(con):
    con.sql("select * from gold.fct_daily_sales order by order_date").df()
    return


if __name__ == "__main__":
    app.run()
