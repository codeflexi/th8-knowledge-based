"""Ask the gold tables a question in Thai (Pydantic AI). Read-only: the agent can only run SELECT on gold.*

    uv sync --extra ai
    uv run python agents/ask_data.py "เดือนนี้ช่องทางไหนขายดีที่สุด"

Needs the provider's API key in .env (e.g. ANTHROPIC_API_KEY) and AGENT_MODEL. AGENT_MODEL=test runs offline
with a fake model, to check the wiring. To change how it answers, edit agents/prompts/system.md (no code).
Every question and answer is appended to the table ops.agent_log, so a person can review what it said.
"""
import re
import sys
from datetime import datetime
from pathlib import Path

import duckdb
from pydantic_ai import Agent

sys.path.append(str(Path(__file__).resolve().parents[1]))
from settings import AGENT_MODEL, DUCKDB_PATH  # noqa: E402

PROMPT = (Path(__file__).parent / "prompts" / "system.md").read_text(encoding="utf-8")
ALLOWED = re.compile(r"^\s*(with|select)\b", re.I)
FORBIDDEN = re.compile(r"\b(insert|update|delete|drop|alter|create|copy|attach|install|load|pragma)\b", re.I)


def model():
    if AGENT_MODEL == "test":
        from pydantic_ai.models.test import TestModel
        return TestModel()
    return AGENT_MODEL


agent = Agent(model(), instructions=PROMPT)


@agent.tool_plain
def list_tables() -> str:
    """List the gold tables and their columns."""
    with duckdb.connect(DUCKDB_PATH, read_only=True) as con:
        rows = con.sql("select table_name, column_name, data_type from information_schema.columns "
                       "where table_schema = 'gold' order by table_name, ordinal_position").fetchall()
    return "\n".join(f"gold.{t}.{c} ({d})" for t, c, d in rows)


@agent.tool_plain
def run_sql(query: str) -> str:
    """Run one read-only SELECT on gold.* tables and return up to 50 rows as CSV."""
    if not ALLOWED.match(query) or FORBIDDEN.search(query) or re.search(r"\b(bronze|silver|ops)\.", query, re.I):
        return "ปฏิเสธ: ใช้ได้เฉพาะ SELECT บนตาราง gold.*"
    with duckdb.connect(DUCKDB_PATH, read_only=True) as con:
        return con.sql(query).limit(50).df().to_csv(index=False)


def log(question, answer):
    with duckdb.connect(DUCKDB_PATH) as con:
        con.sql("create schema if not exists ops")
        con.sql("create table if not exists ops.agent_log (asked_at timestamp, model varchar, question varchar, answer varchar)")
        con.execute("insert into ops.agent_log values (?, ?, ?, ?)", [datetime.now(), AGENT_MODEL, question, answer])


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "ยอดขายรวมแยกตามช่องทางเป็นเท่าไร"
    answer = agent.run_sync(question).output
    log(question, str(answer))
    print(answer)
