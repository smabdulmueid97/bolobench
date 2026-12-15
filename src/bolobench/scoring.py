"""Word and character error rates with counts a reader can check.

Word error rate is substitutions plus deletions plus insertions,
divided by reference words. Character error rate uses the same shape
over characters with spaces removed, so word spacing alone never
changes the character score.

Empty reference rule, fixed here and covered by tests: empty against
empty scores 0.0, and any output against an empty reference scores
1.0. Manifest references are never empty, so this only guards the
upload tab and odd model outputs.
"""

from __future__ import annotations

from dataclasses import dataclass

from bolobench.align import align_words
from bolobench.normalise import NormaliseOptions, normalise


@dataclass(frozen=True)
class Score:
    wer: float
    cer: float
    substitutions: int
    deletions: int
    insertions: int
    reference_words: int
    reference_characters: int


def _prepare(text: str, normalise_text: bool, options: NormaliseOptions | None) -> str:
    if normalise_text:
        return normalise(text, options)
    return " ".join(text.split())


def score_pair(
    reference: str,
    hypothesis: str,
    normalise_text: bool = True,
    options: NormaliseOptions | None = None,
) -> Score:
    ref = _prepare(reference, normalise_text, options)
    hyp = _prepare(hypothesis, normalise_text, options)
    ref_words = ref.split()
    hyp_words = hyp.split()
    ops = align_words(ref_words, hyp_words)
    substitutions = sum(op.kind == "substitute" for op in ops)
    deletions = sum(op.kind == "delete" for op in ops)
    insertions = sum(op.kind == "insert" for op in ops)
    word_errors = substitutions + deletions + insertions
    if ref_words:
        wer = word_errors / len(ref_words)
    else:
        wer = 0.0 if not hyp_words else 1.0

    ref_chars = list(ref.replace(" ", ""))
    hyp_chars = list(hyp.replace(" ", ""))
    char_ops = align_words(ref_chars, hyp_chars)
    char_errors = sum(op.kind != "equal" for op in char_ops)
    if ref_chars:
        cer = char_errors / len(ref_chars)
    else:
        cer = 0.0 if not hyp_chars else 1.0

    return Score(
        wer=wer,
        cer=cer,
        substitutions=substitutions,
        deletions=deletions,
        insertions=insertions,
        reference_words=len(ref_words),
        reference_characters=len(ref_chars),
    )


def word_error_rate(reference: str, hypothesis: str, **kwargs) -> float:
    return score_pair(reference, hypothesis, **kwargs).wer


def character_error_rate(reference: str, hypothesis: str, **kwargs) -> float:
    return score_pair(reference, hypothesis, **kwargs).cer
