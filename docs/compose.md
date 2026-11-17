# Compose: phrasing helpers

`pybot/compose/` holds helpers any module can call on its reply text.

- `text.py`: `pick(rng, options)`, `cap`, `join`, `trim(s, limit)`.
- `answer.py`: `answer_first(text, turn, limit=300)`, plus `sentences`, `clauses` and
  `stand_alone` that it is built from.

## answer_first

A text written for a whole topic often holds the fact asked for, but not first: "What is the
first stage of a frog's life cycle?" got a metamorphosis overview whose last sentence named the
egg (0.25 on dev; 0.60 once that sentence led). `answer_first(text, turn)` returns the text with
the unit that answers the ask first, made to stand alone, plus at most one supporting unit, or
the text unchanged when nothing wins clearly. It is idempotent and cheap (no tables to load).

- Units: sentences, split again at ";" and at ", and" / ", but" when the part after has a finite
  verb. ", while" and ", whereas" are not split: they join two halves of a contrast.
- Kind of fact, from the ask clause (`turn.focus`, or the whole message when that clause has no
  content words, as in "... which is longest? Do you know?"): the superlative or ordinal it
  names (largest = biggest, highest = tallest; "the last", not "how long did it last"; "most"
  only with its word, "the most people"), a number for how many / how long / how tall, a year
  for when / what year, a cause for why / what causes, a name for who, a place for where, the
  term itself for definitions, and both sides for comparisons.
- A unit of a better kind leads. Between units of the same kind, or when no unit has a kind,
  ask words decide: 2 per word of the ask clause, 1 per context word, counting only words that
  are not in every unit and are not the opening sentence's subject (the topic itself). A later
  unit must beat the opener by 2. Comparisons only move a unit naming both sides.
- Standing alone: "For example," / "And" / "However," are dropped; a sentence-initial "It",
  "Its" or "They" becomes the opening sentence's subject ("It beats 100,000 times a day" ->
  "Your heart beats ..."), but only for a sentence's first clause, since a later "it" points at
  the clause before it. Units starting "Then", "Together", "Both", "These" ... never lead.
  A lead runs on through the clauses after it that lean back on it.
- A bare superlative gets the ask's noun back: "Antarctica is the coldest," -> "Antarctica is
  the coldest continent," for "What's the coldest continent?".
- Support: the best-scoring unit from another sentence, else the opening one, if the two fit
  in `limit`.

`modules/fallback.py` applies it to the fact slot for fact asks (fact, quantity, when,
definition, used_for, why, comparison, explain) and to school primers for list and how-to asks
too (they hold facts, not steps). Advice, list and how-to slots of other topics are left alone:
their order is the advice. Tests: `tests/test_answer_first.py` (texts written for the tests,
so they don't move when topic tables change).
