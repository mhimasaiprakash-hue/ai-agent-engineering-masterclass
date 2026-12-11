"""Episode 01: a text-in, text-out research assistant. No tools yet."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

URL = "https://api.openai.com/v1/responses"
INSTRUCTIONS = "Answer briefly. State uncertainty. Never invent sources."


def build_payload(model: str, question: str) -> dict:
    question = question.strip()
    if not question:
        raise ValueError("Enter a non-empty question.")
    return {"model": model, "instructions": INSTRUCTIONS, "input": question}


def extract_text(response: dict) -> str:
    if response.get("status") != "completed":
        raise ValueError("The model response did not complete.")
    parts = [
        part["text"]
        for item in response.get("output", [])
        if item.get("type") == "message" and item.get("role") == "assistant"
        for part in item.get("content", [])
        if part.get("type") == "output_text" and isinstance(part.get("text"), str)
    ]
    if not any(part.strip() for part in parts):
        raise ValueError("No answer text was returned.")
    return "\n".join(parts).strip()


def call_api(payload: dict, key: str) -> dict:
    request = urllib.request.Request(
        URL, data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def demo_response() -> dict:
    return {"status": "completed", "output": [{
        "type": "message", "role": "assistant", "content": [{
            "type": "output_text",
            "text": "A token is a unit of text processed by a model. It can be a word, part of a word, or punctuation.",
        }],
    }]}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--mock", action="store_true", help="Use a fixed fixture; no network.")
    args = parser.parse_args()
    try:
        model = os.environ.get("OPENAI_MODEL", "").strip()
        payload = build_payload(model if not args.mock else "offline-fixture", args.question)
        if args.mock:
            response = demo_response()
        else:
            key = os.environ.get("OPENAI_API_KEY", "")
            if not key or not model:
                raise ValueError("Set OPENAI_API_KEY and OPENAI_MODEL, or try --mock.")
            response = call_api(payload, key)
        print("[Offline mock — fixed answer]" if args.mock else "[Live model response]")
        print(extract_text(response))
        return 0
    except urllib.error.HTTPError as exc:
        print(f"API error: HTTP {exc.code}", file=sys.stderr)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
