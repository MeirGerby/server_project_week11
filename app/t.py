# from repository.data_interactor import ContactCrud 
from core.config import setting 



from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from typing import List, Dict, Optional


# MongoDB Client Setup
def get_database():
    try:
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print("✓ Successfully connected to MongoDB!")
        db = client[setting.mongo_db]
        return db
    
    except ConnectionFailure as e:
        print(f"✗ Failed to connect to MongoDB: {e}")
        print("Make sure MongoDB is running on localhost:27017")
        return None


class ContactCrud:

    @classmethod
    def get_collection(cls):
        """get the connection to db and return the collection of contacts"""
        db = get_database()
        contacts_collection = db[setting.mongo_table] if db is not None else None
        return contacts_collection 

    @staticmethod 
    def create_contact(first_name: str, last_name: str, phone_number: str): # -> str: # → returns new contact ID as string
        """create a new contact within the db"""
        collection = ContactCrud.get_collection()
        if collection is not None:
            try:
                collection.insert_one({
                        'first_name': first_name,
                        "last_name": last_name,
                        "phone_number": phone_number
                    }) 
            except:
                print("Error: Can't insert the contact into db")



ContactCrud.create_contact("meir","gerby","0547952783")

