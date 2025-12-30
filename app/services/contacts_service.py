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
    @staticmethod
    def get_contacts():
        ContactCrud.get_all_contacts()

    @staticmethod
    def add_contact(contact: Contact):
        contact_dict = contact.model_dump()
        ContactCrud.create_contact(**contact_dict)

    @staticmethod
    def update_contact(contact: Contact):
        contact_dict = contact.model_dump()
        ContactCrud.update_contact(**contact_dict)

    @staticmethod
    def delete_contact():
        ContactCrud.delete_contact()


