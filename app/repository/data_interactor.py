from pymongo import MongoClient 
from schemas.contact_schema import Contact
from core.config import setting
from db.connect_to_db import DBConnection
from bson.objectid import ObjectId

contact = dict(first_name="meir", last_name="gerby", phone_number="054-7952783")

class ContactCrud:


    @staticmethod
    def get_collection():
        """get the connection to db and return the collection of contacts"""
        db = DBConnection.get_database()
        contacts_collection = db[setting.mongo_table] if db is not None else None
        return contacts_collection

    @staticmethod 
    def create_contact(first_name: str, last_name: str, phone_number: str) -> str: 
        """create a new contact within the db"""
        collection = ContactCrud.get_collection()
        _id = None 
        if collection is not None:
            try:
                collection.insert_one({
                        'first_name': first_name,
                        "last_name": last_name,
                        "phone_number": phone_number
                    }) 
                _id = collection.find({"first_name": first_name}, {'_id': True})
                return f"The contact added seccesfully. Contact ID: {_id}" 

            except:
                return "Error: Can't insert the contact into db"
        return "" 
    
    @staticmethod    
    def get_all_contacts() -> list:  
        """return a list of all contacts"""
        collection = ContactCrud.get_collection()
        contacts = None 
        if collection is not None:
            try:
                contacts = collection.find()
                return list(contacts)
            except:
                print("Erorr: didn't get the conntacts' list")
        return []

    @staticmethod
    def update_contact(id: str, contact_data: dict[str, str]) -> bool:
        """update cotact based on its id """
        collection = ContactCrud.get_collection()
        contacts = None 
        if collection is not None: 
            try: 
                contacts = collection.update_one({"_id": ObjectId(id)}, {**contact_data}) 
                if contacts:
                    return True 
            except:
                print("didn't update the contact")
        return False 

    @staticmethod
    def delete_contact(id: str) -> bool: 
        """delete a contact from db dased on its id"""
        collection = ContactCrud.get_collection()
        contacts = None 
        if collection is not None: 
            try: 
                contacts = collection.delete_one({"_id": ObjectId(id)}) 
                if contacts:
                    return True 
            except:
                print("didn't update the contact")
        return False 
