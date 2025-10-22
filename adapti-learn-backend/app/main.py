from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.app_routers import api_router
from app.config import get_settings


app = FastAPI(title="AdaptiLearn API")

settings = get_settings()
allowed_origins = [o.strip() for o in settings.CLIENT_ORIGINS.split(",")]

# Update CORS middleware config
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*", "Content-Type", "Authorization", "Origin"],
    expose_headers=["*"]
)

app.include_router(api_router)


@app.get("/health")
async def health():
    return {"status": "ok"}
