"""Load CSV / Excel exports into the bronze layer with dlt.

One resource per file. Rows are merged on their primary key, so running twice does not duplicate data.
To add another file of the same kind: copy one @dlt.resource block, change the file name, the primary key,
and add a schema in checks/raw_checks.py with the same name.
"""
import sys
from pathlib import Path

import dlt
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1]))
from checks.raw_checks import validate  # noqa: E402
from settings import DUCKDB_PATH, RAW_DIR  # noqa: E402


def read(name):
    path = RAW_DIR / f"{name}.csv"
    df = pd.read_csv(path, dtype=str)
    return validate(name, df)


@dlt.resource(name="orders", primary_key="order_id", write_disposition="merge")
def orders():
    df = read("orders").drop_duplicates()
    yield df.to_dict(orient="records")


@dlt.resource(name="customers", primary_key="customer_id", write_disposition="merge")
def customers():
    yield read("customers").to_dict(orient="records")


def run():
    pipeline = dlt.pipeline(
        pipeline_name="files_to_bronze",
        destination=dlt.destinations.duckdb(DUCKDB_PATH),
        dataset_name="bronze",
        progress="log",
    )
    info = pipeline.run([orders(), customers()])
    print(info)
    return info


if __name__ == "__main__":
    run()
