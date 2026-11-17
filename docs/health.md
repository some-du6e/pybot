# Health: stress, anxiety and mental health

Knowledge entries in `pybot/knowledge/health/`, one file per sub-topic. Shared word lists
(`STRESSED`, `MEDITATE`, `SLEEP`, `PETS`, `KIDS`, `OTHER_SENSE`) are in `_shared.py`.
Tests: `tests/test_health_stress.py`, `tests/test_health_support.py`, `tests/test_health_first_aid.py`, `tests/test_health_illness.py`, `tests/test_health_body.py`.

| file | covers |
|---|---|
| anxiety.py | overthinking and worry, panic attacks, grounding, calming down fast, anxiety in general (and naturally), social anxiety, "is it normal to be nervous", a racing heart |
| breathing.py | a guided breathing exercise, "do breathing exercises help", 4-7-8, box and belly breathing |
| meditation.py | how long, how soon it works, best time, wandering mind, sleepiness, restlessness, posture, "does it work", benefits, guided, body scan, loving-kindness, walking meditation, daily mindfulness |
| relaxation.py | how to do PMR, one quick technique, aromatherapy, massage, weighted blankets, time in nature |
| journaling.py | how to start journaling, prompts, whether it helps |
| mood.py | feeling down, sad or low (with winter and rainy-day variants), loneliness (and after a move) |
| support.py | finding a therapist (insurance, UK), seeing a doctor, someone to talk to, crisis lines, online therapy, support groups, cost, first session, needing therapy, EAPs |
| stress_effects.py | stress and your health, headaches, stomach, stress eating, foods, alcohol, caffeine, forgetfulness and focus, appetite |
| methods.py | a method a stressed user wants to try: gardening, a bath, gratitude, a pet, acupuncture, books, stress toys, art, reading, a vacation, a spa day, a cold shower, laughter, volunteering, a sauna, stretching |
| overwhelm.py | where to start when everything piles up, saying no |
| hydration.py | sports drinks outside workouts, the best time to drink, water with meals, cold or warm water, water and skin, whether coffee, tea, milk or juice count ("does coffee dehydrate you?" gets a no), remembering to drink, how to tell you drink enough, too much water, water-rich foods, why you're thirsty (heat or not), rehydrating, sparkling water |
| doctor_visits.py | how long a visit takes, cancelling, still going when you feel better, what to expect (check-up or general visit), what to bring, bringing someone, how early to arrive, nerves before a visit, questions to ask, what a check-up involves, how often, fasting before blood work, when results come back, prescription coverage, video visits |
| first_aid.py | burns (child variant), kitchen and serious cuts (stitches), nosebleeds (first aid or causes), stings, bug bites, ticks, sunburn, ice or heat, choking, CPR, heart attack and stroke signs, swallowed batteries or magnets and household products (Poison Control), splinters, fainting, first aid basics and courses |
| colds_flu.py | vitamin C, zinc and echinacea for colds, boosting your immune system, treating a cold (child variant), avoiding colds (steps aside when the ask names another subject), sore throats, coughs, the flu, the flu shot (whether, when, side effects, where, why yearly), staying home from work or school, feeling under the weather, how long you're contagious, antibiotics, fevers (what counts, when to call) |
| stomach.py | nausea, food poisoning, heartburn and reflux, stomach aches (child variant), stomach bugs and vomiting (child variant), diarrhea, constipation, bloating |
| nutrients.py | a NUTRIENTS table: signs you're low in each vitamin or mineral, and food sources for B12, iron and calcium (the others are `school.nutrition.nutrient_foods`); when to take vitamins, choosing a multivitamin, gummies, getting everything from food, B12 for vegans, whether supplements are regulated, drug interactions, probiotics |
| aches.py | neck pain (desk or slept wrong), toothache, sensitive teeth, dizziness, why headaches keep coming (screen and water variants) |
| heart.py | lowering cholesterol and what its levels mean, normal blood pressure and measuring it at home, a healthy BMI |
| habits.py | low energy, coffee when tired, working out when tired, drinking less alcohol, masks in flu season |
| aging.py | "I'm getting older": the shingles shot and other vaccines, joint pain, screenings, keeping your mind sharp, exercise at your age |
| eyes_ears.py | earaches and ear infections (child variant), pink eye |
| hygiene.py | hand sanitizer versus soap |

Left to other owners, on purpose:

- Generic asks (how to begin meditating, a list of ways to relax, kinds of therapy, where to find
  support) are answered by the topic fallback tips (`topics/food_health.py`: health.stress,
  health.meditation, health.mental_health) and the list rows in `knowledge/lists/health.py`.
  They score well on dev; these entries step aside for list asks (answer functions return ""
  when `turn.qtype == "list"`).
- The stress and sleep link belongs to the sleep entries.
- Stress at work, burnout, work-life balance: `knowledge/work/stress.py`, `balance.py`.
- Exam nerves: `education.exams.test_anxiety`. Interview nerves: `work.interview.nerves`.
  Yoga and exercise for stress: `fitness.yoga.stress`, `fitness.cardio.stress`; dancing and tai chi: the
  sports module. Calming teas:
  `food.drinks.tea_for`. Definitions (box breathing, panic attack, CBT, SAD): the glossary.

## What we learned

- In this pool, stress prompts open with how the user feels and then ask something simple,
  often about a method they want to try. Aspect asks (how long to meditate, a wandering mind,
  panic attacks, 4-7-8) moved neither dev nor val: 0 changed replies. Entries keyed on the
  method (gardening, a warm bath, a pet) and on the feeling (down, lonely, needing someone to
  talk to) are the ones that reach val.
- Single-phrase entries score 0.49, just under a topic verdict (0.50) that answers "does X help?"
  with a generic stress cell. Specific technique entries carry `weight: 0.05` for that reason.
- senses.py blanks "cold" before shower, plunge and water for health topics (there it means the
  illness), so `health.method.cold_shower` matches "shower" and checks the plain text in its answer.
- `understanding/senses.py` blanks stress in "which syllable is stressed", "stress test", "stress
  on a beam" and "stress the importance" for health, work, family, fitness and sleep topics.
- Batches tried on 2026-11-17 (task #54): hydration, doctor-visit and first-aid aspects moved 2 dev and
  2 val replies (+0.17 total); colds, flu and stomach 1 val reply; nutrients, aches, check-up numbers,
  habits, aging and ears none at all. This pool's Health prompts reuse a few openers ("I'm trying to stay
  hydrated", "I have a doctor's appointment tomorrow", "I'm getting older", "I'm trying to stay healthy
  during cold season", "I'm trying to learn more about vitamins"), so aspect entries under those openers
  are the ones that can reach val; illness and symptom asks are rare here.
- `senses.py` blanks "cold" before season, water, drinks and similar for health entries, so "cold season"
  and "cold water" never match a phrase in a `health.*` entry; trigger on other words of the message.
- Twins (task #574): insurance terms and claims live in `health/insurance.py`, adult screenings in
  `screenings.py`, shaving skin in `shaving.py`, shot reactions in `vaccine_reactions.py`, fumes and EpiPen
  use in `exposures.py`, cold-weather water and water enhancers in `hydration_more.py`. A `weather.*` or
  `hygiene.*` id is how an entry keeps "cold" as a trigger (see the line above).
- The copy check scans every file a change touches, whole: `sleep/aspects.py` holds old copied passages, so
  any edit there is rejected until task #628 rewrites them.
