from pydantic_settings import BaseSettings
from functools import lru_cache
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from typing import AsyncGenerator
from pydantic import Field

class Settings(BaseSettings):
    MONGODB_URI: str = "mongodb://localhost:27017"
    MONGODB_DB: str = "adapti_learn"
    JWT_SECRET: str = "change_me"
    JWT_ALG: str = "HS256"
    CLIENT_ORIGINS: str = "http://localhost:5173"
    # VAPI / AI settings
    VAPI_API_KEY: str = "bed2d8fb-98f6-4343-ade3-0e16a129c9a4"
    VAPI_OPENAI_PROVIDER: str = "openai"
    VAPI_OPENAI_MODEL: str = "gpt-4o Cluster"
    VAPI_11LABS_VOICE_PROVIDER: str = "11labs"
    VAPI_11LABS_VOICE_ID: str = "burt"
    GEMINI_API_KEY: str = Field("AIzaSyCV0e32wD13rEuln96mwMTfK344fYvKOEM", description="Google Gemini API key")
    


    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()


client: AsyncIOMotorClient | None = None
db: AsyncIOMotorDatabase | None = None


async def get_database() -> AsyncGenerator[AsyncIOMotorDatabase, None]:
    """FastAPI dependency to provide a MongoDB database instance."""
    global client, db
    if client is None or db is None:
        settings = get_settings()
        client = AsyncIOMotorClient(settings.MONGODB_URI)
        db = client[settings.MONGODB_DB]
        # Ensure indexes
        await db["users"].create_index("username", unique=True)
        await db["learning_styles"].create_index("user_id")
        await db["content"].create_index([("style", 1), ("contentType", 1)])
    yield db


