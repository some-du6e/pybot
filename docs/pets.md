# Pets

Where pet replies come from, in the order the arbiter usually ranks them:

- `pybot/compare/travel_transport.py`: X-vs-Y pairs (cat or dog, harness or collar), 0.78 to 0.82.
- `pybot/knowledge/pets/`: knowledge entries, 0.57 to 0.92. Dogs are in `dog_behavior.py`
  (training and problems), `dog_health.py` (care, health, fleas, vet prep), `dog_food.py` (feeding
  schedules, "can my dog eat X") and `dog_life.py` (getting a dog, services, exercise, weight, old
  age). Cats are in `cats.py`.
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
  bird). Dogs have no cells, and a "" cell on the cat row leaves an ask to the entries and lists
  that answer it (illness signs, senior health, litter box, scratching, vet visits).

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
