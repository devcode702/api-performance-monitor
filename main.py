import streamlit as st
import pandas as pd
import sqlite3
import requests
import time
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="API Performance Monitor",
    page_icon="🚀",
    layout="wide"
)

# =========================
# CUSTOM DARK THEME CSS
# =========================
st.markdown("""
<style>
body {
    background-color: #0E1117;
}
[data-testid="stSidebar"] {
    background-color: #161B22;
}
h1, h2, h3 {
    color: #E6EDF3;
}
.metric-box {
    background-color: #161B22;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
}
.success {
    color: #2ECC71;
}
.warning {
    color: #F39C12;
}
.error {
    color: #E74C3C;
}
</style>
""", unsafe_allow_html=True)

# =========================
# DATABASE SETUP
# =========================
conn = sqlite3.connect("api_monitor.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS api_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    status INTEGER,
    response_time_ms REAL,
    success INTEGER,
    url TEXT
)
""")
conn.commit()

# =========================
# SIDEBAR SETTINGS (LEFT PANEL)
# =========================
st.sidebar.title("🟢 API Monitor Settings")

api_url = st.sidebar.text_input(
    "Enter API URL:",
    "https://jsonplaceholder.typicode.com/posts"
)

refresh_interval = st.sidebar.number_input(
    "Refresh interval (seconds):",
    min_value=2,
    max_value=60,
    value=10
)

slow_threshold = st.sidebar.number_input(
    "Slow Response Threshold (ms):",
    min_value=100,
    max_value=5000,
    value=1000
)

start_monitor = st.sidebar.button("▶ Start Monitoring")

# =========================
# API CHECK FUNCTION
# =========================
def check_api(url):
    try:
        response = requests.get(url, timeout=10)
        status = response.status_code
        response_time = round(response.elapsed.total_seconds() * 1000, 2)
        success = 1 if 200 <= status < 300 else 0
    except:
        status = 0
        response_time = 0
        success = 0

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO api_logs (timestamp, status, response_time_ms, success, url)
        VALUES (?, ?, ?, ?, ?)
    """, (timestamp, status, response_time, success, api_url))

    conn.commit()

# =========================
# AUTO MONITOR LOOP
# =========================
if start_monitor:
    with st.spinner("Monitoring Started..."):
        check_api(api_url)
        time.sleep(refresh_interval)
        st.rerun()


# =========================
# LOAD DATA
# =========================
df = pd.read_sql(
    "SELECT * FROM api_logs WHERE url=? ORDER BY id DESC",
    conn,
    params=(api_url,)
)

# =========================
# MAIN DASHBOARD UI
# =========================
st.markdown("## 🚀 Interactive API Performance Monitor")
st.caption("Monitor your APIs live with metrics, charts, and colored logs")

if not df.empty:
    total_checks = len(df)
    success_rate = round(df["success"].mean() * 100, 2)
    avg_response_time = round(df["response_time_ms"].mean(), 2)

    col1, col2, col3 = st.columns(3)

    col1.markdown(f"""
    <div class="metric-box">
        <h3>Total Checks</h3>
        <h2>{total_checks}</h2>
    </div>
    """, unsafe_allow_html=True)

    col2.markdown(f"""
    <div class="metric-box">
        <h3>Success Rate</h3>
        <h2>{success_rate} %</h2>
    </div>
    """, unsafe_allow_html=True)

    col3.markdown(f"""
    <div class="metric-box">
        <h3>Average Response Time</h3>
        <h2>{avg_response_time} ms</h2>
    </div>
    """, unsafe_allow_html=True)

# =========================
# RESPONSE TREND CHART
# =========================
st.markdown("### 📈 Response Time Trend")

if not df.empty:
    chart_df = df[["timestamp", "response_time_ms"]].copy()
    chart_df["timestamp"] = pd.to_datetime(chart_df["timestamp"])

    st.line_chart(chart_df.set_index("timestamp"))

# =========================
# LOGS TABLE (LIKE YOUR IMAGE)
# =========================
st.markdown("## 📌 API Logs")

if not df.empty:

    def highlight(row):
        if row["response_time_ms"] > slow_threshold:
            return ["background-color:#5C1A1B"] * len(row)
        elif row["success"] == 1:
            return ["background-color:#113B2F"] * len(row)
        else:
            return ["background-color:#4B1E15"] * len(row)

    styled_df = df.style.apply(highlight, axis=1)

    st.dataframe(styled_df, use_container_width=True)

else:
    st.info("No logs yet. Click **Start Monitoring** to begin.")
