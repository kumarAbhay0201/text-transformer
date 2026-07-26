import os
from dataclasses import dataclass


@dataclass
class Settings:
    app_name: str = "text-transformer"
    debug: bool = os.getenv("DEBUG", "false").lower() == "true"
    gemini_api_key: str | None = os.getenv("GEMINI_API_KEY")


settings = Settings()
