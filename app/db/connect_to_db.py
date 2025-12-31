from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from core.config import setting

class DBConnection:
    client = None

    @staticmethod
    def get_database():
        conn = DBConnection.connect_client()
        return conn[setting.mongo_db]

    @staticmethod
    def connect_client() -> MongoClient:
        if DBConnection.client is None:
            try:
                DBConnection.client = MongoClient(setting.mongo_host , serverSelectionTimeoutMS=5000)
                DBConnection.client.admin.command("ping")
                print("✓ Successfully connected to MongoDB!")
            except ConnectionFailure as e:
                print(f"Failed to connect to MongoDB: {e}")
                print("Make sure MongoDB is running on localhost:27017")
                raise 


        return DBConnection.client # type: ignore


def get_database():
    try:
        client = MongoClient(setting.mongo_host , serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("✓ Successfully connected to MongoDB!")
        db = client[setting.mongo_db]
        return db

    except ConnectionFailure as e:
        print(f"Failed to connect to MongoDB: {e}")
        print("Make sure MongoDB is running on localhost:27017")
        return None