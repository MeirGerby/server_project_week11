from pymongo import MongoClient 
from pymongo import MongoClient 
from app.schemas.contact_schema import Contact
# from dotenv import load_dotenv 

client = MongoClient("mongodb://localhost:27017/")
db = client.contacts_db
collection = db.contact


def create_contact(contact_data: dict) -> str: # → returns new contact ID as string
    pass

def get_all_contacts() -> list[Contact]:  # → returns list of Contact objects
    pass

def update_contact(id: str, contact_data: dict) -> bool: # → returns success boolean
    pass

def delete_contact(id: str) -> bool: # → returns success boolean
    pass 