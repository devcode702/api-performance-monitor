import sqlite3

# Connect to (or create) database
conn = sqlite3.connect("api_monitor.db")
cursor = conn.cursor()

# Create table for API logs
cursor.execute("""
CREATE TABLE IF NOT EXISTS api_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    endpoint TEXT,
    status_code INTEGER,
    response_time REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database and table created successfully!")
