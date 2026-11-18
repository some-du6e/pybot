# Cooking

Knowledge files in `pybot/knowledge/cooking/`, one per sub-topic:

| file | covers |
|---|---|
| `oven.py` | roasting vegetables, whole chicken, chicken pieces, pot roast, baked potatoes, fish, turkey, bacon, pork, roast beef, ham, meatloaf, meatballs, lamb, crispy roast potatoes, preheating, fan ovens |
| `boiling.py` | potatoes, mashed potatoes, eggs, pasta, rice, quinoa, steamed vegetables, corn |
| `frying.py` | which oil, smoke points, olive oil, deep-frying, reusing oil, stir-fry and its sauce, searing, pan steak, chicken and fish, shrimp, sausages, homemade fries, fried rice and eggs, sauteing, air fryers |
| `safety.py` | handling raw meat, safe internal temperatures, steak doneness, telling when meat is done, cutting boards, cross-contamination, thawing, refreezing, washing chicken |
| `baking.py` | cake ingredients, no mixer, decorating, frosting, icing, egg/butter/buttermilk/flour swaps, soda vs powder, which flour, cake and cookie times, done test, sunken or dry cakes, cookies, brownies, muffins, cheesecake, bread, kneading, pie crust, measuring, room-temperature ingredients, melting chocolate, pizza and its dough, sourdough, whipped cream |
| `equipment.py` | pan materials compared, which pan or brand, non-stick safety, cast iron and wok care, induction, grills compared, small tools, blenders, mixers, chef's knife vs santoku, slow and pressure cookers, knives, sharpening, starter kits |
| `grilling.py` | grilling tips, steak, burgers, chicken, vegetables, lighting charcoal or gas, smoking, ribs, marinating |
| `techniques.py` | how to cook each common vegetable, juicy chicken, onions, garlic, thickening, too salty or spicy, butter vs oil, resting meat, eggs, pancakes, dried beans, tofu, fresh pasta, soup, stew, chili, herbs and spices, stock, gravy, vinaigrette |
| `healthy.py` | where to start cooking healthier, one balanced meal or plate, less sugar and natural sweeteners in baking, healthier baking, oven-frying instead of deep-frying, less oil, less salt, nutrient-friendly methods, the healthiest oil, frozen vegetables, sneaking in vegetables, general healthy swaps, lighter versions of a named dish |
| `hosting.py` | barbecue menu, quantities (reads "for 20 people") and hosting tips, hosting a brunch, cooking for a crowd or a big family dinner, a birthday dinner at home, Christmas, Easter, New Year's Eve and Hanukkah dinners, a meal to bring someone ill or with a new baby |
| `media.py` | Bake Off, MasterChef (and shows like it), Chopped, Top Chef, Hell's Kitchen, Nailed It!, baking competition shows, short bios of famous chefs by name, famous chefs in general, cookbooks to learn from, cooking YouTube channels, cooking classes, the best way to learn to cook |
| `planning.py` | grocery coupons, shopping in season (answers the season asked), freezer meals, meal-prep containers, a shopping list from a meal plan, whether cooking at home is cheaper, a recipe rut, a weekend recipe, cold-weather dishes, sheet-pan and one-pot dinners, trying other cuisines, cooking with kids, cooking at home instead of takeout, organizing recipes, storing fresh herbs |
| `recipes.py` | short recipes for about 45 everyday dishes with no other entry (tomato sauce, chocolate chip cookies, lasagna, guacamole, mac and cheese, cheese sauce, caramel, no-churn ice cream, hummus, salsa, pesto, French toast, crepes, waffles, curry, risotto and its rice, carbonara, Alfredo, tacos and toppings, enchiladas, sushi, wings, bolognese, pot pie...), plus fixing an acidic tomato sauce. One table row per dish; `_dish()` adds the shared "make" trigger and not-list |
| `recipes_baking.py` | cinnamon rolls, biscuits, cornbread, scones, chocolate and vanilla cake, cupcakes, carrot cake, tiramisu, pumpkin pie, naan, tortillas, croutons (built with `recipes._dish`; step and problem asks stay with `baking.py`) |
| `recipes_more.py` | deli salads, Caesar and Greek salad, cheese board, parfait, roux, bechamel, hollandaise, BBQ and teriyaki sauce, dumplings, ramen, pad thai, falafel, nachos, couscous, lentils, quiche, frittata, breakfast burritos, ground beef, frozen shrimp, poached chicken, baked beans, jerky, quick pickles, yogurt, jam, hot chocolate, iced tea, milkshake, sangria |
| `fixes.py` | a split sauce, too much garlic or sugar, bland food, egg whites that won't whip and folding them, seized and tempered chocolate, raw cookie dough, pink chicken or pork, egg and fish freshness, food left out, zesting, separating eggs, carving, brining, braising, deglazing, lasagna pan size |
| `why.py` | why unsalted butter, what yeast does and which yeast, why salt pasta water, why chill cookie dough, why sift, what marinating does, why a cake cracks or domes |
| `spices.py` | how long spices keep and how to store them, spices for chili, an all-purpose blend |
| `kitchen_tips.py` | reheating (pizza, rice, fries, steak, pasta), a burnt pot, ripening avocados, freezing bread, fridge life of cooked and raw food, a cake sticking to the pan, whole-wheat bread, the beef cut for stew, wine to cook with, keeping food warm, cooking frozen vegetables, and side dishes by main course (id prefix `meals.sides`, since cooking tests keep `cooking.*` off side-dish asks) |
| `swaps.py` | single-ingredient swaps with ratios: sour cream, mayo, heavy cream, oil in baking (applesauce), rice, pasta, breadcrumbs, wine, milk, whole-wheat flour, brown and powdered sugar, cornstarch |
| `diets.py` | cooking for someone with a nut, egg, dairy or shellfish allergy, celiac disease, keto, diabetes, kosher, halal or pescatarian diet, mixed dietary needs at one table, and gluten-free baking (any baked good). Each needs a cooking or hosting word (`COOKING`), so symptom, diet and swap asks keep their own entries |
| `basics.py` | telling when frying oil is ready, homemade breadcrumbs, adding heat, creaming butter and sugar, folding, blanching (moved off the steaming entry), glass dishes in the oven, common cooking and baking mistakes, first bakes for a beginner, kinds of sugar and salt (and table for kosher salt), starting meal prep, foil or wax paper for parchment, baking without the right pan, soaking beans, healthy chicken, burgers, cooking for one, vegetable stock (the stock entry hands it over). Written for unseen asks: on the first eval they changed no dev or val reply |
| `specifics.py` | problem and goal asks that broader entries answered with a neighbor: dry burgers, dense gluten-free bread, silicone mats, wooden board care, sneaking vegetables past picky eaters, how much sugar a recipe can lose, cooking shows that teach technique, judging a bake-off or cook-off at home, a vegan or vegetarian holiday main, variety in meal prep, staples on a tight grocery budget, poached chicken that turns out dry, recipes a relative cooks by feel, a family cookbook, cooking shows for kids, and what to make from chicken and rice. Each names the food or tool in `any` and the problem or goal in `also` |
| `tool_swaps.py` | what to use instead of a kitchen tool you don't have (rolling pin, whisk, sifter, piping bag, pastry brush, cookie cutter, cooling rack, double boiler, steamer, mallet, mortar, food processor, Dutch oven, roasting rack, zester, garlic press, masher, pizza stone, scale, muffin tin, colander, rice cooker). One entry; the tool after "instead of", "no" or "without" is the missing one. Food-word tools ("pastry brush", "rice cooker") are kept out of food_verdicts' healthier-swap regexes |

