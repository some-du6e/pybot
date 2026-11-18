# Home

Answers live in `pybot/knowledge/home/`, one file per kind of household ask (task #141):

- `plumbing.py`: running, clogged and overflowing toilets, slow and smelly drains, dripping faucets, low
  water pressure, leaks under the sink, garbage disposals, water heaters, the main shut-off, frozen and
  burst pipes.
- `repairs.py`: drywall holes, squeaky doors and floors, sticking drawers, cabinet doors, dead outlets,
  tripped breakers, caulk, gutters, which repairs to learn.
- `climate.py`: keeping cool without AC, hot upstairs rooms, HVAC filters, an AC blowing warm, drafts,
  ceiling fan direction, dry winter air, space heaters (safety and cost), radiators, thermostat settings.
- `cleaning.py`: spring cleaning, bathrooms, grout, hard water and soap scum, stainless steel, windows,
  carpets (deep clean, stains), wood floors, microwave, ceiling fans, dust, mattresses, sofas, pet hair,
  keeping a busy house clean.
- `odors.py`: musty rooms, mold, condensation, making a home smell nice, smoke and pet smells, washer,
  fridge and trash can odors.
- `organizing.py`: closets, kitchen cabinets, garages, toys, pantries, sentimental things, small-room
  storage, under the sink, paperwork (and how long to keep it), junk drawers, entryways, linen closets,
  and a warm reply to "I finally finished organizing my garage".
- `moving.py`: touring a rental, lease questions, deposits, landlord repairs, renters insurance,
  decorating a rental, packing fragile things, movers (booking, tipping), planning a move, first days,
  address changes, an empty new place, first-home news and first-time buyer tips.
- `decor.py`: choosing and hanging curtains, cozy and calm rooms, making a room look bigger, rug sizes,
  mixing patterns, primer, coats of paint, accent walls, choosing a paint color, colors for gray, brown
  and beige sofas, hanging art, decorating on a budget.
- `safety.py`: smoke alarms (and cooking false alarms), carbon monoxide alarms, emergency kits,
  childproofing, fire extinguishers, grease fires, fire prevention, older parents, mixing cleaners, a gas
  smell, an empty house while away.
- `hosting.py`: guest bathrooms, a fast tidy, guests with no spare room, a welcoming home, housewarmings
  (hosting and gifts), parties in a small place, getting the house ready for a dinner party.
- `yard.py`: mowing, watering the lawn, brown patches, grass seed, weeds without chemicals, leaves, and
  getting the yard or the house ready for winter.
- `bills.py`: electricity, heating and water bills, standby power, household costs, typical utility
  bills, maintenance budgets, dishwasher or hand washing.
- `rooms.py`: home office and nursery setups, small and dated kitchens, painting cabinets, replacing
  windows, fog between panes, roofs and roof leaks, decks, permits, contractors, selling (value, curb
  appeal), buying an older house, wet basements (prevention and cleanup).
- `appliances.py`: slow dryers and dryer vents, loading and fixing dishwashers, robot vacuums, mattress
  lifespan, installing a ceiling fan, fridge not cooling and fridge temperature, washer not draining or
  shaking, oven not heating, freezer frost, ice makers, repair or replace, and cleaning the dishwasher,
  washer, fridge, coffee maker, kettle and range hood.
- `choices.py`: choosing things when no list row exists: sheets, furniture and kitchen styles, table,
  fence and rug materials, door locks, sofa size for a small room, porch and small-yard ideas, a guest
  room, a winter-cozy home, keeping bugs out, garage sales, attracting birds, fruit trees, saving water in
  the garden, making a place feel like home. Each needs a choosing word (types, materials, ideas, best).
- `words.py`: shared trigger groups (PLACE, TOILET, FAUCET, SINK, AC, HVAC, BROKEN, SMELL, CLEAN,
  ORGANIZE). ORGANIZE leaves out "store", "neat" and "where do I start" on purpose: "how should I store
  herbs in the kitchen" is not an organizing ask.

Depth files (task #39), for asks the breadth files above leave open:

- `security.py`: monitored or DIY alarms, camera features, wired or wireless, camera subscriptions, do
  cameras deter, smart lock safety, front and sliding doors, windows, garage doors, safes, package theft,
  renter-friendly security, after a break-in.
- `hazards.py`: bath time with small children, water heater temperature, pools and hot tubs, hidden leaks
  and leak sensors, electrical warning signs, extension cords, carbon monoxide symptoms, fire escape
  plans, radon, lead paint, asbestos, furniture tip-overs, medicine storage, first aid kits, candles,
  ladders, power outages.
- `hvac.py`: service schedules, duct cleaning, MERV ratings, the outdoor unit, an AC leaking or icing up,
  lifespans, warning signs, closing vents, heat pump care, smells when the heat comes on.
- `noises.py`: dryer, dishwasher, water heater, pipes (water hammer), furnace, AC, freezer, microwave,
  ceiling fan and house noises, cause first.
- `furniture_care.py`: water rings, scratches, polish, greasy cabinets, leather, candle wax, sticky
  residue, sun fading, refinishing, antiques, outdoor furniture, protecting floors.
- `routines.py`: a second how-often table for things `_HOW_OFTEN` lacks (mattresses, pillows, duvets,
  shower curtains, curtains, chimneys, humidifiers, filters and more; it outranks the cleaning.py table
  by 0.02 so the narrower thing wins), cleaning supplies, vinegar, homemade cleaner, bathtubs, toilets,
  mirrors, cleaning order, motivation.
- `decluttering.py`: Swedish death cleaning, where decluttered things go, selling used things, books,
  staying clutter-free, parents downsizing, organizer costs, minimalism.
- `spaces.py`: cables, photo libraries, going paperless, bedrooms.

Pool-shape files (task #49), keyed on the ask of "I'm <context>. <ask>?":

- `garden.py`: watering, sun, poor and best soil, raised beds, pots and balconies, herbs indoors, easy and
  shade plants, starting seeds, planning, flower beds, bulbs, planting a tree, compost, fertilizer, roses,
  pollinators, deer and rabbits, landscaping, mowers. Lawns stay in `yard.py`.
- `furnishing.py`: a modern look, throw pillows, arranging furniture, coffee and dining table sizes,
  reading nooks, bedroom colors, kids' rooms, TV height, fall, Halloween and Christmas decor, outdoor
  lighting, brightening a dark room.
- `improvements.py`: how much paint, paint for wet and dry rooms, exterior painting weather, laminate and
  tile DIY, shelves, kitchen and bathroom remodel costs and first steps (one function picks the room),
  bathroom refresh, wallpaper (a good idea, removing it), front door materials.
- `eco_living.py`: indoor air, attic insulation, energy audits, dehumidifiers, dishwasher features,
  tankless heaters. The eco-friendly home is `home.green.eco_friendly` in `bills.py`.
- `household.py`: home insurance, renting out a room, pools, fireplaces, oven cleaning, where to start
  cleaning, downsizing, deck care, musty closets.
- `lists/home_more.py`: about 60 `LISTS` rows for "I'm looking for a new X. What types are available?"
  (appliances, climate, furniture, lighting, fixtures, house parts, safety gear, textiles, storage, outdoor).

Elsewhere: lists of kinds and options ("What types of mattresses are there?") are `LISTS` rows in
`pybot/knowledge/lists/home.py` (examples module); X-vs-Y asks are `pybot/compare/home_life.py`;
topic-fallback texts are the `home.*` topics in `pybot/topics/home_life.py`; family stays (in-laws,
grandparents) are `family.visit.*`. `tests/probes_home.py` holds 127 invented probes and
`tests/test_home_knowledge.py` holds the entries' tests and near misses.

## Projects and rooms by aspect (task #109)

`pybot/modules/home_projects.py` answers a named job or room by what the ask wants, from tables in
`pybot/knowledge/home_projects/`:

- `paint.py`, `walls.py`, `floors.py`, `kitchen_bath.py`, `build.py`: PROJECTS rows (painting rooms, cabinets,
  furniture, ceilings, trim, doors, brick, over wallpaper; shelves, mirrors, gallery walls, art, curtains,
  blinds, wallpaper, drywall, crown molding, board and batten, baseboards; vinyl plank, tile, refinishing,
  new flooring; backsplashes, recaulking, regrouting, faucets, light fixtures, kitchen, bathroom and basement
  remodels; flat-pack, bookshelves, raised beds, decks and deck stain, DIY project ideas). One cell per aspect:
  how, start, prep, plan, tools, which, time, cost, budget, mistakes, diy, nodrill, worth, often, ideas, yesno.
- `projects_more.py`: new kitchen cabinets, kitchen islands, removing a wall, garage and attic conversions, sheds,
  patios, switches and outlets, toilets, ceiling fans (time and cost; steps stay with the appliance entry),
  painting paneling, soundproofing a music room, home additions, and home renovations in general (where to start,
  value at resale, budget, mistakes, time, living through it; DIY-or-pro stays with compare).
- `rooms.py`, `rooms_more.py`: ROOMS rows with one cell per goal: renter, calm, cozy, bigger, brighter, shared,
  comfort, storage, organize, quiet, kids, pets, shade, update, functional, private, decorate, budget, small.

Scores: 0.80 for a named aspect (above compare's general DIY-or-pro reply at 0.78), 0.70 for steps, 0.74 for
a room goal. A missing cell, or an empty one (`"cost": ""`), keeps the module out, so the knowledge entries
that already answer that ask keep it: cabinet and shelf steps, remodel cost and where-to-start, paint for
wet or dry rooms, raised-bed steps, renting in general. Probes and near misses: `tests/test_home_project_cells.py`.

- dev and val rarely ask these: the module changes 1 of 1198 replies. It is breadth for gold.
- Organizing asks lose when answered with storage products: answers to "organize my closet" start with
  clearing out (keep, donate, toss), as home/organizing.py does. Room `storage` cells answer "more storage"
  asks only; `organize` asks stay with organizing.py (a closet storage cell cost val -0.012 until split).
- The module stays out when the ask names a word that no matched span, the context or the row's `words`
  covers ("How long should I wait between coats?" after "I'm painting my bedroom"). Most probe misses were
  that check catching a harmless word (inside, around, something, a color, "for video calls"): add the word
  to `_FILLER` or the row's `words` rather than a new trigger.
- Job answers to advice asks close with the fallback topic's follow-up question, as knowledge answers do ("What
  kind of walls and paint finish are you using?"), but never the area default ("Which room or project are you
  working on?"), and room answers get none: both would ask what the user just said.
- "Comfortable" is a goal of its own: cozy in a bedroom or guest room, ergonomic in a home office, where the
  warm-lamp cozy cell lost a val reply until `comfort` deferred to home.room.home_office.
- Both val losses were a room cell replacing a dedicated entry. Before submitting, list the probes where the
  module replaces a non-fallback reply (run each with `MODULE.propose` stubbed out) and give the row an empty
  cell where the old reply was as good: small kitchens, kids' room decor, calm bedrooms, "is wallpaper a good
  idea". An empty cell also stops the room path, so "What kind of paint is safe for a baby?" can't fall to a
  nursery goal. A cell can be a list of (regex, reply) pairs, as paint_room `which` is for wet and dry rooms.

## Things by aspect (task #80)

`pybot/modules/home_things.py` answers a named appliance or fixture by aspect, from THINGS rows in
`knowledge/home/things_kitchen.py`, `things_systems.py` and `things_house.py` (49 things): care, problems,
lifespan, clean, leak and buy cells, filled only where knowledge entries left the ask to a fallback.

- The thing must be what the ask is about: the subject right before the verb ("how long does a dishwasher
  last", so "a dishwasher cycle" and "chicken in the fridge" stay out) or the first noun after it with no
  preposition between ("maintain the temperature in my fridge" stays out). A part after the name (PARTS:
  "dryer vent", "furnace filter") also keeps it out. Patterns run per sentence: normalize() drops the breaks.
- Scores: 0.46 (under every knowledge entry, so existing answers keep their asks), 0.52 for care and buy asks
  that name the thing (beats the first-home news entry at 0.49), 0.58 for lifespan (beats gutter cleaning).
- `buy` needs a guidance ask (consider, look for, choose, features) plus a buying cue, and never fires after
  the purchase ("I just got a new fridge") or on types, best or recommend asks, which list rows answer.
- Measured: with the old split the whole table moved 0 dev and 0 val replies; after the 300-prompt move it
  fixed the two visible ones (fridge buying 0.15 -> 0.93, electrical system care 0.38 -> 0.95). The rest is
  breadth for gold. Before adding cells, run the probes with `MODULE.propose` stubbed out and check which
  non-fallback replies the module would replace (three on 540 probes, all better).

## What we learned

- Dev was saturated (86%) while val sat at 24%: on unseen asks the topic fallback gave one paragraph
  per area ("a slow drain" got drains, running toilets and leaks in one go) or a generic reply. One
  answer-first entry per concrete problem moved Home val to 34% with no dev loss.
- Shape each entry as `any` = the problem words, `also` = the object (toilet, faucet, radiator), `not` =
  the other senses. Wrong-sense hits were the worst losers: "toilet keeps running" got jogging tips,
  "smell gas" got air-freshener tips, "touring an apartment" got concert listings at 0.85 (fixed in
  `understanding/live.py`), "how many coats should I bring" would have got paint coats.
- Urgent asks (gas smell, grease fire, burst pipe, overflowing toilet) say what to do first.
- `home.clean.how_often` answers "how often should I clean/vacuum/mop/wash X" from one table
  (`_HOW_OFTEN` in cleaning.py): the first thing named in the ask picks the line. Add a row there
  rather than a new entry.
- In context-first prompts the opening sentence names the topic and the second the ask: "We want a
  greener household. Which plastics go in the blue bin?" must not get general eco tips. Key entries on the ask
  words, and add the specific ask nouns (recycl*, products, supplies) to `not`.
- After the first merge, about 150 more entries (batches of invented problems, cleaning, appliances,
  choosing things) changed no dev or val reply at all: no false positives on 1198 unseen prompts, but
  also no val Home prompt about those asks. Breadth here is for gold; val Home is mostly other asks.
- An `also` group that repeats a word from the `any` phrase is one signal, not two: "stay organized" with
  also "organiz*" took "staying organized with my schoolwork", and "minimalis*" with also "tips" took
  "minimalist packing". Make the second group name the home (room, house, closet) and guard school and
  travel words.
- Other areas' rows grab home asks through a shared word: coffee-origin rows took "refinish a coffee
  table", the laptop-noise row took "ceiling fan clicking", the leftovers row took "freezer food in a
  power outage". A `not` phrase in that row's own list fixes it.
- Run `swarm eval` only after `git rebase main`: on a stale branch the deltas count main's newer wins
  as your losses.
- Task #49 measured it again: 21 garden entries changed 2 val replies (+0.12 val), the 60 list rows 3
  (+0.21), 46 decor, DIY, energy and household entries 1 dev and 1 val (+0.12); Home val went from 38.9% to
  47.4%. A further batch of about 45 entries, 46 list rows and room glossary terms changed no dev or val
  reply at all and was not merged.
- The commonest Home shape is a bare ask after a stated need ("I'm looking for a new microwave. What types
  are available?"). It only works when a `LISTS` row exists for that thing; without one the reply is the
  ask-for-details fallback. Check `lists/home.py` and `lists/home_more.py` first.
- A context entry beats a list the ask names ("It's hot and we have no AC. What types of air conditioners
  can I buy?" got keep-cool tips): give the context entry a `not` for "types of X".
- Knowledge phrases take `*` only on the last word: "decorat* for christmas" never matches (list rows
  allow it anywhere). "neighbor*" in a `not` also blocks "neighborhood".
- When a `not` is an expression (`HOWTO + [...]`), patch the expression: the next `"not": [` in the file
  belongs to the next entry.
- Guards like "can i" or "what can" block the commonest ending, "What can I do?"; guard the specific ask
  ("can i put", "what can go") instead.

## Open

- Depth tasks own their areas: #70 kitchen cleaning, #80 appliances, #97 stains, laundry and pests,
  #118 plant care. Room and DIY projects (#109) are the home_projects tables above. The entries here are breadth: one per problem.
- Paint finish "for a bathroom" now gets `home.improve.paint_wet_rooms`.
- Written for task #49 but not merged (no dev or val reply changed), worth redoing alongside a change that
  moves val: wash temperature, delicates and fabric softener; moving first steps, packing a kitchen, moving
  with kids, picking a neighborhood; houseplant care and yellow leaves; mattress firmness and bed comfort;
  bathroom decor; home warranties, flood prevention, tidy habits; appliance lifespans, vacuum buying, house
  cleaners, mold signs, dust mites, jewelry storage, light fixtures; glossary rooms ("Can you tell me about
  the living room?" gets nothing today); list rows for carpet, accent chairs, TV stands, tableware, blankets,
  hoses, sprinklers, yard machines, bath mats and shower curtains.
- Known grabs, each fixed by a `not` in the grabbing row: `fitness.running.how_far` takes "How long should I
  run my sprinklers?", `fashion.shoes` takes "shoe rack", `fashion.jackets` takes "coat rack",
  `meals.dinner_ideas` takes "dinnerware", `food.meals.special_dinner` takes "make my home welcoming for
  guests". `home.climate.hvac_filter` misses "I'm changing my air filter. How often should I do it?",
  `home.project.paint_cabinets` loses to a list row, `home.choose.guest_room` misses "prepare the guest room".

## Pests, choosing facets and safety gaps (task #97)

- `home/pests.py`: one entry per household pest. Each needs the pest plus a control word or a household
  place (`PEST_ASK`), so science asks ("How do ants communicate?") and other senses (computer mouse, spider
  plant, cricket) stay off. Fleas at home are `pets.care.fleas_home`; garden pests `hobbies.garden.pests`.
- `home/choices_more.py`: material, style and type asks the examples module misses because the ask names a
  facet it does not treat as bare ("What are some popular materials?", "What styles are popular?"):
  countertops, kitchen sinks, cabinets, coffee tables, towels, shower curtains, comforters, toppers, carpet,
  driveways, patios, pergolas, faucets, space heaters, bulbs, hot tubs, blackout coverings, pet-proof floors.
  Keep material names out of `also` groups: "I bought a quartz countertop, where does quartz come from?"
  took the countertop answer when "quartz" was a choosing word.
- `home/safety_more.py`: CO prevention, warm or buzzing outlets, GFCI tripping, cleaners out of kids' reach.
  `home/safety.py` is flagged by `swarm check` (its PASS passage matches a dev reference), so edits there
  fail until that answer is reworded (#587).
- Context that hijacks: "just moved into" must not pick `home.moving.first_days`; "won't sink" is a verb.

- `narrow_asks.py` (task #588): asks inside a topic that the topic's general entry or a home_projects room goal
  (0.74) took: small or shared closets, clothes with no closet or dresser, art height, roller lap marks, outdoor
  cushions in rain, checking a water heater, steamy bathrooms, Christmas in a tiny place, replacing a working
  appliance to save energy (answer by appliance), DIY tiling cost. Three carry weight to beat the room goals.
- `narrow_asks_more.py` (task #588): other aspects of the dev Home topics, found by probing: outdoor
  materials by weather, rusty metal, art size, cutting in, jobs for a pro, fridge styles and size, dishwasher
  film, lead in water, flickering lights, panels, closet systems, mattresses, granite, CO alarm life. Set
  `ask` when the fallback topic's question would be off ("What are you shopping for?" after a closet tip).
