#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original late-for-work excuse to /output/entry.txt.

The excuse was written for the judge's brief: it names the lateness, lands
its laugh through an absurd escalation (the cat treating the rescue like
television) rather than a pun on "late", sounds like something said
straight-faced at the office door, stays one tight line, and avoids the
dead traffic / alarm clock / flat tyre / oversleeping material.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my cat knocked my keys into the fish tank "
    "and watched me fish them out like it was TV."
)

MAX_CHARS = 120


def validate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text of 1-120 chars, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate(EXCUSE)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        os.environ.get("OUTPUT_DIR", "/output")
    )
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"ERROR: cannot create output dir {out_dir}: {exc}", file=sys.stderr)
        return 1
    # Explicit writability check: probe-write a throwaway file first, so a
    # read-only or file-in-the-way output dir fails here with a clear error,
    # not as a traceback at write time. (os.access alone is not enough: it
    # reports writable when running as root even on read-only paths.)
    probe = out_dir / ".writability-probe"
    try:
        probe.write_text("probe", encoding="utf-8")
        probe.unlink()
    except OSError as exc:
        print(f"ERROR: output dir {out_dir} is not writable: {exc}", file=sys.stderr)
        return 1
    out_path = out_dir / "entry.txt"
    out_path.write_text(EXCUSE, encoding="utf-8")
    # Read-back verification: the file on disk must be byte-for-byte the
    # validated excuse. A silent truncation or encoding fault must fail
    # loudly here, not reach the gate as a different text.
    written = out_path.read_text(encoding="utf-8")
    if written != EXCUSE:
        print(
            f"ERROR: read-back mismatch in {out_path}: "
            f"wrote {len(EXCUSE)} chars, read back {len(written)}",
            file=sys.stderr,
        )
        return 1
    validate(written)
    print(f"Wrote {len(EXCUSE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
