import redis
import os

# Connects to the Redis server
def get_redis_connection():
    host = os.getenv("REDIS_HOST", "localhost")
    return redis.Redis(host=host, port=6379, decode_responses=True)
