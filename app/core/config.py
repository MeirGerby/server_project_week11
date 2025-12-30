# from pydantic_settings import BaseSettings 
from dotenv import load_dotenv 
import os 

HOST = os.getenv("MONGO_HOST")
MONGO_DB = os.getenv("MONGO_DB")
MONGO_PORT = os.getenv("MONGO_PORT")
