from pydantic import BaseModel, Field


class TransformResponse(BaseModel):
    instagram: str = Field(..., description="The transformed text for Instagram")
    facebook: str = Field(..., description="The transformed text for Facebook")
    linkedin: str = Field(..., description="The transformed text for LinkedIn")
    x: str = Field(..., description="The transformed text for X")
    reddit: str = Field(..., description="The transformed text for Reddit")
    reddit_title: str = Field(..., description="The transformed title for Reddit")
    threads: str = Field(..., description="The transformed text for Threads")