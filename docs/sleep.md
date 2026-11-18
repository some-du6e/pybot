# Sleep

Most sleep prompts open with a context sentence ("I'm having trouble sleeping lately.") and put
the real ask after it: what could be causing it, is it my age / stress / the season, what's a
normal schedule, the optimal bedtime, bedroom tips, naps, dreams, wake-up time.

## Files

- `pybot/modules/sleep_aspects.py`: finds the aspect the ask clause names and the kind of ask
  (yes/no by direction, how much / how long / when, why, what is, how to) and answers from
  `pybot/knowledge/sleep/aspects.py` (format in its docstring) and its second half `aspects_more.py`
  (habits, waking up, nights, general asks; split at 150 KB). 0.72 when the ask names the
  aspect, 0.62 when it comes from the context and the ask is vague ("Any advice?").
- `pybot/modules/sleep_dreams.py`: dream themes (falling, chased, teeth, naked, late, death,
  cheating, an ex...) read from the sentence that tells the dream, so "I'm flying to Rome. I
  dreamt I was chased" is a chase dream; "is it common" opens "Yes, ...", "how do I stop" gets
  advice. Theme-less asks (why we dream, forgetting dreams, nightmares, vivid, recurring, lucid)
  from `pybot/knowledge/sleep/dreams.py`. References read dreams symbolically, so the texts do.
- `pybot/knowledge/sleep/basics.py`: nap length, hours needed, bedroom, and the catch-all
  `sleep.fall_asleep_faster` (0.39) for "I'm having trouble sleeping. Any tips?". Keep the
  catch-all: switching it off cost val 0.72 (docs/generalization.md).
