import schedule
import time
from monitor_api import monitor_api

# List of APIs to monitor periodically
endpoints = [
    "https://jsonplaceholder.typicode.com/posts",
    "https://api.github.com"
]

# Schedule each endpoint to run every 1 minute
for endpoint in endpoints:
    schedule.every(1).minutes.do(monitor_api, endpoint=endpoint)

print("Scheduler started. Monitoring APIs...")

while True:
    schedule.run_pending()
    time.sleep(1)
