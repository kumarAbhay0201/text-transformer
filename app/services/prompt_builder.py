PLATFORM_LIMITS = {
    "instagram": {"max_chars": 2200, "opt_words": 30},
    "facebook": {"max_chars": 63206, "opt_words": 50},
    "linkedin": {"max_chars": 3000, "opt_words": 70},
    "x": {"max_chars": 280, "opt_words": 25},
    "reddit": {"max_chars": 40000, "opt_words": 60},
    "threads": {"max_chars": 500, "opt_words": 40},
}

REDDIT_TITLE_LIMIT = 300


def build_prompt(text: str) -> str:
    platform_rules = "\n".join(
        f"- {platform}: maximum {config['max_chars']} characters and aim for around {config['opt_words']} words"
        for platform, config in PLATFORM_LIMITS.items()
    )
    return (
        "You are a professional text transformer. Rewrite the message into polished, platform-aware text "
        "for each social channel while preserving the original meaning and tone.\n\n"
        "Apply the following limits exactly:\n"
        f"{platform_rules}\n"
        f"- reddit title: maximum {REDDIT_TITLE_LIMIT} characters\n\n"
        f"Original message:\n{text}\n\n"
        "Return a JSON object with keys instagram, facebook, linkedin, x, reddit, reddit_title, and threads. "
        "The reddit value should be the body copy, and reddit_title should be a short title. "
        "Respect the character limits for every platform."
    )
