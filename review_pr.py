"""Review the Python changes in a GitHub pull request.

Usage: python review_pr.py 1     (1 is the pull request number)
"""
import json
import sys
import urllib.request

from review import review

REPO = "Rishitha366/ai-code-reviewer"


def changed_python_files(number):
    """Return (filename, changes) for each Python file in the pull request."""
    url = f"https://api.github.com/repos/{REPO}/pulls/{number}/files"
    with urllib.request.urlopen(url) as response:
        files = json.load(response)
    return [
        (f["filename"], f["patch"])
        for f in files
        if f["filename"].endswith(".py") and "patch" in f
    ]


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("Usage: python review_pr.py PR_NUMBER")
    files = changed_python_files(sys.argv[1])
    if not files:
        print("No Python changes found.")
    for name, patch in files:
        print(f"\n=== {name} ===")
        note = "These are changes from a pull request. Lines starting with + are new.\n"
        # Never use run=True here: pull request code may not be safe to run.
        print(review(note + patch))
