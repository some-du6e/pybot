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
- `birth_order.py`: trait asks about oldest, middle and youngest children ("Is middle child syndrome
  real?"), verdict first for yes/no asks; a bare "my oldest son" never reaches it.
- `communication.py`: talking and listening as a whole family and between parents and kids.
- `grandparents.py`: visitation rights, a grandparent kept from the grandkids, spoiling and house
  rules, living alone safely, raising grandchildren.
- `relatives.py`: what aunts and uncles do, getting closer to cousins, thanking a relative, adoptees
  looking for birth family.
- `parenting_more.py`: potty training, school mornings, children's screen time, bullying, teen anger,
  finding time for family.
- `lists_ages.py`: list rows by audience and occasion (kids' and teens' parties, teens' summer, little
  graduations, New Year's Eve, family costumes, questions for parents, volunteering together).
- `words.py`: shared trigger groups (KIDS, PARENTS, GRAND, SIB, STEP, INLAW, RELATIVES, FAMILY).
  `normalize()` keeps possessives attached ("grandma's"), so the groups include the "'s" forms.
- `aspects.py`, `aspects_more.py`: aspect rows of the dev topics, each pairing the topic with the
  ask in `also` groups (storing, dividing or valuing heirlooms; a late relative's tradition or a new
  one; potluck sign-up, amount, transport; picnic and lunchbox food safety; kids' walks and crafts;
  surprise secrecy; graduation card; budget anniversary and toast; grandparents' video calls, photos,
  childcare pay and thanks; parents far away; politics at the table; bossy or hurtful siblings; pets
  with toddlers and after a loss; reunion dates and costs; family gift exchanges; chosen family).
- `situations.py`: parents pushing for perfect grades; a relative who shuts down in arguments.
  `parent_asks.py` has curfews, yelling, feeling heard, carers' rules and twin or by-marriage facts.

## What we learned

- Vague ask words ("cheap", "tips", "ideas") do not tie an entry to the ask clause, so an entry that
  matched a content word there ("date ideas") outranks the right one. Give an aspect row an `also`
  group the ask itself names ("date", "celebrate", "keep", "safe").
- Guessed aspects barely move val: the 27 rows of `aspects.py` lifted most dev twins from about 0.1
  to 0.8 but changed 5 val replies (+0.13 pp), and the 12 rows of `aspects_more.py` changed none.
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
  ("a big sister and two little brothers") and names a relative from a chain ("my mother's
  sister's son", "the daughter of my great-uncle") by counting generations up to the shared
  ancestor and down again; spouses at either end give in-laws. A parent's child may be the user's
  own parent or the user, and the reply says so.
- `pybot/modules/family_statements.py` (called by `family_news`, 0.8): family facts shared without a
  question ("I have a twin sister.", "I'm adopted.", "My grandma is teaching me to knit.", "My family
  is from Mexico."): a reaction, one point and a question, with the relative echoed. Hard times
  (lost job, hospital, PTSD) and worries stay out.
- Probe in the pool's own templates. Statements, age-specific lists and holiday facets changed no dev
  or val reply at all; "I'm having trouble X.", "I'm looking for information about X. What is X?" and
  "I'm looking for ways to X. Do you have any suggestions?" found the gaps that moved replies
  (stepmom and potty training got "I see. What would you like to know about it?").
- Triggers are whole phrases: "get along" does not match "getting along", so list the -ing forms.
- `parent_asks.py`: teen curfews, a parent who yells, showing you're listening, a grandparent minding
  the kids who skips your rules, kin verdicts (older twin, an aunt's new husband, a parent's baby with a
  stepparent). `home_asks.py`: indoor days with the kids, real apologies, teen chores, grandparent
  childcare setup, a newly retired parent, opening up in a family that doesn't talk about feelings.
- The twins ("My X does Y. How do I Z?") lose when the ask clause names its own subject and an entry
  matches only the context: "without a fight" in a picky-eater ask gave sibling fighting, "keep the
  conversation friendly" at Christmas dinner gave the dinner menu. Give the right entry ask-side triggers.
- "cheap" and similar modifiers are vague, so they never tie an entry to the ask; a budget entry also
  needs a non-vague ask word ("date ideas", "meaningful") to beat a general cheap-outings entry.
- Tests that build a full Bot take over 120 s under swarm load and fail the gate; call the knowledge
  module directly (tests/test_family_parent_asks.py).
