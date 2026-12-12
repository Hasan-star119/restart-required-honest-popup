#!/usr/bin/env python3
"""The honest restart popup, as a one-line make.fun entry.

The whole joke is the timing: the update is never ready when you are
idle, it is ready ten minutes before your sentence, your upload, and
your dignity all finish at once. This program writes that single line
to entry.txt in the output directory the grader provides.
"""

import os
from pathlib import Path

POPUP = (
    "Update ready. Restart now, or in 10 minutes when you're "
    "mid-sentence, mid-upload, and mid-regret? Choose wisely: "
    "I'll choose for you."
)


def output_path() -> Path:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def check_popup(text: str) -> None:
    # The bounty gate accepts 1 to 199 characters on a single line;
    # fail loudly here rather than hand the judge a broken popup.
    if not 1 <= len(text) <= 199:
        raise ValueError(f"popup is {len(text)} characters, limit is 199")
    if "\n" in text or not text.strip():
        raise ValueError("popup must be one non-empty line")


def main() -> None:
    check_popup(POPUP)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(POPUP + "\n", encoding="utf-8")
    print(POPUP)


if __name__ == "__main__":
    main()
