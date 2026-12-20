#!/usr/bin/env python3
"""Write one short, original entry about a mom's first text.

The punchline nods to caps lock: the message itself is friendly,
but Mom is worried the phone is making it sound like shouting.
"""

from pathlib import Path

ENTRY = (
    "Hi sweetie, this is Mom. I'm texting! "
    "Call me so I know it worked. Also, how do I stop it shouting?"
)


def main() -> None:
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters"

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
