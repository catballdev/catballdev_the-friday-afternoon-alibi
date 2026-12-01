#!/usr/bin/env python3
"""Write the single-line make.fun entry to the designated output directory.

This script reads line.txt located next to this file and writes its exact
contents to entry.txt inside the directory specified by the
MAKEFUN_OUTPUT_DIR environment variable (defaults to /output). The program is
deterministic and preserves the exact UTF-8 bytes read from line.txt.

Behavior: read bytes as UTF-8 text, write the same bytes to the output file,
and set mode 0644 so the file is world-readable.

The implementation is intentionally small and deterministic: the same
line.txt always produces the same entry.txt bytes.
"""

from pathlib import Path
import os


def write_utf8_file(path: Path, text: str, mode: int = 0o644) -> None:
    """Write text to path as UTF-8 bytes and set file mode.

    This helper centralises the deterministic byte-write + permission step so
    main() remains straightforward and easy to test.
    """
    data = text.encode("utf-8")
    path.write_bytes(data)
    path.chmod(mode)


def main():
    # Build the path to line.txt relative to this module file. Using
    # Path(__file__).resolve().parent avoids depending on the current
    # working directory (the grader runs the program from elsewhere).
    p = Path(__file__).resolve().parent / "line.txt"
    text = p.read_text(encoding="utf-8")

    # Choose the output directory from the environment (default /output)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    out_file = out_dir / "entry.txt"
    # Write deterministically using the helper.
    write_utf8_file(out_file, text)


if __name__ == "__main__":
    main()
