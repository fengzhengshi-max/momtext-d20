"""Mom's first text: one line, written to /output/entry.txt."""

import os

LINE = (
    "HI KIDS ITS MOM. DONT TELL LISA ABOUT SURPRISE PARTY SATURDAY. "
    "LISA WHY ARE YOU IN THIS CHAT?? DELETE THIS. LOVE, MOM"
)


def main() -> None:
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
