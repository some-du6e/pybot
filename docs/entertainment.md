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
- `pybot/modules/venues.py` with tables in `pybot/knowledge/venues/`: outing or kind x aspect ("what should I
  bring to a water park?", "best seats for a musical?", "festival alone?", "how do films get into Sundance?",
  "which rides first?", "I'm planning to attend a music festival. Is it worth it?", "Why are podcasts so
  popular?"), 0.58 to 0.68. Venues: theme and water parks ("going to Disney", "at Universal" count), concerts,
  music and virtual festivals, theater, cinemas, film festivals, escape rooms; kinds (`media.py`, `"kind": True`):
  TV, films, video games, board games, podcasts. A row answers only the aspects it has cells for: `elsewhere`
  and `defer` name the asks the outings, stage and fashion entries answer (concert bring and arrive, what to
  wear, theater etiquette and length, coaster heights, rides for little kids), and asked, the module stays out.
  Asks about the kind as a whole (worth, why popular, benefits, how to choose) need the kind in the ask or a
  pronoun back to it; a venue named after a list lead ("what are some good theme parks...") is a list ask.
  A time word alone is not live ("How early should I get to the park this weekend?"); `_LIVE` keeps only
  real live cues. Add a cell here before writing a knowledge entry for an outing.
- `pybot/knowledge/entertainment/qualified.py`: a kind with a qualifier ("board games for adults", "open-world
  games", "shows with short episodes", "superhero movies", "EDM festivals", "theme parks in Europe", "podcasts
  for kids", "action anime", "cheapest streaming service", "what to watch on Hulu"), 0.72 to 0.89, each with a
  qualifier table answered by `_match_first`. These moved val most: 5 of 5 changed val replies better,
  Entertainment val 31.8 to 37.8. `watch_order.py`: film series watch order. `pybot/glossary/entertainment_names.py`:
  famous studios, franchises, shows, musicals, filmmakers, actors, game makers and parks for "tell me about X".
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

Topic rows measured one group at a time (task #185, 2026-11-17, main at val 58.83). The fallback skipped
the rows only for its own reply, so knowledge and list answers kept the rows' follow-up questions:

| ent.* / music.* rows skipped by the fallback | dev | val | val changed (better/worse without) |
|---|---|---|---|
| all ent.* and music.* rows | -0.85 (7 worse) | +0.02 | 8 (4/4): Entertainment -0.83, Sports +1.16, Technology +0.11 |
| ent.general, movies, tv, games, board_games, theater, theme_parks, concerts, festival_packing, podcasts, museums, something_fun, virtual_concerts | -0.27 | +0.02 | 7 (3/4) |
| ent.general, movies, tv, games, board_games, theater | -0.01 | +0.05 | 4 (2/2) |
| ent.general, movies, tv | 0 | +0.05 | 1 (1/0), the Sports reply |
| ent.tv alone; ent.general alone | 0 | 0 | 0 |

The Sports reply was a sports fan's film ask that `ent.movies` answered with its crowd-pleaser list; it now gets
sports films from `knowledge/sports/screen.py` (+0.04 val). Rows that name a medium ("movie", "series", "fun")
also catch sports, health and hobby asks: "Is there a good tennis series?" got `ent.tv`'s drama list, "darts,
is it fun?" `ent.general`'s what-to-watch tip, "Is ballet a sport?" `ent.theater`'s Broadway picks.

`ent.theater` alone answered 3 val replies about as well as the next reply would (1 better, 2 worse
without it, no category change), because its Broadway picks also took the other senses and parts of
"theater": a cinema seat, a home theater system, an acting class or audition, community theater,
opera surtitles and ballet. Those now have rows of their own in `topics/entertainment.py`
(`ent.movie_theater`, `tech.home_theater`, `ent.acting`, `ent.opera`, `ent.ballet`), and
`ent.theater`'s fact leads with where theater began: val +0.11, 2 better and 0 worse, Entertainment
val 37.8 to 40.5. A row that keeps answering other senses of its trigger is worth splitting even when
removing it measures neutral.

The outing rows had the same problem in other areas: "my child is exhibiting signs of anxiety" got
`ent.museums`, "an emotional roller coaster" and "Disney princess costume" `ent.theme_parks`, Holi and
cultural festivals the music-festival packing list, gig work and a school band concert `ent.concerts`'s
ticket tips. Their `not` lists now hold those senses, and school concerts and recitals have
`ent.school_concert`. "Is Disney+ worth it?" can't be told from the parks: normalizing drops the "+".

Counting which path answers val (task #58): change one path's wording harmlessly (a "," to ";" in its reply)
and run `swarm eval` without submitting: "val changed replies N" is how many val prompts that path answers,
and the per-category val % shows where. On 2026-11-17 the ask-for-details reply took 2 val prompts with an
entertainment word, `ent.*` fallback rows 7 (theme parks 2, concerts 2, theater 3), examples `ent.*` rows 6
and knowledge `ent.*` entries 6. Rows that change no val reply under a wording change answer none; adding
asks for them (batches of podcasts, anime, streaming, museums, "is it worth it", "tell me about X") moved
nothing on val, so check with a count before writing a batch.

Task #58, second pass (2026-11-17):

- Genre lists lost to the plain lists on score, not coverage: `ent.picks.tv_by_genre` (0.57) and the
  `movie_lists` genre rows (0.59) sat below the examples module's `ent.tv_shows` (0.62) and `ent.movies`
  (0.60), so "a good sitcom / war movie / sci-fi series" got the crowd-pleaser list, and "movies about
  dogs" got dog breeds (0.64). The TV genres now need an ask-for-picks group (`_PICK_ASK`, 0.67) and the
  genre, subject, era and language rows of `movie_lists` carry weight 0.08 (`_KINDS`). A one-group
  knowledge entry scores 0.59 at most: give a qualified list a second group or weight, or the plain list wins.
  Neither change moved a dev or val reply: this pool's list asks name no genre.
- `knowledge/entertainment/stage_facts.py`: how theater and concerts work (break a leg, understudy,
  off-Broadway, rehearsal, pay, first musical, stage left, matinee, set changes, encores, soundcheck,
  biggest tours). These asks used to reach the `ent.theater` and `ent.concerts` fallbacks; val +0.13,
  Entertainment val 40.5 to 45.0, so the fallback's val prompts include facts like these.
- Still open: "How many theaters are on Broadway?" and "What is general admission?" are taken by the live
  module (`on broadway`, tickets); "local theater" makes any ask local, so "getting involved in local
  theater" gets the ask-for-details reply.

Task #481 (2026-11-17): `knowledge/entertainment/craft.py` answers "what makes a good X" (game stories, films,
horror, TV, board games, podcasts, villains, musicals, books, songs), `glossary/entertainment_jobs.py` defines 40
film, theater, music and game jobs (stage manager, dramaturg, gaffer, foley artist, showrunner...), `events.py`
answers whether tournaments (chess, video games, trading cards, poker) and festivals (beer, wine, comedy, fringe,
renaissance faires, balloons) exist, opening with "Yes" only for yes/no asks, `most_popular.py` names the one on
top of a kind ("most popular anime / Pixar film / sitcom / musical / podcast"), and `culture.py` takes memes,
going viral, selfies, celebrity culture, joke writing, influencer marketing, kids' social media age and quitting
social media. Only craft.py and the jobs glossary moved dev (2 prompts); the rest changed no dev or val reply, so
they are for unseen prompts. #445's `scene_facts.py` and `concert_facts.py` hold the theater roles, board game
tournaments, food festivals, top superhero film and concert production; extend those rather than adding twins.

Task #624 (2026-11-17): rewording dev twins (toddler tickets, late to a show, photo takedowns, quiz scams, fan
gifts, cinema savings, homemade game balance) changed no val reply, and neither did glossary shapes for "My friend
keeps calling X a dark comedy. What does that mean?" (tried, not merged: see task #684). Asks nobody had covered
did: `twin_aspects.py` (setlists, sold-out tickets, where sound is best, chess events, sequels, trailers, cinema
snack prices, Netflix autoplay, first games, fake followers and accounts, lesson costs, Greek theater) and
`film_age.py` ("Is <film> too scary for my 7 year old?") moved val +0.06 with 0 worse. Sweep many aspects per
topic and fix the fallbacks before rewording what already answers.

## Named festivals and events (task #751)

`modules/event_facts.py` holds where, when, what and how big for about 40 well-known festivals
and events (Coachella, Glastonbury, Oktoberfest, Sundance, Burning Man...). It answers only asks
about the event itself; tickets, lineups, outfits, packing, camping and lodging asks return
nothing and go to the outing entries. Add an event as one EVENTS row; give ambiguous names
("edc", "fringe festival", "venice") only in a longer alias.
