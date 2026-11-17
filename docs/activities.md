# Activities

Exercise, dance, water and winter activities are rows in the sports tables, answered by
`pybot/modules/sports.py` (see `docs/sports.md`): one dict per activity, one cell per aspect.

| file | rows |
|---|---|
| `pybot/knowledge/sports/exercise.py` | running, hiking, tai chi, Pilates, powerlifting, Zumba |
| `pybot/knowledge/sports/dance.py` | dancing in general, ballet, salsa, hip-hop, ballroom, tap |

## Adding a row

1. Pick the file by group, or start a new one in `pybot/knowledge/sports/` with `SPORTS = [...]`.
2. `names`: unambiguous names and phrases ("trail running", "go for a run"). Ordinary words
   ("running", "jog") go in `weak` with `cues`, words that must also be in the message ("miles",
   "pace", "treadmill"). `not` phrases veto the row anywhere in the message ("running a business",
   "price hike", "to the ballet"), so keep them specific.
3. Cells: `beginner`, `first_time`, `equipment`, `wear`, `muscles`, `benefits`, `safety`, `age`,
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
- `learn_time` also takes "Is it hard?", "How hard is X?" and "How long until I can...".
- `format` no longer takes "how long does it take to get a black belt" (a skill or learn time).
- `age` takes "too late", "too old?" and "at my age"; `safety` takes "stay safe"; `benefits`
  takes "would it be good for her".
