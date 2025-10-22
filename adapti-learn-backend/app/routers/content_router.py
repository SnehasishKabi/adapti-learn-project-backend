from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.controllers.content_controller import get_personalized_content
from app.config import get_database
from app.controllers.auth_controller import get_current_user


router = APIRouter(tags=["content"])


@router.get("/get_content")
async def get_content(
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user)
):
    return await get_personalized_content(db, current_user)


