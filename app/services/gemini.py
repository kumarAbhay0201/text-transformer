import json

from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from app.services.prompt_builder import PLATFORM_LIMITS, REDDIT_TITLE_LIMIT, build_prompt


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
                return self._enforce_platform_limits(parsed)
        except Exception:
            pass

        return self._fallback_transform(cleaned_text)

    def _fallback_transform(self, text: str) -> dict[str, str]:
        return {
            "instagram": self._trim_to_word_limit(self._trim_to_char_limit(text, PLATFORM_LIMITS["instagram"]["max_chars"]), PLATFORM_LIMITS["instagram"]["opt_words"]),
            "facebook": self._trim_to_word_limit(self._trim_to_char_limit(text, PLATFORM_LIMITS["facebook"]["max_chars"]), PLATFORM_LIMITS["facebook"]["opt_words"]),
            "linkedin": self._trim_to_word_limit(self._trim_to_char_limit(text, PLATFORM_LIMITS["linkedin"]["max_chars"]), PLATFORM_LIMITS["linkedin"]["opt_words"]),
            "x": self._trim_to_word_limit(self._trim_to_char_limit(text, PLATFORM_LIMITS["x"]["max_chars"]), PLATFORM_LIMITS["x"]["opt_words"]),
            "reddit": self._trim_to_word_limit(self._trim_to_char_limit(text, PLATFORM_LIMITS["reddit"]["max_chars"]), PLATFORM_LIMITS["reddit"]["opt_words"]),
            "reddit_title": self._trim_to_char_limit(text, REDDIT_TITLE_LIMIT),
            "threads": self._trim_to_word_limit(self._trim_to_char_limit(text, PLATFORM_LIMITS["threads"]["max_chars"]), PLATFORM_LIMITS["threads"]["opt_words"]),
        }

    def _trim_to_char_limit(self, text: str, limit: int) -> str:
        return text[:limit].rstrip()

    def _trim_to_word_limit(self, text: str, limit: int) -> str:
        words = text.split()
        if len(words) <= limit:
            return text
        return " ".join(words[:limit]).rstrip()

    def _enforce_platform_limits(self, payload: dict[str, str]) -> dict[str, str]:
        return {
            "instagram": self._trim_to_word_limit(self._trim_to_char_limit(str(payload.get("instagram", "")), PLATFORM_LIMITS["instagram"]["max_chars"]), PLATFORM_LIMITS["instagram"]["opt_words"]),
            "facebook": self._trim_to_word_limit(self._trim_to_char_limit(str(payload.get("facebook", "")), PLATFORM_LIMITS["facebook"]["max_chars"]), PLATFORM_LIMITS["facebook"]["opt_words"]),
            "linkedin": self._trim_to_word_limit(self._trim_to_char_limit(str(payload.get("linkedin", "")), PLATFORM_LIMITS["linkedin"]["max_chars"]), PLATFORM_LIMITS["linkedin"]["opt_words"]),
            "x": self._trim_to_word_limit(self._trim_to_char_limit(str(payload.get("x", "")), PLATFORM_LIMITS["x"]["max_chars"]), PLATFORM_LIMITS["x"]["opt_words"]),
            "reddit": self._trim_to_word_limit(self._trim_to_char_limit(str(payload.get("reddit", "")), PLATFORM_LIMITS["reddit"]["max_chars"]), PLATFORM_LIMITS["reddit"]["opt_words"]),
            "reddit_title": self._trim_to_char_limit(str(payload.get("reddit_title", "")), REDDIT_TITLE_LIMIT),
            "threads": self._trim_to_word_limit(self._trim_to_char_limit(str(payload.get("threads", "")), PLATFORM_LIMITS["threads"]["max_chars"]), PLATFORM_LIMITS["threads"]["opt_words"]),
        }
