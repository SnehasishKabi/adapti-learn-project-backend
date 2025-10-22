from fastapi import Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.config import get_database
from app.controllers.auth_controller import get_current_user


async def ask_chatbot(
    question: str,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user),
):
    # Placeholder response; integrate HF/OpenAI later
    return {"answer": f"AI: I received your question: '{question}'. Here's a helpful response."}


