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
| `swaps.py` | single-ingredient swaps with ratios: sour cream, mayo, heavy cream, oil in baking (applesauce), rice, pasta, breadcrumbs, wine, milk, whole-wheat flour, brown and powdered sugar, cornstarch |

`_shared.py` holds `NOT_FOOD_FOR` (pets, babies, pregnancy: "can dogs eat boiled eggs?" is not
a cooking question) and `is_yesno(turn)`, used by answers that open with "Yes," only for yes/no asks.

Conventions:
- Every answer leads with the number that was asked for (temperature in F and C, time, ratio),
  then the one tip that matters. 300 to 450 characters.
- Match on the food in `any` and the method in `also` (roast/oven, boil, fry, grill). Each method's
  entries exclude the other methods in `not`, so "fry chicken wings" never gets the oven answer.
- Definition asks ("what is a Dutch oven?") belong to the glossary (`pybot/glossary/food_cooking.py`),
  which wins them at 0.78. The equipment entries here answer how-to, buying and care questions.
- Technique answers stay off idea asks ("any ideas for cooking with spinach?", "muffin flavor
  suggestions?", "what sides go with chili?"): add `IDEA_ASKS` from `_shared.py` to the `not`
  list of any entry whose answer is a method. Without it, round 2 changed 12 val replies (9 slightly
  worse); with it, none. "Making pasta tonight" means a dish, so only dough phrases ("fresh pasta",
  "pasta dough") reach the fresh-pasta entry.
- Healthy-cooking entries stay off list asks ("what are some healthy dinner ideas?"): the examples
  rows answer those. They answer "where do I start", "how do I make X healthier" and one-meal asks.
  Specific entries (less sugar, oven-fry, less oil, one ingredient) beat the general ones through
  `not` lists on the general entries, not through weight.
- Comments and docstrings must not quote example prompts: the gate flagged invented ones that
  matched eval text. Describe the intent instead.

Near misses worth keeping in tests: grilling someone with questions, cooking up a plan, car oil,
essential oils, Turkey the country, browser cookies, icing an injury, quitting smoking, cast iron
plant, rib pain, defrosting a freezer, stock market, gym rest, convection in science, "what
equipment do I need" for a sport.
