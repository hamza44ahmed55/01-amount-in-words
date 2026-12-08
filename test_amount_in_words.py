"""Tests for the amount in words.

Run with pytest, or with no installs at all: python3 test_amount_in_words.py
"""

from amount_in_words import amount_to_words, number_to_words


def test_zero():
    assert number_to_words(0) == 'صفر'


def test_one_pound_is_singular():
    assert amount_to_words(1) == 'فقط جنيه واحد مصرياً لا غير'


def test_two_pounds_is_dual():
    assert amount_to_words(2) == 'فقط جنيهان مصرياً لا غير'


def test_three_pounds_is_plural():
    assert amount_to_words(3) == 'فقط ثلاثة جنيهات مصرياً لا غير'


def test_twenty_one_pounds():
    assert amount_to_words(21) == 'فقط واحد وعشرون جنيهاً مصرياً لا غير'


def test_one_thousand_two_hundred_fifty():
    assert number_to_words(1250) == 'ألف ومئتان وخمسون'


def test_thousands_plural():
    assert number_to_words(3000) == 'ثلاثة آلاف'


def test_millions():
    assert number_to_words(2_000_000) == 'مليونان'


def test_piastres():
    assert amount_to_words(1250.50) == 'فقط ألف ومئتان وخمسون جنيهاً وخمسون قرشاً مصرياً لا غير'


def test_hundred_thousand_keeps_singular():
    assert number_to_words(100000) == 'مئة ألف'


def test_piastres_only():
    assert amount_to_words(0.05) == 'فقط خمسة قروش لا غير'


if __name__ == '__main__':
    import sys

    failures = 0
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_') and callable(v)]
    for test in tests:
        try:
            test()
            print('ok   ', test.__name__)
        except AssertionError as exc:
            failures += 1
            print('FAIL ', test.__name__, exc)
    print(f'{len(tests) - failures} of {len(tests)} tests passed')
    sys.exit(1 if failures else 0)
