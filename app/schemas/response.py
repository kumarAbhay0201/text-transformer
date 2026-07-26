from pydantic import BaseModel, Field


class TransformResponse(BaseModel):
    transformed_text: str = Field(..., description="The transformed text response")
