"""Funniest Error Message for Real Life Wins - make.fun entry.

One mechanism: the alarm treats snoozing as signed consent and acts on it
perfectly, rebooking the commuter onto a train that already left.
"""

import os
from pathlib import Path

ENTRY = (
    "ERR_SNOOZE_410: Your 6:30 alarm accepted nine snoozes as signed "
    "consent, cancelled your 7:15 train to work, and punctually "
    "rebooked you into yesterday's window seat."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
