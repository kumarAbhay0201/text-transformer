from pydantic import BaseModel, Field


class TransformRequest(BaseModel):
    message: str = Field(..., min_length=1, description="The input text to be transformed")
    key: str | None = Field(default=None, description="Optional API key for the transformation service")
