# Travel

## Destinations (modules/travel_destinations.py)

"I'm planning a trip to Japan. What souvenirs are popular?" is answered from a place x aspect
table in `pybot/knowledge/travel/places_*.py` (`PLACES` lists, one file per region, imported in
the module's `TABLES`). To add a place or a cell, edit the table, not the module.

- Place: found anywhere in the message by its `names` (longest match wins, so "south africa"
  is not "africa"). `adj` forms ("japanese") count only with a trip word or before a place
  noun ("Greek island"). `ambiguous` names (Paris, Sydney, Safari, China, India) need a trip
  cue. `not` phrases veto the place ("new york times", "paris hilton").
- Aspect: from the ask clause (`turn.focus`); when the ask is bare ("What are my options?")
  it comes from the rest of the message. The earliest match wins. Aspects: attractions,
  best_time, transport, transit (system facts: name, biggest station), stay, hotels,
  souvenirs, crafts, food, culture, etiquette, money, language, safety, packing, photo,
  islands, beaches, daytrips, duration, budget, car, plus overview for generic asks.
- A missing cell falls back to the parent place (kyoto -> japan), then to a gated `FALLBACK`
  neighbor (crafts -> souvenirs, hotels -> stay, car -> transport that mentions cars). With no cell
  the module stays silent: an answer about another aspect loses.
- Skipped on purpose: live and booking asks (flights, tickets, prices, tonight), visas and
  vaccines, comparisons of two places, and the user's home town ("I live in London").

Lessons from the gate:

- A cell must answer the ask it is used for. Opening the NYC getting-around cell with
  subway trivia (station count, biggest hub) helped "what is the subway called" asks but made
  a val reply win only in one judge position, which fails the gate. Fact asks now have their
  own `transit` aspect and no fallback.
- Ties at the same score go to devices (higher priority), which now covers cameras and photo
  tips; the `photo` cells win only for destination-specific asks.

- A list ask that points back at an earlier noun takes its aspect from that clause: "...bring
  home some gifts. Which ones are best?" gets souvenirs, "...visit the islands. Which are
  nicest?" gets islands. Islands, sights and gifts count as context nouns. A plain "Any tips?"
  still gets the overview.
- "Planning a safari" is a trip cue, and "which country is best" asks for attractions.
- Destination list asks ("popular destinations", "vacation spots", "hotspots", "where to go",
  "which regions/areas/cities") get attractions through `_DEST_STRONG`/`_DEST_WEAK`, but only
  when the ask names no other aspect ("spots for snorkeling" stays beaches). `_DEST_VETO`
  keeps off-the-beaten-path, places to avoid, ski/surf/dive/nightlife/shopping asks, "spots for
  ramen", destination weddings, Wi-Fi hotspots and yes/no verdicts ("Is Italy a good
  destination?"). Plain nouns (cities, regions) need a trip cue or an appeal word, so "the
  biggest cities in Japan" stays geography. A sightseeing verb before an ambiguous name ("do in
  Paris", "stay in Paris") counts as a trip cue. On val these asks were rare: 2 replies moved.

### More cells, merged by place id (task #218)

Besides the region tables, the module merges `CELLS = {place id: {aspect: text}}` from
`practical_*.py` (tipping, plugs, water, language, driving, dress, budget, meals, money, timezone,
aurora, blossoms, foliage, monsoon, etiquette), `trip_styles.py` (kids, hidden, romantic,
theme_parks, shopping) and `places_more.py` (beaches, packing, flight_time, transit gap fills).
A key may live in only one file; `tests/test_travel_practical.py` checks ids, aspects, collisions
and the 300-character cap.

- Cell lookup: the aspect's own cell on the place or its nearest ancestor first (Rome's dress ask gets
  Italy's dress cell), then a `FALLBACK` neighbor, which answers only when its text matches the pair's
  check (car -> a getting-around cell that mentions cars; monsoon -> a best-time cell that mentions
  rain). Otherwise the module stands down.
- Practical asks (`PRACTICAL_ASPECTS`) are facts about the place: no trip cue needed, "in Paris" is
  enough for an ambiguous name, and they hold for people who live there or are moving there.
- A seasonal sight in a when-ask takes over from best_time ("When can I see the northern lights?").
  Trip styles take over from the plainer aspect they come with (`STYLES`): theme parks and shopping
  in the ask, hidden gems in the ask, kids or romance anywhere in the message.
- Time zones: one place gets its cell (offsets from New York and Los Angeles); two places get a
  computed answer from `time_zones.py` (UTC offset plus daylight-saving rule, January vs July).

What the gate showed: the practical cells (about 250) and the beaches, packing, romantic, theme-park,
flight-time, transit, shopping and currency batches changed no dev or val reply. Dev and val
rarely ask those, but gold has 1000 prompts. One val reply moved with the kids, hidden-gems and
vacation-rental asks, and one dev reply with time zones (a New York and California time difference).

## Trip kinds, no place named (knowledge/lists/travel_trips.py)

Examples rows answer "I'm looking for a romantic getaway. Any suggestions?" for honeymoons, winter
sun, winter and summer trips, diving, snorkeling, northern lights, glamping, wine regions, bucket
list, food, history, group trips, spring break, eco, hiking, city breaks, weekend getaways,
relaxing trips, fall foliage, Christmas markets, New Year's Eve, surfing and a first trip abroad.
Older rows for solo, adventure, all-inclusive, beach, family, budget, cruise and ski trips live in
lists/travel_transport.py.

- Each row pairs its kind with generic trip nouns like "destination*" and "getaway*" and requires
  the kind in `also`. With weight -0.04 a context-only match scores 0.60. That ties the
  destinations overview, and the destinations module wins ties, so "our honeymoon in Italy" gets
  the Italy answer.
- The examples module never answers "where" asks. Each row has a knowledge twin in the file's
  `ENTRIES` list that needs "where" plus a go, visit or see word. It scores about 0.59 and gives
  the same reply.
- Seasonal `ideas.*` rows match "Any ideas?" in the ask, so they carry trip words in `not`.

What the gate showed on the 1198 dev and val prompts:

- The first batch of trip kinds changed 5 val replies, for +0.1 pp. Nothing after it changed a
  single dev or val reply: about 55 placeless tips entries for jet lag, liquids, visas, cruises,
  budgets and hostels, ambiguous names without a trip word ("Where should I stay in Paris?"),
  region places for Asia, South America and Scandinavia, and 13 more trip kinds. Dev's travel
  prompts almost always read "I'm planning a trip to X. <ask>" or "I'm looking for a <kind of
  trip>."
- That second batch first made 5 val replies worse. Probing then found 4 of its 13 rows answering
  other areas' asks: "lake house" took decorating, "places to take my dog" took dog outings,
  "backpacking" took hiking trails and "seniors" took places for seniors to live. A merged row's
  "bachelor*" also took careers for a bachelor's degree. Probe every trigger word in non-travel
  sentences before you merge a row.
- A `shopping` aspect (streets, malls, markets) is separate from souvenirs: "Where's the best
  shopping in Paris?" gets the Paris shopping cell, and "shopping for crafts" the crafts cell.

## Asks travel_destinations leaves to others (L2-w20)

- Definition and meaning asks (`_DEFINE_FOCUS`): "What is a ryokan?", "What do cherry blossoms
  symbolize?", "Why are cows sacred in India?", "What's the story behind X?". The glossary answers
  them; holidays, festivals and customs live in `pybot/glossary/travel_culture.py`.
- Cause asks that only hit the best-time cell (`_CAUSE_FOCUS`): "Why is London so rainy?", "How
  does climate change affect Venice?". A "why" that names the trip ("Why is spring a good time to
  visit Japan?") keeps the cell. Climate by place is #194.
- None of these shapes is in dev or val (0 changed replies), so they only pay off on gold.

## Placeless travel asks (task #201)

`knowledge/travel/booking.py` (finding flights, which airlines, when to book, fare pricing, flight status,
booking sites, direct vs site, upgrades, hostels, rental scams, hotel valuables, points and miles),
`documents.py` (passport timing, lost and expiring passports, Schengen 90/180, UK ETA, Canada and Mexico
crossings, entry documents, cancellation and travel insurance, health cover abroad, sports cover),
`abroad.py` (eSIMs, bank notices, paying in dollars, blending in, theft and pickpockets, advisories, women
alone, sick abroad, staying healthy, plane germs, vaccines, blood clots, pregnancy, devices on board,
medicines and blades in carry-ons, pet paperwork, jet lag direction, group costs and plans, older parents,
bear country, the parks pass, honeymoon cost) and `packing.py` (roll or fold, wrinkles, outfit counts,
leaks, shoes, carry-on essentials, cubes, carry-on or checked, luggage picks, babies, camping clothes,
jewelry). They answer with or without a place; a place cell (0.80) still wins when one fits.

- Probes: `tests/probes_travel.py`, 132 invented messages. Before: 25 generic and 17 wrong-topic replies.
  After: 9 generic (7 of them places the tables lack, task #72) and 5 wrong-topic.
- The gate: `find_flight` lifted dev train-1957 from 0.58 to 0.82 by offering help, naming the
  destination from the message ("a flight to Lisbon") and asking for dates and the departure city. The
  first version cost one val reply. A bare "travel website" or "booking site" trigger gave a flight-site ask
  the hotel-first direct-or-site answer, and "my flight was cancelled, what are my options?" got the
  status check. Narrowing both and adding `best_sites` turned it into one val reply better.
- Stand-downs added: transport_modes skips fare hunting ("find cheap flights, any tips?" got check-in
  tips), `fashion.wardrobe.fold` skips trip words, and "what should I know about visiting temples" is an
  etiquette ask in travel_destinations.
- Shared rng: `compose.pick` draws from `ctx.rng` even for a one-answer list, and modules run in name
  order on one ctx. So a new knowledge entry that matches, even one that loses, can change the variant a
  later module (live, smalltalk, verdicts...) picks. If an eval moves replies your entries never produce,
  check whether they are another module's variants before blaming a hijack.

### More trip kinds (task #201, batch 2)

`knowledge/travel/trip_kinds.py` adds rows in the travel_trips.py format for luxury, volunteering,
sailing, wildlife, hot springs, teens, staycations, last-minute trips, deserts, lakes, writing retreats,
nightlife, art, birthdays, stargazing, seniors, wheelchair users, fishing, language immersion and whole
regions (Asia, Southeast Asia, South America, Central America, Scandinavia). Before, 25 of 40 invented
kind asks got the catch-all `travel.vacation_types` list, a generic reply, or another area's answer (a
desert getaway got the world's largest deserts, a fishing trip got beginner tackle).

- `transport.trains` now takes "train vacation" and "rail trip", and `travel.solo_destinations` takes trip
  nouns ("a solo vacation. Any recommendations?"). `ideas.summer_activities` skips trip words, so "a lake
  vacation this summer. Any ideas?" reaches the lake row.
- The hot springs row is `leisure.hot_springs`: senses blanks "springs" after "hot" for `travel.` ids,
  which mean the season.
- Golf trips are the sports module's `golf.places`. It misses "a golf vacation, any suggestions?".

### Planning cells (task #201, batch 3)

`knowledge/travel/planning.py` (a CELL_FILES entry) adds about 45 `duration` cells (how many days and a
first itinerary), 30 `daytrips` cells and 20 `budget` cells with daily costs, for popular places that had
none. Popular cities get their own duration cell, since a missing one falls back to the country's plan.

- `_DEFINE_FOCUS` no longer takes "What's a good souvenir/beach/day trip?" for a definition ask, which
  sent places with the cell to the fallback.
- "Where can I go on a day trip?" is a day-trip ask: the attractions pattern "where can I go" starts at
  the same word, and the day-trip pattern is longer, so it wins the tie.
- "How many islands can I see in ten days?" is a duration ask.
- Booking overlaps: when to book, the cheapest days, airline miles and whether an upgrade pays are
  `transport.air_tickets` (task #57). booking.py keeps card and hotel points and how to get upgraded.

### Unknown places and zone names (task #201, batch 4)

- `modules/travel_unknown_place.py`: a trip to a place the tables lack ("a trip to Vienna. What are some
  popular attractions?"), or a known place with no cell for the ask, gets a general answer that names the
  place, at 0.25. It covers attractions, food, getting around, stays, culture, souvenirs, day trips and the
  bare "What should I know?". Weather, costs, safety, money and language depend on the country, so it
  stands down. Before, these asks got the area default, which ended "Where are you headed?". It changed
  no dev or val reply, so long-tail places are still task #72's to answer properly.
- Time differences: `time_zones.ZONES` holds US states, Canadian provinces, the coasts, the zones and big
  cities the tables lack, for time asks only. Paired with a place or another zone name, they get the
  computed answer. US and Canadian pairs name their zones ("New York (Eastern Time) is 3 hours ahead of
  California (Pacific Time)"), the side the message names first leads, and a gap that is the same all year
  drops "in January". Two names of one place on different clocks pair too ("Toronto and Vancouver"),
  and "on the same time as" is a time ask. tests/test_travel_sweep.py holds 20 invented pairs (task #331).
- `places_more.py` had transit cells for nine cities whose table rows already had one. CELLS merge with
  `setdefault`, so the table text always won and these never answered. They are gone, so
  test_travel_practical's collision check passes again.

## Trip prep, booking help and the re-split (task #296, L3x-w5)

- The sets were re-split (dev 898, val 300): about 14 former val Travel prompts are now visible in dev, and
  they show what val misses look like: a facet the reply skips, not a missing place. Beach food got the beach
  packing list, toiletries got general packing, "practical things I can get" (souvenirs context) got the
  generic souvenir tip, and "help me create an itinerary" for Paris got the how-long cell.
- `knowledge/travel/trip_prep.py`: placeless prep asks that reached travel.general (first trip abroad, phrases
  and whether you need the language, tourist traps, valuables, itineraries, guidebooks, mountain packing,
  beach activities and food, day trips, toiletries). Only beach food and toiletries moved dev; none moved val.
- `modules/trip_booking.py` (0.86, above live's "I can't make bookings" at 0.85): explicit help requests for a
  hotel, flight booking, rental car, tour, cruise, package or itinerary offer help, name the place, give one
  tip (the place's stay or duration cell) and ask for dates. "Find a flight" stays with find_flight.
- List asks that say "things / items / gifts I can get or buy" borrow the context's aspect like "Which ones?".
- Meter (main, before the re-split): switching travel_destinations off changed 12 val replies, 11 worse.

## Twins round 2 (task #606)

- `knowledge/travel/trip_choices.py` and `trip_situations.py`: verdict and situation asks no place cell answers
  (guided tour or on your own, hop-on hop-off, Navigo, JR Pass, hotel or Airbnb, room changes, late arrival,
  homestay rules, rental arrival and missing check-in details, delay compensation, host and coworker gifts,
  small, eco and fragile souvenirs, overnight hikes, toiletries). Weights 0.1 to 0.2 where a place cell (0.80),
  live's booking pointer (0.85) or the day-hike list (0.82) would answer another facet.
- live's `book.hotel` stands down on "a hotel or an Airbnb?": the compare table and the entry above answer it.
- `culture_cells.py`: 27 places had no culture cell, so culture asks got the unknown-place template.
  `culture shock` is not a culture ask (it stays with school.culture.culture_shock_cope).
- `city_cells.py`, keyed by the matched name: cities folded into a country's `names` (Lisbon in Portugal)
  answer how-many-days asks themselves; two names for one place ("Lisbon and Porto") keep the country cell.
  trip_booking's itinerary help uses the same cell. Other aspects for those cities still come from the country.
- Gate: these moved few dev or val replies each (+0.14, +0.03, +0.02 pp); the wins were wrong-facet replies
  (a booking pointer for a choice, the day-hike list for an overnight trip, Portugal's route for Lisbon).
- Never squash with `git reset --soft main` after main moved: the commit then reverts everyone's newer work.
  Use `git reset --soft $(git merge-base HEAD main)` or just rebase.

## Trip picks, facets and splits (task #692, rebuilt from #645)

- `knowledge/travel/trip_picks.py`: one or two picks for a narrow trip kind, by the place or region named
  (beginner dive spots, northern lights within easy reach, lesser-known regions with city and coast
  variants, warm on a budget by home region, who gets which souvenir, a day out with kids).
- `knowledge/travel/trip_facets.py`: other sides of common dev topics (wildlife lens, one itinerary app,
  Times Square noise, capsule hotels, ryokans, park lodges 13 months ahead, retreat cost, a car in NYC,
  safari clothes, a group choosing a destination, meeting people solo).
- `modules/trip_split.py` (0.88): N days between two or more named cities, in proportion to first-visit
  needs (largest remainder), with leg times and day-trip notes for ground legs under 90 minutes.
- Val lesson: the first trip_picks version moved 7 val replies, 6 of them worse. Broad words cost val:
  "gift*" (every gift ask), "family" (every family trip), "quiet", "outdoors", "get to", and a 0.15 weight
  over place cells. `focus` groups (the ask must be the where/which-place ask) fixed most of it.
- `knowledge/travel/twin_aspects.py` (task #747 follow-on): other aspects found by asking each dev topic
  another way and probing (about a third missed): food, alcohol and goods through customs, where to stay in
  NYC, the Great Migration, market haggling (fixed prices in Japan/Singapore), beach valuables, transit at
  night (NYC, London, general; `live/transit.py` no longer reads "late at night" as a delay), NYC
  observation decks, drones abroad, a silent-retreat day, finding hidden gems, adventure-sport places,
  Disney World or Universal, the Paris Museum Pass. The Eurail entry now skips Japan asks (JR Pass entry).

## Practical asks round 3 and 4 (task #296, L6z-w12)

- `knowledge/travel/twin_aspects3.py` and `twin_aspects4.py`: practical asks found by probing each dev topic
  with another aspect (about half got another topic's reply): airport timing, reclining, lounges, helicopter
  tours, Fuji, the Ring Road, self-drive safaris, elephants, glamping, hot springs, packages, group rentals,
  hotel toiletries, backpack liters, crowd-free photos, solo selfies, sunscreen, Florida beaches, the Disney
  park for young kids, rental checks and complaints, rental-car fuel, walk-around and debit cards, resort fees,
  guides, walking-tour tips, free days, spending apps, street food, first-aid kits, post-trip blues, touts and
  phrases. Also: customs entries read "bring X back to the U.S." ("U.S." normalizes to "you s") and
  nationality adjectives; "zip lining" reaches the adventure entry; "passport gets stolen" the lost-passport one.
- Val lesson: the first eval moved 5 val replies (3 better, 2 worse) and no dev reply. Entries that override a
  place cell for a general ask (Fuji in an itinerary, "which parks with my kids", Florida beaches) are the
  risky ones: they now carry no weight, need a `focus` on the thing itself, or need a young-kid marker.
