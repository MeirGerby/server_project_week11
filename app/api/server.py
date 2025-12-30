from fastapi import FastAPI 
import uvicorn 
# from typing import Annotated
# from pydantic import BaseModel, Field
from app.schemas.contact_schema import Contact 
# from pymongo import MongoClient 
# class Contact(BaseModel):
#     first_name: Annotated[str, Field(max_length=50)] 
#     last_name: Annotated[str, Field(max_length=50)] 
#     phone_number: Annotated[str, Field(max_length=20)]  

app = FastAPI()

@app.get("/contacts")
def get_all_contacts() -> list[Contact]:
    return []

@app.post("/contacts")
def add_new_contacts(contact: Contact) -> str:
    return f""

@app.put("/contacts/{id}")
def update_contact(id, contact: Contact) -> str:
    return f""

@app.delete("/contacts/{id}")
def delete_contact(id) -> str:
    return f"" 

# client = MongoClient("mongodb://localhost:27017/")
# db = client.mydb 
# collection = db.users
# collection.insert_one({
#     "Name": "David", "Age": 25
# })

# uvicorn.run(app, host="localhost", port=5000)
