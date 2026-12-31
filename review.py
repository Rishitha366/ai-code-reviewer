"""Ask a local AI model to review a code file.

Usage: python review.py yourfile.py
       python review.py yourfile.py --run   (also runs the file: trusted code only)
"""
import json
import os
import subprocess
import sys
import tempfile
import urllib.request

MODEL = "qwen2.5-coder:7b"  # use "qwen2.5-coder:1.5b" on a low-RAM laptop


def run_code(code):
    """Run the code and return what it printed, including any error."""
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "snippet.py")
        with open(path, "w", encoding="utf-8") as f:
            f.write(code)
        try:
            done = subprocess.run(
                [sys.executable, path],
                cwd=folder,
                input="",
                capture_output=True,
                text=True,
                timeout=5,
            )
        except subprocess.TimeoutExpired:
            return "The code did not finish within 5 seconds."
    return (done.stdout + done.stderr).strip()[-2000:]


def review(code, run=False):
    prompt = (
        "You are a code reviewer for students. Report only real problems "
        "you are sure about. Do not invent security issues. For each one, "
        "explain it simply, give a hint, then a fix.\n\n" + code
    )
    if run:
        output = run_code(code)
        if output:
            prompt += "\n\nI ran this code. This is what really happened:\n" + output
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False})
    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=body.encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request) as response:
        return json.load(response)["response"]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--run"]
    if len(args) != 1:
        sys.exit("Usage: python review.py yourfile.py [--run]")
    with open(args[0], encoding="utf-8") as f:
        print(review(f.read(), run="--run" in sys.argv))
