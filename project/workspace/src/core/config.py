from pydantic_settings import BaseSettings
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    database_url: str = os.getenv("DATABASE_URL", "postgresql://vaka:vakapass@localhost:5432/vakadb")
    jwt_secret: str = os.getenv("JWT_SECRET", "change-this-in-production-use-openssl-rand-hex-32")
    jwt_algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")
    jwt_expire_minutes: int = int(os.getenv("JWT_EXPIRE_MINUTES", "480"))
    environment: str = os.getenv("ENVIRONMENT", "development")
    
    # CORS settings
    cors_origins: list = ["http://localhost:5173", "http://127.0.0.1:5173"]
    
    class Config:
        env_file = ".env"

settings = Settings()