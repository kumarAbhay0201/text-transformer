class GeminiService:
    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key

    def transform(self, text: str) -> str:
        if not text.strip():
            return ""
        return f"[Gemini] {text.strip()}"
