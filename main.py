"""Fresh Start — Akun 1 (@walta-exchange).

Writes one line of advice for someone starting over to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is a single sentence, plain words, with a concrete step
a person can act on today: one bag, tonight, three friends, Friday.
Warmth: telling friends makes the fresh start real and shared.
Insight: starting over means keeping only what matters and letting
the rest go. Fresh: no journeys, chapters, or silver linings.
"""

import os

ENTRY = "Pack one bag by 9 tonight, keep only what matters, and text three friends your plan before Friday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
