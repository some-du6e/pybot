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

`python3 -m tests.test_calibration "message" ...` lists messages whose two best candidates
(any module) are within 0.05.
