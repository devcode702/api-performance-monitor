import streamlit as st
import sqlite3
import pandas as pd
import requests
from datetime import datetime
import time

# ===== Dark theme setup =====
st.set_page_config(page_title="API Performance Monitor", page_icon="🚀", layout="wide")
st.markdown("<style>body{background-color:#0E1117;color:white;}</style>", unsafe_allow_html=True)

# ===== Sidebar Settings =====
st.sidebar.header("API Monitor Settings")
endpoint_input = st.sidebar.text_input("Enter API URL:", "https://jsonplaceholder.typicode.com/posts")
refresh_interval = st.sidebar.number_input("Refresh interval (seconds):", min_value=1, value=10)
slow_threshold = st.sidebar.number_input("Slow Response Threshold (ms):", min_value=100, value=1000)

# ===== Database setup =====
conn = sqlite3.connect("api_monitor.db", check_same_thread=False)
cursor = conn.cursor()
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

# ===== Function to log API =====
def log_api(endpoint):
    try:
        resp = requests.get(endpoint, timeout=10)
        status = resp.status_code
        response_time = resp.elapsed.total_seconds() * 1000  # convert to ms
    except:
        status = None
        response_time = None
    
    cursor.execute(
        "INSERT INTO api_logs (endpoint, status_code, response_time) VALUES (?, ?, ?)",
        (endpoint, status, response_time)
    )
    conn.commit()
    return status, response_time

# ===== Main Dashboard =====
st.title("🚀 Interactive API Performance Monitor")
st.write("Monitor your APIs live with metrics, charts, and colored logs")

if st.button("Test API Now"):
    status, resp_time = log_api(endpoint_input)
    st.success(f"Status: {status} | Response Time: {round(resp_time,2)} ms")

# Fetch logs
df = pd.read_sql("SELECT * FROM api_logs WHERE endpoint=? ORDER BY timestamp DESC", conn, params=(endpoint_input,))

if not df.empty:
    # Metrics
    total_checks = len(df)
    success_rate = round((df['status_code'].between(200,299).sum()/total_checks)*100,2)
    avg_resp = round(df['response_time'].mean(),2)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Checks", total_checks)
    col2.metric("Success Rate", f"{success_rate}%")
    col3.metric("Average Response Time", f"{avg_resp} ms")
    
    # Response Time Trend
    st.subheader("📈 Response Time Trend")
    st.line_chart(df[['timestamp','response_time']].set_index('timestamp'))

# ===== Auto-refresh =====
st_autorefresh = st.experimental_rerun
time.sleep(refresh_interval)
