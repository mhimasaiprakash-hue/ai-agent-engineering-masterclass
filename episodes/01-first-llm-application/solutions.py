"""Exercise solutions that use only offline fixtures."""
import unittest

from main import INSTRUCTIONS, build_payload, extract_text


class ExerciseSolutions(unittest.TestCase):
    def test_change_instructions_without_changing_question(self) -> None:
        payload = build_payload("offline-fixture", "What is a token?")
        original_question = payload["input"]
        payload["instructions"] = "Reply in two short sentences."
        self.assertEqual(payload["input"], original_question)
        self.assertNotEqual(payload["instructions"], INSTRUCTIONS)

    def test_extracts_two_text_parts_in_order(self) -> None:
        response = {
            "status": "completed",
            "output": [
                {"type": "reasoning"},
                {
                    "type": "message",
                    "role": "assistant",
                    "content": [
                        {"type": "output_text", "text": "First."},
                        {"type": "output_text", "text": "Second."},
                    ],
                },
            ],
        }
        self.assertEqual(extract_text(response), "First.\nSecond.")

    def test_incomplete_fixture_fails_explicitly(self) -> None:
        with self.assertRaisesRegex(ValueError, "did not complete"):
            extract_text({"status": "incomplete", "output": []})


if __name__ == "__main__":
    unittest.main()
