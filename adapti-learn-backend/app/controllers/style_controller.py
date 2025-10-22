from fastapi import Depends, HTTPException
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId

from app.config import get_database
from app.models import LearningStyleSet
from app.controllers.auth_controller import get_current_user


async def set_learning_style(
    data: LearningStyleSet,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user),
):
    user_id = current_user["_id"]
    await db["learning_styles"].update_one(
        {"user_id": user_id},
        {"$set": {"user_id": user_id, "style": data.style}},
        upsert=True,
    )
    return {"message": "Learning style saved", "style": data.style}


async def get_learning_style(
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user),
):
    ls = await db["learning_styles"].find_one({"user_id": current_user["_id"]})
    return {"style": ls.get("style") if ls else None}


