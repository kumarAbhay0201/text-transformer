from app.services.gemini import GeminiService


def transform_text(text: str) -> str:
    service = GeminiService(api_key=None)
    return service.transform(text)
