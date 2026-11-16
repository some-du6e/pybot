# Compare: "difference between X and Y", "X vs Y", "X or Y?"

`pybot/modules/compare.py` answers comparison asks from the pair tables in `pybot/compare/`
(one file per area: science, life, earth_space, school, tech, food, health_fitness, home_life,
leisure, travel_transport). On a miss it returns nothing.

## When it fires (score)

A sentence must name two sides of one entry and carry a comparison cue:

- 0.82: "difference(s)", "differ", "distinguish", "vs/versus/v", "compare", "the same",
  "similar", "alike", "apart", "tell X from Y", "mix up", "confuse", "decide/choose between",
  "how is X different". "What's the difference between the two/them?" looks for the pair in the
  whole message.
- 0.78: the ask parser's `comparison` subject ("should I X or Y", "which is better, X or Y") or
  "X is longer/better/more Y than Z".
- 0.70: "can I use X instead of Y", "substitute", "swap".
- 0.66: a bare "X or Y?" question with the two sides joined by "or". Skipped after negation
  ("won't eat wet or dry food") and after a quantifier ("any vitamins or supplements").

Ties go to sides joined by and/or/vs ("flat or eggshell paint" beats "home ... flat"), then the
entry naming more sides, then the one with fewer unnamed sides (so a pair beats a three-way entry
that also fits), then longer names.

## Adding pairs

```python
{"id": "cookware.stainless_nonstick",
 "sides": [["stainless steel", "stainless"], ["non stick", "nonstick", "teflon"]],
 "also": [["pan", "pans", "skillet", "cookware"]],  # needed when a side is a bare modifier
 "not": ["wok"],                                    # optional
 "tight": True,                                     # optional: sides must be joined directly
 "answer": "Key difference first, then who or what each suits; 200 to 400 characters."}
```

- Plurals are generated (+s, +es, -y to -ies, -f to -ves). Write aliases the way people type,
  run through `normalize()`: "non-stick" is "non stick", "it's" is "it is", "BC" is "because".
- Bare modifiers ("wet", "dry", "red", "digital") need an `also` group so "wet and dry food"
  fires but "wet and dry cleaning" doesn't.
- Confusable words (its/it's, a/an, then/than, affect/effect) need `"tight": True`.
- Search before adding, here and in other modules: `rg -n '"id": "' pybot/compare/`. Device
  buying pairs (cameras, phones, computers, audio, gaming) belong to `modules/devices.py`, and
  some cooking and work pairs are knowledge entries (pan materials, flours, soda vs powder, resume
  vs CV). Don't duplicate them: compare scores 0.82 with priority -1, so a topic module that ties
  wins, but a lower-scoring knowledge entry would lose. Keep each file under 64 KB.
- Write answers in your own words; `tests/test_compare.py` checks ids, sides and lengths.
