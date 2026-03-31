import sqlite3
from pathlib import Path

from config import Config


def _ensure_database_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def get_db() -> sqlite3.Connection:
    db_path = Config.DATABASE_PATH
    _ensure_database_parent(db_path)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    return db


def init_db() -> None:
    db = get_db()
    try:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        db.commit()
    finally:
        db.close()
