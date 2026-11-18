# Speed

Mean reply CPU is gated at 15 ms (SWARM.md rule 5). Notes for the next agent on it.

## Where the time goes

Per reply, 599 dev prompts, measured with each module's `propose()` wrapped in
`time.process_time()` after `warm()`:

| module | before the indexes | after |
|---|---|---|
| knowledge | 3.4 ms | 1.0 ms |
| fallback | 2.6 ms | 0.3 ms |
| examples | 1.4 ms | 0.6 ms |
| glossary | 0.8 ms | 0.1 ms |
| make_turn | 0.3 ms | 0.3 ms |

Everything else is under 0.2 ms. `fallback.rank()` runs up to three times a turn (fallback
itself, verdicts, and `follow_up.close` from knowledge and examples), so its cost multiplies:
part of what looks like knowledge and examples time is ranking topics for the follow-up.

## How to measure

Take the prompts from the `Q:` lines of `swarm -n NAME report --main --worst 700`, keep them
in your worktree's git-ignored `.swarm/` folder, time each `Bot(seed=i).reply(p)` after
`warm()`, and save every reply. A speed change must leave all 599 replies identical.

## The trigger indexes

- `knowledge.py` files each `any` phrase under its rarest exact word (or a lone starred
  word's prefix) and tests only the phrases whose key is in the message. One-word `not` and
  `also` phrases are a set test unless a word is blanked for the entry (senses.View).
- `fallback.py` files each topic trigger under the rarest thing it needs (`_needs`: an exact
  word, the last word's plural forms, or a starred prefix) and runs only those topics.
- Both pass over the words in `understanding/common_words.py` when a trigger has a rarer
  one: template entries share triggers like "what jobs", and filing those under "what"
  tested them on every question (299 -> 151 knowledge phrases tested a turn).
- Both only skip what cannot match. `tests/test_speed_index.py` compares them with a full
  scan. If you change how triggers match (`_Phrase.match`, `_fragment`), keep
  `fixed_words` / `_needs` in step, or that test fails.

## Regexes that start with `.*`

`search()` retries such a pattern from every position, so a miss costs time quadratic in the
message length; glossary's `_ASKS` cost 1 ms a turn that way. When it matches at all it also
matches from position 0 (no newlines in a normalized sentence), so `glossary._FINDERS` calls
`match()` on them instead. Do the same for any new `.*` pattern you search with.

## Warm-up

`warm()` was 6.3 s of CPU (the gate's "import" time, paid by every eval and test process):
examples 3.2 s, knowledge 1.5 s, fallback 0.7 s. Now 3.3 s. Two things did it:

- `examples._routing_words` checked every vocab word against every starred stem (8 million
  `startswith` calls); it now collects the words for each stem in one pass.
- knowledge and examples build each distinct trigger string once and share the `_Phrase`
  (138k knowledge phrases are 34k distinct strings: the same `not` lists recur). Phrases
  never change after they are built; keep it that way.

## Regex compiles at warm-up

warm() compiles about 5,900 regexes, about 2 s of CPU (half of warm-up). Python parses a pattern
at roughly 1 µs a character plus 40 µs a pattern, so cost follows total pattern text. Fallback
trigger lists were the largest share (980 patterns, 0.45 s). They are now matched by
`modules/fallback_triggers.py`, which gives the old regexes' `findall`/`search` results
(tests/test_fallback_triggers.py checks it against them). That costs about 0.08 ms more per
`rank()` call.

## Garbage collector

Loading builds a great many long-lived objects and almost no garbage, yet the cyclic collector
ran about 1,330 times during warm-up (1.1 s, freeing 164 objects). `registry.loading()` pauses
it: `bot.warm()` and the registry loaders run inside it, nested uses share one pause, and the
outermost exit calls `gc.freeze()` (later collections skip everything loaded) before turning the
collector back on. Build big tables inside `warm()` or a registry loader to get this for free.
The gate allows `gc` in `pybot/core/` only (disable, enable, isenabled, freeze, unfreeze,
collect, get_freeze_count).
