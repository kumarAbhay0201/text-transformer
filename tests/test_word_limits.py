import unittest

from app.services.transformer import transform_text


class WordLimitTests(unittest.TestCase):
    def test_transform_text_returns_platform_specific_outputs_with_word_limits(self) -> None:
        long_text = (
            "This is a very long sample message designed to test whether the transformation "
            "service can adapt the output to different platform constraints without exceeding "
            "the allowed word count for each channel. It should be rewritten into concise "
            "versions that preserve the original meaning while staying within the platform limits."
        )

        outputs = transform_text(long_text, api_key=None)
        limits = {
            "instagram": 30,
            "facebook": 50,
            "linkedin": 70,
            "x": 25,
            "reddit": 60,
            "reddit_title": 300,
            "threads": 40,
        }

        self.assertIsInstance(outputs, dict)
        for platform, text in outputs.items():
            with self.subTest(platform=platform):
                self.assertLessEqual(len(text.split()), limits[platform])


if __name__ == "__main__":
    unittest.main()