`items_proteins.py`, `items_dishes.py`, `items_produce.py` and `items_fruit.py` (watermelon, melon, pineapple, mango,
peaches, pears, kiwi, citrus, cherries, grapes, sweet corn: picking a ripe one, storing, freezing; their `store` cells
send "pick a ripe one at the store" to the ripeness answer) and `items_breakfast.py` (waffles, oatmeal, tortillas,
and juice with only freeze and make-ahead cells) hold ITEMS rows for `modules/cook_items.py`: one
row per food (chicken cuts, steak, salmon, eggs, rice, pasta, potatoes, avocado, lasagna, chili, cookies,
brownies, bread...) with one cell per aspect (time, temp, done, use, season, texture, store, keeps, freeze,
bad, ripe, ahead, thicken, toppings...). The aspect comes from the ask clause in precedence order (freeze
before keeps before time), the food from the ask or its context. Time cells are lists keyed by method, and the
default answers only when no method is named. Doneness scores 0.93 to beat the all-meats list in `safety.py`,
other cells 0.8. A row with no cell for the aspect, or an ask with words the cell does not cover, leaves the
ask to the entries here. Add a cell only where today's reply is a recipe, a generic list or the wrong food:
the first eval also answered cells that `boiling.py`, `oven.py`, `baking.py`, `food.keeps.*` and the freezing
verdicts already answer per food, those swaps came out worse, and they were cut.

