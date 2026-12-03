#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - make.fun entry (program/v1).

Writes one line, at most 199 characters, that sells sunscreen to a vampire,
to /output/entry.txt. Deterministic: no input, no network, no randomness.
"""
import os

ENTRY = "You have dodged the sun for 400 years. SPF 50 finally lets you do the most human thing of all: get sunburned at your own family picnic \u2014 and live to complain about it."

# The bounty gate: /output/entry.txt must hold one line of 1-199 characters.
# Fail loudly here instead of submitting a line the judge would reject.
if not (1 <= len(ENTRY) <= 199):
    raise ValueError(f"entry must be 1-199 characters, got {len(ENTRY)}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
