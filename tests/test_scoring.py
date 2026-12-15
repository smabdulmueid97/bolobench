from bolobench.align import align_words
from bolobench.scoring import character_error_rate, score_pair, word_error_rate


def test_perfect_match_scores_zero():
    assert word_error_rate("আমি যাই", "আমি যাই") == 0.0
    assert character_error_rate("আমি যাই", "আমি যাই") == 0.0


def test_one_swap_in_four_words():
    result = score_pair("আমি স্কুলে যাই আজ", "আমি বাজারে যাই আজ")
    assert result.substitutions == 1
    assert result.deletions == 0
    assert result.insertions == 0
    assert result.reference_words == 4
    assert result.wer == 0.25


def test_missing_word_counts_as_deletion():
    result = score_pair("আমি স্কুলে যাই", "আমি যাই")
    assert result.deletions == 1
    assert result.wer == 1 / 3


def test_extra_word_counts_as_insertion():
    result = score_pair("আমি যাই", "আমি আজ যাই")
    assert result.insertions == 1
    assert result.wer == 0.5


def test_alignment_labels_each_word():
    ops = align_words(["আমি", "স্কুলে", "যাই"], ["আমি", "যাই", "আজ"])
    kinds = [op.kind for op in ops]
    assert kinds == ["equal", "delete", "equal", "insert"]


def test_cleaning_rules_change_the_score():
    # Same words, but Bangla digits in the reference and ASCII in the output.
    raw = score_pair("\u09e7\u09e8\u09e9 টাকা", "123 টাকা", normalise_text=False)
    cleaned = score_pair("\u09e7\u09e8\u09e9 টাকা", "123 টাকা")
    assert raw.wer == 0.5
    assert cleaned.wer == 0.0


def test_character_error_rate_counts_characters_not_spaces():
    # One wrong character in a four character reference.
    assert character_error_rate("abcd", "abxd") == 0.25
    assert character_error_rate("ab cd", "abcd") == 0.0


def test_empty_reference_rules_are_fixed():
    assert word_error_rate("", "") == 0.0
    assert word_error_rate("", "আমি") == 1.0
    assert character_error_rate("", "") == 0.0
    assert character_error_rate("", "ক") == 1.0


def test_empty_hypothesis_scores_one():
    assert word_error_rate("আমি যাই", "") == 1.0
