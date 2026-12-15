"""Bangla text normalisation for speech scoring.

Each rule can be switched off on its own. That matters for BoloBench,
because the same model output can score very differently depending on
which cleaning rules run before scoring. The cleaning tab in the demo
will flip these switches and show the score move.

Rules, in the order they run:
1. Unicode NFC, so one word written two ways becomes one form.
   This also settles nukta letters: single code point forms such as
   U+09DC become base letter plus nukta under NFC, and two part vowel
   signs such as U+09C7 U+09BE become U+09CB.
2. Zero width marks removed: ZWJ, ZWNJ, zero width space and BOM.
3. Bangla digits U+09E6 to U+09EF become ASCII digits 0 to 9.
4. Punctuation becomes a space, so words never join by accident.
   The danda U+0964 and double danda U+0965 count as punctuation here.
5. Case folding for Latin letters in mixed text.
6. Repeated whitespace collapses to one space, ends trimmed.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass


BANGLA_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
ZERO_WIDTH = dict.fromkeys(map(ord, "\u200b\u200c\u200d\ufeff"), None)
DANDA = {"\u0964", "\u0965"}


@dataclass(frozen=True)
class NormaliseOptions:
    unicode_form: bool = True
    zero_width: bool = True
    digits: bool = True
    punctuation: bool = True
    case_fold: bool = True
    whitespace: bool = True


def normalise(text: str, options: NormaliseOptions | None = None) -> str:
    opts = options or NormaliseOptions()
    if opts.unicode_form:
        text = unicodedata.normalize("NFC", text)
    if opts.zero_width:
        text = text.translate(ZERO_WIDTH)
    if opts.digits:
        text = text.translate(BANGLA_DIGITS)
    if opts.punctuation:
        text = "".join(
            " " if char in DANDA or unicodedata.category(char).startswith("P") else char
            for char in text
        )
    if opts.case_fold:
        text = text.casefold()
    if opts.whitespace:
        text = " ".join(text.split())
    return text
