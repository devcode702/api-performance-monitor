🚀 Interactive API Performance Monitor

A real-time dashboard to track API health, uptime, response time, failures, and performance trends — built using Python + Streamlit.

📸 Dashboard Preview

⭐ Features
✅ Real-Time API Monitoring

Continuously checks any API endpoint

Measures response time, latency, uptime, and failures

📊 Visual Metrics

Success vs failure stats

Response time trend chart

Total checks

Avg response time

API health indicator

⚙️ Custom Inputs

User can enter any API URL

Refresh interval selection

Slow response threshold

Toggle monitoring on/off

🗄 SQLite Logging

Every API call is stored in database

Helpful for audits, reports, and debugging

🎨 Modern Interface

Clean UI with Streamlit

Auto-refresh

User-friendly layout

🏗 Project Structure
api-monitor/
│
├── main.py                # Main dashboard UI
├── dashboard.py           # Alternative dashboard
├── combined_dashboard.py  # Optional combined file
├── monitor_api.py         # API checking logic
├── scheduler.py           # Monitoring scheduler
├── setup_db.py            # Initialize SQLite DB
├── requirements.txt       
├── images/
│   └── capture_20251209071847702.bmp
└── README.md

⚙️ Installation
1️⃣ Clone the repository
git clone https://github.com/devcode702/api-performance-monitor.git
cd api-performance-monitor

2️⃣ Create a virtual environment
python -m venv .venv

3️⃣ Activate it

Windows:

.venv\Scripts\activate


Mac/Linux:

source .venv/bin/activate

4️⃣ Install dependencies
pip install -r requirements.txt

5️⃣ Initialize the database
python setup_db.py

▶️ Running the Dashboard
Start the main dashboard:
streamlit run main.py


Or run the alternative UI:

streamlit run dashboard.py


Or the combined dashboard:

streamlit run combined_dashboard.py

🧠 How It Works
🔍 API Monitoring Logic

Sends a GET request

Calculates response time

Detects failure or success

Flags slow responses

Logs data into SQLite

📊 Dashboard Components

Metrics cards

Latency graph

Logs table

Auto-refresh every few seconds

User inputs for URL & settings

📦 Tech Stack
Component	Technology
UI	Streamlit
Backend	Python
Database	SQLite
Charts	Streamlit line chart
Scheduler	Python loop / schedule
🔮 Future Enhancements

Email / WhatsApp / Slack alerts

Multi-API monitoring

Export logs to CSV/Excel

Authentication for secure usage

Docker deployment

Dark/light theme toggle

🤝 Contributing

Contributions are welcome!
Feel free to open issues or submit PRs.

📜 License

This project is licensed under the MIT License.