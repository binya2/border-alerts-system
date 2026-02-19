from pymongo import MongoClient
import os

def get_mongo_db():
    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    client = MongoClient(uri)
    return client["border_defense"]
