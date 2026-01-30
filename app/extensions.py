import os 
from pymongo import MongoClient

MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise RuntimeError("MONGO_URI environment variable are not set")

client = MongoClient(MONGO_URI)

db = client["webhook_db"]
events_collection = db["events"]
