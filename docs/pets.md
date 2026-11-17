# Pets

Where pet replies come from, in the order the arbiter usually ranks them:

- `pybot/compare/travel_transport.py`: X-vs-Y pairs (cat or dog, harness or collar), 0.78 to 0.82.
- `pybot/knowledge/pets/`: knowledge entries, 0.57 to 0.92. Dogs are in `dog_behavior.py`
  (training and problems), `dog_health.py` (care, health, fleas, vet prep), `dog_food.py` (feeding
  schedules, "can my dog eat X") and `dog_life.py` (getting a dog, services, exercise, weight, old
  age). Cats are in `cats.py`.
- `pybot/knowledge/pets/pet_food.py` and `pet_toys.py`: cat and dog food and toy asks with a
  specific angle (grain-free, raw, homemade, switching, labels, ingredients to avoid, organic,
  fresh delivery, eco, supplements, picky, sensitive stomach; tough chewers, safe chews, toys to
  avoid, DIY, puzzle toys, catnip, lasers, scratching posts, cat trees), 0.67 to 0.87. Each answer
  has a cat, dog and generic wording (`by_species`), and OTHER_PETS (`words.py`) vetoes "pet food
  for my hamster". Weights sit just above pet_species' cat cells (0.70 when the ask names the cat).
  They moved 0 dev and 2 val replies (val +0.05): these shapes are rare in dev and val.
- `pybot/knowledge/pets/cat_gear.py`: the cat side of `dog_gear.py` (litter brands and odor, box
  types, self-cleaning boxes, carriers and carrier training, fountains and drinking more, harness
  walks, beds, bowls, feeders, cameras, trackers, cat flaps). Product asks need a SHOP word, and
  litter box problems ("stopped using it") stay with `cats.py`. Before it, "a good brand of cat
  litter" got cat food brands (pet_species reads "brand" first and finds no product).
- `pet_feeding.py`: how to feed (cat food for dogs, wet plus dry, free-feeding, meal times, always
  hungry, storage, the same food daily), food for a condition (kidney, urinary, diabetes,
  pancreatitis, liver, heart, thyroid: the vet diets), breed size, coat, teeth, protein, pregnancy,
  budget, and "pet food" asks naming no species. `pets.food.recommend` returns "" for cats and for
  dog brand asks: its triggers match two or three at once and would beat the brand cells.
- `pet_vet.py` (dental cleanings, vet costs, emergencies, questions for the vet), `dog_problems.py`
  (noise fear, cat and dog together, adult house soiling), `adoption.py` (why adopt from a
  shelter), `cat_care.py` (cat vet prep), `pet_outings.py` (daycare, pet-friendly restaurants and
  hotels).
- `pybot/knowledge/lists/family_pets.py`: "popular X" lists for the examples module (breeds,
  brands, toys, supplies), about 0.54 to 0.64.
- `pybot/topics/home_life.py` and `pets_worries.py`: fallback topic rows (0.05), one tip per
  subtopic for any species.
- `pybot/modules/pet_species.py`: species x aspect table, cells in
  `pybot/knowledge/pets/species_*.py` (cats and kittens, small mammals, birds and chickens, fish,
  reptiles, horses), 0.62 to 0.70. The species can be anywhere in the message; the aspect
  (food, housing, lifespan, vet, grooming, toxic foods, left alone...) comes from the ask, or from
  the context when the ask is bare or defers ("What should I do?", "Should I be worried?").
  Missing aspects fall back along FALLBACK, then to the parent row (kitten -> cat, budgie ->
  bird). Dogs have only two cells (a trip without the dog, food brands), and a "" cell on the
  cat row leaves an ask to the entries and lists that answer it (illness signs, senior health,
  litter box, scratching).
- Brand asks ("What's a good brand?") lead with brand names; the product comes from the context,
  and gear (crates, litter, carriers) gets no food answer. Brand-first beat the AAFCO-first
  wording on dev (0.80 -> 0.85), and a cat vet-visit cell beat the generic one (0.78 -> 0.92).

