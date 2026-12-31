# AI Code Reviewer for Students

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

## Next steps

- Check answers with Pylint
- Test on 30+ planted bugs and some correct code
- Review GitHub pull requests automatically
- Track each student's repeated mistakes
