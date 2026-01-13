"""CMU Pronouncing Dictionary utilities."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List


def load_cmudict(path: Path) -> Dict[str, List[str]]:
    """Load a CMUdict file into a mapping of uppercase word -> phoneme list."""
    if not path.exists():
        raise FileNotFoundError(f"CMUdict file not found at {path}")

    cmu: Dict[str, List[str]] = {}
    with path.open("r", encoding="latin-1") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line or line.startswith(";;;"):
                continue

            parts = line.split("  ")
            if len(parts) != 2:
                continue

            word, phoneme_string = parts
            cmu[word] = phoneme_string.split()

    return cmu
