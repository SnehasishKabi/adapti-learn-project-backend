from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

from app.config import get_settings


class ChatSessionRequest(BaseModel):
    style: str


router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/session")
async def create_chat_session(req: ChatSessionRequest):
    settings = get_settings()

    style = (req.style or "").strip().lower()
    if style != "verbal":
        # Non-verbal styles don't need a VAPI session; return empty config
        return {"enabled": False}

    system_prompt = (
        "You are a patient Java tutor. The student prefers VERBAL learning, so always explain "
        "concepts using clear text explanations, real-world analogies, and step-by-step reasoning in words. "
        "Do NOT use diagrams or visuals. Keep answers between 150–250 words."
    )

    return {
        "enabled": True,
        "model": {
            "provider": settings.VAPI_OPENAI_PROVIDER,
            "model": settings.VAPI_OPENAI_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt}
            ],
        },
        "voice": {
            "provider": settings.VAPI_11LABS_VOICE_PROVIDER,
            "voiceId": settings.VAPI_11LABS_VOICE_ID,
        },
    }


