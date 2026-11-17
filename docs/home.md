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

Elsewhere: lists of kinds and options ("What types of mattresses are there?") are `LISTS` rows in
`pybot/knowledge/lists/home.py` (examples module); X-vs-Y asks are `pybot/compare/home_life.py`;
topic-fallback texts are the `home.*` topics in `pybot/topics/home_life.py`; family stays (in-laws,
grandparents) are `family.visit.*`. `tests/probes_home.py` holds 127 invented probes and
`tests/test_home_knowledge.py` holds the entries' tests and near misses.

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
- Run `swarm eval` only after `git rebase main`: on a stale branch the deltas count main's newer wins
  as your losses.

## Open

- Depth tasks own their areas: #70 kitchen cleaning, #80 appliances, #97 stains, laundry and pests,
  #109 room and DIY projects, #118 plant care. The entries here are breadth: one per problem.
- Types-and-options asks for Home objects are still the examples module's; paint finish "for a
  bathroom" gets the full finishes list rather than "semi-gloss or satin".
