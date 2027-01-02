# AI Code Reviewer for Students

**Demo video:** https://youtu.be/sqIT5_YRNOQ

A small tool that reviews a Python file using a local AI model. It explains each problem, gives a hint, and then suggests a fix. The code never leaves your computer.

## Setup

1. Install Python and [Ollama](https://ollama.com).
2. Download the model: `ollama pull qwen2.5-coder:7b`

## Usage

    python review.py test2.py

## Early results

| Test | Result |
|---|---|
| First prompt, `test.py` | Found the bug, but overstated a security issue |
| Stricter prompt, `test.py` | Found the bug, no false alarm |
| Stricter prompt, `test2.py` (3 planted bugs) | 2.5 / 3 |

In `test2.py`, the fix for `last()` was right but the explanation was wrong: it said the code fails for an empty list, when it fails for every list.

These are single runs on very small files, so they are only a first check.

## Test run with 10 cases

Run `python evaluate.py` to repeat it. The model's answers are in `results.md`. Scored by hand.

- Bugs found: 7 of 8
- Score: 6 / 8 (half marks where the answer had a serious error)
- False alarms on correct code: 1 of 2

What went wrong:

- List changed while looping: claimed a `RuntimeError`, but items are silently skipped
- Hardcoded password: the suggested hash does not match the password, so login always fails
- Missing return: missed the crash and said the code prints 17

These are single runs on small examples, so treat the numbers as a first check.

## Running the code before reviewing

`python review.py file.py --run` also executes the file and gives the model the real output or error. This runs the code on your computer, so use it only on code you trust.

Same 10 cases, one run each (answers in `results_run.md`):

| | Without running | With running |
|---|---|---|
| Score (8 buggy cases) | 6 / 8 | 6.5 / 8 |
| False alarms (2 correct cases) | 1 of 2 | 2 of 2 |
| Missing return bug | Missed | Found |

Only two cases print anything when run, so changes in the other eight are variation between runs. The second run also gave unsafe advice: its `eval` fix still ran `eval`, and it suggested accepting any password.

## Reviewing pull requests

    python review_pr.py 1          # print a review of pull request 1
    python review_pr.py 1 --post   # also post it as a comment

Posting needs a fine-grained GitHub token for this repository with "Pull requests: Read and write". The script reads it from `GITHUB_TOKEN` or asks for it. Never commit the token. Pull request code is reviewed but never executed. The repository name is set in `REPO` inside `review_pr.py`.

Tried on pull request #1 (one planted bug): it found the wrong index and posted the comment.

## Next steps

- Repeat each test 3 times and average the scores
- Reduce false alarms on correct code
- Test on 30+ planted bugs and some correct code
- Run the pull request review automatically when a pull request is opened
- Track each student's repeated mistakes
