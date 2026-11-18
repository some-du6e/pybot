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
  languages), what comes before/after/between, and next or missing terms of patterns (constant
  gap, ratio, squares, cubes, triangular, Fibonacci-style, growing gaps, primes, two patterns
  taking turns). Arithmetic patterns name their family ("These are the even numbers").
- `stories.py` (score 0.9): sums told as a story. Tips (a percent, or the 15-20% range on a
  bill), discounts, sales tax, splitting a bill, N items at a price each, percent change between
  two amounts, pay and spending rates (2,080 working hours a year for pay; 365/52/12 for
  spending and saving), weeks to reach a savings goal, and trips (time, distance, average speed,
  fuel and fuel cost, running pace). Each detector needs exactly one of each quantity it uses and
  an explicit ask ("how much", "how long", "how far"), so advice asks that mention numbers stay
  silent; the near misses are in `test_stories_with_numbers_but_no_sum_stay_silent`.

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

## Scores seen

Only 11 of the 599 dev prompts contain a digit, and 3 are maths asks. Those went from 0.01 to
0.55-0.60: a correct short answer with one line of working is about a tie with the plain
reference. Naming the pattern family ("These are the even numbers") lifted the pattern ask from
0.55 to 0.65. Val moved one reply (+0.14). No dev or val prompt is a story sum, so `stories.py`
is breadth for gold only. Before widening any filler or cue list, run all dev prompts through
the bot and check that the module still wins only those 3.

## Left to do

Task #23 keeps primes, factors and multiples, rounding, place value, Roman numerals and number
words ("how do you write 45 in words"). Task #20 owns temperature conversion in `units.py`.
School word problems ("I have 5 apples and eat 2, how many are left?") stay silent on purpose;
times-table teaching lives in `education.teach.times_tables`. Not routed: a sum written only in
symbols with every number above 10,000.

## Follow-up wording and the calendar (task #751)

Second questions often open with an acknowledgment ("That's great, thanks. What comes after
10?", "That makes sense. What about the pattern: 1, 2, 4, 8, 16?"). `arithmetic.py` runs the
pattern and neighbor parsers on the message after `understanding/lead_in.strip_acks` and a
leading "what about", so the strict filler lists in `sequences.py` stay as they are.
`modules/calendar_order.py` answers the order of days, months and seasons ("What day comes
after Tuesday?", "If today is Friday, what was yesterday?", "What is the fifth month?", "Is
December 31 the last day of the year?", "What are the days of the week?"); every other word
must be filler, so "the day after Christmas" and "the first day of the week at a new job" stay
with other modules. `units.py` answers conversion asks with no amount ("How do I convert
ounces to grams?") with the factor both ways, and "convert between the two" takes the units
from the earlier user turns.
