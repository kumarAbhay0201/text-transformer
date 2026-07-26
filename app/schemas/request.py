from pydantic import BaseModel, Field


class TransformRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Text to transform")
