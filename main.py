"""Loading screen tip for real life: the free-trial trap.

One sentence, second person, fake-helpful: set the reminder on day 6,
because day 7 is already charging you for forgetting.
"""

import os

ENTRY = (
    "Tip: Set the free-trial reminder for day 6; "
    "day 7 is already charging you $14.99 for forgetting."
)


def check_gate(text):
    words = len(text.split())
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert words <= 25, "entry must be at most 25 words"
    assert "\n" not in text, "entry must be a single line"
    return words


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    check_gate(ENTRY)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
