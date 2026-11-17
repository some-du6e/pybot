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
- A unit of a better kind leads (for why asks it may share no ask word: "The distance comes
  from the 1908 Olympics"; otherwise it must share one). Between units of the same kind ask
  words decide, and a sibling must beat the opener by 4: swapping two units that both give a
  number lost on val (a water-per-day reply). With no kind to go on, ask words decide (2 per
  word of the ask clause, 1 per context word, counting only words that are not in every unit
  and are not the opening sentence's subject), a later sentence must beat the opener by 2, and
  the opener's own clauses are never reshuffled. Comparisons only move a unit naming both sides.
- Standing alone: "For example," / "And" / "However," are dropped; a sentence-initial "It",
  "Its" or "They" becomes the opening sentence's subject ("It beats 100,000 times a day" ->
  "Your heart beats ..."), but only for a sentence's first clause, since a later "it" points at
  the clause before it. Units starting "Then", "Together", "Both", "These" ... never lead.
  A lead runs on through the clauses after it that lean back on it.
- A bare superlative gets the ask's noun back: "Antarctica is the coldest," -> "Antarctica is
  the coldest continent," for "What's the coldest continent?".
- A lead cut at ", and <clause>" gets its series "and" back ("..., and spread Latin.").
- Support: the best-scoring unit from another sentence, else the opening one, if the two fit
  in `limit` (plus what stand_alone put back). When the lead took the opener's subject, the
  opener says "It" / "They" instead, so the subject isn't said twice.

`modules/fallback.py` applies it to the fact slot for fact asks (fact, quantity, when,
definition, used_for, why, comparison, explain) and to school primers for every ask (they hold
facts, not steps, and use one text for every ask). Tests: `tests/test_answer_first.py` (texts
written for the tests, so they don't move when topic tables change).

## Where it lost (don't retry without a new idea)

- Knowledge entries (`modules/knowledge.py`, fact asks but comparisons): val 1 better / 4
  worse, then 0 / 3 with the stricter rules. Entries are written to lead with a framed answer,
  and pulling a later detail ahead of it reads worse.
- Fallback tip slots for fact asks ("How often should I bathe my dog?" on a grooming tip):
  invented asks looked better, val went 1 better / 4 worse. Tips keep their order.
- Compare-module texts are balanced two-sided answers; reordering breaks them.
