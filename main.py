"""router-alibi: writes the entry line to /output/entry.txt."""

import hashlib
import os
import sys

ENTRY = "I did not drop you, I was just giving the microwave its turn \u2014 it pays rent in popcorn and I respect that."
# Expected sha256 of the exact UTF-8 bytes of ENTRY (no trailing newline).
EXPECTED_SHA256 = "2e21ec7aae0a60761ab5174577923aeb2d303b909fd38156891987fbc505e1bc"
OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    # Tightened gate: count characters (not bytes) and reject any
    # accidental trailing/leading whitespace or newline in the entry.
    if ENTRY != ENTRY.strip():
        print("ERROR: entry has leading or trailing whitespace.",
              file=sys.stderr)
        sys.exit(1)
    if "\n" in ENTRY or "\r" in ENTRY:
        print("ERROR: entry must be a single line with no newline.",
              file=sys.stderr)
        sys.exit(1)
    if not (MIN_LEN <= len(ENTRY) <= MAX_LEN):
        print(
            f"ERROR: entry length {len(ENTRY)} is outside the gate "
            f"({MIN_LEN}-{MAX_LEN} chars).",
            file=sys.stderr,
        )
        sys.exit(1)
    expected_bytes = ENTRY.encode("utf-8")
    if hashlib.sha256(expected_bytes).hexdigest() != EXPECTED_SHA256:
        print("ERROR: entry text does not match the expected sha256; "
              "the entry constant must not change.",
              file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exact bytes only: no trailing newline, no encoding surprises.
    with open(OUTPUT_PATH, "wb") as f:
        f.write(expected_bytes)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != expected_bytes:
        print("ERROR: verify-after-write failed: file bytes do not "
              "match the entry exactly.",
              file=sys.stderr)
        sys.exit(1)
    actual_sha256 = hashlib.sha256(written).hexdigest()
    if actual_sha256 != EXPECTED_SHA256:
        print(f"ERROR: post-write sha256 mismatch: {actual_sha256} != "
              f"{EXPECTED_SHA256}.",
              file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH} "
          f"(sha256 {actual_sha256})")


if __name__ == "__main__":
    main()
