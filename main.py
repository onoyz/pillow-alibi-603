"""The pillow's courtroom defence for making its owner late.

The pillow did not shout, ring, or snooze; it merely held a head
for eight hours while the alarm clock did all the noise.
"""

from pathlib import Path

TEXT = (
    "Your honor, I only held his head for eight hours; the alarm "
    "clock at 6:03 did the shouting, yet somehow I am on trial."
)
LIMIT = 160
SPOT = Path("/output/entry.txt")
PILLOW_NOTE = "the pillow pleads not guilty"
ALARM_NOTE = "the alarm clock shouted first"
VERDICT = "acquit the pillow, blame 6:03"


def check_text(text):
    """One line, inside the 160-character gate, alibi intact."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"text runs {len(text)} chars, gate is 1 to {LIMIT}")
    for needed in ("Your honor", "eight hours", "6:03"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"pillow alibi filed for the 6:03 alarm: {len(TEXT)} chars; {PILLOW_NOTE}; {ALARM_NOTE}; {VERDICT}")


if __name__ == "__main__":
    send()
