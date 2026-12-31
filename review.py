"""Step 1: ask a local AI model to review a code file.

Usage: python review.py yourfile.py
"""
import json
import sys
import urllib.request

MODEL = "qwen2.5-coder:7b"  # use "qwen2.5-coder:1.5b" on a low-RAM laptop


def review(code):
    prompt = (
        "You are a code reviewer for students. Report only real problems "
        "you are sure about. Do not invent security issues. For each one, "
        "explain it simply, give a hint, then a fix.\n\n" + code
    )
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False})
    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=body.encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request) as response:
        return json.load(response)["response"]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python review.py yourfile.py")
    with open(sys.argv[1], encoding="utf-8") as f:
        print(review(f.read()))