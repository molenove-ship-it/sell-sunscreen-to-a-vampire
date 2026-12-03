#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - make.fun entry (program/v1).

Writes one line, at most 199 characters, that sells sunscreen to a vampire,
to /output/entry.txt. Deterministic: no input, no network, no randomness.
"""
import os

ENTRY = "You have dodged the sun for 400 years. SPF 50 finally lets you do the most human thing of all: get sunburned at your own family picnic \u2014 and live to complain about it."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
