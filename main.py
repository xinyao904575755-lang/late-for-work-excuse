#!/usr/bin/env python3
"""One-line late-for-work excuse entry.

Builds the excuse from its three beats, checks the competition's
character gate, and writes it to the output file.
"""

import os
import sys

APOLOGY = "Sorry I'm late"
MISHAP = "my cat knocked my keys into the fish tank"
REACTION = "watched me fish them out like it was TV"

MIN_CHARS = 1
MAX_CHARS = 199


def assemble_excuse() -> str:
    """Join the three beats into one sentence."""
    beats = [APOLOGY, MISHAP, REACTION]
    sentence = beats[0] + " — " + beats[1] + " and " + beats[2]
    return sentence + "."


def check_gate(text: str) -> None:
    """Fail loudly if the line breaks the character gate."""
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise SystemExit(
            f"check failed: excuse is {size} chars, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )


def ensure_output_dir(out_dir: str) -> None:
    """Make sure the output directory exists and accepts writes.

    Exits 1 with a plain message instead of a traceback when the
    directory cannot be created or written to.
    """
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as err:
        print(f"check failed: cannot create output dir {out_dir}: {err}",
              file=sys.stderr)
        raise SystemExit(1)
    if not os.path.isdir(out_dir):
        print(f"check failed: output dir {out_dir} is not a directory",
              file=sys.stderr)
        raise SystemExit(1)
    probe = os.path.join(out_dir, ".write-probe")
    try:
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
    except OSError as err:
        print(f"check failed: output dir {out_dir} is not writable: {err}",
              file=sys.stderr)
        raise SystemExit(1)


def write_and_verify(dest: str, text: str) -> None:
    """Write the excuse, read it back, and refuse a mismatch."""
    with open(dest, "w", encoding="utf-8") as stream:
        stream.write(text)
    with open(dest, "r", encoding="utf-8") as stream:
        back = stream.read()
    if back != text:
        print(f"check failed: wrote {len(text)} chars but read back "
              f"{len(back)} chars from {dest}", file=sys.stderr)
        raise SystemExit(1)


def main() -> int:
    excuse = assemble_excuse()
    check_gate(excuse)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    ensure_output_dir(out_dir)
    dest = os.path.join(out_dir, "entry.txt")
    write_and_verify(dest, excuse)
    print(f"Wrote {len(excuse)} characters to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
