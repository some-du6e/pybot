# Family

Answers live in `pybot/knowledge/family/`, one file per sub-topic:

- `relationships.py`: siblings, parents, grandparents, in-laws, step-family, divorce, visits, grief.
- `parenting.py`: allowance, phones, chores, discipline, tantrums, sleep, picky eaters, school, big talks.
- `celebrations.py`: anniversary gift by year (`GIFTS`, `anniversary_year()`), retirements, showers,
  engagements, weddings, holiday hosting, Mother's/Father's/Grandparents Day, big birthdays, reunions.
- `heritage.py`: genealogy, family trees, old photos, heirlooms, recording stories, culture, values.
- `household.py`: family calendar, meetings, quality time, game night, photo-shoot ideas, emergency plan.
- `lists.py`: `LISTS` rows for the examples module (indoor/outdoor/summer activities, reunion
  activities, Thanksgiving and birthday traditions, game night, dinner questions, grandparent gifts).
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
- Outfit asks for family photos belong to `fashion.occasion.photos`; pets in a family belong to Pets.
- Shared news with no question ("My sister just had a baby!", "I have a lot of cousins") still
  gets the general family fallback; it needs a reply that reacts first and asks a follow-up.
