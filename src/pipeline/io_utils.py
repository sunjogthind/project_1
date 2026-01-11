"""I/O helpers for the CHILDES speech processing pipeline."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Iterator, List


def ensure_directory(path: Path) -> None:
    """Create *path* (and parents) if it does not already exist."""
    path.mkdir(parents=True, exist_ok=True)


def iter_transcript_files(root: Path, suffix: str = ".cha") -> Iterator[Path]:
    """Yield transcript files under *root* recursively."""
    if not root.exists():
        raise FileNotFoundError(f"Transcript root does not exist: {root}")

    yield from root.rglob(f"*{suffix}")


def read_lines(path: Path, encoding: str = "utf8") -> List[str]:
    """Return all lines from *path* using the provided encoding."""
    with path.open("r", encoding=encoding) as handle:
        return handle.readlines()


def write_lines(path: Path, lines: Iterable[str], encoding: str = "utf8") -> None:
    """Write *lines* to *path*, appending newlines to each entry."""
    with path.open("w", encoding=encoding) as handle:
        for line in lines:
            handle.write(f"{line}\n")
