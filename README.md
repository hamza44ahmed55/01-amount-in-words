# 01 - Amount in words

Project 1 of 100. The idea: **variables and types**.

## The problem

In Egypt a cheque, and many invoices, are rejected when the amount is written in digits only. Someone has to write it out in words as well: `1,250.50` becomes *فقط ألف ومئتان وخمسون جنيهاً وخمسون قرشاً مصرياً لا غير*. People get this wrong, banks send the cheque back, and the payment waits another week.

This tool does it in one line.

## Run it

```
python3 amount_in_words.py
```

Type an amount like `1250.50` and it prints the sentence. Type `q` to stop.

The tests need nothing installed:

```
python3 test_amount_in_words.py
```

## The idea, in plain words

A variable is a name pointing at a value, and every value has a type. The one that matters here:

| Type | Example | What it is |
| --- | --- | --- |
| `str` | `"1250.50"` | text, even when it looks like a number |
| `int` | `1250` | a whole number |
| `Decimal` | `1250.50` | a decimal that does not lose piastres to rounding |

`input()` always gives you a `str`. Type `1250.50` and Python hands you ten characters, not a number. `Decimal(text)` is what turns that text into something you can calculate with, and it is the reason this tool uses `Decimal` instead of `float`: `float` cannot hold 0.10 exactly, and a cheque tool that loses a piastre is a cheque tool that gets returned.

Once the amount is a number, the program splits it into two whole numbers, pounds and piastres, and turns each into Arabic words. The words come from lists and dictionaries of Arabic forms, not from a formula.

## The check for today

Why does `"1250" + "50"` give `"125050"` while `"1250" * 2` gives `"12501250"`?

Because `+` between two strings means *join*, and `*` between a string and a number means *repeat*. Neither is arithmetic, and Python will not guess that you meant maths. That is why the first thing this program does is convert the text into a `Decimal`. If you can explain that out loud, you have today's idea.

## What it handles

Whole pounds and piastres up to 999,999,999.99, with the singular, dual and plural forms of جنيه and قرش, and the right form of ألف and مليون after each count.

It is not a grammar engine. The wording follows what Egyptian banks accept in practice, and the closing phrase is fixed. If a bank wants a different closing, that is a one-line change in `amount_to_words`.

## Things worth trying

- Type `0.05` and then `0.5`. Watch which one mentions piastres and which does not.
- Type `100000` and then `11000`. Both are thousands, and Arabic uses a different form after each.
- Type `abc`. The program asks again instead of crashing. Find the four lines that make that happen.
- Replace `Decimal` with `float` and try `0.1 + 0.2`. That is the reason this tool does not use `float`.

## Tests

```
python3 -m pytest
```

Eleven tests, covering the dual and plural forms, thousands and millions, piastres alone, and the exact sentence for 1,250.50.
