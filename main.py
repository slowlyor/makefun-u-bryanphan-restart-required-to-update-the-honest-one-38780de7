"""The honest 'Restart Required to Install Updates' popup, in one line."""

import os

# The joke in three beats: no fix you asked for, telemetry you cannot
# refuse, and a logout that takes the unsaved form with it -- followed by
# the two buttons every such popup really offers: now, or now-but-later.
LINE = (
    "Restart required: this update fixes nothing you reported, "
    "adds telemetry you can't turn off, and logs you out of all 40 tabs, "
    "unsaved form included. [Restart now] [Remind me in 10 minutes, forever]"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
