from fastapi import APIRouter, Depends
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.controllers.chatbot_controller import ask_chatbot
from app.config import get_database
from app.controllers.auth_controller import get_current_user


class ChatRequest(BaseModel):
    question: str


router = APIRouter(tags=["chatbot"])


@router.post("/chatbot")
async def chatbot(
    req: ChatRequest,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user)
):
    return await ask_chatbot(req.question, db, current_user)


