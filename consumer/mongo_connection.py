from pymongo import MongoClient
import os

def get_mongo_collection():
    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    client = MongoClient(uri)
    db = client["border_defense"]
    return db["alerts"]
