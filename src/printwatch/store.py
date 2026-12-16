"""Учебный журнал. Фото загружаются из пакета, оценки остаются на компьютере."""

import sqlite3
from pathlib import Path

FRAMES = Path(__file__).with_name("frames")
DEFAULT_DB = Path.home() / ".printwatch-2107" / "lesson02.sqlite"
SESSIONS = {"A": 175, "B": 430, "C": 595}
LABELS = {"normal": "Норма", "problem": "Проблема", "unclear": "Не видно"}


def connect(path: Path = DEFAULT_DB) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS sessions (
            id TEXT PRIMARY KEY, source TEXT NOT NULL, job_id TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS frames (
            id TEXT PRIMARY KEY, session_id TEXT NOT NULL REFERENCES sessions(id),
            position INTEGER NOT NULL, seconds INTEGER NOT NULL, image_ref TEXT NOT NULL,
            UNIQUE(session_id, position)
        );
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY, frame_id TEXT NOT NULL REFERENCES frames(id),
            reason TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS annotations (
            frame_id TEXT PRIMARY KEY REFERENCES frames(id),
            label TEXT NOT NULL CHECK(label IN ('normal','problem','unclear')),
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
    """)
    with db:
        for code, start in SESSIONS.items():
            db.execute("INSERT OR IGNORE INTO sessions VALUES (?, 'FullHeat', '0000CB')", (code,))
            for i in range(1, 11):
                name = f"{code}{i:02}"
                db.execute(
                    "INSERT OR IGNORE INTO frames VALUES (?, ?, ?, ?, ?)",
                    (name, code, i, start + 5 * (i - 1), f"{name}.png"),
                )
        for i, frame in enumerate(("A03", "A09", "B02", "B08", "C08"), 1):
            db.execute("INSERT OR IGNORE INTO alerts VALUES (?, ?, 'Учебный пример')", (i, frame))
    return db


def frames(db: sqlite3.Connection, session_id: str) -> list[dict]:
    return [
        dict(row)
        for row in db.execute(
            """SELECT f.*, s.source, s.job_id, a.label, e.reason
           FROM frames f JOIN sessions s ON s.id=f.session_id
           LEFT JOIN annotations a ON f.id=a.frame_id
           LEFT JOIN alerts e ON f.id=e.frame_id
           WHERE f.session_id=? ORDER BY f.position""",
            (session_id,),
        )
    ]


def save(db: sqlite3.Connection, frame_id: str, label: str) -> None:
    with db:
        db.execute(
            """INSERT INTO annotations (frame_id, label) VALUES (?, ?)
               ON CONFLICT(frame_id) DO UPDATE SET label=excluded.label,
               updated_at=CURRENT_TIMESTAMP""",
            (frame_id, label),
        )
