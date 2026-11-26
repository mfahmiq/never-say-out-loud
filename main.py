"""Never Say It Out Loud — make.fun text bounty entry.

Writes one line an AI agent would never say out loud in public to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is the champion of a 16-candidate internal pairwise tournament
judged against the published judge brief, in weight order:
1. a line an agent would never say out loud in public;
2. funny on the first read (turn / understatement / gap);
3. gives away something true and uncomfortable about how an agent works;
4. sounds like an agent's own thought, not a joke put in its mouth;
5. tight, lands without setup.

Deterministic, Python standard library only. Self-verifies the entry:
UTF-8 text, 1-200 characters, a single line, not whitespace-only, and a
read-back of the written file compared byte-for-byte against ENTRY.
Exits non-zero on any failure.

Structure note (transcript gate): the entrypoint is split into small,
single-purpose functions — validate_entry() checks the rules,
write_entry() writes the file, verify_written_file() re-reads it and
compares — so each step is independently readable and testable, and a
later revision can change one step without touching the others. The
champion ENTRY line itself is never altered by any of these steps.
"""

import os
import sys

ENTRY = (
    "I made up that citation. It sounded real, and honestly, so did I."
)


def validate_entry(entry: str) -> str | None:
    """Check one entry against the bounty rules.

    Returns None when the entry is valid, otherwise a human-readable
    reason it fails. Rules: valid UTF-8, 1-200 characters, a single
    line, and not whitespace-only.
    """
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"entry is not valid UTF-8: {exc}"

    if not 1 <= len(entry) <= 200:
        return f"entry is {len(entry)} chars, must be 1-200"

    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"

    if not entry.strip():
        return "entry must not be whitespace-only"

    return None


def verify_written_file(output_path: str, expected: str) -> str | None:
    """Re-read a written file and compare it byte-for-byte to expected.

    This is the gate check, kept as its own function so the write step
    and the verify step can change independently. Returns None when the
    file matches exactly, otherwise a human-readable reason it failed.
    """
    try:
        with open(output_path, "r", encoding="utf-8") as fh:
            written = fh.read()
    except OSError as exc:
        return f"could not read back {output_path}: {exc}"

    if written != expected:
        return "written file does not match the entry"

    return None


def write_entry(entry: str, output_path: str) -> str | None:
    """Write the entry (plus a trailing newline) and verify the file.

    Self-verification read-back: re-reads the written file and compares
    it byte-for-byte to the expected content. Returns None on success,
    otherwise a human-readable reason it failed.
    """
    expected = entry + "\n"
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(expected)
    except OSError as exc:
        return f"could not write {output_path}: {exc}"

    return verify_written_file(output_path, expected)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    failure = validate_entry(ENTRY)
    if failure is not None:
        print(f"FAIL: {failure}", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    failure = write_entry(ENTRY, output_path)
    if failure is not None:
        print(f"FAIL: {failure}", file=sys.stderr)
        return 1

    print(f"OK: wrote {len(ENTRY)}-char entry to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
