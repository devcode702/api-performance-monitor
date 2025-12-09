import requests
import sqlite3
from datetime import datetime

def monitor_api(endpoint):
    try:
        response = requests.get(endpoint, timeout=10)
        status = response.status_code
        response_time = response.elapsed.total_seconds()
    except requests.exceptions.RequestException:
        status = None
        response_time = None

    # Log into SQLite
    conn = sqlite3.connect("api_monitor.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO api_logs (endpoint, status_code, response_time) VALUES (?, ?, ?)",
        (endpoint, status, response_time)
    )
    conn.commit()
    conn.close()

    print(f"{datetime.now()} | {endpoint} | Status: {status} | Response Time: {response_time}")
