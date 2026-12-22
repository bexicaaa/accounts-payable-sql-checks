import os
import sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
conn = sqlite3.connect(os.path.join(ROOT, "data", "racuni.db"))

print("Tablice:", conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())
print("Računi:", conn.execute("SELECT COUNT(*) FROM racuni").fetchone())
print("Račun 42:", conn.execute("SELECT * FROM racuni WHERE id = 42").fetchall())
print("Račun 42 bez dobavljača:", conn.execute("SELECT * FROM racuni WHERE dobavljac_id IS NULL").fetchall())

conn.close()