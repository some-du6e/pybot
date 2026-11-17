# Yes/no asks: verdict first

About 6% of prompts are real yes/no questions, and most references open with the verdict
("Yes, golf is a very popular sport..."). A reply with the right facts but no verdict scores
far below one that leads with it.

## Pieces

- `understanding/predicate.py`: `parse(turn)` reads the ask clause and returns the predicate
  family and polarity: "Is coffee bad for you?" is `healthy`, negated; "Is it hard to learn?"
  is `hard`, with the subject left in the context (`pronoun`). Families: safe, healthy, okay,
  polite, normal, worry, popular, worth, idea, good, should, need, can, hard, late, works,
  enough, cost, legal, eco. Requests shaped like yes/no ("Can you recommend...", "Do you have
  any tips?"), choices ("X or Y", "cheaper than"), claim checks ("is it true"), "is it normal"
  and classification asks ("is a tomato a fruit") parse as None on purpose.
- `pybot/topics/verdicts/*.py`: `YESNO = {topic id: cells}`, merged into each topic's `yesno`
  slot. A cell answers the plain word of its family ("Is it safe?") and opens with the
  verdict; a negated ask flips the opening Yes/No ("Is hiking dangerous?" gets "Generally, no:
  hiking is a safe hobby..."). Keys like `"safe:after eating|ate"` only apply when one of the
  triggers is in the message; `"not": [...]` turns the cells off. Format and opener rules in
  `pybot/topics/verdicts/__init__.py`; `tests/test_yesno.py` checks them.
- `modules/fallback.py` uses the cell for a yes/no ask when the topic has one, else its tip.
- `modules/verdicts.py` offers the same reply at 0.5 when the topic trigger is in the ask
  clause (or the ask points back with it/they): that beats single-word knowledge matches
  (0.45 to 0.49) that answer another facet, and loses to every specific answer.

## What to add next

- Cells on more topics. Only write one when the topic decides the answer; key it with
  `family:triggers` when the topic covers several questions ("can:freez*" on rice).
- A cell must read right after the flip: restate the fact after the verdict ("No, it isn't
  safe on the counter: ..."), and never bury a yes or no after another opener ("For many
  people, yes" can't be flipped; write "Yes, for many people").
- Verdicts that depend on the user's numbers (hours of sleep, age) need a module, not a cell.
