"""Alarm clock excuse one-liner entry.

The clock tells its side: it rang on time, got snoozed
nine times, then was thrown at the wall. The witness
protection punchline explains why it stayed silent
under the bed instead of ringing again.
"""
import os

OPENING = "I rang at 7, you snoozed me nine times and threw me at the wall"
PUNCHLINE = "I'm not late, I'm in witness protection under your bed."
ENTRY = OPENING + " — " + PUNCHLINE


def write_entry():
    """Write the excuse to entry.txt in the output folder."""
    assert "witness protection" in ENTRY, "punchline missing"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
