from pydantic import BaseModel, Field
from typing import Optional

class DiagramRequest(BaseModel):
    topic: str = Field(..., min_length=2, max_length=100, description="Educational topic")
    layout: Optional[str] = Field("TD", description="Layout direction: TD or LR")

    class Config:
        json_schema_extra = {"example": {"topic": "Operating System", "layout": "TD"}}

class DiagramResponse(BaseModel):
    success: bool = True
    mermaidCode: str
    topic: str

class ErrorResponse(BaseModel):
    success: bool = False
    error: str
