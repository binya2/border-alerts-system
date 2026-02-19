import json
import os
import time
from pathlib import Path

from redis_connection import get_redis_connection
from priority_logic import classify_priority

def run_producer():
    r = get_redis_connection()

    file_path = Path(__file__).resolve().parent.parent / "data/border_alerts.json"

    while not os.path.exists(file_path):
        print(file_path)
        time.sleep(1)

    with open(file_path, "r") as f:
        alerts = json.load(f)

    for alert in alerts:
        priority = classify_priority(alert)
        alert["priority"] = priority

        queue_name = "urgent_queue" if priority == "URGENT" else "normal_queue"
        r.rpush(queue_name, json.dumps(alert))
        print(f"Pushed to {queue_name}: {alert.get('zone')}")

if __name__ == "__main__":
    run_producer()
