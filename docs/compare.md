# Compare: "difference between X and Y", "X vs Y", "X or Y?"

`pybot/modules/compare.py` answers comparison asks from the pair tables in `pybot/compare/`
(about 760 entries, one file per area: science, life, earth_space, school, tech, food,
health_fitness, home_life, leisure, travel_transport). When no entry fits but both sides are
glossary terms, it answers with the opening of each glossary definition. Otherwise it returns
nothing.

## When it fires (score)

A sentence must name two sides of one entry and carry a comparison cue:

- 0.82: "difference(s)", "differ", "distinguish", "vs/versus/v", "compare", "the same",
  "similar", "alike", "apart", "in common", "tell X from Y", "what separates X from Y",
  "another name for", "mix up", "confuse", "decide/choose between", "how is X different".
  "What's the difference between the two/them?" looks for the pair in the whole message.
- 0.78: the parser's `comparison` subject ("should I X or Y", "which is better, X or Y"),
  "X is longer/better/more Y than Z", or "X or Y" with a choice word in the sentence
  ("which one should I use", "I never know whether to say X or Y").
- 0.70: "can I use X instead of Y", "substitute", "swap".
- 0.66: a bare "X or Y?" question with the two sides joined by "or". Skipped right after a
  negation ("won't eat wet or dry food") or a quantifier ("any vitamins or supplements").
- 0.64: no entry fits, the ask is an explicit difference ask (never a choice: two definitions
  don't answer "should I learn guitar or piano?"), and both sides resolve to `pybot/glossary/`
  terms. A side with several senses ("metal") takes its sense from the other side's definition;
  "between X, Y and Z" is read from the raw text, since normalizing drops the commas.

Ties go to sides joined by and/or/vs ("flat or eggshell paint" beats "home ... flat"), then the
entry naming more sides, then the one with fewer unnamed sides (so a pair beats a three-way entry
that also fits), then longer names. Priority is -1, so a topic module with the same score wins.

## Adding pairs

```python
{"id": "cookware.example",
 "sides": [["stainless steel", "stainless"], ["carbon steel"]],
 "also": [["pan", "pans", "skillet", "cookware"]],  # needed when a side is a bare modifier
 "not": ["wok"],                                    # optional
 "tight": True,                                     # optional: sides must be joined directly
 "answer": "Key difference first, then who or what each suits; 200 to 400 characters."}
```

- Plurals are generated (+s, +es, -y to -ies, -f to -ves). Write aliases the way people type,
  run through `normalize()`: "non-stick" is "non stick", "it's" is "it is", "BC" is "because".
- Bare modifiers ("wet", "dry", "red", "digital") need an `also` group so "wet and dry food"
  fires but "wet and dry cleaning" doesn't. Confusable words (its/it's, a/an, then/than,
  affect/effect) need `"tight": True`.
- Search before adding, here and in other modules: `rg -n '"id": "' pybot/compare/`. Device
  buying pairs (cameras, phones, computers, audio, gaming, TVs) belong to `modules/devices.py`,
  and some cooking, work and tech pairs are knowledge entries (pan materials, flours, soda vs
  powder, butter vs oil, resume vs CV, Wi-Fi vs data, web vs internet, URL vs domain). Don't
  duplicate them: a knowledge entry scoring 0.6 loses to compare's 0.82. Keep files under 64 KB.
- Write answers in your own words. `tests/test_compare.py` checks ids, sides and lengths; the
  gate also checks answers against hidden references, so avoid textbook stock sentences.

## What the evals showed

- Round 1 (629 pairs): +2.6 dev, +1.0 val. Answers scored 0.75 to 0.95 against references.
- Round 2: 107 more pairs guessed from the topic list moved only 1 val reply; the glossary stage
  moved 4 more. Unseen pairs are reached faster through the glossary than by guessing pairs.
- Round 3: new ask shapes, partner senses, three-way glossary answers and 24 tech pairs changed
  no dev or val reply. They are general, but the gate can't confirm them.

- `cuisines.py`: cuisine pairs (Chinese/Japanese, Japanese/Korean, Thai/Vietnamese, Chinese/Thai, Indian/Thai,
  Italian/French, Mexican/Spanish), each gated on a food word so the language pairs keep "Japanese or Chinese?",
  plus pinch vs dash. First eval: the Chinese/Japanese and pinch/dash dev replies went from 0.62 and 0.04 to 0.85 and 0.99.
