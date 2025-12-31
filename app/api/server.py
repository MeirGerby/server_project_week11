from fastapi import FastAPI 
from schemas.contact_schema import Contact 
from services.contacts_service import ContactsService



app = FastAPI()

@app.get("/contacts")
def get_all_contacts() -> list[Contact]:
    contacts = ContactsService.get_contacts()
    if contacts:
        return contacts
    return []

@app.post("/contacts")
def add_new_contacts(contact: Contact) -> str:
    return ContactsService.add_contact(contact)
    
@app.put("/contacts/{id}")
def update_contact(id, contact: Contact) -> str:
    if ContactsService.update_contact(id, contact):
        return f"the contact updated seccessfully"
    else:
        return f"the contact did not updated seccessfully"

@app.delete("/contacts/{id}")
def delete_contact(id) -> str:
    if ContactsService.delete_contact(id):
        return f"the contact removed seccessfully"
    else:
        return f"the contact did not removed seccessfully"


