"""Cron job confessions entry.

The excuse in one breath: monthly looked lonely, so the job
ran every minute and the inbox now holds the evidence.
"""

import os

LINE = (
    "Sorry — monthly looked lonely, so I set the cron to every "
    "minute; your inbox now holds 43,200 little reminders of me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
