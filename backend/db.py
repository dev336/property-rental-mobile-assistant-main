import sqlite3
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database.db"
def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript((BASE_DIR / "schema.sql").read_text(encoding="utf-8"))
    conn.executescript((BASE_DIR / "data" / "sample_data.sql").read_text(encoding="utf-8"))
    conn.commit(); conn.close()
    print("Database created successfully.")
if __name__ == "__main__": init_db()
