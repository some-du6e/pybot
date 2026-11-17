# Sports

`pybot/modules/sports.py` answers sport asks from tables in `pybot/knowledge/sports/`:

- `SPORTS` (team_sports, racket_sports, individual_sports, combat_action, events): one dict per
  sport or event with a cell per aspect (`popular`, `goat`, `records`, `scoring`, `format`,
  `players`, `origin`, `equipment`, `made_of`, `size`, `dimensions`, `beginner`, `improve`,
  `injuries`, `safety`, `controversy`, `olympic`, `draft`, `places`...) plus `skills`, a list of
  (regexes, answer) for technique asks (serve, free throws, putting). Narrow skills go first.
- `ATHLETES` (athletes_team, athletes_solo) and `TEAMS` (teams): one `bio` each. Full names, or
  surnames nobody else has; nicknames that are ordinary words go in `weak` (need "fan", "team"...).
- `GENERIC` in the module: sport-independent advice (nerves, tryouts, coaching, team building,
  spectators, scholarships, officiating, playing time, quitting, burnout, comeback, late starters,
  return-to-play times, fear, can't swim well, height, fitness level, joining a league).
- Extension files: an entry with no `names` adds cells to the sport with the same id (it fills
  gaps only; its `aka`, `weak`, `not` and `skills` lists are appended). They hold one aspect for
  many sports, so a new aspect needs no edit to the big tables:
  - `more_sports`: fencing, archery, darts, rowing, karting (full entries), triathlon extras.
  - `late_start` (`late_start`: "Is 30 too old to start soccer?"; the module adds "No, " or "Yes, ",
    so cells open with a common word), `spectating` (`spectator`, `etiquette`), `speeds` (`speed`),
    `gear_sizes` (`size`), `types_positions` (`types`, `positions` for sports the examples lists
    lack), `concerns` (`fear`, `swim_skill`, `height`, `position_choice`, `cost`, `join_league`).
- `choosing.py` holds knowledge ENTRIES, not sport tables: "which sport for <criterion>" when no
  sport is named (bad knees, calories, confidence, ADHD, shy, cheap, with friends, seniors, teens,
  hardest, oldest, most watched). Plain lists stay in `pybot/knowledge/lists/sports.py`.
- `pybot/modules/sports_news.py`: news shared without a question (won, lost, first race, signed
  up, made or cut from the team, scored) gets a reaction, one point and a follow-up, at 0.87.
- Fan statements ("I'm a big fan of rugby.", "I love watching golf on TV.") get the overview with
  a warm lead and "Do you have a favorite team/player/driver?" (`_FAN_OF` in the module).
- Probes: `tests/probes_sports.py` holds ~190 invented asks (never dev prompts) in the brief's
  facets and in the sets' own "I'm <context>. <ask>?" shape; `tests/test_sports_sweep.py` pins 80+.

How a reply is chosen: the aspect must be in the ask clause (`turn.focus`); a bare ask ("Any
tips?", "How does it work?") takes the earliest aspect in the whole message, and a skill named in
the context sentence answers an ask with no aspect. A named athlete or team in the ask gets its
bio; he/she (they/their for teams) after one also does. Comparisons go to `compare`, "what is X"
terms to `pybot/glossary/sports_terms.py`, "what are some X" lists to the examples module.

Scores: skill 0.82, cell 0.80, bio 0.84, generic 0.76 (0.70 with no sport named), overview 0.60.

What the evals showed (Nov 2026):
- Specific cells beat the old crammed topic blurbs: Sports dev 63.8 -> 84.5, val 25.2 -> 39.8.
- "What's popular in X?" and "What are some popular types?" are list asks: `popular` cells
  ("Yes, X is popular...") lose badly there, so they are vetoed on wh-list phrasing.
- Teams, drafts, officiating, Olympic status and similar asks changed no dev or val reply; they are
  for gold. Live asks (next game, tonight's channel, standings) belong to the live module.
- Keep facts stable: phrase records as "a men's record 24" and avoid "current champion" claims.
- The #145 sweep (new sports, late starters, spectators, sizes, speeds, types, positions, worries)
  changed no dev reply and no val reply: those asks are not in dev or val. Only statements ("I'm
  looking for information about X.", "I'm a big fan of X.") moved val. Context-first worries ("I
  want to start surfing, but I'm not a strong swimmer. Is that okay?") need the follow-up to count
  as bare so the worry in the context is the aspect; a stated worry beats "I want to start".
- "Which sport for <criterion>" entries moved a val "sports and exercise" prompt (+0.70). Keep their
  `any` to "sport"/"sports": with "activity" or "workout" they took a self-care ask and two home
  workout asks from better entries.
- Short "what is a/an X?" asks and "what does a X do?" role asks go to the glossary, not a skill
  row. Keep that skip narrow: "What's the best grip?" is a skill ask, and blocking it lost a val reply.

Races: `5k` (with parkrun, fun runs, couch to 5k), `10k`, `half_marathon` and `marathon` are separate rows in
`individual_sports.py`, so a first-5K plan is not a 16-week marathon plan; their `format` cells also say how long
getting ready takes, since "how long will it take" can mean either. Motivation and bounce-back asks from a coach or
captain ("motivate my teammates", "team morale") get `motivation_team` and `bounce_back_team`.
