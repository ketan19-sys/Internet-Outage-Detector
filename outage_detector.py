import requests
import time
import sqlite3
from datetime import datetime

internet_status = True
outage_start = None

def check_internet():
    try:
        requests.get("https://www.google.com", timeout=5)
        return True
    except:
        return False

while True:

    status = check_internet()

    if not status and internet_status:
        outage_start = datetime.now()
        print("Internet outage started:", outage_start)

    elif status and not internet_status:
        outage_end = datetime.now()
        duration = outage_end - outage_start

        print("Internet restored:", outage_end)
        print("Outage duration:", duration)

        conn = sqlite3.connect("outages.db")
        cursor = conn.cursor()

        cursor.execute(
        "INSERT INTO outages (start_time, end_time, duration) VALUES (?, ?, ?)",
        (str(outage_start), str(outage_end), str(duration))
        )

        conn.commit()
        conn.close()

    internet_status = status

    time.sleep(5)