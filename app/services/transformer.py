from app.core.config import settings
from app.services.gemini import GeminiService


def transform_text(text: str, api_key: str | None = None) -> dict[str, str]:
    service = GeminiService(api_key=api_key or settings.gemini_api_key)
    return service.transform(text)
