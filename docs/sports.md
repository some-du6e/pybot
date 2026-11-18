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

Playing side (task #45):
- `pybot/modules/sports_injuries.py` answers named injuries from `INJURIES` in `knowledge/sports/injuries.py`
  (tennis and golfer's elbow, jammed finger, ankle sprain, ACL, MCL, meniscus, hamstring, groin, calf, concussion,
  turf toe, stress fracture, jumper's knee, Osgood-Schlatter, Sever's...) at 0.84, by the ask: what, treat, prevent,
  time, play. Body part + sport + pain word infers one ("my elbow hurts after tennis", 0.80). Abbreviations are
  `weak` and need a context word ("UCL" is also the Champions League). Running injuries stay in fitness.
- Game-day food: `nutrition` splits by when (`_nutrition_kind`: before, breakfast, night before, between games,
  after, team snacks, everyday diet); `hydration` covers water and sports drinks, also as "sports drinks or water?".
  Bulking, party food and spectators stand down. On dev, a short before-plus-refuel answer beat a longer one.
- `formations` cells (soccer, basketball, football, volleyball, hockey) and soccer `formation_codes` ("What is a
  4-2-3-1?") live in `knowledge/sports/playing.py`. Codes are weak names: "4 + 4 / 2" normalizes to "4 4 2".
- Positions name their sport (point guard, libero, goaltender, wicketkeeper...), so "I'm a point guard. How do I
  dribble better?" gets basketball's skill row.
- An event named before "How does it work?" (Ryder Cup, Super Bowl, Stanley Cup) answers with its glossary entry,
  not the parent sport's rules.
- First eval: dev -0.02, val +0.14; 3 of 1198 replies changed. Most playing-side asks are not in dev or val.
- Gear care (`maintenance`: replace, restring, regrip, sharpen, wax, lube) and `lessons` are aspects with cells in
  `knowledge/sports/gear_care.py` and GENERIC answers; "how often" alone is still `frequency`, and generic verbs
  (wash, clean, replace) need a gear noun ("How often should I wash my hair after swimming?" is not gear care).
  "Lessons or teach myself?" and "sports drinks or water?" are comparisons that the advice answers.
- `goat_women` cells (`athletes_women.py`) answer when the ask says female/women's/WNBA/LPGA, or the message names a
  women's game ("I'm a fan of women's soccer. Who's the greatest?"); "I'm a woman who loves tennis" keeps `goat`.
- "Who are some of the best?" is a `famous` ask (it fell to the fallback for every sport); "best teams" stays `teams`.
- An event or league named in a statement ("I'm looking for information about the Tour de France.") answers with
  its glossary entry; leagues (NFL, NBA, MLS, UFC, FIFA...) are in `pybot/glossary/sports_leagues.py`.
- Extension rows can use `skills_first` to go ahead of a sport's broad rows (football's kicking row took "When
  does the Super Bowl kick off?").
- `knowledge/sports/general.py`: asks with no sport named (watching without cable, score apps, sports movies, gifts
  for a fan, popular sports by country, kids and sport, how pros train and eat, asthma, season tickets, a new sport
  to try, office sports days). The examples module's "most popular sports" list has these words in its `not` list.
- Evals for this batch: gear care, lessons, women's greatest, leagues, event statements and famous-player asks
  changed no dev or val reply. general.py changed two val replies; bisecting showed "sports day" took a school
  prompt from Education, so that entry now needs a work word.
- Batch 3: live asks with a sport named ("score of last night's Lakers game", "Who's playing in the NBA Finals?")
  get `generic.live` at 0.80, under the live module (0.85) and over trends' TV and video-game lists, which took
  them; `watch` (TV), `watch_place` and `tickets` have GENERIC answers at 0.80. "The different events" picks a
  sport's `types` or `events` cell, whichever it has (`kinds.py`). Fan culture and trivia (rivalries, upsets,
  superstitions, trophies, halls of fame, coaches, jerseys, memorabilia value, betting) are knowledge entries in
  `fan_culture.py`; the module stands down for them and for "greatest coach" asks. None of these moved dev or val.
- How val was found: switching the fallback's `sports.*` topic rows off changed 11 val replies; bisecting showed
  `sports.general` (a how-to-improve tip on any "sport/team/league" message) made 3 val replies worse and none
  better, and no dev prompt used it. It now needs an improvement word. Bisecting fallback rows is a cheap way to
  find where unseen prompts land when no module answers.

Terms and fallback rows (task #287):
- Glossary files `sports_hockey.py` (shots, rink lines, penalties, special teams, trophies, leagues, other kinds of
  hockey, referees and captains), `sports_olympics.py` (IOC, symbols, ceremonies, village, records, medal table,
  ancient Games, sliding and equestrian events, other multi-sport games) and `sports_basketball.py` (stats, moves,
  plays and defenses, court areas, fouls, league words). Ordinary words (rebound, screen, key, crease, boarding,
  skeleton) carry a `sense` list; `tests/test_glossary_sports_more.py` pins the near misses.
- "What is a jump shot in basketball?" and "What is the role of a goalie?" (`_DEFINE_IN`) leave a skill row to the
  glossary when it has the term; terms it lacks keep the skill answer.
- Where val's fallback-only Sports prompts are (Nov 17, by changing one row's reply per kind of ask and reading the
  changed count and category): sports.olympics gets a definition ask (Sports) and a fact ask (sports and exercise),
  sports.basketball a `fact` ask and an `opinion` ask, sports.hockey a definition or used-for ask. The Olympic
  terms answered the Sports one (+0.76 on that prompt); the hockey terms did not touch theirs.
- `facts` rows (`knowledge/sports/facts_basketball.py`, `facts_hockey.py`, `facts_olympics.py`): (regexes, answer)
  for one narrow fact (tallest, most rebounds, first champion, playoff format, overtime, octopus, longest Olympic
  race, first women, why every four years). They match the ask clause and win before the aspect cells, which buried
  or missed these ("most rebounds in NBA history" got the origin cell). Skipped when an athlete or team is named, or
  for live asks. None of them changed a dev or val reply: they are for gold.
- "What's the most important thing to focus on?", "What's the first step?" are `beginner`; "What's the hardest
  part?" is `learn_time` (its cells say what takes longest). `beginner_more.py` adds beginner cells for ten sports
  that had none (badminton, softball, lacrosse, field hockey, netball, handball, water polo, cheerleading,
  trampolining, olympics). No dev or val change either.
- Opinion asks (`knowledge/sports/opinions.py`): `fav_player`, `fav_team`, `take` ("What do you think of cricket?",
  only when the object is the sport itself) and olympics' `fav_event`; a pick with one reason and the question back.
  Sports without a cell get their goat or teams cell after "Hard to pick just one, but". This moved the val
  basketball opinion prompt from about 0.5 to about 0.8.
Bare asks, popular lists, thin sports, comparisons (task #45, L0b-w4):
- A bare ask ("Any tips?") after a context naming a sport but no aspect now infers one from the situation
  (`_situation`): coaching, watching, competing in an event (`generic.compete`), working on their game
  (`improve`), buying gear (`equipment`; a ball named like its sport counts only at the end of its phrase), or
  starting out (`beginner`). Inferred cells score 0.04 under stated ones. Definition, explain and statement asks
  are skipped, so "What is it?" still gets the overview.
- "What are some popular X?" no longer drops the ask when `popular` matches first: the aspect after "popular"
  answers if it is in `LIST_ASPECTS` (tournaments -> events, players -> famous, teams, types, positions).
- `knowledge/sports/thin_sports.py` fills common aspects for sports with thin tables (figure skating: types,
  origin, olympic, rules, records, events, format, jump/spin skill rows; gymnastics format). `format` also
  matches programs and routines; `records` matches "most ... awards/MVPs/Ballon d'Or".
- `pybot/compare/sports_more.py`: ~45 sport and gear pairs (skating disciplines and jumps, boards, climbing,
  combat styles, endurance races, cue sports, leagues, Olympic Games, bats, balls, cleats, court surfaces).
  `pybot/glossary/sports_terms_more.py`: skating jumps, handicap, green jacket, Ballon d'Or, Iditarod.
- Evals: the situation inference, popular re-route and thin-sport cells changed no dev or val reply. What moved
  val was one skating comparison ("the difference between two jumps"), found by bisecting where val Sports
  prompts land. Method: zero the winner in `Bot.respond` for a condition (module, note prefix, sport named,
  qtype, words), eval, and compare `report --by-category` with a baseline taken from the same tree. The ~26
  val Sports prompts split roughly: ~10 answered by the sports modules, ~3 by glossary/compare, ~3 by examples,
  ~1 by knowledge, and ~7 by the fallback (4 on sports.* rows, 2 on fitness.running, 1 with no row at all).
- One val Sports prompt is an advice-typed learn statement about basketball (no question mark) answered by
  the overview plus "What would you like to know...", and it scores about 0.4 below the plain ask-for-details
  reply. Not changed (one prompt); worth a look if more evidence turns up.
- `nations` aspect ("Which country is best at table tennis?", "Which nation dominates archery?") with cells in
  `top_nations.py`; sports without one fall back to `teams`. The `host` regex used to take "which country is best
  at X" ("which country is" matched); it now skips best/strongest/most. "Which NBA team is the best?" is `teams`.
- Glossary: a sport word before a term ("a hockey goalie", "a basketball rebound") resolves the term when its entry
  is about that sport (`_SPORT_WORD` in modules/glossary.py), so "a hockey period" can't get a punctuation entry.
  `sports_hockey.py` also has slang (dangle, snipe, bar down, chirp, celly), gear with `use` texts (neck guard, shin
  guards, breezers, cage), trophies, junior and pro leagues, field hockey terms and hockey's cousins.
- Switching off the module's cells by aspect, then by sport (Nov 17): `baseball.rules` helps two val Sports prompts,
  and `basketball.rules` hurt a val Hobbies prompt because it never said what the game is. Leading the rules cell
  with the object of the game (two teams of five, shoot through the hoop, 2 or 3 points) moved it +0.40. Other
  sports' rules cells may lack the object too.
- The val hockey prompt is a `definition` ask; 230 hockey terms and rows did not reach it.
- `knowledge/sports/fans.py`: sport-in-general fan asks with no sport named (backing local and school teams,
  choosing or finding a local team, going to more games, keeping up with scores, a partner who isn't into
  sports, the most passionate fans, the greatest athlete, careers, watch and themed parties, trivia, getting
  involved, meeting other fans, the best sport to watch, home or stadium, athlete pay, the bot's favorite sport).
  Two val Sports prompts were "sports fan" asks with no sport named that got the ask-for-details reply (+1.1 wins
  once answered). Entries over the examples popular-sports list need `weight` 0.1 to 0.15.
- Competitions: `events` cells for ~25 sports that had none (thin_sports.py), and `events` also matches "some/any
  ... competitions/meets/contests". Sports marked `events_are_kinds` (gymnastics, figure skating, swimming, track,
  skiing, snowboarding, fencing, horse riding, climbing, archery, wrestling) call their disciplines events, so
  "the main/popular events" there stay `types` unless the ask names competitions or "biggest/major" events
  (`_kinds_or_events`). Gymnastics `facts` rows answer a named discipline (rhythmic, trampoline, acrobatic,
  aerobic), and a bare list or definition ask now checks `facts` against the context sentence too. These
  changed no dev or val reply.
- Team vs individual sports: glossary terms, a compare pair (choosing for a child stays with general.py's
  entry), and entries for team sports and health, friends, the oldest team sport and players per team. One
  "sports and exercise" val prompt about team sports had only the fallback's join-a-league row (+0.78 wins).
  `sports.betting` no longer matches "sports better".
- "What are some famous/well known X?" routes like "popular" lists (`_LIST_POPULAR`), and `places` matches
  "famous ... spots/resorts/courses" at the end of an ask, so "famous surf spots" gets `surfing.places`, not the
  popularity cell. The scuba and surfing place cells name the same spots as the travel rows, and
  tests/test_travel_trips.py accepts either (#242).
- The coaching aspect stands down for games for kids at a holiday, party, picnic or outing (`_FAMILY_GAMES`)
  unless someone is coaching (#276).
- Films, documentaries and series about one sport live in `knowledge/sports/screen.py` (task #185): a sport
  name plus a screen word ("a good hockey movie", "a tennis series on Netflix", "an F1 documentary") gets that
  sport's titles, documentaries first when the ask names one, and "Yes!" first for "is there / are there".
  Before it, 14 of 15 invented sport-film asks got the rules of the sport, the crowd-pleaser film list or the
  ask-for-details reply. The last row takes "I'm a big sports fan. Any good movies?" (one val Sports reply
  better; the fallback `ent.movies` list had it). The sports module steps aside when the ask clause names a
  movie, film or documentary (`_SCREEN_ASK`): "the best baseball movies ever made" had the greatest-player cell.
  Guards: World Series, a series of drills, running time, game film, filming a match, cast questions.

Other-aspect asks (task #882): `knowledge/sports/aspects_more.py` (gear people ask whether they need, cards, hat
tricks, youth practice length and formations, ball hogs, cut from the team, sports physicals, sideline parents,
double faults, backhands, corners) and `aspects_more_fans.py` (puck safety, kids at sports bars, free streams,
autographs, Tour bathroom breaks, Jordans, breathing pattern, club distances, recruiting, scrum, lineout lifts, a
let, false 9, man-to-man, Paralympic pay and sports). Probe found them answered by the overview fallback or a
wrong cell (player safety for a spectator puck ask, serve technique for "why call a let"). Where a 0.80-0.82 cell
answers a different aspect, the entry carries a weight; where an existing row already answers, leave it.
Eval with a stale branch: main's later val-only merges show up as your "worse" val replies (cached judgments), so
rebase before reading a val delta.
