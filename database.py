import sqlite3

conn = sqlite3.connect("data/farmers.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS farmers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    village TEXT,
    crop TEXT,
    land REAL
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")