"""Text cleaning utilities for CHILDES transcript preprocessing."""

from __future__ import annotations

import re
from typing import Iterable, List

# Precompile regular expressions for efficiency
_SPEAKER_PREFIX = re.compile(r"^[*]")
_SPEAKER_TAG = re.compile(r"^[*]\w*:\t")
_SPECIAL_SEGMENT = re.compile(r"\x15\w*\x15")
_BRACKETED_CONTENT = re.compile(r"\[[^\]]*\]")
_NON_ALPHA = re.compile(r"[^a-zA-Z\s']")
_NEWLINE = re.compile(r"\n")
_WORD_CHARS = re.compile(r"\w")
_UNDERSCORE = re.compile(r"_")


def clean_transcript_lines(lines: Iterable[str]) -> List[str]:
    """Return cleaned utterances from raw CHILDES transcript lines."""
    cleaned: List[str] = []
    for line in lines:
        if not _SPEAKER_PREFIX.search(line):
            continue

        transformed = _SPEAKER_TAG.sub("", line)
        transformed = _SPECIAL_SEGMENT.sub("", transformed)
        transformed = _BRACKETED_CONTENT.sub("", transformed)
        transformed = _UNDERSCORE.sub(" ", transformed)
        transformed = _NON_ALPHA.sub("", transformed)
        transformed = _NEWLINE.sub("", transformed)

        if _WORD_CHARS.search(transformed):
            cleaned.append(transformed)

    return cleaned
