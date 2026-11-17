# Family

Answers live in `pybot/knowledge/family/`, one file per sub-topic:

- `relationships.py`: siblings, parents, grandparents, in-laws, step-family, divorce, visits, grief.
- `parenting.py`: allowance, phones, chores, discipline, tantrums, sleep, picky eaters, school, big talks.
- `celebrations.py`: anniversary gift by year (`GIFTS`, `anniversary_year()`), retirements, showers,
  engagements, weddings, holiday hosting, Mother's/Father's/Grandparents Day, big birthdays, reunions.
- `heritage.py`: genealogy, family trees, old photos, heirlooms, recording stories, culture, values.
- `household.py`: family calendar, meetings, quality time, game night, photo-shoot ideas, emergency plan.
- `lists.py`, `lists_occasions.py`, `lists_life.py`: `LISTS` rows for the examples module
  (activities by season and setting, games, books, questions; traditions, celebrations, parties
  and gifts; family roles, rules, grandparent names, parenting).
- `pybot/glossary/family.py`: relatives (aunt, niece, great-aunt, cousin once removed), heraldry
  (coat of arms, family crest, motto), family dynamics, twins, leave types, family therapy.
- `words.py`: shared trigger groups (KIDS, PARENTS, GRAND, SIB, STEP, INLAW, RELATIVES, FAMILY).
  `normalize()` keeps possessives attached ("grandma's"), so the groups include the "'s" forms.

## What we learned

- List asks ("What are some ...") go to the examples module at 0.72+, above most knowledge
  entries (0.5 to 0.7). A narrow list row beats the general rows in `lists/family_pets.py` only
  with more content words in the matched phrase or more `also` groups; when it can only tie, it
  carries `weight: 0.03`. Before this, Thanksgiving traditions got the Christmas list, reunion
  activities got generic family activities, and "outdoor activities with my kids" got kids' sports.
- Perspective matters: "my brother and I fight" is a sibling asking, "my kids fight" is a parent.
  `family.siblings.fighting` picks its text from the wording (parent side, causes, jealousy,
  "is it normal", or how to get along), and `family.new_baby_sibling` answers the older child
  while `family.parenting.new_sibling` answers the parent.
- Kid-centric lists lose when the asker may be an adult: a "things to do with my sister" row
  (forts, LEGO) made a val reply worse than `family.siblings.bond` (lunches, trips, a class), so
  sibling activity asks stay with the knowledge entry.
- `tradition*` also matches "traditional"; write `tradition`, `traditions` when foods are a risk.
- A broad row on "celebrations" or "holidays" hijacked "ideas for family celebrations" (a surprise
  party) and "family traditions around the holidays"; such rows need the exact phrase and `not`s.
- To find which row moves a hidden val reply, filter rows out with a temporary
  `LISTS = [r for r in LISTS if r["id"] not in _OFF]` and re-run `swarm eval` (judgments are
  cached, so each run takes about a minute).
- Outfit asks for family photos belong to `fashion.occasion.photos`; pets in a family belong to Pets.
- Shared news with no question ("My sister just had a baby!", "I have a lot of cousins") goes to
  `pybot/modules/family_news.py` (0.85, 0.78 for "big family" statements): a reaction, one useful
  point and a follow-up question, with the relative echoed from the user's words ("your sister ...
  her"). It stays quiet on asks, stated needs ("...and I need a dress"), worries ("dreading it")
  and pets, so knowledge entries answer those.
- `pybot/modules/family_relations.py` (0.9) works out birth order from the siblings the user lists
  ("an older brother and a younger sister") and names a relative from a chain ("my mother's
  sister's son", "the daughter of my great-uncle") by counting generations up to the shared
  ancestor and down again; spouses at either end give in-laws. A parent's child may be the user's
  own parent or the user, and the reply says so.
