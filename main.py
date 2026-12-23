"""Empty mug, 3 PM: one text message, 160 characters or fewer.

The mug texts its owner begging for an afternoon refill. Voice notes:
lowercase, tired, keeping receipts about the morning meeting that was
supposed to be quick, and one small threat involving the keyboard.
"""

import os
from pathlib import Path

LINE = (
    "hi. it's your mug. 3pm. empty since the 9am meeting you called "
    "'quick'. refill me, or explain the 'asdf' to your keyboard."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