Notes:

- Knowledge phrases match whole words only: "dog" misses "dogs" and "dog's". Use the groups in
  `pybot/knowledge/pets/words.py` (DOG, PUPPY, CAT, PET, NOT_DOG), which list plurals,
  possessives, breeds and the dog phrasings of "lab" ("my lab", "black lab"; bare "lab" is also a
  laboratory).
- Give every entry an `ask` (its follow-up question, or "" for none). Without one, the reply gets
  the fallback topic's question, usually `pets.general`'s "What kind of pet do you have?", after
  the user has just said "my dog".
- Human-advice entries outrank the pet fallback rows and hijack pet messages: gym exercise
  ("how much exercise does a husky need"), sleep hours ("how many hours do cats sleep"), dental
  care (fluoride toothpaste, which is wrong for dogs), stress, weight loss, motion sickness, bath
  frequency. A pet entry with an `also` pet group fixes it; for other modules' scores (compare
  0.78, transport_modes 0.68 to 0.76) a second `also` group or `weight` does.
- `understanding/senses.py` blanks "dog" in idioms for pets topics ("dog tired", "sick as a dog",
  "hot dogs"), but not "my dogs tired" or "top dog food".
- Dev and val Pets prompts are mostly adoption, choosing a pet, food brands, toys and vet visits,
  so dog problem entries move them little (task #44: 4 dev and 4 val replies changed); they are
  for gold and unseen chat.
- Species names that are also food, pests, wild animals or gadgets (chicken, fish, bird, rat,
  mouse, snake) count only with a keeping cue ("my", "pet", a cage, a tank, a coop), and `anti`
  words veto them ("cook", "recipe"; "trap"; "feeder"). Keep near misses in
  `tests/test_pet_species.py` when adding names.
- "Can my rabbit eat X?" picks the toxic cell when it names X and the treats cell does not
  recommend it, so name the main foods to avoid in both cells.
- The `pet` row (`species_pets.py`) answers "pet" with no species named: costs, vacations and
  sitters, vet frequency and choosing a vet, microchips, insurance, fostering, pet-proofing, older
  pets, treats, allergies, apartments, signs of a happy pet, exercise. For every species but dogs,
  the ANY_PET asks borrow it ("a sitter for my rabbit"). Its "" cells keep the dev shapes on their
  lists (benefits, breeds, toys, food, grooming products, and "which pet?" with no constraint, which
  the fallback row answers at 0.90 on dev).
- Which-pet asks (choosing, good_pet, consider, ready) are refined by who the pet is for (`_REFINE`):
  a constraint in the ask first, then one anywhere in the message, in priority order (allergies, kids,
  seniors, apartment, busy, budget, first-timer), then kids when "my son/our kids" appears. Without
  this, every "I travel a lot / live in an apartment / am on a budget. What pet?" got the generic
  fallback. Merged at val +0.15 (task #53).
- Adoption is split into one aspect per ask: fee, where to adopt, questions for the shelter, the
  process ("How does it work?" after an adoption context), readiness and what to consider. Dogs
  borrow these cells too (`ADOPTION`); no dog entry covers them. The catch-all `adopt` stays "": a
  single process cell for every adoption ask lost a val reply earlier.
- Knowledge entries take four adoption asks the cells missed (task #598, eval dev +0.15, val +0.06):
  what to bring and which papers (`adoption_day.py`, "what" asks only, so "Should I bring my dog to
  meet him?" passes), how long adopting takes or whether the pet goes home that day (same file),
  rescues for a named breed (`breed_rescue.py`, needs a breed name, so "Where can I adopt a dog?"
  stays with adopt_where; asks in breed-rescue words like "breed-specific" or "purebred" go to
  `pets.adopt.breed_rescue` in `pet_fit.py`, which scored higher on dev), and a grown pet for an
  older owner (`older_owner.py`, needs
  a choosing phrase, so health asks about grandma's old dog pass; the older-pet-or-puppy choice is
  `pets.senior.older_pet_for_elderly` in `pet_senior.py`).
- "What kind of toys/cage/food" is not a breeds ask (`_NOT_BREED`), and "What fish are good for
  beginners?" is (the fish breeds cell lists beginner species).
- Bisecting the pet row on val (blank half the cells, eval, repeat) took four evals and found
  the one cell that lost; most cells fire on no val prompt and are there for unseen chat.
- When the ask defers ("Any tips?"), the aspect comes from the last context clause that names one,
  read earliest-first: "We just moved and need a vet" -> choosing a vet, "how often to clean his
  cage" -> cleaning. Taking the last-matching aspect instead ("cage") lost a val reply.
- Which path answers val Pets prompts (ablations on 2026-11-17, one path off at a time): pet_species
  5 (all better with it), pets knowledge entries 8 (7 better), pets examples lists 4 (3 better),
  pets fallback tips 7 (4 better, 2 worse than the ask-for-details reply). Bisecting the 30 fallback
  topics (6 evals) put 2 of those on `pets.food` and 1 on `pets.vet_visit`; the feeding and vet
  files above then won one of them (val +0.11). Shapes probed and added for unseen chat (cat gear,
  adoption benefits, dog problems, outings, spaying) moved no dev or val reply.
- pet_species treats "I'm having issues/problems/trouble with my cat. <problem>" and asks like "What
  age is best?" or "What's healthy?" as bare, so the aspect comes from the other sentence (before,
  the opener was the ask and nothing answered). `spay` is its own aspect (cat, rabbit cells; other
  rows fall back to `vet`), and dogs borrow the pet row's `groomer` cell.
- Bisecting the 43 pets examples lists (6 evals) found `pets.dog_food` ("healthy options": a
  complete food plus people-food extras) answering a val ask that does better with brands: keeping
  only health words in its second group sent "best/good dog food" to `pets.food.recommend` (val
  +0.135, dev unchanged). Letting an adoption context answer process asks for every species
  ("I want to adopt a cat. Where should I start?" -> adoption process) changed 4 val replies, 3
  worse: those asks want care advice, so only the generic pet row and fostering take it.
- Bisecting the 203 pets knowledge entries (7 evals) found `pets.dogs.getting_old` (slower pace,
  graying muzzle) answering two val asks about older dogs, one worse than the fallback. It now
  vetoes one-topic words (`_ONE_ASK`) and `dog_senior.py` answers those asks (end of life, night-time
  confusion, hearing and sight, mobility and comfort, exercise; health problems are
  `pets.dogs.senior_health`): val +0.113, both replies better. A broad entry with two `also`
  groups (0.69+) swallows every specific ask that shares its words, so give each ask its own entry.
- Shapes absent from dev and val (task #346, 2026-11-17, 6 evals, 0 dev and 0 val replies changed):
  cat behavior (biting, hissing, shyness, being held, bonding, counters, settling in), cats fighting
  and cat-to-cat introductions, cat symptoms (sneezing, eyes, ears, hair loss, dandruff, thirst,
  straining, diarrhea, constipation, limping, weight loss, heat, pregnancy, a new baby, essential oils,
  an eaten lily), litter cleaning and setup, collars, and generic "my pet" food and vet asks (fasting
  before blood work, spay recovery, fiber, grocery or USA-made food, vet fear, what to bring). Dev has
  one cat symptom ask ("acting weird") and val none, so work on these cannot pass the feature gate by
  itself. Main's wrong answers to them, and the split-aspect design that fixed them, are in task #396.
- Removing every `pets.*` fallback topic changes 15 dev and 8 val replies (val: 7 worse, 1 better),
  mostly through the follow-up question other answers borrow from the topic; only 4 dev prompts take a
  fallback tip as the answer, and those score 0.85 to 0.91, so val's Pets losses are not on those rows.
- Human-advice rows answering pet asks (task #259): `pet_wellbeing.py` answers stress, separation
  anxiety, teeth and bad breath, sleep hours, car sickness, sneezing, cat itching, noise fear, fleas in
  the house, first aid kits and disaster plans for cats, small pets, birds and "my pet" (`for_kind`
  words each answer for the species named; dogs keep their own entries). health.stress, dental,
  immune, cuts_burns and hydration (`topics/food_health.py` PETS), sleep.hours_needed and the health
  `_shared.PETS` group veto pet words. `pet_people.py` answers asks about people and animals (a child
  scared of dogs, shelter volunteering, therapy and support animals). pet_species counts "I have a
  fish/bird" as keeping one. Senses rows stop CAT scans, Cat 6 cables, the cat-cow pose and cooked
  rabbit from picking pets rows. The vetoes and these entries moved 0 dev and 0 val replies; the val
  win (+0.139, 281b0bf4) came from probing 60 dev-style Pets prompts and answering the 9 that reached a
  fallback row (food ingredients, cat collars and fleas, home prep for an adopted pet, rescue vs
  shelter, dog alone, dog hikes). Keeping only fallback-module replies from such a probe is the
  cheapest way to find val's Pets gaps, but three more rounds (task #459) moved nothing.
- Val bisection of the pets fallback rows (task #373, main 2f84d5a, 6 evals; blank ids in
  `fallback.propose`, keep `topic()`). Blanking every `pets.*` tip changes 5 val replies (1 better, 4
  worse). The judge is deterministic, so one prompt always moves val by the same amount: use that to
  halve two searches in one eval. Located: `pets.dog_training` (-0.111 pp when blanked),
  `pets.choosing` (-0.118) and `pets.loss` (-0.120); the brief's food and general hits were not
  rechecked. house_training, barking, weight, safety, travel, introductions, names, toys,
  cat_behavior, for_older_owner, fish, small_pets, birds, toxic_food, fear and heat hold none.
- Those three prompts are generic shapes the tips already answer well (about 0.7 each). Specific
  entries for 23 dog training shapes (won't listen, distracted outdoors, only works for treats,
  clicker, rewards, shock or prong collars, session length, too old to train, hyper, guests, sudden
  behavior change, vet fear, stealing, couch, leave it, learning a name, online courses, potty at
  night, potty timeline, pads, dog doors, excitement peeing, kids) and 8 loss shapes (telling kids,
  when to euthanize, another pet, memorials, a grieving pet left behind, aftercare, guilt, what to
  say to a friend) changed 0 dev and 0 val replies. So did a module replacing the `pets.general`
  tip with a clarifying question (owners, non-owners, sharing, off-topic list asks), so the val
  reply that improved when the tips were blanked is a care ask or sits on `pets.food`.
- Wrong-topic answers seen on main while probing (no dev or val prompt): "put her to sleep" (a cat's
  euthanasia) gets pet_species `cat.sleep`; "We had to put our cat down and the house feels empty"
  gets `home.moving.empty_place`; "How do I teach my dog his name?" gets the education lesson-plan
  entry; "My cat brings dead mice inside" gets `home.pests`; and the split phrasings "put my dog to
  sleep" and "put our cat down" match no `pets.loss` trigger.
- Body language and quirks (task #408) are in `pybot/knowledge/pets/pet_signals.py`: head tilts (and the
  tilt with stumbling or ear scratching that needs a vet; rabbits always), tails, ears, belly, licking,
  staring, following, zoomies, circling, kicking grass, rolling, kneading, purring, slow blinks, prey
  gifts, boxes, petting bites, hiding, happy and upset signs. `_say` words each answer for the species and
  answers "Is it normal...?" with a direct yes (or "Not usually." for vet signs). Cat entries weigh in at
  0.72, just over pet_species' 0.70 cells. They moved 0 dev and 0 val replies (no such asks in either set).
- Fallback rows with bare trigger words steal other areas' asks: `pets.vet_visit` took people's "check-up,
  what vaccinations do I need?" (dev 0.02) until it needed a pet word, and the seasons primer took every
  "tilt" until `school.earth_tilt` needed an Earth word. `popular_pets.py` answers "popular types of pets"
  and "pets people adopt from shelters" with species; breed lists lost those (0.75, 0.80).
