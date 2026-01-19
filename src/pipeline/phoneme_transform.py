"""Phoneme transformation helpers."""

from __future__ import annotations

from typing import Dict, Iterable, List

PhonemeDictionary = Dict[str, List[str]]


def utterances_to_phonemes(
    utterances: Iterable[str],
    cmu_dict: PhonemeDictionary,
) -> List[str]:
    """Convert cleaned utterances to ARPAbet phoneme strings."""
    transformed: List[str] = []
    for utterance in utterances:
        phonemes_for_line: List[str] = []
        for token in utterance.split():
            entry = cmu_dict.get(token.upper())
            if entry:
                phonemes_for_line.append(" ".join(entry))
        transformed.append(" ".join(phonemes_for_line))
    return transformed
