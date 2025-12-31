from repository.data_interactor import ContactCrud
from api.server import Contact


class ContactsService:
    """
    this class for now is just moving on the requests 
    but this layer is critical for extending the project and add more logic,
    this layer will do this.
    for example: if I'll want to add logic with pandas, I will do it here.
    """
    @staticmethod 
    def find_id():
        """finding the id base on the fields"""
        pass 
    
    @classmethod
    def convert_to_dict(cls, contact: Contact):
        """convert contact object into dict"""
        return contact.model_dump()
    
    @classmethod
    def convert_to_contact(cls, first_name: str, last_name: str, phone_number: str):
        """convert contact dict to an object"""
        return Contact(first_name=first_name, last_name=last_name, phone_number=phone_number)
    

    
    @staticmethod
    def get_contacts() -> list[Contact]:
        contact_list = ContactCrud.get_all_contacts()
        if contact_list:
            return contact_list 
        return []

    @staticmethod
    def add_contact(contact: Contact):
        contact_dict = ContactsService.convert_to_dict(contact)
        return ContactCrud.create_contact(**contact_dict)
        

    @staticmethod
    def update_contact(id: str, contact: Contact):
        contact_dict = ContactsService.convert_to_dict(contact)
        return ContactCrud.update_contact(**contact_dict)

    @staticmethod
    def delete_contact(id):
        return ContactCrud.delete_contact(id)


