# Live and local asks

`pybot/understanding/live.py` (`is_live`) decides whether a message asks for facts we can not
know: the weather today, the next bus, fares, traffic, events near me, showtimes, opening hours,
stock, a store's policies, ticket availability, prices that move daily, today's news.
`pybot/modules/live.py` then picks a need from the tables in `pybot/live/` (`NEEDS`, format in
`pybot/live/__init__.py`) and replies with where to check plus one concrete tip, at 0.85. A live
ask with no matching need keeps the fallback's ask-for-details reply.

## Detection

- Each sentence is tested on its own; the ask clause (`turn.focus`) is the scope unless the ask is
  bare ("Do you have any recommendations?", "Any details?"), which takes the whole message.
- Not live: climate asks ("weather in Paris in May"; weather needs a now-cue or a bare ask), trend
  asks ("a popular show right now", unless "tonight", "in theaters" or "near me"), concept asks
  ("how do forecasts work", "what is an exchange rate", "how do airlines decide ticket prices"),
  tips and advice asks with a date in them ("tips for my game tomorrow"), and a stated weather
  sentence next to another ask ("It's snowing today. Any ideas?").

## What the evals showed

- "I can't see X, but Y shows it, plus one tip" took live asks from 0.6-0.8 (the bare
  ask-for-details reply) to 0.85-0.97 on dev, against references that invent facts.
- Lead with the honest line. The route reply ("It depends on where you're starting...") won a val
  item in only one judge order; the same content opening with "I can't see where you're
  starting from" passed. The school-event reply needed the same fix.
- Leave list asks to the list modules: "popular movies in theaters" (trends) and "what shipping
  options do you have" (examples) scored better as named examples than as a pointer.
- An airport-route need cost about 0.07 on val and was dropped; airport asks fall through.
- Tightening detection alone helped: tips asks and the "what i read do you have" cross-sentence
  match had been getting the ask-for-details reply (0.05 to 0.15 on dev).
- "who won" and "what is the score" are live only for games and recent dates: "Who won the
  Battle of Hastings?" and "the score of a perfect game in bowling" are knowledge questions.
- A guard that treated "usually", months and seasons as not live cost 0.14 on val: people ask
  "what time does the store usually close?". Only the bare "Will the weather be nice?" form is
  live; "...nice in Lisbon in October?" is a climate ask and stays out.
- A catch-all pointer for live asks no table covers ("check the official website or Google Maps")
  lost on val (-0.02, 2 better and 2 worse) against the fallback's ask-for-details reply: only a
  specific pointer and tip wins, so add a need instead.

## General asks (task #217)

- `general(s)` in understanding/live.py: usually, typically, in general, most stores, ever, of all
  time, longest-running, in the winter, in December, on Sundays, on weekends, on holidays make a
  clause general unless a here-and-now cue is there (today, this weekend, right now, near me,
  local, still, yet, next Monday). `live_shape(turn)` still reports them, and modules/live.py
  answers them at `GENERAL_SCORE` 0.28: any topical answer wins, but the pointer still beats the
  ask-for-details reply. The earlier `_TYPICAL` guard had no backstop and cost 0.14 on val.
