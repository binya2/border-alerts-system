from mongo_connection import get_mongo_db


def get_alerts_by_border_priority():
    db = get_mongo_db()
    pipeline = [
        {
            "$group":
                {
                    "_id":
                        {
                            "border": "$border",
                            "priority": "$priority"
                        },
                    "count": {"$sum": 1}
                }
        }
    ]
    return list(db.alerts.aggregate(pipeline))


def get_top_urgent_zones():
    db = get_mongo_db()
    pipeline = [
        {
            "$match": {"priority": "URGENT"}
        },
        {
            "$group":
                {
                    "_id": "$zone",
                    "urgent_count": {"$sum": 1}
                }
        },
        {
            "$sort": {"urgent_count": -1}
        },
        {
            "$limit": 5
        }
    ]
    return list(db.alerts.aggregate(pipeline))


def get_distance_distribution():
    db = get_mongo_db()
    pipeline = [
        {
            "$bucket":
                {
                    "groupBy": "$distance_from_fence_m",
                    "boundaries": [1, 300, 800, 1500],
                    "default": "Other",
                    "output":
                        {
                            "count": {"$sum": 1}
                        }
                }
        }
    ]
    return list(db.alerts.aggregate(pipeline))


def get_low_visibility_high_activity():
    db = get_mongo_db()
    pipeline = [
        {
            "$match":
                {
                    "visibility_quality": {"$lte": 0.3},
                    "people_count": {"$gte": 5}
                }
        },
        {
            "$group":
                {
                    "_id": "$zone",
                    "count": {"$sum": 1}
                }
        }
    ]
    return list(db.alerts.aggregate(pipeline))


def get_hot_zones():
    db = get_mongo_db()
    pipeline = [
        {
            "$match": {"priority": "URGENT"}
        },
        {
            "$group":
                {
                    "_id": "$zone",
                    "avg_distance": {"$avg": "$distance_from_fence_m"},
                    "urgent_count": {"$sum": 1}
                }
        },
        {
            "$sort": {"urgent_count": -1, "avg_distance": 1}
        }
    ]
    return list(db.alerts.aggregate(pipeline))
