# Food

Knowledge files in `pybot/knowledge/food/`, one per sub-topic:

| file | covers |
|---|---|
| `cuisines.py` | about 45 cuisines by adjective (Thai, Peruvian, Cajun, Middle Eastern...): dishes, desserts and breakfast for each, flavors and spice level for 30 (`FLAVORS`), mild picks for Thai, Indian, Korean, Mexican and Chinese (`MILD`); types of cuisine; the most popular cuisine |
| `desserts.py` | desserts for an occasion or need (Christmas, Thanksgiving, Halloween, Easter, romantic, no-bake, vegan, crowd, summer, kids, healthy, quick, chocolate, fruit), birthday and wedding cakes, Christmas cookies, pies, ice cream flavors and toppings |
| `meals.py` | one idea for a singular ask ("a simple breakfast idea": one dish and how to make it), breakfast and brunch, quick/budget/healthy meal ideas, date-night and dinner-party menus, ideas for one ingredient ("what can I make with ground beef / overripe bananas"), vegetarian and vegan mains, soups (sick, winter), salads and dressings, sandwiches, pasta, pizza, party food, potlucks, picnics |
| `drinks.py` | juice (healthy ones), tea by need (sleep, stomach, sore throat, energy, green tea), smoothies (protein, green), coffee drinks, mocktails, cocktails, wine pairing and styles, beer styles, hot and summer drinks, soda swaps |
| `snacks.py` | snacks by occasion (party, movie night, late night, protein, kids, travel, sweet, salty), healthy snacks, popcorn, nuts |
| `eating_out.py` | how eateries differ (`PLACES`: bistro, brasserie, diner, café, pub, gastropub, trattoria, izakaya... composed into "A is ..., while B is ..."), types of restaurants, tipping in the US, fine-dining basics |
| `facts.py` | where about 45 foods come from or who invented them (pizza, sushi, the sandwich, potatoes...), the hottest pepper, saffron, the most eaten meat, fruit and drink |
| `favorites.py` | the bot's own pick when asked "what's your favorite cuisine / dessert / fruit", "do you like spicy food?" |
| `groceries.py` | saving on groceries: the general plan, store brands, unit prices, what to buy in bulk, cheap staples and cheap healthy foods, loyalty cards, best day to shop, online orders, discount grocers, impulse buys, a monthly budget (coupons and in-season produce are in `cooking/planning.py`) |
| `labels.py` | nutrition labels, % Daily Value, added sugar (a day's limit, its other names, cutting back), sodium |
| `portions.py` | hand guide and plate method, pasta and rice per person, meat per person, fruit and veg a day, protein a day |
| `nutrition.py` | eating healthier: where to start, eat more / less of, clean eating, healthy fats, whole grains, fiber, protein sources, less meat, organic, meals a day, counting calories, staying full, pantry staples, healthiest fruits and vegetables |
| `storage.py` | fridge or counter, keeping produce fresh, potatoes and onions, bananas, freezer times and freezer burn, past the date, what freezes, canned food, mold, food waste, the four food safety steps |
| `eating_out_tips.py` | choosing where to eat, as the pool asks it ("I'm looking for a place to eat. <ask>?"): finding a good restaurant, good signs and red flags, a date spot, with kids, with a group, reservations, buffets, eating out cheaply, vegetarian-friendly cuisines, reading reviews; live asks ("near me", "tonight") stay with the live module |
| `pairings.py` | drinks to have with a food (pizza, burgers, tacos, sushi, curry, barbecue, Chinese, steak, seafood, dessert, brunch, pasta); needs a drink word, so "what goes well with pasta?" stays a sides ask; wine asks stay with `food.drinks.wine` |
| `keeping.py` | how long about 30 foods keep (milk, cheese, butter, berries, greens, bread, salsa, dips, wine, condiments, tofu, fruit and veg, nuts, flour, pizza, cake), one entry per `KEEPS` row; leftovers and raw meat stay with `cooking/kitchen_tips.py` |
| `verdict_foods.py` | rows for `pybot/modules/food_verdicts.py` (no ENTRIES), plus `SWAPS`, healthier alternatives to chips, ice cream, candy, chocolate, donuts, bacon, sugary cereal, white bread, energy drinks, instant noodles and pizza |
| `nutrient_amounts.py` | calories, protein, carbs, sugar, fiber, fat (and caffeine, sodium, vitamin C) per serving for about 60 foods, for the same module |
| `meal_asks.py`, `kitchen_asks.py` | aspects the dev topics' twins ask, each gated on the food word plus an ask-side word: breakfast without eggs, quick dinners on a tired night, lunch beyond sandwiches or with no fridge, hiking and desk snacks, first sushi order, smoothie without banana or made ahead, juicer combos, tender stir-fry meat, burger grill times, flare-ups, hot chocolate from scratch, cutting a mango, pineapple, avocado, watermelon or pomegranate. "waffle iron" can't be a food trigger: senses.py hides "iron" after "waffle" from `food.` ids |
| `dish_ideas.py` | options for one dish: muffin flavors, pasta, steak, fish and chicken sauces, waffle and French toast toppings, taco, quesadilla and omelet fillings, kinds of stew and curry, frosting flavors, brownie add-ins, cheesecake and baked potato toppings, mashed potato, grilled cheese and rice upgrades, hummus pairings, which fish to cook. Each row needs the dish and a facet word and has `qtypes` for option asks (docs/understanding.md), so how-to, how-long, why and yes/no asks stay with the cooking entries; weight 0.12 beats the dish's recipe entry and the general examples lists. A bare "ideas" is no facet (after a dish it asks for tips), "<dish> ideas" is. One val reply changed, better |
| `aspect_gaps.py` | second asks about the dev topics (hot chocolate from scratch, coupon sources, sangria, onion soup, cake made ahead...), from #824 |
| `breakfast_asks.py` | breakfast with a need: on the go, keeps you full, bored of the same one, savory, low carb, for a crowd is in `everyday_more.py` |
| `choice_asks.py` | corn or flour tortillas and which is lighter, coq au vin and bourguignon wine, is a juicer worth it, juice without one, does meal planning save money and how to plan on a budget, gazpacho |
| `everyday_more.py` | cold-pressed juice, smoothie without a blender, healthier frozen pizza, microwave meals, spiciest cuisines, digital or paper coupons, cocoa bombs, breakfast for a crowd, high-protein bars, tempeh |

Definitions ("what is a bistro / moussaka / pavlova / horchata?") are in `pybot/glossary/food_world.py`:
about 200 eateries, dining terms, world dishes, desserts and drinks. Names with a common second meaning
(mole, cobbler, madeleine, blondie, mimosa, margarita, chai, mocha, port, bratwurst) carry `sense` words,
so "what is a mole on my skin?" stays quiet.

`_shared.py` holds `PICKS` (words that make a food word an ask for names or ideas), `HOWTO`
(how-to and problem words, which belong to `pybot/knowledge/cooking/`), `NOT_FOOD_FOR` (pets,
babies, pregnancy; "a baby shower" still matches) and `first(turn, rows, default)`.

## Living next to the examples module

`pybot/knowledge/lists/food_more.py` adds narrower list rows: soft drinks, exotic fruits, burger and
pancake toppings, fast food chains, sauces and hot sauces (weight 0.05 over `meals.dips`, whose `sauce*`
answers with dips), sushi rolls, fish to eat, rice and apple varieties, candy, chip flavors, crunchy snacks.
Cravings ("I'm craving something spicy / savory / cheesy / sour") are rows there too, so a craving gets
ideas instead of the health fallback's tips for resisting it. Keep weak qualifiers out of their triggers: "different fruits to try" took the exotic-fruit list and "eat
less fast food" the chains list until their `not` lists covered cutting back (2 val replies got worse).

`pybot/knowledge/lists/food.py` and `lists/ideas.py` (examples module, 0.72 on list asks, priority 2)
already answer plain list asks: popular desserts, types of tea, breakfast foods, quick dinners. So:

- General entries here that repeat an examples row carry `"weight": -0.1`. They answer only the
  phrasings examples misses ("what's Greek food like?", "what should I order at an Indian place?")
  and never fight it on a plain list ask.
- Narrow entries carry `+0.16`: the ask has an occasion or need word (`also` = the category) and
  the answer fits it better than a general list ("tea for a sore throat", "movie night snacks",
  "Italian desserts", "a typical French breakfast", "Christmas desserts").
- New cuisine? Add a row to `CUISINES`. If `lists/food.py` gets a row for it, add the key to
  `COVERED` so the dishes entry yields.

Origin entries carry +0.2 because the glossary reads "what is the origin of sushi?" as a definition ask.
Singular idea asks ("a quick dinner idea") get one dish with a method (+0.16); plural ones ("dinner ideas")
stay with the examples lists.

On dev the general entries changed almost nothing; the gains came from the gaps (more cuisines,
cuisine desserts and breakfasts, wine pairing, tipping, ingredient ideas, favorites, place
comparisons), where main answered with a generic topic fallback.

Near misses worth keeping in tests: languages ("learning Spanish", "French phrases"), German
shepherds and pet food, browser cookies, tipping points, pie charts, Thai massage, Russian twists,
treating acne or a fever, "what should I eat before a marathon / with the flu", "a cold winter
night" (not a cold), and outfit questions for dinner parties and fancy restaurants (Fashion).

## "Is X healthy?" (`pybot/modules/food_verdicts.py`)

65 food rows (267 names) with a verdict kind (good, usually, in moderation, limit, depends) and a text with numbers.
It answers only when the food is what the ask judges: "Are eggs good for you?", "Is it bad to drink soda
every day?", "I love cheese, but is it bad for me?" (one food in the rest of the message), "I heard bananas
are fattening. Is that true?", "How healthy is sushi?" and "What's the healthiest bread?" (a `best` text).
Openers follow polarity: "Yes," to "Are eggs healthy?", "No," to "Are eggs bad for you?". Score 0.8, so a
topical entry that matched "good for" (fridge life on "Is salmon good for you?") no longer wins. It stays
quiet on comparisons (compare module), timing asks ("at night", "before a workout"), freshness, pets,
babies, pregnancy and medical conditions. A row with `yesno` False (bread) leaves yes/no asks to its
verdict cell in `pybot/topics/verdicts/food_health.py`.

The same module answers healthier alternatives ("What's a healthier alternative to chips?", "I love ice
cream. Is there a lighter option?", the food taken from the rest of the message) from `SWAPS`, and nutrient
amounts ("How much protein is in an egg?", "Do bananas have a lot of sugar?") from `nutrient_amounts.py`,
leading with the nutrient asked. Modifiers before a food are matched lazily so "diet soda" never reads as
"diet" + soda.

Evals (2026-11-16): the first batch moved dev +0.01 and val +0.31 (5 val replies changed). Swaps, keeping
times and nutrient amounts changed no val reply and only one dev reply (pizza, +0.05): they are for unseen
phrasings, and the gate needs a dev or val gain to take them, so bundle such tables with a real fix.

The eating-out tips moved val +0.11 with a single reply: before them, every "I'm looking for a place to eat."
ask except a comparison or a list got the same restaurant-types fallback.

`pybot/knowledge/lists/food_kinds.py` holds "popular kinds of X" rows that had none: hot chocolate, granola and snack bars (the cereals row skips bars), protein bars, chocolate, doughnuts, dumplings, potato chips, milk and noodles (the pasta row no longer takes "noodles"). Each skips making and baking words, so recipe asks stay with the cooking entries.

## Twin aspects (#650, 2026-11-18)

`food/snack_lunch_shop.py`, `sweets_drinks.py`, `topic_aspects.py` and `everyday_asks.py` answer the other
sides of the dev Food topics (a fix, a pick, a verdict or a comparison) that used to fall back or lose to a
broad list. To beat `food.desserts.occasion` (0.83) and the cuisine sweets cells (0.85) an entry needs the
food word in `any`, two `also` groups (what it is about, and the ask) and weight 0.15 to 0.2. One entry per
family with a `first(turn, table, default)` answer generalizes better than one entry per item: the fruit
dessert, tea steeping, toast topping, bistro and breakfast-by-country entries pick the row the message names.
Test new entries on a private Knowledge loaded with just your file (see `tests/test_food_sweets_drinks.py`).
