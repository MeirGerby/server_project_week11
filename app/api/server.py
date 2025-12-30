from fastapi import FastAPI 
import uvicorn 
from app.schemas.contact_schema import Contact 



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

# uvicorn.run(app, host="localhost", port=5000)
    # @staticmethod
    # def get_contacts():
    #     server.get_all_contacts()

    # @staticmethod
    # def add_contact():
    #     server.add_new_contacts() 

    # @staticmethod
    # def update_contact():
    #     server.update_contact() 

    # @staticmethod
    # def delete_contact():
    #     server.delete_contact()