# Activities

Exercise, dance, water and winter activities are rows in the sports tables, answered by
`pybot/modules/sports.py` (see `docs/sports.md`): one dict per activity, one cell per aspect.

| file | rows |
|---|---|
| `pybot/knowledge/sports/exercise.py` | running, hiking, tai chi, Pilates, powerlifting, Zumba |
| `pybot/knowledge/sports/dance.py` | dancing in general, ballet, salsa, hip-hop, ballroom, tap |
| `pybot/knowledge/sports/water_winter.py` | kayaking, canoeing, paddleboarding, sailing, scuba, snorkeling, water skiing, curling, snowshoeing |
| `pybot/knowledge/sports/more_activities.py` | handball, netball, ultimate, dodgeball, kickball, polo, Gaelic football, hurling, Australian rules, horse riding, mountain biking, BMX, roller skating, parkour, trampolining, pool, disc golf |
| `pybot/knowledge/sports/cells_everyday.py` | extension entries (no `names`): wear and muscles cells for rows defined in other files (tennis, golf, soccer...) |
| `pybot/knowledge/sports/cells_profiles.py` | extension entries: popular, benefits, safety, age, injuries, learn-time and cost cells for popular sports that lacked them (skateboarding, surfing, hockey, skiing, softball...) |
| `pybot/compare/activities.py` | canoe vs kayak, kayak vs paddleboard, snorkel vs scuba, trail vs road and treadmill vs outdoor running, mat vs reformer, tai chi vs yoga |

## Adding a row

1. Pick the file by group, or start a new one in `pybot/knowledge/sports/` with `SPORTS = [...]`.
2. `names`: unambiguous names and phrases ("trail running", "go for a run"). Ordinary words
   ("running", "jog") go in `weak` with `cues`, words that must also be in the message ("miles",
   "pace", "treadmill"). `not` phrases veto the row anywhere in the message ("running a business",
   "price hike", "to the ballet"), so keep them specific.
3. Cells: `beginner`, `first_time`, `equipment`, `wear`, `muscles`, `late_start` (opens with a common
   word: the module adds "No, " or "Yes, "), `benefits`, `safety`, `age`,
   `learn_time`, `cost`, `origin`, `famous`, `rules`, `overview`... 150 to 400 characters, answer
   first, with real names and numbers. A missing cell stays silent unless `FALLBACK` maps it
   (`wear` <-> `equipment`, `first_time` -> `beginner`, `muscles` -> `benefits`).
4. `skills`: (regexes, answer) for asks one cell cannot hold (side stitches, breathing, shoes,
   what to pack). The first matching row wins, so list narrow ones first.
5. Leave out cells the fitness knowledge files or the examples lists already answer well
   ("what are the benefits of running" is `fitness.benefits_running`), or the 0.80 cell wins over them.
6. Add asks you have not seen to `tests/test_activities.py`, plus near misses that must stay out.

## Aspects added for activities (Nov 2026)

- `wear` ("what should I wear", "clothes"), `muscles` ("what muscles does it work") and
  `first_time` ("going kayaking for the first time", "my first hike").
- Late starters ("Am I too old to start tennis?") are the sports sweep's `late_start` aspect and
  `late_start.py`; rows here hold their own `late_start` cells, and a child in the message ("my son
  is 11") makes it the `age` ask, since most `age` cells are about kids.
- Mountain biking and BMX are rows of their own now (taken out of cycling's names), and polo and
  horse riding pass the pet veto (`_PET_OK`).
- `wear` comes before `equipment` in `ASPECTS`, so a row's wear cell answers first; a bare "What
  should I wear?" keeps `wear` even when the context says it's a first time.
- `beginner` also takes a plan in the context, so a bare "Any tips?" after "I want to start
  running", "I'm thinking of taking up tennis", "I just got into kayaking" or "I'm new to golf"
  gets the beginner cell instead of falling through (it used to need "start playing").
- `learn_time` also takes "Is it hard?", "How hard is X?" and "How long until I can...".
- `format` no longer takes "how long does it take to get a black belt" (a skill or learn time).
- `age` takes "how old do you have to be" and "how young can"; `safety` takes "stay safe"; `benefits` takes "would it
  be good for her"; `equipment` takes "do I need special boots" and "what does she need".

## What the evals showed (Nov 2026)

- Batch 1 (exercise, dance) and batch 2 (water, winter, wear and muscles cells) changed no
  val reply and one dev reply (running form, 0.30 -> 0.78): these asks are rare in dev and val,
  so the rows are for gold and for users. Keep them specific and veto near misses.
- Batch 3 (team and outdoor rows, plan-to-start context) and the precision fixes also changed no
  dev or val reply. Filling popular-sport gaps (popular, benefits, safety, age) was the first change
  to move a val reply (+0.010 val): the common asks about common sports carry over, rare activities don't. To find gaps, print which popular sports lack a cell (loop over
  `sports._BY_ID` after `sports._load()`) and fill them with extension entries.
- A generic "what's the first step / what should I do first" beginner pattern lost a val reply, so
  only the running row holds a first-step skill (checkup, fitted shoes, walk-run intervals).
