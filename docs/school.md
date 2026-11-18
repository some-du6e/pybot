# School

About a fifth of every set is grade-school questions, filed under ~45 small categories (3 per set
each), so val per category is noise; read it as a check, never a target.

## Where answers come from

- `pybot/glossary/` answers "what is X", "what is X used for" (`use` text) and "what does X do"
  (the `use` text again). `everyday_objects.py` and `everyday_objects_more.py` hold ~200
  household, kitchen, school, clothing and outdoor objects;
  `community_helpers.py` holds jobs; `school_extra.py` holds UV and infrared light, meteor
  showers, kinds of community, city council and a plain `mineral`.
- `pybot/knowledge/school/*_basics.py` answer the why, how, when, which and how-many asks a
  definition can't: sound and light, heat, electricity and magnets, forces, planets, the Moon,
  the Sun and stars, earth and weather, history events, civics, health and hygiene, how things
  work, time and measurement, body language.
- `pybot/modules/units.py` computes "how many X in a Y" for time, length, mass and volume, with
  special wording for months, leap years and days in a named month.
- `pybot/topics/school.py` primers are the fallback: right topic, but often not the fact asked.

## What the evals showed (task #140)

- Dev school rows are saturated; the sets' school asks are mostly definitions after a context
  sentence ("I'm learning about X in school. What is Y?"), types, differences, functions and
  practical asks filed under school names ("health and hygiene" holds "ways to relax").
- An entry that leads with the fact beats a primer that holds it later: "why do we have
  seasons" went from 0.23 to 0.96 and "what do crossed arms mean" from 0.20 to 0.92.
  "I'm interested in astronauts. What do they do?" reached 0.90 once the glossary answered
  "<context>. What do they do?" with the use text; that change waits on task #174.
- Dense trivia can lose to a plain reference: a number-heavy Jupiter reply scored 0.11 on one
  biggest-planet ask and 0.90 on another; the plainer rewrite won both.
