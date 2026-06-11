"""
database/db_connect.py — SQLite / PostgreSQL connector
"""

import sqlite3
import sys
import os
from pathlib import Path
from contextlib import contextmanager

import pandas as pd

# Allow imports from project root
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config import DB_PATH, SCHEMA_PATH


def init_db():
    """Create tables from schema.sql if they don't exist."""
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
    with get_connection() as conn:
        conn.executescript(schema_sql)


@contextmanager
def get_connection():
    """Context-manager that yields a sqlite3 connection and closes it on exit."""
    conn = sqlite3.connect(str(DB_PATH), timeout=60.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        yield conn
    finally:
        conn.close()


def execute_query(sql: str, params=None) -> pd.DataFrame:
    """Run a SELECT query and return results as a DataFrame."""
    with get_connection() as conn:
        return pd.read_sql_query(sql, conn, params=params)


def execute_write(sql: str, params=None):
    """Run a non-SELECT statement (INSERT/UPDATE/DELETE)."""
    with get_connection() as conn:
        cur = conn.cursor()
        if params:
            cur.execute(sql, params)
        else:
            cur.execute(sql)
        conn.commit()
        return cur.rowcount


def bulk_insert_df(df: pd.DataFrame, table: str, if_exists: str = "append"):
    """Write a DataFrame to a SQLite table using pandas to_sql."""
    with get_connection() as conn:
        df.to_sql(table, conn, if_exists=if_exists, index=False, method="multi", chunksize=500)
        conn.commit()


def get_table_info() -> pd.DataFrame:
    """Return metadata about all tables in the DB."""
    return execute_query(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
    )


if __name__ == "__main__":
    init_db()
    print("[OK] Database initialised at:", DB_PATH)
    print(get_table_info())
