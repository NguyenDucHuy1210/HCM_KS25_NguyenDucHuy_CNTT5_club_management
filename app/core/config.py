from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    
    DATABASE_URL: str
    SECRET_KEY: str 

    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    allowed_origins: List[str] = [] 

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()