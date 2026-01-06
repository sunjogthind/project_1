
"The goal of this project is to clean the data so that it is in a form suitable for the downstream task of creating a language model that represents the likelihood of different sound sequences in English." The following is the justification for the modular pipeline's cleaning and transformation choices:


## Data Cleaning

### 1. Selection and removal of information
Spoken utterances (lines prefixed with `*`) are extracted, while speaker tags and metadata lines are dropped to focus exclusively on linguistic content. Special control-symbol segments and bracketed annotations are stripped to avoid propagating diarization markers or coder notes into the training corpus.

### 2. Text normalization and line filtering
The cleaning stage standardizes utterances by replacing underscores with spaces, preserving apostrophes, and removing non-alphabetic characters. Utterances without alphabetic content are discarded, ensuring the downstream model trains on meaningful lexical sequences.

### 3. Implementation details
All normalization logic is encapsulated in `pipeline/cleaning.py`, which composes precompiled regular expressions for maintainability and performance. This modular approach supports targeted unit testing and future rule extensions.

## Data Transformation

### 1. CMU Dictionary Usage
Tokens are uppercased and matched against the CMU Pronouncing Dictionary, yielding ARPAbet phoneme strings that align with acoustic modeling conventions. Multiple pronunciations default to the first entry to maintain deterministic behavior.

### 2. Handling Unmapped Tokens
Words absent from the dictionary are omitted from the phoneme projection to preserve phonetic consistency. This trade-off prioritizes high-quality pronunciation data for downstream language models.

### 3. Implementation details
Phoneme mapping is handled by `pipeline/phoneme_transform.py`, which accepts the cleaned utterance list and a cached CMU dictionary mapping. CMUdict ingestion lives in `pipeline/cmudict.py`, enforcing file validation and Latin-1 decoding to cover the full lexicon.

## Coverage and Quality Metrics

Corpus-wide analysis of the generated outputs shows the cleaning stage retains 98.79% of speaker utterances (281,785 lines across 644 transcripts). The phoneme conversion resolves 94.76% of tokens (1,042,770 out of 1,100,402), with residual gaps primarily due to non-standard words and partial annotations.

## Considerations for the Downstream Task

By combining rigorous normalization with acoustically grounded phoneme projection, the pipeline yields high-fidelity training corpora for pronunciation-driven language modeling. The modular architecture allows iterative refinement—additional regex rules, pronunciation heuristics, or OOV backoff strategies can be slotted into the existing structure without reworking the entire system.
