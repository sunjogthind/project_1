"""CLI entry point for the CHILDES speech processing pipeline."""

from __future__ import annotations

import argparse
from pathlib import Path

from pipeline.cleaning import clean_transcript_lines
from pipeline.cmudict import load_cmudict
from pipeline.io_utils import ensure_directory, iter_transcript_files, read_lines, write_lines
from pipeline.phoneme_transform import utterances_to_phonemes


def process_transcript(
    transcript_path: Path,
    relative_root: Path,
    clean_root: Path,
    transformed_root: Path,
    cmu_dict,
) -> None:
    """Clean and transform a single transcript file."""

    relative_path = transcript_path.relative_to(relative_root)

    clean_output_path = (clean_root / relative_path).with_suffix(".txt")
    ensure_directory(clean_output_path.parent)

    lines = read_lines(transcript_path)
    cleaned_lines = clean_transcript_lines(lines)
    write_lines(clean_output_path, cleaned_lines)

    transformed_output_path = (transformed_root / relative_path).with_suffix(".txt")
    ensure_directory(transformed_output_path.parent)

    transformed_lines = utterances_to_phonemes(cleaned_lines, cmu_dict)
    write_lines(transformed_output_path, transformed_lines)


def process_all(
    data_root: Path,
    clean_root: Path,
    transformed_root: Path,
    cmu_dict,
) -> None:
    """Process every transcript found under *data_root*."""
    for transcript_path in iter_transcript_files(data_root):
        process_transcript(
            transcript_path=transcript_path,
            relative_root=data_root,
            clean_root=clean_root,
            transformed_root=transformed_root,
            cmu_dict=cmu_dict,
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-root",
        type=Path,
        default=Path("data"),
        help="Directory containing CHILDES .cha transcripts.",
    )
    parser.add_argument(
        "--clean-root",
        type=Path,
        default=Path("output") / "clean",
        help="Output directory for cleaned transcripts.",
    )
    parser.add_argument(
        "--transformed-root",
        type=Path,
        default=Path("output") / "transformed",
        help="Output directory for phoneme-transformed transcripts.",
    )
    parser.add_argument(
        "--cmu-dict-path",
        type=Path,
        default=Path("src") / "cmudict-0.7b",
        help="Path to CMU Pronouncing Dictionary (cmudict-0.7b).",
    )
    parser.add_argument(
        "--single",
        type=Path,
        default=None,
        help="Process only a single transcript file.",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    data_root = args.data_root.resolve()
    clean_root = args.clean_root.resolve()
    transformed_root = args.transformed_root.resolve()
    cmu_dict_path = args.cmu_dict_path.resolve()

    cmu_dict = load_cmudict(cmu_dict_path)

    if args.single:
        transcript_path = args.single.resolve()
        process_transcript(
            transcript_path=transcript_path,
            relative_root=transcript_path.parent,
            clean_root=clean_root,
            transformed_root=transformed_root,
            cmu_dict=cmu_dict,
        )
    else:
        process_all(
            data_root=data_root,
            clean_root=clean_root,
            transformed_root=transformed_root,
            cmu_dict=cmu_dict,
        )


if __name__ == "__main__":
    main()