- Invented probes (`tests/probes_school.py`, 276 messages): the first 159 went from 50 generic
  replies to 0 and the next 117 from 32 to 2, but batches 2 and 3 moved only one val reply.
  Most val misses are answered-but-off-facet replies, not generic ones (task #176).

## Sweep 2 (task #216): the twenty subjects under 40% on val

- `tests/probes_school2.py` holds 203 invented asks across language, astronomy, time, hygiene,
  sports and exercise, climate, community, seasons, numbers, objects, life cycles, maths
  concepts, space, plants, sound, colors, arts, nutrition, communication and geology. Before the
  sweep 87 got the fallback; after it 14, all owned by other tasks (records #92, makers #136,
  living-thing whys #137, people #62). `tests/test_school_sweep2.py` pins 136 asks to entries.
- New answer-first files in `pybot/knowledge/school/`: language, sky (eclipses, star birth,
  telescopes), clock_calendar, hygiene, climate, community, seasons (each season's months, start
  and what happens, built from small tables), math_concepts, space_travel, plants (what each
  part does, life-cycle durations), colors (mixing targets, meanings, mood), nutrition,
  communication_skills, geology, arts. Glossary terms in `pybot/glossary/school_more.py`,
  pairs in `pybot/compare/school_more.py`.
- Eval after rebasing: dev +0.03 (2 better, 0 worse), val +0.36 (6 better, 1 worse). Val moved
  more than dev, so these asks are in the hidden sets even though dev barely has them.
- Traps found: `school.space.year_orbit` owned "leap year" (now `school.time.leap_year`); a bare
  word in a `not` list ("solar") silently blocks context sentences ("I'm learning about the solar
  system"), so exclude the phrase ("solar eclipse*") instead.
- Batch 2 (168 more asks, same file): 103 got the fallback, 10 after. Eval +0.06 (dev 1 better,
  val 1 better, no losses): these asks are rare in dev and val, so they are breadth for gold.
  Four glossary terms (division, multiple, musical, monsoon) answered nothing because of `sense`
  tags or a missing alias; check a term's sense list when a plain "what is X" falls back.
- Batch 3 (29 everyday asks filed under school subjects: skincare, a small cut, body odor, local
  events, reporting a pothole, stargazing, practicing English, winter tiredness) in
  `everyday_basics.py`: 22 entries moved 3 val replies up and none down (+0.32 val), more than
  the 90 fact entries of batch 2. The flat school rows on val (hygiene, community, time,
  language) hold practical requests, so probe those shapes before more textbook facts.
- The glossary's "how does X work" and "<context>. How does it work?" answers (0.70 to 0.72)
  outrank a knowledge entry (about 0.6), so a how-it-works entry only fires when X has no term.

## Sweep 3 (task #267): everyday asks in every school subject

- `tests/probes_school3.py` holds 430 invented everyday asks, 10 per school subject, in the
  pool's shapes ("I'm worried about X. What can I do?", "I'm having trouble with X. Can you
  help?"). Before the sweep 116 got the bare ask-for-details reply and about 90 more a wrong-topic
  one; after it 10 are generic, all owned by records (#92) and living-thing whys (#137).
  `tests/test_school_sweep3.py` pins about 280 asks to entries and keeps 90 near misses away.
- New files in `pybot/knowledge/school/`: `everyday_people.py` (community, communication, time,
  language, hygiene), `everyday_sky.py`, `everyday_life.py` (seasons, climate, sound, life
  cycles), `everyday_numbers.py` (money math, measuring, shapes with a sides table, machines,
  objects), `everyday_earth.py` (hazards, rocks, environment, home energy), `everyday_body.py`
  (genetics, body), `everyday_matter.py` (magnets, matter, chemistry, forces, water, light,
  colors), `everyday_nature.py` (plants, animals, food chains, ecosystems) and `everyday_world.py`.
- Evals: batch 1 +0.08 total, batch 2 +0.06, batch 3 +0.30 (val +0.49, 4 better, 0 worse). The
  one dev row that moved most went 0.20 to 0.70 just by opening a help request with "Sure, tell
  me the words": say yes and ask for the material.
- Most misses were frames, not missing knowledge: entries whose `also` group lacked "what can I
  do" or "worried" (bad breath), possessives that slip past `not` lists ("my dog's skin" is not
  "dog"), and exact phrases ("donate used clothing", "mornings are always chaotic"). A topic word
  in `any` plus a verb group in `also` generalizes better than a list of whole phrases.
- Misfires fixed in other modules: `places.general` took "where can I find local events" (its
  "where can I find" outscored "events"); `events.general` took any "What can I do?" worry once
  the message was live; `transport_modes` read a bare "why do I" as a benefits ask ("why do I
  feel pushed back when the car speeds up?" got car benefits); `fridge_life` took "is eating less
  meat good for the climate?" and "is fish good for your brain?" (its bare "good for");
  `space.news` took "can regular people go to space now?".
- Batch 4 (`everyday_tables.py`): table-driven answers, one row per animal, nutrient or plant,
  for "How long do owls live?" (56 wild and farm animals; pets keep their own rows), "What foods
  are high in vitamin D?" (12 nutrients; iron, calcium, fiber, protein and B12 have their own
  entries) and "What is the life cycle of a sunflower?". Almost every wild-animal lifespan got
  the bare fallback before. Plus single facts the flat val subjects missed, found by probing in
  the dev shapes ("I'm learning about stars. Why do stars die?"). Eval +0.04 (val 1 better).
- The val school rows that sit near 0% (language, time, astronomy, hygiene) did not move in any
  batch: about 250 entries moved 7 val replies, all in other categories. Whatever those rows ask,
  it isn't a missing everyday or textbook answer in these subjects; word questions (#134) and
  time zones (#103) are the likeliest owners.
- The gate's import limit (30 s) is wall time: at load average 10+ a 5 s CPU warm-up reads as
  35 s. Eval again when the load drops; main moving forces a fresh eval.

## Near misses worth keeping in tests

Live weather ("windy tomorrow", "high tide today"), kitchen sinks for floating, cloud storage
for clouds, party balloons for static, thunder-scared pets, tax filing for why-taxes, Titanic
the movie, "how many hours a week should I study" for the units module, "what is a match in
tennis" and "the key to happiness" for object terms.

## Records (task #92)

- `pybot/modules/records.py` answers superlative asks ("the tallest mountain", "which ocean is the
  deepest", "Africa's longest river", "which planet has the most moons", "the biggest country by
  population") from `pybot/knowledge/records/*.py` (format in that package's `__init__.py`). It
  answers only when the rank, a known noun and the words after it are all understood; anything
  else after the noun ("in Colorado", "for a small flat", "second largest") returns nothing.
- Before records, about 40 of 50 invented record asks got the bare fallback or a primer that buried
  the fact ("What's the largest ocean?" got the five-oceans list). The one dev record ask (oldest
  artifact) went from 0.05 to 0.75.
- Firsts use the same table: "first" is a rank, rows answer it only when their dims list it
  (`firsts.py`; rows where the first is the oldest, like civilizations, list both). "When did
  humans first go to space?" and "Who first climbed Everest?" have their own patterns. Women's
  firsts are separate rows: the first woman up Everest was Junko Tabei, not Hillary and Tenzing.
- Existing entries that say "first video game" miss "first ever video game": the lexicon is
  word-level, so "first ever" can't be folded there; the records parser skips "ever" itself.
- Records that other files already answer are left out (planets, the largest organ, hottest and
  coldest places, foods, films, sports, transport, the longest and shortest days in
  `modules/daylight.py`); add a row only after checking what main says for the ask.

## Life science aspects (task #12)

- `pybot/knowledge/school/life_aspects.py` answers the asks a definition can't: how plants feed,
  drink, breathe and grow, why leaves change color, photosynthesis where/needs/products/equation/night,
  soil, what lives in each habitat and how it survives there (desert, tundra, rainforest, ocean,
  forest, grassland, pond: a `_habitat` row makes three cells), food chains by habitat, and food
  chain asks (top, bottom, example, energy source, 10% rule, arrows, a removed link, humans).
  Probes in `tests/probes_env.py`; `tests/test_life_aspects.py` pins 75 asks and 45 near misses.
- Before: 37 of the 84 life probes got the bare or primer fallback, and several got a wrong
  topic ("Why do plants wilt?" got Wilt Chamberlain, "plants that eat insects" got garden pests,
  "why are coral reefs important" got the bleaching answer). Eval: dev +0.00, val +0.14 (2 better).
- The first draft lost 3 val replies to broad triggers. What fixed it: no bare "live" for habitats
  ("I live near a river"), no "food pyramid" (nutrition), no bare "chain", "link", "level" or
  "consumers" (web pages, games, economics), and producer asks need a food chain context ("Which
  country is the top producer of coffee?").
- `pybot/knowledge/school/env_aspects.py`: pollution kind (general, air, water, ocean, plastic, soil,
  noise, light) x aspect (causes, effects, prevent, trend), built by `_cell`; "Can I recycle X?" for
  about 45 items, built by `_item` (item names in `any`, recycle or dispose words in `also`); and the
  recycling asks (why, what happens to it, worth it, plastic numbers, rinsing, decomposing, less
  waste, easy ways to help the environment). Air, water, soil and light causes stay with the
  fallback primers, which already lead with them. `tests/test_env_aspects.py` pins 70 asks.
- The one dev row that moved: "Is pollution getting better or worse?" went 0.62 to 0.92 once a
  trend cell answered it ("It's mixed...") instead of the types-of-pollution primer. Eval dev +0.05,
  val +0.11, no reply worse.
- "get rid of" and "throw away" are also for smells, stains, pests, rashes and replacing worn
  things ("how often should I throw away my toothbrush"), so `_ITEM_NOT` blocks those words, and
  the dispose group has no bare "go in the" ("Do shoes go in the washing machine?").
- Climate (`pybot/knowledge/school/climate_aspects.py`): what shapes a place's climate, altitude,
  coasts, rain differences, the hottest/coldest/wettest/driest kinds, climate zone asks (how many,
  the poles, the equator, four seasons, where most people live, why zones exist), CO2, how much
  Earth has warmed, 1.5 vs 2 °C, top emitters, climate worry, and everyday asks after "I'm worried
  about climate change." (books, documentaries, charities, careers, getting involved, school,
  foods, nuclear, having kids, where to live, 2050, convincing family). Kinds of climate are in
  `pybot/glossary/climate_kinds.py`.
- `pybot/modules/place_climate.py` answers "What's the climate like in X?" for about 75 countries,
  US states and regions (`pybot/knowledge/geography/climates.py`, names from capitals.py) at 0.84,
  over travel_destinations' best-time rows, and stands aside for trips, months, comparisons,
  superlatives, growing things and health asks.
- None of this moved a dev or val reply (eval +0.000 three times, 0 changed): the val climate row
  (12% on 3 prompts) asks something else. It merged with one dev fix (the part that makes food
  now answers "The leaves." first, 0.70 to 0.75) and is breadth for gold.

`pybot/knowledge/school/nutrients.py` answers what each nutrient does in the body ("what does iron do for your body?",
"what is zinc used for?", "why do we need carbs?"): carbs, fat, vitamins A, B, B12, C, D, E and K, folate, calcium,
iron, potassium, magnesium, zinc, sodium, iodine and omega-3. Sources, amounts, deficiency, supplements and treating an
illness are other asks and stay out; minerals with other senses (an iron) need a body or diet word. Protein stays
`school.health.why_protein`, which now also takes "used for" and "function" asks.

## Primer facets (task #176)

- `pybot/modules/stages.py` answers one position in an ordered sequence from `pybot/knowledge/stages/`
  (format in its `__init__.py`): "What is the first/second/last stage of X?", "What comes after/before
  the pupa?", "How many stages...?", "What does a tadpole turn into?", "What stage is a chrysalis?",
  "What stage of life is the Sun in?". 30 life cycles (insects, amphibians, birds, reptiles, fish,
  mammals, plants, trees, ferns, fungi, stars) plus the water cycle, hurricanes, the scientific method,
  grief and labor. Whole-cycle list asks score 0.5, so glossary and examples answers keep them.
  Rows whose names have everyday senses (chicken, bee, plant, fish) need "life cycle" in the message.
  Add a sequence as a table row; moon phases and the rock cycle are the obvious next ones.
- The life-cycle primer in `pybot/topics/school.py` has a bare "first stage" trigger, so a stage ask the
  stages module can't answer ("the first stage of a product life cycle") gets frog eggs. Dropping the
  trigger and adding a `not` list for product, software and business life cycles is still to do: on
  2026-11-17 the copy gate flagged four older passages in that file, so any edit to it is refused until
  they are reworded.
- `pybot/modules/planet_facts.py`: day and year length, travel time, gravity, moons and distance for each
  planet, the Moon and Pluto. A missing cell stands down, so Earth's year, the Moon's distance and the
  tides stay with `knowledge/school/space_basics.py`.
- The 300 prompts moved from val to dev on 2026-11-17 hold the school misses that never moved before:
  one missing fact each (word origins, Earth's rotation, "What is a billion?") or a primer that holds a
  nearby fact ("What color is linked with happiness?" got the color-and-mood primer). Feeling-to-color
  asks are in `colors_feelings.py`, big-number names in `pybot/glossary/number_names.py`.

## Language, communication, culture and community (task #14)

- `pybot/modules/word_origins.py` answers "where does the word X come from", etymology, "what language", "why is
  it called X", "named after", "originally mean" and 'that word' after a sentence naming it, from the table in
  `knowledge/school/word_origins.py` (~150 words). Add a word there; a word it lacks gets no answer. Asks that
  name "the word" score 0.93 so they beat food-origin entries; plain "where does chocolate come from" stays food.
- `knowledge/school/culture_symbols.py`: what symbols mean (sugar skulls, red in China, lucky 8, poppies, koi...).
  Each entry needs the symbol's name plus a meaning cue; care and how-to senses are in `not` lists.
- `knowledge/school/communication_everyday.py`: practical asks the twins showed (eye contact amount and across
  cultures, body language on video, rude-sounding emails, mumbling, culture shock, coworkers' cultures).
- The copy check flagged textbook wordings of famous etymologies (OK's "oll korrect", Hopper's moth) as copies
  of hidden twin references: tell famous stories in your own order and words.
- Test files that build a full `Bot` can pass the 120 s test limit when swiss is loaded; call the module
  (glossary, knowledge, word_origins) directly where you can.

## Physics and chemistry facets (task #591)

- `knowledge/school/chem_matter_facets.py`: atomic number (names the element's number), periodic table layout,
  inventor and symbols, balancing equations (why or how), lab spills, chemicals in the eye, why each lab rule,
  rust on pans, stainless and cars (plain "why does iron rust?" stays `school.chemistry.rust`), "is X a physical or
  chemical change?" (a process table where earlier rows win, so "boiling an egg" is cooking), separating a mixture
  by the pair named, atoms, density computed from a mass and a volume, freezing expansion, pot handles and more.
- `knowledge/school/forces_magnets_facets.py`: ice (car or feet), orbits (Moon or satellites), friction by surface,
  treads, cutting and weakening magnets, Earth's field origin and protection (flips are
  `school.earth.magnetic_reversal`, true north is a compare answer), maglev (definitions stay with the glossary
  through `not_qtypes`), magnets in machines, newtons, wet floors.
- Twins are relayed asks ("My kid asked me why...", "...can you explain?", "How do I explain that?") that parse as
  advice, howto or yesno, so a knowledge answer got the context's follow-up ("Do you prefer sweet or tangy?" after
  juice: 0.35, against 0.75 for the same answer without it). Fact entries need `"ask": ""`.
- "Why doesn't a magnet stick to all metals?": the rule first, then the object named, beat leading with the object.
- `swarm eval` compares with today's main: rebase first, or new merges by others show up as your losses.
- The copy gate flagged textbook sentences written from scratch (a worked density example, "the only metal liquid
  at room temperature"); say standard facts in your own order and examples.
- `knowledge/school/heredity_cycles.py`, `adaptation_animals.py`, `life_science_more.py` (task #16): one aspect of a
  life-science topic per entry (inbreeding, twins, nature or nurture, chromosomes, where DNA is, chrysalis length,
  tadpole changes, viceroy mimicry, why polar bears are white, camel humps, taming vs domestication, why animals
  become endangered, clearing land, the Everglades, ducks' feathers, which animals hibernate, Darwin...). Subject
  word plus an aspect group; plain "what is X" stays with the glossary.
- Life-science words are everyday words elsewhere: "adapt" (a time zone, a new home, a recipe), "cut down" (on
  sugar), "reintroduce" (two pets), "wildlife" + "how can I" (a trip), "come from" (a breed's origin), "camel"
  (a coat color). Gate on a biology subject and test those near misses.
- `knowledge/school/history_ancient.py`, `history_inventors.py`, `history_local.py`, `space_aspects.py`,
  `shapes_aspects.py`, `numbers_time_aspects.py` (task #756): one aspect per entry for the history, space, shapes,
  numbers and time topics (rivers and the first cities, mummies, inventors, dating finds, house history, nearest
  black hole, Webb vs Hubble, arches and triangles, which shapes tessellate, a million seconds, time travel).
  `modules/primes.py` answers "is N prime", prime factors and prime lists; arithmetic.py leaves primes to it.
- Twin references are Opus-written, so an Opus agent's natural sentence for a standard fact can match one word for
  word: the copy gate refused 7 freshly written passages of history_ancient.py (task #756). Run `swarm check`
  before submitting and say facts in a less obvious order and voice.
## Physics facets (task #13)

- New answer-first files in `pybot/knowledge/school/`: `color_feelings.py` (which color goes with a feeling or
  idea, 24 rows behind a color-question frame), `sound_facets.py`, `light_facets.py`, `energy_facets.py`
  (energy, electricity and heat; tables for pros/cons per source, "is X renewable" and energy changes in 17
  devices). Glossary terms in `pybot/glossary/physics_more.py`. Probes in `tests/probes_physics.py`;
  `tests/test_physics_facets.py` pins about 120 asks and 35 near misses.
- Before: 55 of 136 probes got the bare fallback and two got a wrong topic ("where does Earth's energy come
  from" got Earth's age, "faster in solids or liquids" got states of matter). Evals: +0.18, +0.02, then +0.28
  dev on the personal-context rows ("My kid asked me why...", "My new apartment is so echoey...").
- What won on those rows: lead with the variable the ask names (a tighter string, the counted seconds, metal vs
  wood), and compute when the ask gives a number (`school.sound.thunder_distance`). Answer functions read
  `turn.text` for that.
- Senses traps: the view blanks the word after "the opposite of" for every topic (word questions), so "opposite
  of red" can't name red in a trigger (`school.colors.opposite_on_wheel` reads the color in its answer
  function); and it blanks "plants" after nuclear/coal/power for every `school.` id. An idiom misfired once:
  "right around the corner" (= soon) fired the sound-diffraction entry, so that entry now needs hearing words.
- Body, health, plants and diet aspects (task #797): `body_health_aspects.py`, `plant_diet_aspects.py` and
  `body_plant_more.py` (stomach growling, digestion time, lungs, muscles, gums, brushing, tetanus, kids' colds,
  roots, seed travel, houseplant watering by plant, yellow or brown leaves, Mediterranean/DASH diets, protein,
  Japanese food). Tests: `tests/test_body_plant_aspects.py`, `tests/test_body_plant_more.py`, each indexing only
  its files. Senses trap: the view blanks "cold"/"colds" in illness phrases ("catch a cold", "getting colds") for
  every `school.` id, so the illness entries there use `health.colds.*` ids.
