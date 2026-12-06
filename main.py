"""Deterministic entry runner for 'Your Job in 2027: The Sharpest Line'.

Reads the single-line entry from ``line.txt`` next to this module and writes
its exact bytes deterministically to ``entry.txt`` inside the configured
output directory (``MAKEFUN_OUTPUT_DIR``, defaulting to ``/output``) with
world-readable ``0644`` permissions using only the Python standard library.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return ``MAKEFUN_OUTPUT_DIR`` when non-empty, otherwise ``/output``."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` bytes into ``MAKEFUN_OUTPUT_DIR/entry.txt`` with mode 0644."""
    # Anchor to __file__ rather than cwd because the grader invokes from elsewhere.
    source = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = source.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    # Enforce world-readable permissions regardless of the process umask.
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
