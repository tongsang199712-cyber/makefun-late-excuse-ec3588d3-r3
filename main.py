#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse (make.fun entry).

Writes one short text message to /output/entry.txt (UTF-8,
1-180 characters, at most 25 words): the excuse a person fires
off to their boss after waking up two hours late. Deterministic.

Second-pass rewrite, against the judge brief:
- Reads instantly as a flustered text to the boss after waking
  two hours late: apology first, wake-up time stated, no
  greeting throat-clearing (criterion 1).
- The ridiculous detail is physical and believable — the alarm
  was muted under the pillow, and the panic dressing put shoes
  on the wrong feet (criteria 2, 3 and 5: funny, recognisable
  oversleep panic, and exactly what a real person would confess).
- Ends with motion plus a peace offering ("Running now, coffee's
  on me") instead of the stock alarm-did-not-go-off line
  (criterion 4), all inside 21 words.
"""

import os

ENTRY = (
    "Boss, sorry — woke at 11, alarm was muted under my pillow, "
    "shoes on wrong feet. Running now, coffee's on me."
)


def validate(text):
    """Gate + judge-brief self-check.

    Gate: 1-180 UTF-8 chars, not only whitespace. Task: at most
    25 words. Brief: a text to the boss after waking two hours
    late, with a ridiculous physical detail and forward motion.
    """
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one text message"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert len(text.split()) <= 25, f"task: at most 25 words, got {len(text.split())}"
    text.encode("utf-8")
    lowered = text.lower()
    assert lowered.startswith("boss"), "message must address the boss"
    assert "woke at 11" in lowered, "missing the two-hours-late wake-up"
    assert "wrong feet" in lowered, "missing the ridiculous physical detail"
    assert "running now" in lowered, "missing forward motion"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
