from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from core.config import setting

def get_database():
    try:
        client = MongoClient(setting.mongo_host , serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("✓ Successfully connected to MongoDB!")
        db = client[setting.mongo_host]
        return db

    except ConnectionFailure as e:
        print(f"Failed to connect to MongoDB: {e}")
        print("Make sure MongoDB is running on localhost:27017")
        return None