- Elsewhere: glossary terms (insomnia, melatonin, REM, sleep apnea, restless legs), compare rows
  (`pybot/compare/health_fitness.py`), topic rows `sleep.*` in `pybot/topics/` (dreams,
  snoring, naps, screens, melatonin, morning routine), `modules/enough.py` (user's own hours).
- Probes: `tests/probes_sleep.py`; tests: `tests/test_sleep_aspects.py`, `tests/test_sleep_dreams.py`.

## What the evals showed (task #184)

- Answering the ask instead of the context sentence: dev Sleep 68% -> 81%.
- Ablations on val, one kind of ask switched off at a time: yes/no verdicts +0.13, tips
  +0.12, context-sourced answers +0.09. One amount cell answering the wrong amount (a dose
  for "how long does it take", a stop time for "how much") cost -0.11 on its own, so amount
  cells now answer only the asks named in their `amount_for`, with no fallback to the tip.
- A verdict-first yes/no answer must match the ask's direction: "Does alcohol help me sleep?"
  wants "Not really", "Is it because I nap?" wants the harm side of naps, "Would cutting out
  caffeine help?" is a quit ask. `intent()` reads normal / blame / affect / quit / neg / pos.
- Where an examples or knowledge list names things (music pieces, bedtime drinks, pillow types,
  sheet fabrics), a general tip loses to it: tip cells in rows 9 to 17 cost val 0.13 until those
  rows (`"lists": False`) answered list asks at 0.45, under the lists. When the ask names an
  aspect whose row has no cell for it ("bedroom environment for better sleep"), the general rows
  stay out too.
- Tiredness alone is not a sleep topic ("I'm so tired after work. Easy dinner ideas?").
  Babies, kids and pets, sleeping bags, sleep mode, bedtime stories and product hunts are left
  to their own modules.

## Task #489 (moved-from-val failures)

- The four losers were misread asks, not missing tips: "What are some common sleep disorders?",
  "do different cultures believe the same things about dreams?", "What's a good alarm sound?" and
  "I'm thinking about starting a dream journal". Each got the generic tip for its context sentence.
- New aspect rows: `sleep.disorders` (list, most common, how many, signs, treatment, serious; after every
  other specific row), `sleep.diary`, `sleep.stages` (cycle length, deep/REM amounts; no "what" cell, the
  glossary owns definitions), `sleep.short_night` (all-nighters), `sleep.body_clock` (no tip cell, so
  "reset my body clock" stays with `sleep.schedule`), `sleep.morning_routine`; alarm cells on `sleep.morning`.
- Dream ASKS rows take optional `also` (a second regex) and `score` (0.74 for the journal, which beats
  the sleep complaint in the same message and answers before the how-to-stop advice).
- Tiredness put down to diet or water is `pybot/knowledge/health/fatigue_causes.py`, not this table.
- Dev Sleep is near ceiling (every item 0.70+). Batches of unseen-phrasing coverage move neither dev nor
  val and fail the gate on their own; pair them with a dev item they fix.

## Task #641 (twins)

- Val twins ask other angles on the same real topics, so cells tuned to the dev twins' wording moved no val
  replies. What moved val (+0.15): `_last_resort` in `sleep_aspects.py`. When the ask names something no row
  knows ("Is it genetic?", "Could low iron be the cause?") and the context names a row, that row answers: a
  keyed cell at 0.62, else its cell for the kind of ask at 0.25, above the 0.01 to 0.05 fallbacks. So give
  rows keyed cells for their common sub-asks (causes, family history, side effects); the last resort reaches
  them from the context.
- Choice asks ("music or a beep?") get the kind "choice": only keyed cells that list it (`ALARM` lists every
  kind) answer them, so the rest stay with the compare modules.
- `pybot/knowledge/sleep/needs_and_conditions.py` loads after `aspects_more.py` (narcolepsy, sex differences).
  Symptoms are triggers too: crawly calves, frozen in bed, nodding off mid-conversation.
- Guessed angles alone fail the gate: a batch of nine new rows and cells (light boxes, separate rooms, athletes,
  sleepwalkers, hypnic jerks...) moved dev +0.05 and val +0.00 (commit d30948b, unmerged).
- Tests: call the module (`MODULE.propose(make_turn(msg), Context(1, {}, []))`), not a full `Bot`; a file of
  30 full-bot replies went over the gate's 120 s test limit under load.

## Task #641, second pass (sub-asks)

- `_last_resort` takes a keyed cell for an amount ask only when the cell lists "amount" itself (the melatonin
  jet-lag timing cell), so travel's "how long does jet lag last" no longer answers "how long before bed".
- A row whose own `not` rules the message out no longer counts as named by the ask, so the context and last-resort
  passes still run ("Since starting melatonin my dreams are wild. Is it the pills?" reaches sleep.melatonin).
- " or will it / my body ..." after a yes/no ask is a second yes/no question, not a choice.
- Dream THEMES rows take `cultures`: (regex, text) pairs for what cultures make of that theme (teeth, death and
  dead relatives, snakes, flying, falling, pregnancy); a dreams.cultures ask with that theme answers from them.
- Kids' melatonin and teens' sleep need live in `pybot/knowledge/sleep/melatonin.py` (sleep_aspects skips kids).
- `modules/enough.py`: "hurt / harm / damage / dangerous" asks get the sleep-hours verdict (not steps or water), and
  long-run health asks name the costs of short nights.

## Task #826, third pass (landing parked/sleep-narrow)

- parked/L1z-w3 (L7z-w2's landing of parked/sleep-narrow plus L1z-w3's cells), rebased on main 2026-11-18: dev +0.066
  (2 changed), val +0.011 (1 changed, the siesta amount ask). Still short of the val bar.
- On top, each tested on invented asks, and together they changed 0 dev and 0 val replies: pronoun asks take the
  context row at 0.70 (`SCORE_POINTED`, so "I've started magnesium at bedtime. Does it help?" beats a nutrient fact),
  bedroom degrees in the gate and "what temperature" read as an amount ask, a night-shift long-term health cell,
  "in the long run" is not running, `dreams.everyone`, `sleep.insomnia_signs` (insomnia against a bad night passes the
  comparison gate), "benefits of a good night's sleep" reaches `sleep.importance`, dream asks skip the general
  poor-sleep rows, and 13 "tired, could it be X?" causes in `pybot/knowledge/health/fatigue_more.py`.
- So hidden Sleep prompts are answered by existing cells none of this touches. A val gain needs better wording in the
  cells the dev topics' rows give for other kinds of ask, or a fallback where the module goes silent today: an ask that
  names a row with no cell for its kind ("white noise machine ... sleep through traffic?" names `sleep.noise`, which
  has no pos cell) makes `find()` return nothing.

## Task #826, fourth pass (L7z-w7: landing parked/L7z-w5 with #903)

- Since main split the table, rows live in `aspects.py` then `aspects_more.py` (read in name order; `aspect_narrow.py`
  loads before both). Edit a row where it lives.
- #903: an ask that names a row with no cell for its kind now gets that row's `pick` chain at `SCORE_LAST` (0.25), so
  any topical answer still wins. It changed no dev reply.
- Misroutes fixed, each tested on invented asks in `tests/test_sleep_misroutes.py`: CPAP (gate, keywords and two keyed
  cells on `sleep.snoring`), a partner's grinding or clenching is `sleep.bruxism`'s, "how many days / how quickly" after
  a time-zone change, "my bedroom is 85 degrees" in the gate, iron pills are `sleep.restless_legs`' (not remedies or
  medication), teens' late body clock (`knowledge/sleep/melatonin.py`), pets in the user's bed
  (`knowledge/sleep/pets_in_bed.py`), the jolt before landing in a falling dream (`modules/sleep_dreams.py`), and
  coffee naps and marathon sleep asks kept off food origins and race times.
- `swarm eval` took 22 minutes under load and main merged 3 to 6 times meanwhile, so its val line counted main's new
  val gains as this tree's losses. Only the submit's re-evaluation of the rebased commit measures val.
