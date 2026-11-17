# Health: stress, anxiety and mental health

Knowledge entries in `pybot/knowledge/health/`, one file per sub-topic. Shared word lists
(`STRESSED`, `MEDITATE`, `SLEEP`, `PETS`, `KIDS`, `OTHER_SENSE`) are in `_shared.py`.
Tests: `tests/test_health_stress.py`, `tests/test_health_support.py`.

| file | covers |
|---|---|
| anxiety.py | overthinking and worry, panic attacks, grounding, calming down fast, anxiety in general (and naturally), social anxiety, "is it normal to be nervous", a racing heart |
| breathing.py | a guided breathing exercise, "do breathing exercises help", 4-7-8, box and belly breathing |
| meditation.py | how long, how soon it works, best time, wandering mind, sleepiness, restlessness, posture, "does it work", benefits, guided, body scan, loving-kindness, walking meditation, daily mindfulness |
| relaxation.py | how to do PMR, one quick technique, aromatherapy, massage, weighted blankets, time in nature |
| journaling.py | how to start journaling, prompts, whether it helps |
| mood.py | feeling down, sad or low (with winter and rainy-day variants), loneliness (and after a move) |
| support.py | finding a therapist (insurance, UK), seeing a doctor, someone to talk to, crisis lines, online therapy, support groups, cost, first session, needing therapy, EAPs |
| stress_effects.py | stress and your health, headaches, stomach, stress eating, foods, alcohol |
| methods.py | "I'm stressed and want to try X": gardening, a bath, gratitude, a pet, acupuncture, books, stress toys, art, reading |

Left to other owners, on purpose:

- The generic asks the pool uses most ("I'm feeling stressed and I want to try meditation, but I
  don't know where to start", "what are some relaxation techniques?", "therapy options?",
  "mental health resources?") are answered by the topic fallback tips (`topics/food_health.py`:
  health.stress, health.meditation, health.mental_health) and the list rows in
  `knowledge/lists/health.py`. They score 0.80 to 0.93 on dev; these entries step aside for
  list asks (answer functions return "" when `turn.qtype == "list"`).
- Stress and sleep ("is stress affecting my sleep?") belong to the sleep entries.
- Stress at work, burnout, work-life balance: `knowledge/work/stress.py`, `balance.py`.
- Exam nerves: `education.exams.test_anxiety`. Interview nerves: `work.interview.nerves`.
  Yoga and exercise for stress: `fitness.yoga.stress`, `fitness.cardio.stress`. Calming teas:
  `food.drinks.tea_for`. Definitions (box breathing, panic attack, CBT, SAD): the glossary.

## What we learned

- The pool's stress prompts are almost all "I'm feeling stressed [and I want to try X]. <simple
  ask>?". Aspect asks (how long to meditate, a wandering mind, panic attacks, 4-7-8) moved
  neither dev nor val: 0 changed replies. Entries keyed on the X ("try gardening", "a warm bath",
  "a pet") and on how the user feels ("feeling down", "lonely", "need to talk to someone")
  are the ones that reach val.
- Single-phrase entries score 0.49, just under a topic verdict (0.50) that answers "does X help?"
  with a generic stress cell. Specific technique entries carry `weight: 0.05` for that reason.
- `understanding/senses.py` blanks stress in "which syllable is stressed", "stress test", "stress
  on a beam" and "stress the importance" for health, work, family, fitness and sleep topics.
