"""Write the contest entry into the configured output directory.

This small deterministic program reads the exact bytes of line.txt located
next to this file and writes them unchanged to entry.txt inside the
MAKEFUN_OUTPUT_DIR (defaults to /output). Files written are set to mode 0644
so they are readable by everyone.

The implementation intentionally keeps binary reads/writes to preserve any
trailing newline and ensure byte-for-byte determinism.
"""

from pathlib import Path
import os


def main():
    # Read the source file by absolute path relative to this module.
    src = Path(__file__).resolve().parent / "line.txt"
    data = src.read_bytes()

    # Determine output directory from MAKEFUN_OUTPUT_DIR env var, default to /output.
    out_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / 'entry.txt'

    # Write exact bytes and set file mode to 0644.
    out_file.write_bytes(data)
    out_file.chmod(0o644)


if __name__ == '__main__':
    main()
