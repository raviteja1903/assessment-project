import os
from datetime import datetime

LOG_FILE = "output/logs.txt"

def log_message(message):

    os.makedirs("output", exist_ok=True)

    with open(LOG_FILE, "a", encoding="utf-8") as file:

        file.write(
            f"[{datetime.now()}] {message}\n"
        )

    print(message)