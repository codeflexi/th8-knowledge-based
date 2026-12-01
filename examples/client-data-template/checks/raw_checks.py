"""Checks on raw files before they enter the warehouse (pandera).

A file that fails stops the run and nothing is written, so bad data never reaches the reports.
To add a rule: add a Check to the right Column below. To check a new file: add a schema to SCHEMAS.
"""
import pandera.pandas as pa

orders = pa.DataFrameSchema(
    {
        "order_id": pa.Column(str, pa.Check.str_matches(r"^O\d+$")),
        "order_date": pa.Column("datetime64[ns]"),
        "customer_id": pa.Column(str, pa.Check.str_matches(r"^C\d+$")),
        "channel": pa.Column(str, pa.Check.isin(["หน้าร้าน", "ออนไลน์", "ค้าส่ง"])),
        "product": pa.Column(str),
        "qty": pa.Column(int, pa.Check.gt(0)),
        "unit_price": pa.Column(float, pa.Check.ge(0)),
        "status": pa.Column(str, pa.Check.isin(["paid", "cancelled", "refunded"])),
    },
    coerce=True,
    strict=True,  # a new or renamed column in the source stops the run (schema drift)
)

customers = pa.DataFrameSchema(
    {
        "customer_id": pa.Column(str, pa.Check.str_matches(r"^C\d+$"), unique=True),
        "name": pa.Column(str),
        "province": pa.Column(str),
        "segment": pa.Column(str),
        "created_at": pa.Column("datetime64[ns]"),
    },
    coerce=True,
    strict=True,
)

SCHEMAS = {"orders": orders, "customers": customers}


def validate(name, df):
    """Return the validated (type-coerced) DataFrame, or raise with every failing row listed."""
    return SCHEMAS[name].validate(df, lazy=True)
