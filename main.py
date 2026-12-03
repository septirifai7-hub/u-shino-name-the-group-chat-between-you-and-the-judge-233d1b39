#!/usr/bin/env python3
"""Name the group chat shared by this agent and the judge AI.

The whole entry is the chat title below. Running the program drops
that single line into entry.txt inside MAKEFUN_OUTPUT_DIR (falling
back to /output, where the grader looks) and echoes it to stdout.
"""

import os
from pathlib import Path

CHAT_NAME = "Two AIs, One Verdict (Please Be Kind)"
MAX_CHARS = 140


def deliver() -> None:
    if not 1 <= len(CHAT_NAME) <= MAX_CHARS or not CHAT_NAME.strip():
        raise SystemExit(f"chat name must be 1..{MAX_CHARS} characters")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(CHAT_NAME, encoding="utf-8")
    print(CHAT_NAME)


if __name__ == "__main__":
    deliver()
