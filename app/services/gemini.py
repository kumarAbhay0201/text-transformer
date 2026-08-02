import json

from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from app.services.prompt_builder import PLATFORM_LIMITS, build_prompt


class GeminiService:
    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key.strip() if api_key else None
        self.model = None

        if self.api_key:
            self.model = ChatGoogleGenerativeAI(
                model="gemini-2.0-flash",
                api_key=self.api_key,
                temperature=0.2,
            )

    def transform(self, text: str) -> dict[str, str]:
        cleaned_text = text.strip()
        if not cleaned_text:
            return {platform: "" for platform in PLATFORM_LIMITS}

        if self.model is None:
            return self._fallback_transform(cleaned_text)

        try:
            response = self.model.invoke([HumanMessage(content=build_prompt(cleaned_text))])
            content = getattr(response, "content", response)

            if isinstance(content, list):
                content = "".join(
                    item.get("text") if isinstance(item, dict) else str(item)
                    for item in content
                )

            payload = str(content).strip()
            if payload.startswith("```json"):
                payload = payload.removeprefix("```json").removesuffix("```").strip()

            parsed = json.loads(payload)
            if isinstance(parsed, dict):
                return self._enforce_word_limits(parsed)
        except Exception:
            pass

        return self._fallback_transform(cleaned_text)

    def _fallback_transform(self, text: str) -> dict[str, str]:
        return {
            platform: self._trim_to_limit(text, limit)
            for platform, limit in PLATFORM_LIMITS.items()
        }

    def _trim_to_limit(self, text: str, limit: int) -> str:
        words = text.split()
        if len(words) <= limit:
            return text
        return " ".join(words[:limit])

    def _enforce_word_limits(self, payload: dict[str, str]) -> dict[str, str]:
        return {
            platform: self._trim_to_limit(str(payload.get(platform, "")), limit)
            for platform, limit in PLATFORM_LIMITS.items()
        }
