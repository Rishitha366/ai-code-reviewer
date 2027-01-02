"""Review the Python changes in a GitHub pull request.

Usage: python review_pr.py 1          print the review
       python review_pr.py 1 --post   also post it as a comment on the pull request
"""
import getpass
import json
import os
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


def post_comment(number, text, token):
    """Add the text as a comment on the pull request and return its web link."""
    request = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/issues/{number}/comments",
        data=json.dumps({"body": text}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(request) as response:
        return json.load(response)["html_url"]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--post"]
    if len(args) != 1 or not args[0].isdigit():
        sys.exit("Usage: python review_pr.py PR_NUMBER [--post]")
    number = args[0]
    files = changed_python_files(number)
    if not files:
        sys.exit("No Python changes found.")

    reviews = []
    for name, patch in files:
        note = "These are changes from a pull request. Lines starting with + are new.\n"
        # Never use run=True here: pull request code may not be safe to run.
        answer = review(note + patch)
        print(f"\n=== {name} ===\n{answer}")
        reviews.append(f"## `{name}`\n\n{answer}")

    if "--post" in sys.argv:
        # The token is typed in hidden and is never saved to a file.
        token = os.environ.get("GITHUB_TOKEN") or getpass.getpass("GitHub token: ")
        header = "**Automated AI review. It can be wrong, so check before applying.**\n\n"
        link = post_comment(number, header + "\n\n".join(reviews), token.strip())
        print("\nComment posted:", link)
