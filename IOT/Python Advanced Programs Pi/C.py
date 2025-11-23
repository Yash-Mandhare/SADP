# c) Print current time for 10 times with 10-second interval

import time
from datetime import datetime

for _ in range(10):
    current = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("Current Time:", current)
    time.sleep(10)   # wait 10 seconds
