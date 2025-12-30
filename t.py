

import os

from pydantic_settings import BaseSettings, SettingsConfigDict


DOTENV = os.path.join(os.path.dirname(__file__), ".env")


class Settings(BaseSettings):
    pg_dsn: str
    pg_pool_min_size: int
    pg_pool_max_size: int
    pg_pool_max_queries: int
    pg_pool_max_intactive_conn_lifetime: int

    model_config = SettingsConfigDict(env_file=DOTENV)





