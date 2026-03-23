import requests
import time

def check_internet():
    try:
        requests.get("https://www.google.com", timeout=5)
        return True
    except:
        return False

while True:
    if check_internet():
        print("Internet is ON")
    else:
        print("Internet is OFF")
        
    time.sleep(5)