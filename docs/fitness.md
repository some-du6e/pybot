# Fitness

Knowledge files in `pybot/knowledge/fitness/`, one per sub-topic:

| file | covers |
|---|---|
| `home.py` | full-body circuit without equipment, home cardio, family workouts with kids, how much activity kids need, workout videos (YouTube channels), quick workouts for busy days, staying fit while traveling |
| `gym.py` | beginner routine, leg and upper-body work (machine answer when the message mentions machines or the gym), which machines first, sets and reps, how often to train, first visit and etiquette, gym nerves, choosing a gym, personal trainers, whether to do cardio or weights first |
| `moves.py` | squat, push-up, plank and lunge form; core, glutes, back and posture; gentle exercise for back pain |
| `yoga.py` | first poses (Child's Pose), yoga for stress, getting started and which style, yoga at home, benefits, yoga before bed, choosing a mat |
| `stretching.py` | flexibility, stretches before and after a workout, desk stretches |
| `equipment.py` | starting a home gym, which dumbbells and what weight, dumbbell, kettlebell and band workouts, jump rope, cardio machines, foam rollers and massage guns for soreness |
| `cardio.py` | good cardio in general, low-impact options (bad knees, seniors), HIIT sessions, benefits of swimming, cycling, walking and strength training, class types |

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
- Running, motivation, weight loss, muscle gain and team sports are a separate fitness task.

Conventions: lead with the move, machine or name that was asked for, then sets, reps or minutes.
Keep answers to 300 to 420 characters. Broad entries (`home.full_body`, `gym.beginner`,
`equip.home_gym`) carry `not` lists that hand body-part, equipment and comparison asks to the
narrower entries, because the context sentence ("I'm new to the gym") is often not the ask.

Near misses worth keeping in tests: clothes that fit, a flexible schedule, gym class at school,
train the dog, washing machines, a sore throat, core values, stretching a budget, push-up bras,
wooden planks, aerobic respiration, Pontius Pilate, brain exercises, tying knots, gym bags.
