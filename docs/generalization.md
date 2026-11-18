# Generalization: what holds up on unseen prompts

Measured by switching one path off at a time and running `swarm eval` (task #91, 2026-11-16,
main at about dev 79%, val 46%). Deltas are "path off" minus main, in points; "b/w" counts
changed val replies that got better/worse with the path off. Rebase right before each run:
main moves every few minutes and its drift lands in the printed delta.

## Paths switched off

| path off | dev | val | val b/w | verdict |
|---|---|---|---|---|
| fallback topic tables (ask-for-details reply instead) | -17.5 | -7.52 | 80/129 of 227 | keep |
| examples module | -5.18 | -3.86 | 41/74 of 128 | keep |
| glossary module | -3.72 | -2.74 | 4/35 | keep |
| knowledge entries matched only outside the ask clause | -1.43 | -2.02 | 6/34 | keep |
| compare module | -0.95 | -1.37 | 0/12 | keep |
| examples context category (bare ask, 0.62) | -1.08 | -1.33 | 8/22 | keep |
| examples advice asks | -0.83 | -1.06 | 15/29 | keep |
| live module | -1.57 | -0.92 | 2/20 | keep |
| knowledge `sleep.fall_asleep_faster` catch-all | -0.59 | -0.72 | 0/10 | keep |
| travel_destinations module | about -2.0 | about -0.65 | 2/13 | keep |
| transport_modes module | -0.14 | -0.64 | 0/6 | keep |
| fallback `fact` slot | n/a | about -0.5 | 12/19 | keep |
| fallback subtopic tip for a question of fact | -1.23 | -0.50 | 11/20 | keep |
| sports module | -0.67 | -0.48 | 2/11 | keep |
| devices module | -0.50 | -0.45 | 2/7 | keep |
| compare glossary-backed pairs (0.64) | 0.00 | -0.43 | 0/4 | keep |
| trends module | -0.51 | -0.39 | 1/12 | keep |
| examples stated need ("I'm looking for a mattress.", 0.55) | -0.24 | -0.28 | 1/6 | keep |
| fallback area defaults (`.general`), all asks | -0.18 | -0.10 | 28/8 | keep |
| fallback area defaults, all but advice asks | -0.16 | -0.10 | 13/3 | keep |
| glossary "tell me about X" | -0.13 | -0.09 | 0/3 | keep |
| glossary name with a qualifier stripped (0.74) | -0.28 | -0.02 | 0/1 | keep |
| glossary "have you heard of X" | -0.12 | -0.01 | 0/1 | keep |
| compare "X instead of Y" swap | 0.00 | +0.03 | 1/0 | noise |
| devices context device, smalltalk, compare bare "X or Y?", examples `now` and `pick` | 0 | 0 | none | never fire on dev or val |

## Changes tried

| change | dev | val | result |
|---|---|---|---|
| examples focus score 0.72 -> 0.60 / 0.56 / 0.52 | -0.05 / -0.02 / -0.01 | +0.16 / +0.17 / +0.19 | merged at 0.52 |
| examples lists end with the topic's follow-up question | +0.22 | +0.10 | 63/28 better/worse |
| ... skipping questions that offer a choice the user already made ("something creative") | +0.26 | +0.14 | merged |
| knowledge answers end with the topic's follow-up question | +0.05 | +0.10 | 29/20 better/worse |
| ... only for non-factual asks, as fallback tips (`modules/follow_up.py`) | +0.06 | +0.12 | merged |
| same for devices, travel_destinations, transport_modes, sports, trends answers | +0.05 | -0.06 | dropped: 11/18 |
| examples skips the follow-up after factual list asks | 0.00 | -0.02 | dropped |
| glossary "tell me about" and "heard of" answers get a follow-up | +0.02 | +0.005 | too small to merge |
| examples context score 0.62 -> 0.44 | +0.03 | -0.19 | dropped |
| examples context score 0.62 -> 0.56 | +0.02 | 0.00 | dropped, no val change |
| examples treats singular "What's a good X?" as a list ask | -0.54 | -0.02 | dropped |
| examples ranks a head-noun row over a qualifier row ("movies for a family night") | 0 | 0 | dropped |
| examples skips "My shoes smell bad. Any ideas?" (category is the subject of a problem) | 0 | 0 | merged for unseen chat |
| live pointer 0.85 -> 0.76, under specific answers (#847, 2026-11-18) | +0.00 | -0.07 | dropped: val 1/2 better/worse |
| live/sports precision: "what X do you have to", own-subject asks, glossary terms after a game (#847) | +0.04 | 0.00 | no val reply changed |

## What this says

- Standing down almost never pays. The ask-for-details reply scores near zero, so a topical
  reply needs only a small chance of helping to beat it. Area defaults lose 28 of their 40
  changed val replies to it and still come out ahead. Remove a path only when it is wrong
  nearly every time it fires; otherwise make its answer better.
- Mechanisms and entity x aspect tables generalize best: val loss when off, relative to dev
  loss, is 4.7x for transport_modes, 1.4x for compare and for context-sentence knowledge
  matches, and only 0.4x for the fallback topic tables and their tip-for-fact replies.
- With the topic fallback off, val drops 5.5 points in Education, 5.3 in Pets and 4.8 in Shopping,
  but nothing in Entertainment, Sleep and Music: the topic rows there fit dev only.
- A list loses to a specific answer that matched on more signals, and singular asks ("What's a
  good pose to start with?") want one pick with a reason, not a list.
- A short follow-up question pays wherever the answer invites one: +0.66 val for fallback tips
  (docs/fallback.md), +0.14 for lists, +0.12 for knowledge answers to advice asks. After a
  fact it costs. Don't ask what the user already said. `modules/follow_up.py` holds the rules;
  try it on another module's advice answers before writing a new question table.
- Scores are set per module, so check who wins when two modules answer. On dev the pairs are
  knowledge vs examples (38), trends over examples (15), glossary over knowledge (12) and
  glossary over examples (7). Only knowledge vs examples was off; trends rightly wins "popular
  right now", and glossary rightly wins "what is a kettlebell?" and "what are the four seasons?".
- Probe with this pool's shapes. About 26% of prompts open "I'm looking for...", 15% "I'm
  learning about / interested in...", 6% "I'm having trouble...". Plausible chat shapes that
  this pool lacks ("My X keeps doing Y. Any ideas?") move neither dev nor val.
