"""Shared settings: every script reads paths and keys from here (values come from .env)."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

# Where the warehouse lives. A local file for solo / small clients; "md:<db>" for MotherDuck.
DUCKDB_PATH = os.getenv("DUCKDB_PATH", str(ROOT / "data" / "warehouse.duckdb"))
RAW_DIR = Path(os.getenv("RAW_DIR", ROOT / "data" / "raw"))

# AI agent (optional): provider:model, e.g. anthropic:claude-sonnet-5-5 · openai:<model> · google-gla:<model> · test
AGENT_MODEL = os.getenv("AGENT_MODEL", "anthropic:claude-sonnet-5-5")
