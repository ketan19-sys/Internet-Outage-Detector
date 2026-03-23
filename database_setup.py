import sqlite3

conn = sqlite3.connect("outages.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS outages(
id INTEGER PRIMARY KEY AUTOINCREMENT,
start_time TEXT,
end_time TEXT,
duration TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")