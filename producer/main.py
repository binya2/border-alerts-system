

from producer.priority_logic import  produce_orders
from producer.redis_connection import RedisManager






if __name__ == "__main__":
    redis_manager = RedisManager()
    redis_manager.connect()
    produce_orders(redis_manager.get_client())
