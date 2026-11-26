"""Laugh Track: The Crypto Trading Joke Contest — final entry.

Writes the keeper line to /output/entry.txt with no trailing newline.
Pure stdlib only (grader runs python:3.13-slim with no site-packages).
"""

import os

ENTRY = "KYC approved me in 9 minutes. My withdrawal has been pending 6 days. I am a verified person with unverified money."


def main():
    # Gate: the scorer counts 1-200 characters; a trailing newline would count.
    assert 1 <= len(ENTRY) <= 200, "keeper must be 1-200 characters"
    assert ENTRY.isascii(), "keeper must be pure ASCII"
    assert not ENTRY.endswith("\n"), "no trailing newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
