import sqlite3
import os

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, "database.db")

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hospital TEXT,
    username TEXT,
    rating INTEGER,
    review TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database Created Successfully!")