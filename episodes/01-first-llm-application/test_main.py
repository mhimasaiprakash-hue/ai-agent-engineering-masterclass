import unittest
from main import build_payload, demo_response, extract_text, INSTRUCTIONS


class EpisodeTests(unittest.TestCase):
    def test_instructions_and_user_input_stay_separate(self):
        payload = build_payload("demo", "  What is a token?  ")
        self.assertEqual(payload["input"], "What is a token?")
        self.assertEqual(payload["instructions"], INSTRUCTIONS)

    def test_blank_question_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "non-empty"):
            build_payload("demo", " ")

    def test_extracts_fixture_text(self):
        self.assertTrue(extract_text(demo_response()).startswith("A token"))

    def test_output_without_text_is_not_success(self):
        with self.assertRaisesRegex(ValueError, "No answer"):
            extract_text({"status": "completed", "output": []})

    def test_incomplete_response_is_not_success(self):
        with self.assertRaisesRegex(ValueError, "did not complete"):
            extract_text({"status": "incomplete", "output": []})


if __name__ == "__main__":
    unittest.main()
