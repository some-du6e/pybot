# Examples: list asks

`pybot/modules/examples.py` answers asks for a few examples of a kind of thing: "What are some
popular board games?", "What types of mattresses are there?", "What are my options for car
insurance?", "Can you suggest some herbal teas?", "Which positions are there in baseball?".
About a quarter of all prompts are like this. The reply names 4 to 8 real examples with a few
words on each, plus one useful tip, in 160 to 400 characters.

## When it fires

1. The ask is a list ask: `turn.qtype == "list"`, or an advice ask that wants examples
   ("suggest", "recommend", "any ideas", "know any", "what kind of X", "what X should I
   read/watch/get", "what X are best for"), or a fact/yes-no ask shaped like one ("which X
   are popular", "is there a list of X"). Tips, how-to and "help" asks never fire.
2. Live or local asks ("near me", "this weekend", "playing now") are left to other modules.
3. A row's `any` phrase must be in the ask clause (`turn.focus`): score 0.72. A bare ask
   ("What are some popular options?", "Do you have any recommendations?") may take the
   category from the rest of the message instead, at 0.62, unless that context is a how-to or a
   problem ("I need ideas on how to store my yarn stash").
4. Each `also` group adds 0.02. Among matching rows the most specific wins: content words in
   the matched phrase (generic words like "types of" don't count), then `also` groups, then
   `weight`.

## Adding rows

Rows live in `pybot/knowledge/lists/<area>.py` as `LISTS = [...]`; any file under
`pybot/knowledge/` may define `LISTS`. Check the existing files first (`rg -n '"any"'
pybot/knowledge/lists/`) so you extend a row instead of adding a rival.

```python
{"id": "food.herbal_teas",                      # unique, area.topic
 "any": ["herbal tea*", "tisane*"],             # the category noun as people say it
 "also": [["sleep", "bedtime"]],                # optional; each group must match the message
 "not": ["iced"],                               # optional; none may match the message
 "weight": 0.0,                                 # optional, -0.05 .. 0.05, breaks ties
 "answers": ["Popular herbal teas are chamomile (calming before bed), ..."]}
```

- Phrases use the knowledge syntax on normalized text, and a `*` may end any word:
  `"type* of dog*"` matches "types of dogs". Plain words also match their possessive.
- Use exact words when a prefix would catch other words: `"tea"`, not `"tea*"` (teach, team);
  `"pet"`, not `"pet*"` (petal).
- A narrow variant gets its own row with an `also` group (`horror` movies, `small` dog
  breeds) rather than a longer answer on the broad row. Give the broad row `not` words for its
  variants when the variants are better answers.
- Answers: start with the examples, name real things, keep them lasting favorites (no "right
  now" or "this year"; the tests reject dated words), 160 to 400 characters.
- Add an unseen phrasing for the row to `tests/test_examples.py` and a near miss when the
  trigger word has another sense.