- Answer-first modules for the stable shapes, tables in `pybot/usual/`: `usual_hours` (opening
  days and hours by kind of place, country and holiday, and named museums and chains, 0.88, also
  for non-general asks like "What time does the post office close?", since the pattern plus where
  to check beats the bare pointer), `daylight` (0.86), `broadcasters` (named events, 0.88) and
  `meal_times` (0.79, under travel's own meals cells). Each leaves here-and-now asks to live.
- Eval: dev unchanged (no dev prompt has these shapes), val +0.04 (1 better, 0 worse) from the
  hours module; daylight, broadcasters and meal times changed no val reply, so their value is
  for unseen prompts.
- Built after that merge and dropped, because not one of the 1198 dev and val prompts reached
  them (eval: 0 changed replies, gate +0.000): busy and quiet times by place (DMV, gym, post
  office, airport, Disney, Costco), rush hour, usual event times (concerts, July 4th and New
  Year fireworks, trick-or-treating, movie previews, Broadway curtain), West End and
  longest-play records, and pointer needs for jobs, used cars, salons, libraries, museums,
  civic lookups, comedy shows, mortgage rates, gold prices, outages ("Is Gmail down?"), school
  closings, childcare, school ratings, alterations, printing, car services, phone repair,
  worship, hospitals, post offices, salaries, bike rental, travel advisories and what's going
  around. The pool's live asks are the ones the needs already cover, so a new need is worth
  building only for a shape seen in dev; the bigger val gaps are elsewhere (Entertainment 31%
  and Music 32% on val against 87% on dev).
- Two traps from that work: a pattern like `r"car washes?"` misses "car wash" (write
  `wash(?:es)?`), and a new need with a longer match steals an old one's asks ("How busy is the
  post office right now?" left places.busy until the post-office need excluded busy words), so
  rerun tests/test_live.py after every new need.

## Adding needs

Put a need in the table for its area, with regexes for the dozens of ways people ask, a `not`
list for near misses, and an unseen case in `tests/test_live.py` (the routing test there checks
that `KEYWORDS` in the module covers it). Never put a time, price, date or local name in an answer.

- Matching tries the ask clause first, then the whole message. Ids ending in `.general` (weather,
  events, places) are area defaults and lose to any specific need, so a broad pattern like "where
  can I get" belongs there, not in a specific need where its length would win ties.
- A pattern must not end in a space: `_rx` adds a word-end lookahead, so it would never match.

Order tracking needs a parcel word: "track my order / package / parcel" and "tracking number" are live
(`shop.order`), but "track my steps / runs / progress / calories" is a fitness or apps ask and stays with
those modules (understanding/live.py and live/shopping.py, task #40: one val reply better).

Store-policy asks put to us as the store ("Do you offer gift wrapping / price matching / student discounts /
financing / installation / alterations / a loyalty program / free returns / a warranty?", "What payment
methods do you accept?") get what big stores typically do from `live/store_policy.py` (task #274). The
policy is the entry's `any`, matched on the ask clause first, and the store-directed ask is an `also`
group, so these outrank `shop.offer`, whose pointer now answers only asks naming no policy. No dev or val
prompt asks one (0 of 1198 replies changed, 2026-11-17), so they are for unseen prompts.

Transport (task #57): traffic asks without a now word ("Is there traffic on the highway?", "How is the
traffic?", "Will there be a lot of traffic in the morning?"), "Is there a bus that goes there?", "Is it still
running?", "Are the roads going to be icy?" and highway construction are live cues. `live/transit_local.py`
answers the transit asks that had no need (which line, nearest stop, departure time, weekend service,
trip time from here, bike rental, driving school). "How can I avoid traffic on my commute?" stays tips:
"traffic on my X" alone is not a cue.

## Leaks and local coverage (task #128)

- Find leaks first: generate many phrasings of one ask and flag those where `is_live` is true but
  no need matches, since they get the bare ask-for-details reply. Weather adjective asks ("Is it
  going to be foggy tomorrow?", "Will it be sunny on Saturday?") were live through "will it be /
  is it going to be" with no need; giving each adjective its need won 2 val replies (Weather val
  62% to 67%). The fixes for #374 and #379 won 1 more.
- Generic ask clauses after a context sentence ("Are there any available?") are matched on their
  own first, so a need that matches one steals every context. Of about 40 generic clauses, only
  "Where can I find one?", "What's going on?", "Is it open?" and "Where can I sign up?" match a
  need on their own.
- `places.nearby.general` (0.8, in modules/live.py) answers a live place search that no table
  names, but only with a place cue and a search shape in the ask clause ("Is there a Costco near
  me?"), unlike the broad catch-all above that lost. It changed no val reply when it merged.
- An ask that points back ("Where can I get it fixed today?") takes a specific need from the
  context when the ask alone only matches a `.general` need.
- Alternatives in an `any` list match first come, first served at one position, so put the
  longer one first when two start at the same word (places.busy).
- New needs for local places guard advice asks (`_ADVICE`: "what should I bring", "should I X or
  Y", "how do I choose"), which a bare "local" makes live but which want advice from other modules.
- Tried and reverted: making a bare "local" live only for search-shaped asks cost 1 val reply.
- Tables added: leisure.py, services.py, happenings.py, disruptions.py, prices.py, errands.py,
  outdoors.py. Almost none of their needs reach a dev or val prompt; they are for unseen ones.

## Teams, awards, TV contests and finals (task #393)

- `understanding/live_sports.py` holds the sports cues the gate must tell apart from everyday asks.
  "play next" is live only with a team, they or we as the subject of a who/when ask ("Who do the
  Lakers play next?"), never "What should I / would you play next?". "How did/are the X do(ing)" is
  live only when X looks like a team: a nickname only teams use (Lakers, Packers), a name as typed
  ("the Wildcats", "the Twins"), or a sports word in the message. Family, pet and plant words
  ("the kids", "the twins", "the tomatoes") never count. Its `KEYWORDS` route these to modules/live.py.
- Who won an award (`events.awards`) or a TV contest (`events.tv_contest`), and who is in a final
  (`events.matchup`, via `live_sports.MATCHUP`, present tense and no year), had been getting the
  sports-scores or concert tour-dates reply. `events.scores` now skips award and contest words, and
  `events.concerts` skips league and final words.
- "How are the kids doing these days?" is a wellbeing ask, not a trend ask (`_HOW_DOING` in
  modules/trends.py). It and the gaming picks now get the ask-for-details fallback.
- Eval: 0 of 1198 dev and val replies changed. No prompt in either set has these shapes, so this
  work is for unseen prompts.
- The pool's sports asks with one more word in the middle had been missing their need or taking the
  wrong one. Fixed: "their next home / away / big game" and "the next big fight" (`events.sports`,
  `events.fight_schedule`), "Who's leading the league / in first place / top of the table"
  (`events.scores`), "the score of the match today" (scores, not the schedule), "a sports bar to watch
  the game tonight" (`places.bar`, not the TV-channel reply) and "how much snow is on the slopes"
  (`weather.ski`, which had been getting a maths answer about slope). Also 0 of 1198 replies changed.
- The user's own game or fight is live only as a schedule ask: "When is my next game?" is, but "How do
  I calm my nerves before my next game?" and "What should I eat before my next match?" are advice
  (`_OWN_NEXT` respects the advice flag; they had been getting the team-schedule pointer).
- "How did the X do" counts only when "do" ends the ask or comes before a time or a preposition
  ("...do last night?", "...do against the Bears?"). "How did the Romans do math?" and "How did the
  Vikings do it?" are history questions, and they had been getting the live-scores reply.
