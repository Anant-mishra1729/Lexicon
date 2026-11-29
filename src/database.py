import sqlite3
from pathlib import Path
from urllib.parse import quote

from gi.repository import GLib

APP_NAME = "lexicon"

def _get_database_path() -> Path:
    for data_dir in GLib.get_system_data_dirs():
        installed_path = Path(data_dir) / APP_NAME / "dictionary.db"
        if installed_path.exists():
            return installed_path

    local_path = Path(__file__).resolve().parent.parent / "data" / "dictionary.db"
    print(local_path)
    if local_path.exists():
        return local_path

    raise FileNotFoundError(f"dictionary.db not found at {local_path}")


DATABASE_PATH = _get_database_path()


def search_words(query, limit=15):
    if not query:
        return []

    # Open in read-only URI mode so it works inside read-only Flatpak/system dirs
    db_uri = f"file:{quote(str(DATABASE_PATH))}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)

    try:
        rows = conn.execute(
            """
            SELECT word, pos
            FROM words
            WHERE norm LIKE ?
            AND frequency >= 3.0
            GROUP BY norm, word, pos
            ORDER BY frequency DESC, MIN(rank)
            LIMIT ?
            """,
            (query.lower() + "%", limit)
        ).fetchall()

        return rows

    finally:
        conn.close()

def random_word():
    db_uri = f"file:{quote(str(DATABASE_PATH))}?mode=ro"
    conn = sqlite3.connect(db_uri, uri=True)

    try:
        rows = conn.execute(
            """
            SELECT w.norm, w.pos, s.definition
            FROM words w join synsets s on s.id = w.synset_id
            WHERE w.frequency >= 3 and rank = 1
            ORDER BY RANDOM()
            LIMIT 1;

            """
        ).fetchone()

        return rows

    finally:
        conn.close()
