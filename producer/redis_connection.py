import os
from typing import Optional

import redis


class RedisManager:
    def __init__(self):
        self.client: Optional[redis.Redis] = None
        self.redis_host = os.getenv('REDIS_HOST', "localhost")
        self.redis_port = os.getenv('REDIS_PORT', 6379)

    def redis_url(self) -> str:
        return f"redis://{self.redis_host}:{self.redis_port}"

    async def connect(self):
        if self.client:
            return
        try:
            self.client = redis.from_url(
                self.redis_url(),
                encoding="utf-8",
                decode_responses=True
            )
            await self.client.ping()
            print("Connected to Redis.")
        except Exception as e:
            print(f"Redis connection failed: {e}")
            raise e

    async def close(self):
        if self.client:
            await self.client.aclose()
            self.client = None
            print("Redis connection closed.")

    def get_client(self) -> redis.Redis:
        if not self.client:
            raise RuntimeError("Redis not initialized.")
        return self.client


