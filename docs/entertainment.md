# Entertainment

Where the answers live:

- `pybot/knowledge/lists/entertainment.py`: lists of popular titles (examples module, 0.52 to 0.64).
- `pybot/knowledge/entertainment/`: one facet of one subject per entry (task #142): what to expect at
  outings and shows (`outings.py`, `stage.py`), ratings, awards, streaming and what to watch for a
  mood or a person (`screen.py`), books and podcasts (`reading.py`), games (`games.py`), how things
  work from the inside (`insider.py`), picks by genre or platform (`picks.py`) and record holders,
  award shows, festivals and game titles by name (`facts.py`), films by qualifier (set in a city, a
  decade, a country, quotes, directors, soundtracks...) and "something like X" (`movie_lists.py`).
- `pybot/trends/media.py`, `pybot/trends/entertainment.py`: "popular right now" (0.72 to 0.76); the
  genre rows (horror films, sitcoms, crime shows, kids' games...) are rank 3, so they beat the general
  film, TV and games rows.
- `pybot/modules/venues.py` with tables in `pybot/knowledge/venues/`: outing x aspect ("what should I
  bring to a water park?", "best seats for a musical?", "festival alone?", "how do films get into
  Sundance?"), 0.58 to 0.68. A venue answers only the aspects it has cells for; `elsewhere` lists the
  aspects outings/stage/fashion entries already answer (concert bring, arrive and cost, theater length
  and etiquette, what to wear), so asked, the module stays out. Few val asks are shaped like this (2 of
  599 changed when it landed), so it is for unseen prompts; add a cell before adding a knowledge entry.
- `pybot/topics/leisure.py`: fallback topic rows (0.05), the last resort.

What #142 found (160 invented probes in `tests/probes_entertainment.py`, 60 dev-shaped siblings):

- Before: on the invented probes, 32 got the ask-for-details reply and 26 a wrong-topic one
  ("Who directed Jurassic Park?" got the geologic time scale, "Netflix or Disney+?" theme-park tips).
  After: most land on their facet; the rest are film and show facts (who directed, when, who
  starred, sequels, how many films, watch order, "shows like X"), which need a title table.
- The new rows change almost nothing on dev or val (1 val reply of 599): this pool's Entertainment
  asks are mostly lists and "popular right now", already served by examples and trends. Rows that
  replaced an existing list with a near-duplicate (classic films, family TV) made val worse; leave
  list asks to the lists, or give a gap-filling row a negative weight (`ent.picks.comedians`).
- "watch" is also the thing on your wrist: never put bare "watch" in an `also` group ("a good
  watch for my teenage son"). Use "to watch", "watch together", or name the medium.
- "thrill*" used to open the extreme-sports list for "a good thriller"; `senses.PREFIX_EXCEPTIONS`
  now blocks it. Check stems against longer words before adding a starred trigger.
- The live module (0.85) takes "this year", "these days", "touring", "tickets" and "on Netflix";
  those asks are #128's.

Where val Entertainment prompts go (ablations against a fresh main, 2026-11-17; read the
Entertainment row of `report --by-category`, val 30.46 on main):

| path off | Entertainment val |
|---|---|
| examples `ent.*` list rows | 20.12 (spread over all four quarters of the rows) |
| live events | 28.67 |
| glossary, compare, devices, verdicts | 29.29 |
| trends media rows | 29.33 |
| fallback `ent.*` topic rows | 30.33 |
| every knowledge entry | 30.42 |
| the 18 small modules | 30.46 |

So val's Entertainment asks reach the list rows, not knowledge entries: new knowledge rows can only
win them by matching what the lists match. The fallback `ent.*` rows fire on 20 val replies in other
areas; with all of them off val gains 0.06 and dev loses 0.5. `ent.movies` alone lost one val list ask
(+0.05 with it off; a `list` slot recovers a little), and `ent.tv` one (+0.01). Bisect further under
task #185.
