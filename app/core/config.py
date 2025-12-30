# from pydantic_settings import BaseSettings 
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field 

class Setting(BaseSettings):
    mongo_host: str # = Field(default="localhost")
    mongo_db: str # = Field(default='contactsdb')
    mongo_port: str # = Field(default='27017')
    mongo_table: str # = Field(default='contacts')

    model_config = SettingsConfigDict(
        env_file = ".env",
        case_sensitive=False
        )

setting = Setting()