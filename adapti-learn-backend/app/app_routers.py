from fastapi import APIRouter

from app.routers.auth_router import router as auth_router
from app.routers.style_router import router as style_router
from app.routers.content_router import router as content_router
from app.routers.chatbot_router import router as chatbot_router
from app.routers.chat_session_router import router as chat_session_router

from app.routers import diagram_router


api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router(style_router)
api_router.include_router(content_router)
api_router.include_router(chatbot_router)
api_router.include_router(chat_session_router)

api_router.include_router(diagram_router.router)


