from fastapi import APIRouter
import json
import dal
from redis_connection import get_redis_client

router = APIRouter()
redis_client = get_redis_client()
CACHE_TTL = 60

def fetch_with_cache(cache_key, fetch_func):
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    data = fetch_func()
    formatted_data = [{"_id": str(item["_id"]), **{k:v for k,v in item.items() if k!="_id"}} if isinstance(item.get("_id"), dict) else item for item in data]
    redis_client.setex(cache_key, CACHE_TTL, json.dumps(formatted_data))
    return formatted_data

@router.get("/analytics/alerts-by-border-and-priority")
def alerts_by_border_priority():
    return fetch_with_cache("cache:alerts_by_border", dal.get_alerts_by_border_priority)

@router.get("/analytics/top-urgent-zones")
def top_urgent_zones():
    return fetch_with_cache("cache:top_urgent", dal.get_top_urgent_zones)

@router.get("/analytics/distance-distribution")
def distance_distribution():
    return fetch_with_cache("cache:dist_distrib", dal.get_distance_distribution)

@router.get("/analytics/low-visibility-high-activity")
def low_visibility():
    return fetch_with_cache("cache:low_vis", dal.get_low_visibility_high_activity)

@router.get("/analytics/hot-zones")
def hot_zones():
    return fetch_with_cache("cache:hot_zones", dal.get_hot_zones)
