# Maths

`pybot/modules/arithmetic.py` routes and scores (0.95). The work is in `pybot/maths/`:

- `numbers.py`: `Q`, an exact rational (so 0.1 + 0.2 is 0.3 and 1/2 + 1/4 is 3/4), number words to
  digits ("one hundred and five" -> 105, "a dozen" -> 12), formatting (commas from 10,000 up).
- `calc.py`: `analyze(clause)` rewrites operator words and set phrases into symbols ("twelve
  times eight", "subtract 3 from 10", "the square root of 81", "a third of 90", "20% of 150") and
  parses with a small recursive-descent parser (no eval). Also percent forms (what percent, percent
  change, off, tip, increase/decrease by), mean/median/mode/range, comparisons, "is 7 x 8 = 56?",
  conversions between fractions, decimals and percents, and `story_percent` ("I got 45 out of 50,
  what percentage is that?").
- `explain.py`: the answer first, then one line of working (count on, make a ten, jump by place
  value, split a factor, remainder, 10% steps, common denominator).
- `sequences.py`: counting (to N, from A to B, by Ns, backwards, evens/odds, 1-10 or 1-20 in eight
  languages), what comes before/after/between, and next or missing terms of patterns.

## The one rule that keeps it safe

A clause is answered only when every word left after the rewrites is in `calc._FILLER` (what, is,
can, you, calculate, please...). Numbers in stories leave content words ("kids", "dogs", "bedroom")
and stay silent. On the 599 dev prompts exactly the 3 maths asks fire. Other guards: digit-letter
hyphens ("7-eleven", "9-to-5"), dates with two slashes, and literal idioms (9/11, 24/7, 50/50,
20/20, a 4x4) when they are the whole sum. Add near misses to `tests/test_arithmetic.py` whenever
you widen `_FILLER`.

## Routing

Normalization drops symbols ("12 + 8" -> "12 8"), so keywords are the digit strings 0-10000,
round hundreds and thousands up to a million, "NxM" up to 20x20, number words and operator words.
A sum written only with symbols and numbers above 10,000 ("123456+654321") is not routed.

## Scores seen (first eval)

The three dev asks went from 0.01 to 0.55-0.60: a correct short answer with one line of working is
about a tie with the plain reference. Val moved one reply. These asks are rare in every set, so
the value is breadth on gold, not dev.

## Left to do

Task #23 keeps primes, factors and multiples, rounding, place value, Roman numerals and number
words ("how do you write 45 in words"). Word problems ("I have 5 apples and eat 2") stay silent
on purpose; times-table teaching lives in `education.teach.times_tables`.
