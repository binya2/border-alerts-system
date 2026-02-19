import json
from datetime import datetime
from redis_connection import get_redis_connection
from mongo_connection import get_mongo_collection

def run_consumer():
    r = get_redis_connection()
    collection = get_mongo_collection()

    while True:
        result = r.blpop(["urgent_queue", "normal_queue"], timeout=0)
        if result:
            queue, data = result
            alert = json.loads(data)
            try:
                alert["insertion_time"] = datetime.now().isoformat()
            except Exception as e:
                print(alert, e)
            collection.insert_one(alert)
            print(f"Inserted to Mongo from {queue}")

if __name__ == "__main__":
    run_consumer()
