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

## Next steps

- Test on 30+ planted bugs and some correct code
- Review GitHub pull requests automatically
- Track each student's repeated mistakes
