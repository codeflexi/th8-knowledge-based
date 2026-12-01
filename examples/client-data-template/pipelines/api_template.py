"""Template: pull a REST API into bronze with dlt's rest_api source. Not run by run_all.py until you enable it.

Steps:
1. Put the API base URL and token in .env (API_BASE_URL, API_TOKEN).
2. Edit RESOURCES: one entry per endpoint, with its primary key and the field used for incremental loads.
3. Run once by hand:  uv run python pipelines/api_template.py
4. When it works, add `api_template.run()` to run_all.py and a silver model that reads bronze.<resource>.
"""
import os
import sys
from pathlib import Path

import dlt
from dlt.sources.rest_api import rest_api_source

sys.path.append(str(Path(__file__).resolve().parents[1]))
from settings import DUCKDB_PATH  # noqa: E402

RESOURCES = [
    {
        "name": "invoices",                      # table name in bronze
        "endpoint": {
            "path": "invoices",
            "params": {
                "updated_since": "{incremental.start_value}",
                "page_size": 200,
            },
            "incremental": {"cursor_path": "updated_at", "initial_value": "2026-01-01T00:00:00Z"},
        },
        "primary_key": "id",
        "write_disposition": "merge",
    },
]


def run():
    source = rest_api_source({
        "client": {
            "base_url": os.environ["API_BASE_URL"],
            "auth": {"type": "bearer", "token": os.environ["API_TOKEN"]},
        },
        "resources": RESOURCES,
    })
    pipeline = dlt.pipeline(pipeline_name="api_to_bronze",
                            destination=dlt.destinations.duckdb(DUCKDB_PATH), dataset_name="bronze")
    print(pipeline.run(source))


if __name__ == "__main__":
    run()
