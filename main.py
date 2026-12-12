#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one funny line: the Wi-Fi router's excuse for dropping.

Deterministic, standard-library only. Writes /output/entry.txt when
that directory is available, otherwise ./entry.txt. The line is
validated against the competition gate (1-200 characters, one line,
no leading/trailing whitespace) before anything is written.
"""
import os

LINE = (
    "My signal bars weren't weak \u2014 they were waving goodbye from the "
    "cupboard behind your TV, where you asked 5GHz to swim through solid brick."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip()
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
