"""Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt (1-160 chars).
"""

import os

ENTRY = (
    "Your autonomous agent needs a babysitter to watch it, approve it, "
    "and clean up after it \u2014 you didn't hire a coworker, you "
    "adopted a toddler with a logo."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
