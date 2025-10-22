from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models import LearningStyleSet
from app.controllers.style_controller import set_learning_style, get_learning_style
from app.config import get_database
from app.controllers.auth_controller import get_current_user


router = APIRouter(tags=["style"])


@router.post("/set_style")
async def set_style(
    data: LearningStyleSet,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user)
):
    return await set_learning_style(data, db, current_user)


@router.get("/get_style")
async def get_style(
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user)
):
    return await get_learning_style(db, current_user)


