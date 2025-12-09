import streamlit as st
import sqlite3
import pandas as pd
from monitor_api import monitor_api

st.title("API Performance Monitor")

# User input for API URL
endpoint_input = st.text_input("Enter API URL to search/test:")

if endpoint_input:
    if st.button("Test & Log API"):
        monitor_api(endpoint_input)
        st.success(f"API tested and logged: {endpoint_input}")

    # Connect to database
    conn = sqlite3.connect("api_monitor.db")
    df = pd.read_sql(
        "SELECT * FROM api_logs WHERE endpoint = ? ORDER BY timestamp DESC",
        conn,
        params=(endpoint_input,)
    )
    conn.close()

    if df.empty:
        st.warning("No logs found for this API yet.")
    else:
        st.subheader(f"Performance logs for {endpoint_input}")
        st.dataframe(df)

        # Line chart for response time
        st.line_chart(df.pivot(index='timestamp', columns='endpoint', values='response_time'))

        # Summary stats
        st.write("**Summary Statistics:**")
        st.write(df[['response_time']].describe())
else:
    st.info("Enter an API URL above to see its performance logs.")
