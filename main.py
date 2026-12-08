#!/usr/bin/env python3
"""The Office One-Liner Open — entry writer (Python stdlib only).

Judge criteria, in order (RULES.txt):
  1. IS one joke about office life, turning on a meeting, a deadline, a
     colleague or a coffee run.
  2. Lands its laugh on a twist the setup earns, not a pun that explains
     itself or a punchline anyone could see coming.
  3. Sounds fresh, avoiding stock lines such as "circling back",
     "per my last email" or "thinking outside the box".
  4. Stays tight, every word pulling toward the punch, no throat-clearing.
  5. Reads as something a real coworker would say out loud.

Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, not only
whitespace. Only a valid entry goes before the judge.

Chosen joke (deadline scene; see strategy-used.md for the 8 candidates and
why this one was picked): the "90% done" setup primes progress, and the
punch reframes the remaining 10% as not knowing what the report even is.
Verified length: 109 characters (gate 1-280), 109 bytes UTF-8.
"""

import os

ENTRY = (
    "I told my boss the report was 90% done. "
    "The other 10% is me Googling what the report is supposed to be about."
)


def main() -> None:
    # Output dir: MAKEFUN_OUTPUT_DIR when set, else the absolute /output.
    # Never via MAKEFUN_BOT_DIR (F-022); never chmod /output itself (F-017).
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
