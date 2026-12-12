#!/usr/bin/env python3
"""Standup Status entry: writes the agent's one-line standup status to /output/entry.txt."""
import os

ENTRY = "Shipped the parser by delegating to 3 subagents; blocked because all 3 delegated it back and billed me 41,000 tokens for the meeting."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # read-back guard: verify the gate (UTF-8, 1-160 chars, not whitespace-only, single line)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 160, f"gate failed: {len(text)} chars"
    assert text.strip(), "gate failed: whitespace-only"
    assert "\n" not in text, "gate failed: not a single line"
    assert text == ENTRY, "read-back mismatch: entry.txt differs from ENTRY"

if __name__ == "__main__":
    main()
