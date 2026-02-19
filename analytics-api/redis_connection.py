import redis
import os

def get_redis_client():
    host = os.getenv("REDIS_HOST", "localhost")
    return redis.Redis(host=host, port=6379, decode_responses=True)
