PLATFORM_LIMITS = {
    "instagram": 30,
    "facebook": 50,
    "linkedin": 70,
    "x": 25,
    "reddit": 60,
    "threads": 40,
}


def build_prompt(text: str) -> str:
    platform_rules = "\n".join(
        f"- {platform}: maximum {limit} words"
        for platform, limit in PLATFORM_LIMITS.items()
    )
    return (
        "You are a professional text transformer. Rewrite the message into polished, platform-aware text "
        "for each social channel while preserving the original meaning and tone.\n\n"
        "Apply the following word-limit rules exactly:\n"
        f"{platform_rules}\n\n"
        f"Original message:\n{text}\n\n"
        "Return a JSON object with keys instagram, facebook, linkedin, x, reddit, and threads. "
        "Each value must be a short transformed version that respects the word limit for that platform."
    )
