"""Deterministic emitter for the make.fun Best AI Shorts Formula entry.

Reads the sibling ``line.txt`` file and writes its exact bytes to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``).
"""

from pathlib import Path
import os


def resolve_output_dir() -> Path:
    """Return the configured output directory path, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy sibling line.txt bytes deterministically to entry.txt with mode 0644."""
    # Resolve relative to __file__ so execution from any working directory succeeds.
    source = Path(__file__).resolve().parent / "line.txt"
    payload = source.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    # Preserve exact raw bytes across environments so output remains deterministic.
    output_path.write_bytes(payload)
    # Enforce world-readable permissions regardless of the process umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
