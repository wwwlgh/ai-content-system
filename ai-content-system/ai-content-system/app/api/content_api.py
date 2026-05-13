from fastapi import APIRouter
from app.schemas.content import ContentRequest
from app.workflows.content_workflow import workflow

router = APIRouter()

@router.post("/generate")
def generate_content(request: ContentRequest):

    result = workflow.invoke({
        "topic": request.topic
    })

    return {
        "success": True,
        "data": result
    }