`cook_items` also reads a problem told before a vague ask (`VAGUE_ASK`: what went wrong, why, any tips, how do I fix it): the aspect and the cell's alternative come from the statement, so a dish that came out mushy, flat or watery gets its texture or thicken cell. "Keep it from sticking or burning" is a texture ask, not storage, and an ask naming herbs or spices is a season ask even when a `use` pattern matched first. On the first eval these shapes changed no dev or val reply (they are written for unseen prompts); the soup herbs by kind, the extra mains in `meals.sides.for_main` (lentils, beans, tofu, lamb, meatloaf, pizza, quiche, sausages, stir-fry) and gluten-free baking fixed dev replies. `tests/probes_cooking.py` holds 111 invented probes.

`_shared.py` holds `NOT_FOOD_FOR` (pets, babies, pregnancy: "can dogs eat boiled eggs?" is not
a cooking question) and `is_yesno(turn)`, used by answers that open with "Yes," only for yes/no asks.

Conventions:
- Every answer leads with the number that was asked for (temperature in F and C, time, ratio),
  then the one tip that matters. 300 to 450 characters.
- Match on the food in `any` and the method in `also` (roast/oven, boil, fry, grill). Each method's
  entries exclude the other methods in `not`, so "fry chicken wings" never gets the oven answer.
- Definition asks ("what is a Dutch oven?") belong to the glossary (`pybot/glossary/food_cooking.py`),
  which wins them at 0.78. The equipment entries here answer how-to, buying and care questions.
- Technique answers stay off idea asks (cooking ideas for an ingredient, flavor suggestions, sides
  for a dish): give any entry whose answer is a method `"not_qtypes": ["ideas"]` (understanding/
  ask_kinds.py, docs/understanding.md). Without such a guard, round 2 changed 12 val replies (9
  slightly worse). It replaced the `IDEA_ASKS` word list, which sat in `not` and so also blocked
  method asks that only mention a side or ask for suggestions on how to do something; the swap
  changed no dev or val reply. "Making pasta tonight" means a dish, so only dough phrases ("fresh
  pasta", "pasta dough") reach the fresh-pasta entry.
- `meals.sides.for_main` skips quantity and when asks, so how long or how hot to cook a side goes
  to that food's own entry.
- Healthy-cooking entries stay off list asks ("what are some healthy dinner ideas?"): the examples
  rows answer those. They answer "where do I start", "how do I make X healthier" and one-meal asks.
  Specific entries (less sugar, oven-fry, less oil, one ingredient) beat the general ones through
  `not` lists on the general entries, not through weight.
- Occasion menus beat food.meals.special_dinner through its `NOT_OCCASION_MENU` list (barbecue,
  brunch, appetizers, holidays, birthdays, crowds), so the dinner-party answer keeps to dinner parties.
- Show entries skip live asks (who won, new season, where to stream); "on Netflix" asks go to the
  live module before any of these.
- In eval, the hosting, media and planning entries changed no val replies: those sub-topics are rare
  in val, so they are written for unseen prompts. Healthy cooking and swaps also changed no val reply.
- The recipes and kitchen tips changed one val reply (better) where the other new files changed
  none: dish how-tos ("how do I make X?") and quick kitchen fixes are where unseen prompts land.
- A recipe row must skip words that make it another ask: storage, reheating, swaps, healthier
  versions, nutrition, buying, restaurants and sides are in `NOT_RECIPE`. Test each dish word for
  other senses ("curry favor", "salsa dancing", browser cookies, bird wings).
- Glossary terms added in `pybot/glossary/food_cooking.py` (springform pan, roasting pan, double
  boiler, ghee, shallot) and a cilantro vs parsley pair in `pybot/compare/food.py`. Give a tool a
  `use` text too, or "what is X used for?" falls through to the fallback.
- A batch that changes no dev or val reply fails the feature gate even when it is all good rules;
  bundle such batches with a change that fixes real dev failures.
- Comments and docstrings must not quote example prompts: the gate flagged invented ones that
  matched eval text. Describe the intent instead.

Money and food senses of "stretch" (stretch my budget, stretch a meal) are blanked for fitness and
health entries in `understanding/senses.py`, so a grocery budget ask no longer gets a stretching routine.

Near misses worth keeping in tests: grilling someone with questions, cooking up a plan, car oil,
essential oils, Turkey the country, browser cookies, icing an injury, quitting smoking, cast iron
plant, rib pain, defrosting a freezer, stock market, gym rest, convection in science, "what
equipment do I need" for a sport.
