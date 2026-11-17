# Calibration: the ask decides between knowledge entries

Most messages are "<context>. <ask>?". When the ask names a subject of its own, the knowledge
entry that matched the ask wins over one that matched only the context:

- "I just started a new job. How do I deal with a difficult coworker?": the coworker entry,
  not the first-day one.
- "My dog has fleas. Is it safe to give my dog bananas?": dog fruit, not flea treatment. "dog"
  is in both clauses, so it ties neither entry to the ask.

When the ask is bare, vague or repeats the context ("Any tips?", "some affordable options?",
"Which laptop should I buy?"), nothing changes and the best-scoring entry answers as before.

## How it works

- `understanding/focus.py: own_subject(turn)` returns an `Ask` when the message has context,
  `turn.subject` is not the topic, and the subject has a content word the rest of the message
  lacks. Function words (`common_words.COMMON`) and `_VAGUE` words (options, ideas, tips,
  affordable, healthy, popular, stock verbs like use/buy/try) are not content.
- `modules/knowledge.py: _touches()`: an entry touches the ask when a matched `any` phrase or
  an `also` phrase is in `turn.focus` and names one of those new words ("tips" and words the
  context also has don't count).
- The ranking key puts touching entries first. Scores are unchanged.

## What lost on val

Capping context-only entries at 0.46, so that an examples row matched in the ask (0.52) could
win across modules, cost val -0.08 (9 changed: 3 better, 6 worse) and dev -0.02. Real contexts
usually frame the ask: in "I'm starting at the gym. What basic exercises should I do?" the
gym-beginner answer beats a generic exercise list. Reranking inside knowledge only: val +0.09,
dev unchanged.

## Opt-in gate: "focus" groups

An entry with `"focus": [[...], ...]` answers only asks about its goal or situation: when the
ask names its own subject, each group needs a match in `turn.focus`; a bare ask ("Any tips?")
or one that only points back ("How should I handle it?", "Is it my fault?":
`focus.Ask.points_back`) tests the whole message. It only ever drops the entry, and entries
without the key are unchanged (tests/test_focus_gate.py).

Measured on val (2026-11-17) before any entry used it, so opt in only with evidence:

- Dropping every context-only entry whose ask names its own subject: 31 val replies changed,
  7 better and 22 worse (dev 5 worse). Only factual asks: 8 changed, 3 better, 5 worse.
  Home and family entries only: 1 changed, worse. The context entry usually beats whatever
  replaces it, which is often a generic fallback or a list row.
- Focus groups on 20 situation entries (busy house, go green, sibling fights, bullying,
  grandparents far away, second dog, vet nerves, can't sleep, overwhelmed at work, ...):
  0 dev and 0 val replies changed, though invented two-sentence messages show the misfires.
- Not demoting context entries when the ask points back: 0 val changes. Turning off the
  ask-over-context ranking: 5 changed, 2 better, 3 worse, so the ranking stays.

`python3 -m tests.test_calibration "message" ...` lists messages whose two best candidates
(any module) are within 0.05.
