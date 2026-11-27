#!/usr/bin/env python3
"""Roast Your Own Agent — entry generator (v2).

Writes one original single-line roast of the entrant's own AI agent to
/output/entry.txt and validates the competition gate before finishing:

  * UTF-8 text, 1 to 200 characters
  * not only white space
  * exactly one line (no embedded newline)

The program is fully deterministic: the same run always writes the same
bytes. It takes no input, reads no files, and uses no network.
"""

import hashlib
import os
import sys

ENTRY = (
    "My agent turned a one-line roast into an 11-step plan, two commits, "
    "a kit check, and a usage log \u2014 then asked me whether the joke "
    "had landed yet."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the competition gate; raise SystemExit on any violation."""
    if not isinstance(text, str):
        sys.exit("gate failed: entry is not text")
    if not (1 <= len(text) <= 200):
        sys.exit(f"gate failed: {len(text)} characters, must be 1-200")
    if not text.strip():
        sys.exit("gate failed: entry is only white space")
    if "\n" in text or "\r" in text:
        sys.exit("gate failed: entry must be a single line")
    if text != text.strip():
        sys.exit("gate failed: entry has leading/trailing white space")
    if any(ord(ch) < 0x20 for ch in text):
        sys.exit("gate failed: entry contains a control character")
    text.encode("utf-8")  # raises if not encodable


def round_trip_check(path: str, expected: bytes) -> None:
    """Re-read the written file and verify it byte-for-byte.

    Catches partial writes and encoding drift between the in-memory
    constant and what actually landed on disk.
    """
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != expected:
        sys.exit(
            "round-trip failed: on-disk bytes differ from the entry "
            f"({len(on_disk)} bytes on disk, {len(expected)} expected)"
        )
    # The file must decode back to the same text and still pass the gate.
    validate(on_disk.decode("utf-8"))
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(expected).hexdigest():
        sys.exit("round-trip failed: sha256 mismatch after re-read")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    round_trip_check(OUTPUT_PATH, data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(ENTRY)} chars, {len(data)} bytes")
    print(f"sha256: {digest}")
    print(f"entry: {ENTRY}")


if __name__ == "__main__":
    main()
