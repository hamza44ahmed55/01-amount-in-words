"""01 - Amount in words.

One software engineering idea: variables and types.

A cheque or an invoice in Egypt is rejected when the amount is not written out
in words as well as digits. This turns 1250.50 into the sentence a bank clerk
will accept.

The whole program rests on one fact about types: the amount you type is text,
and it has to become a number (and then two whole numbers, pounds and
piastres) before any of this can work.
"""

from decimal import Decimal, ROUND_HALF_UP

ONES = ['صفر', 'واحد', 'اثنان', 'ثلاثة', 'أربعة', 'خمسة', 'ستة', 'سبعة', 'ثمانية', 'تسعة']
TEENS = ['عشرة', 'أحد عشر', 'اثنا عشر', 'ثلاثة عشر', 'أربعة عشر', 'خمسة عشر',
         'ستة عشر', 'سبعة عشر', 'ثمانية عشر', 'تسعة عشر']
TENS = {2: 'عشرون', 3: 'ثلاثون', 4: 'أربعون', 5: 'خمسون',
        6: 'ستون', 7: 'سبعون', 8: 'ثمانون', 9: 'تسعون'}
HUNDREDS = ['', 'مئة', 'مئتان', 'ثلاثمئة', 'أربعمئة', 'خمسمئة',
            'ستمئة', 'سبعمئة', 'ثمانمئة', 'تسعمئة']


def _below_100(number):
    """Arabic words for 0 to 99."""
    if number < 10:
        return ONES[number]
    if 10 <= number < 20:
        return TEENS[number - 10]
    tens, ones = divmod(number, 10)
    if ones == 0:
        return TENS[tens]
    return f'{ONES[ones]} و{TENS[tens]}'


def _below_1000(number):
    """Arabic words for 0 to 999."""
    parts = []
    hundreds, rest = divmod(number, 100)
    if hundreds:
        parts.append(HUNDREDS[hundreds])
    if rest:
        parts.append(_below_100(rest))
    return ' و'.join(parts)


def _thousands(number):
    """Words for a count of thousands, with the right plural."""
    if number == 1:
        return 'ألف'
    if number == 2:
        return 'ألفان'
    if 3 <= number <= 10:
        return f'{_below_1000(number)} آلاف'
    if 11 <= number <= 99:
        return f'{_below_1000(number)} ألفاً'
    return f'{_below_1000(number)} ألف'


def _millions(number):
    """Words for a count of millions, with the right plural."""
    if number == 1:
        return 'مليون'
    if number == 2:
        return 'مليونان'
    if 3 <= number <= 10:
        return f'{_below_1000(number)} ملايين'
    if 11 <= number <= 99:
        return f'{_below_1000(number)} مليوناً'
    return f'{_below_1000(number)} مليون'


def number_to_words(number):
    """Arabic words for a whole number from 0 to 999,999,999."""
    if not 0 <= number <= 999_999_999:
        raise ValueError('the amount must be between 0 and 999,999,999')

    if number == 0:
        return ONES[0]

    millions, rest = divmod(number, 1_000_000)
    thousands, units = divmod(rest, 1_000)

    parts = []
    if millions:
        parts.append(_millions(millions))
    if thousands:
        parts.append(_thousands(thousands))
    if units:
        parts.append(_below_1000(units))
    return ' و'.join(parts)


def _currency_words(amount, singular, dual, few, many):
    """The right form of the currency word for a count."""
    if amount == 1:
        return f'{singular} واحد'
    if amount == 2:
        return dual
    if 3 <= amount <= 10:
        return f'{number_to_words(amount)} {few}'
    return f'{number_to_words(amount)} {many}'


def amount_to_words(amount):
    """The full sentence a bank clerk reads, for an amount in Egyptian pounds."""
    value = Decimal(str(amount)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    if value < 0:
        raise ValueError('a cheque amount cannot be negative')

    pounds = int(value)
    piastres = int((value - pounds) * 100)

    piastre_part = _currency_words(piastres, 'قرش', 'قرشان', 'قروش', 'قرشاً')
    if pounds == 0 and piastres:
        return f'فقط {piastre_part} لا غير'

    words = [_currency_words(pounds, 'جنيه', 'جنيهان', 'جنيهات', 'جنيهاً')]
    if piastres:
        words.append(piastre_part)
    return 'فقط ' + ' و'.join(words) + ' مصرياً لا غير'


def main():
    print('Amount in words. Type an amount like 1250.50, or q to stop.')
    while True:
        text = input('\nAmount: ').strip()
        if text.lower() in {'q', 'quit', 'خروج'}:
            return
        try:
            amount = Decimal(text.replace(',', '.'))
        except Exception:
            print(f"  '{text}' is not an amount. Try 1250.50")
            continue
        try:
            print('  ' + amount_to_words(amount))
        except ValueError as error:
            print(f'  {error}')


if __name__ == '__main__':
    main()
