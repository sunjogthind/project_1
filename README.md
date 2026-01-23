# CHILDES Speech-to-Phoneme Processing Pipeline

This project builds a reproducible NLP data-engineering pipeline that converts CHILDES `.cha` transcripts into cleaned text corpora and ARPAbet phoneme sequences for downstream acoustic language modeling.

The workflow is composed of three stages:

1. **Transcript ingestion** – recursively enumerate CHILDES transcripts while mirroring their directory layout in the generated outputs.
2. **Linguistic cleaning** – apply a suite of regular-expression–driven normalizations that remove annotations, preserve contractions, and standardize speaker utterances.
3. **Phoneme projection** – map cleaned tokens to ARPAbet sequences via the CMU Pronouncing Dictionary, producing a phonetic representation that can power probabilistic models of English sound patterns.

## Quick start

```bash
python -m pip install --upgrade pip  # optional but recommended
python src/main.py \
  --data-root data \
  --clean-root output/clean \
  --transformed-root output/transformed \
  --cmu-dict-path src/cmudict-0.7b
```

All arguments are optional; the defaults shown above execute the full end-to-end pipeline. Use `--single path/to/file.cha` to process an individual transcript.

Outputs mirror the source directory structure:

```
output/
  clean/
    .../example.txt          # normalized utterances
  transformed/
    .../example.txt          # ARPAbet phoneme sequences
```

## Dependencies

- Python 3.10+
- Standard library modules only (pathlib, argparse)

## Resources

- CMU Pronouncing Dictionary: http://www.speech.cs.cmu.edu/cgi-bin/cmudict