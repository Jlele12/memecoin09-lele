#!/usr/bin/env python3
"""One-Line Memecoin Pitch (u-ninetynine99-n-one-line-memecoin-pitch-49a12b45).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "$CHADGEN: no roadmap, no utility, one line of pitch \u2014 if you need a whitepaper you are the exit liquidity."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
