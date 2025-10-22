from fastapi import Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.config import get_database
from app.controllers.auth_controller import get_current_user


DUMMY_CONTENT = {
    "Visual": "Here’s a diagram/video.",
    "Verbal": "Here’s a text explanation.",
    "Sequential": "Here’s a step-by-step guide.",
    "Global": "Here’s a big-picture overview.",
}


async def get_personalized_content(
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: dict = Depends(get_current_user),
):
    ls = await db["learning_styles"].find_one({"user_id": current_user["_id"]})
    style = (ls or {}).get("style") or "Global"
    # In future, fetch from content collection; for now return dummy
    value = DUMMY_CONTENT.get(style, DUMMY_CONTENT["Global"])
    return {
        "style": style,
        "items": [
            {"contentType": "text", "contentValue": value},
        ],
    }


