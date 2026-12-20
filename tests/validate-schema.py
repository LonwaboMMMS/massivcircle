import pathlib
import sqlite3

schema = pathlib.Path(__file__).resolve().parents[1] / "schema.sql"
connection = sqlite3.connect(":memory:")
connection.executescript(schema.read_text(encoding="utf-8"))
required = {"users", "profiles", "sessions", "posts", "follows", "reactions", "comments", "reposts", "bookmarks", "notifications"}
found = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
missing = required - found
if missing:
    raise SystemExit(f"Missing tables: {sorted(missing)}")
print(f"Schema OK: {len(found)} tables created.")
