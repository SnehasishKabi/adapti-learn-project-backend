from fastapi import APIRouter, HTTPException
from app.models.diagram import DiagramRequest, DiagramResponse, ErrorResponse
from app.controllers.gemini_service import generate_mermaid_diagram
from app.controllers.validators import validate_and_clean_mermaid, validate_topic

router = APIRouter(prefix="/api/diagram", tags=["diagram"])

@router.post(
    "/generate",
    response_model=DiagramResponse,
    responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}},
)
async def generate_diagram(request: DiagramRequest):
    # 1) validate input
    ok, msg = validate_topic(request.topic)
    if not ok:
        raise HTTPException(status_code=400, detail=msg)

    layout = (request.layout or "TD").upper()
    if layout not in ("TD", "LR"):
        raise HTTPException(status_code=400, detail="Layout must be 'TD' or 'LR'")

    # 2) call Gemini
    try:
        raw_code = await generate_mermaid_diagram(topic=request.topic, layout=layout, timeout=30)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Diagram generation failed: {str(e)}")

    # 3) validate/clean output
    ok, cleaned, err = validate_and_clean_mermaid(raw_code)
    if not ok:
        raise HTTPException(status_code=500, detail=f"Invalid diagram generated: {err}")

    # 4) success
    return DiagramResponse(success=True, mermaidCode=cleaned, topic=request.topic)
