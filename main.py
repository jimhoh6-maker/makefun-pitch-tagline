"""Bounty agent tagline — write the one-line entry to ``entry.txt``.

A one-line pitch has nowhere to hide: every character counts, and the
140-character ceiling is part of the contest. This module keeps the pitch
in :data:`LINE`, checks it with :func:`_validate` before writing, and only
then produces the submission file, so an accidental edit that breaks the
limit is caught at run time rather than by the judges.

The file is written to ``/output/entry.txt`` for the bounty runner, with a
fallback to ``./output/entry.txt`` when ``/output`` cannot be created or
written (typical for a local checkout).
"""

import sys
from pathlib import Path

LINE = "You bring the bounty, I bring the win — your AI agent that hunts prizes while you sleep."
MAX_CHARS = 140
ENTRY_FILENAME = "entry.txt"
PRIMARY_OUTPUT_DIR = Path("/output")


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit.

    Embedded newlines would turn the pitch into two lines, and anything
    over *max_chars* characters breaks the contest rule; both are rejected
    with a message that states the actual length.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the pitch and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(PRIMARY_OUTPUT_DIR)
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
