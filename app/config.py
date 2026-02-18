import os 
from dotenv import load_dotenv 
from datetime import timedelta 

load_dotenv()

class Config:
    SECERT_KEY=os.getenv("SECRET_KEY")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    TRINO_HOST = os.getenv("TRINO_HOST")
    TRINO_PORT = int(os.getenv("TRINO_PORT", 8080))
    TRINO_USER = os.getenv("TRINO_USER")
    TRINO_CATALOG = os.getenv("TRINO_CATALOG")
    TRINO_SCHEMA = os.getenv("TRINO_SCHEMA")
    ACCESS_TOKEN_EXPIRES = timedelta(
        minutes=int(os.getenv("ACCESS_TOKEN_EXPIRES_MINUTES", 15))
    )
    REFRESH_TOKEN_EXPIRES = timedelta(
        days=int(os.getenv("REFRESH_TOKEN_EXPIRES_DAYS", 7))
    )
