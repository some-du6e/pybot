# Fitness

Knowledge files in `pybot/knowledge/fitness/`, one per sub-topic:

| file | covers |
|---|---|
| `home.py` | full-body circuit without equipment, home cardio, family workouts with kids, how much activity kids need, workout videos (YouTube channels), quick workouts for busy days, staying fit while traveling, cold and hot weather |
| `gym.py` | beginner routine (a dumbbell version for home), leg and upper-body work (machine answer when the message mentions machines or the gym), which machines first, sets and reps, how much weight to lift, how often to train, first visit and etiquette, gym nerves, choosing a gym, workout partners, plateaus, CrossFit, best time of day, morning workouts, personal trainers, whether to do cardio or weights first |
| `moves.py` | squat, push-up, pull-up, plank, lunge and deadlift form; core (with "crunches every day?"), glutes, back, posture and balance; gentle exercise for back pain |
| `yoga.py` | first poses (Child's Pose), yoga for stress, getting started and which style, yoga at home, benefits, yoga before bed, a first class, what to wear, choosing a mat, Pilates on its own |
| `stretching.py` | flexibility, stretches before and after a workout and in the morning, cooling down, desk stretches |
| `equipment.py` | starting a home gym, which dumbbells and what weight, dumbbell, kettlebell and band workouts, jump rope, cardio machines and workouts on them, stability balls, soreness (DOMS is normal; foam rollers and massage guns) |
| `start.py` | getting active from scratch ("out of shape", "where do I start"), "am I too old / is it too late", working out alone or in a group |
| `cardio.py` | good cardio in general, low-impact options (bad knees, seniors), HIIT sessions, fun ways to exercise, endurance, benefits of swimming, cycling, walking and strength training, class types |
| `running.py` | form, breathing, side stitches, how often and how far, pace, shoes, clothes, eating before and after, warm-up, stretch before or after, heat and cold, coming back, clubs, hills, stamina, speed, heavy legs, treadmill or outside |
| `injuries.py` | shin splints, runner's knee, IT band, plantar fasciitis, Achilles, blisters, running with bad knees, staying injury-free (running, lifting, in general), coming back after an injury |
| `weight.py` | how long a goal takes (from the user's own number), belly and spot fat, plateaus, calories, best exercise, a weekly routine, walking, running or not running, hunger, what to eat, carbs, counting calories, losing fat while building muscle, losing it fast, intermittent fasting, how much cardio, motivation, metabolism, weigh-ins, apps, whether to join a gym |
| `muscle.py` | protein (from the user's own weight), protein powder, creatine, how long results take, gaining weight when skinny, how often to lift, building muscle without a gym, heavy or light, bulky, cardio while building, eating before and after a workout |
| `recovery.py` | rest days, overtraining, exercising with a cold, recovering faster, warming up before lifting, tired after work or after a workout, hydration, evening workouts and sleep |
| `teams.py` | joining an adult team or league, being a good teammate, team sports for beginners |
| `motivation.py` | getting a partner or friend to exercise with you, tracking progress |
| `pregnancy.py` | exercise while pregnant, getting back in shape after a baby |

`_shared.py` holds `EXERCISE` (an `also` group without bare "fit", "train" or "routine"), `PAIN`
(a `not` list for injury and health questions) and `is_yesno(turn)`.

Who owns what:
- "What are some X" lists (cardio activities, leg exercises, yoga poses, apps, classes, benefits
  of X) are the examples module's, in `pybot/knowledge/lists/fitness.py`. It scores 0.72 to
  0.74 and beats these 0.57 entries, which answer the how-to, advice and statement asks it skips.
- X vs Y (dumbbells vs barbells, yoga vs Pilates, home vs gym, cardio vs strength) is the compare
  module's, in `pybot/compare/health_fitness.py`. The one exception is `gym.cardio_weights_order`
  ("cardio before or after weights?"), which has weight 0.1 so it beats the general comparison.
- Definitions ("what is a kettlebell?") are the glossary's (`pybot/glossary/fitness_sports.py`).
- Fitness apps and trackers are technology's (`knowledge/technology/apps.py`, `devices/wearables.py`).
- Named races (5K, 10K, half marathon, marathon) are the sports module's rows in
  `knowledge/sports/individual_sports.py`, and running with a sport cue ("I'm a new runner", "go running" plus
  pace, shoes, miles) is the `running` row in `knowledge/sports/exercise.py` at 0.80 to 0.82. `running.py` answers
  the rest, mostly the bare verb ("when I run"), which that row does not take.
- Motivating a team as captain or coach is the sports module's `motivation_team` GENERIC; nerves and team
  building are its GENERIC answers too.
- "Getting back into working out" and "how do I stay motivated" stay with the fitness.motivation topic tip.
- With no answer, the topic fallback (`pybot/topics/food_health.py`, fitness.*) replies with a
  good general point at 0.03 to 0.05, so a new entry here must beat that, not a shrug. Entries
  pay off when the ask is narrower than the topic: "which machines for legs", "is soreness normal".

Conventions: no double-quote characters in replies (write 5 ft 7, not 5'7"): a reply with inch
marks won only in one judging position and the gate rejected it as steering. Lead with the move, machine or name that was asked for, then sets, reps or minutes.
Keep answers to 300 to 420 characters. Broad entries (`home.full_body`, `gym.beginner`,
`equip.home_gym`) carry `not` lists that hand body-part, equipment and comparison asks to the
narrower entries, because the context sentence ("I'm new to the gym") is often not the ask.

Near misses worth keeping in tests: clothes that fit, a flexible schedule, gym class at school,
train the dog, washing machines, a sore throat, core values, stretching a budget, push-up bras,
wooden planks, aerobic respiration, Pontius Pilate, brain exercises, tying knots, gym bags.

What val said (task #40, ablations one file or entry at a time, 2026-11-16): `recovery.py` +0.13 val
(Health: exercising with a cold, hydration), `weight.py` and `muscle.py` about +0.08 each, the running
entries +0.09, injuries and teams neutral. Three entries lost and were dropped: a restart plan for
"getting back into working out" (the motivation tip's goals, streak and buddy beat it), "running every
day" and "first race" (both fired on context sentences like "I run every day and..." or "I signed up
for a..."). Entries whose trigger is a common context phrase need the ask in `any`, not the situation.

