from pydantic import BaseModel

class ContentRequest(BaseModel):
    topic: str
