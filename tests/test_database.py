
import sqlite3
from pathlib import Path
from datetime import datetime
from contextlib import closing

DB_PATH = Path(__file__).with_name("drafts.db")


def init_db():
    with closing(sqlite3.connect(DB_PATH)) as con:
        with con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS drafts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    action TEXT NOT NULL,
                    request TEXT NOT NULL,
                    subject TEXT NOT NULL,
                    body TEXT NOT NULL
                )
            """)


def save_draft(action, request, subject, body):
    with closing(sqlite3.connect(DB_PATH)) as con:
        with con:
            con.execute(
                """
                INSERT INTO drafts
                (created_at, action, request, subject, body)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    action,
                    request,
                    subject,
                    body
                )
            )


def get_drafts():
    with closing(sqlite3.connect(DB_PATH)) as con:
        con.row_factory = sqlite3.Row

        rows = con.execute(
            "SELECT * FROM drafts ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]
