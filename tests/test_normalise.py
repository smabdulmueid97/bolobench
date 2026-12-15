from bolobench.normalise import NormaliseOptions, normalise


def test_nukta_letters_match_across_encodings():
    composed = "\u09ac\u09dc"  # বাড় with single code point RRA
    decomposed = "\u09ac\u09a1\u09bc"  # বাড় with ড plus nukta
    assert normalise(composed) == normalise(decomposed)


def test_yya_matches_across_encodings():
    assert normalise("\u09df") == normalise("\u09af\u09bc")


def test_two_part_vowel_sign_matches():
    assert normalise("\u0995\u09c7\u09be") == normalise("\u0995\u09cb")  # কো


def test_bangla_digits_become_ascii_digits():
    assert normalise("\u09e7\u09e8\u09e9") == "123"


def test_digits_rule_can_be_switched_off():
    options = NormaliseOptions(digits=False)
    assert normalise("\u09e7\u09e8\u09e9", options) == "\u09e7\u09e8\u09e9"


def test_zero_width_marks_are_removed():
    text = "\u0995\u09cd\u200d\u09b7"  # ক্‌ষ with ZWJ
    assert "\u200d" not in normalise(text)
    assert "\u200c" not in normalise("\u0995\u200c\u09b7")
    assert "\ufeff" not in normalise("\ufeff\u0995")


def test_zero_width_rule_can_be_switched_off():
    options = NormaliseOptions(zero_width=False)
    assert "\u200d" in normalise("\u0995\u200d\u09b7", options)


def test_punctuation_and_danda_are_removed():
    assert normalise("আমি যাই। তুমি?") == "আমি যাই তুমি"
    assert normalise("hello, world!") == "hello world"


def test_punctuation_does_not_join_words():
    assert normalise("আমি,তুমি") == "আমি তুমি"


def test_repeated_spaces_and_nbsp_collapse():
    assert normalise("  আমি   \u00a0 তুমি\n") == "আমি তুমি"


def test_empty_and_space_only_text():
    assert normalise("") == ""
    assert normalise("   ") == ""


def test_english_case_is_folded():
    assert normalise("Dhaka DHAKA") == "dhaka dhaka"
