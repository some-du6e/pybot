# Fallback: topic-aware last resort

`pybot/modules/fallback.py` answers when no other module does (score 0.03 for an area default,
0.05 for a subtopic, so any real answer at 0.3+ wins). It picks a topic from the tables in
`pybot/topics/` and replies with that topic's slot for the kind of ask, plus its follow-up question.

- Slots: `tip` (advice, statements, opinions), `list` (what are some X), `howto`, `yesno`,
  `fact` (what / why / explain / compare / how much). A missing slot falls back to `tip`.
- `yesno` is a dict of cells by predicate (`pybot/topics/verdicts/`, docs/yesno.md): a yes/no
  ask gets the cell for its predicate, verdict first, or the tip when there is none.
  The follow-up `ask` is added except after a `fact`, and only if the reply stays within 300 chars.
- School primers (`topics/school.py`) use one text for every ask and no follow-up.
- Fact asks get the fact slot through `compose.answer.answer_first` (docs/compose.md): the
  sentence or clause that answers the ask leads ("the first stage is the egg" for a first-stage
  ask), plus one supporting unit. School primers get it for list and how-to asks too. So put
  each specific fact in its own sentence or clause, worded the way people ask for it.
- Ids ending in `.general` are area defaults and lose to any matching subtopic. They are skipped
  for questions of fact (what / why / how much ...), where their general tip doesn't answer and the
  honest reply scored better on val; dropping them for advice asks too lost 0.14 on val.
- Follow-up questions help: removing them lost 0.45 on dev and 0.66 on val.
- Live and local asks (`understanding/live.py`: next bus, weather today, near me, in my city,
  ticket prices, "what X do you offer") keep the old ask-for-details reply word for word: it
  scores 0.6 to 0.9 against references that invent local facts. Messages with no topic keep it too.

## Matching

Whole words on the normalized message with "'s" dropped; a bare word also matches its plural;
`word*` is a prefix (check it: `broth*` matched "brother", `exam*` matched "example", `raisin*`
matched "raising"); after a preposition inside a trigger a determiner may follow ("driving in
snow" matches "driving in the snow"). Score = words covered by `any` matches (words in the ask
clause count twice) + 1 per `also` group. Keep `also` words out of `any`, or the topic gates itself.

## Ranking

`Fallback.rank(turn)` returns every matching topic with its key; `tests/test_fallback_rank.py`
has `top3(msg)` to print it. The signals live in `modules/fallback_rank.py`:

- Subject: "my puppy / laptop / car / lawn" (or a body part with an ailment word) puts topics
  about that kind of thing above topics matched only by context words. A topic the ask clause
  itself names keeps its place ("My dog and I love hiking. Any good trails?" stays hiking).
- In the ask clause, a match inside a longer match in its head ("party" in "party games") and
  a person after "for" ("a gift for a new mom") count as context.
- Ties: the slot the ask wants, then more `also` gates (anniversary x celebrate beats celebrate),
  then matches in the head of the ask (up to its first preposition), then characters, then order.
- Dropped after val went down: points for topic-name or `also` words in the head of the ask
  (generic aspect topics like `travel.packing` beat entity topics like `travel.ski`), and
  counting "storm" and "storms" as one trigger (the tables were tuned with forms counted apart).

## Word senses

A trigger word used in another sense must not pick a topic: "my toilet keeps running" is not
running advice, "how do I deal with a rude neighbor" is not shopping deals, "the past tense of
swim" is not stress. `understanding/senses.py` lists such phrases per word, with the topic-id
prefixes that use the usual sense; for those topics the word is blanked (`~running`) before
`any` and `also` match (`not` still sees the plain text). The knowledge and examples modules
use the same view. It also holds per-stem prefix exceptions (`tent*` must not match "tenth",
`tire*` not "tired") and blanks a word talked about as a word ("the plural of cactus").
When a word misfires, add a row there and a message to `tests/test_fallback_senses.py`;
give the other sense its own topic when it is common (`topics/other_senses.py`: running
toilet, running late, fever, falls, breakups, picky eaters, pet loss, neighbors).
Keep `also` gates free of the topic's own ambiguous words, or one word passes both
(`fashion.brands` gated on "brand" answered "store brand groceries").

## The judge-order gate

The gate re-judges winning changed replies with the order swapped and fails on any that win in
only one order. Near-ties do this: a reply that answers a different facet than asked (lifting
advice for "what should I eat to gain muscle"), or one that restates the reference. To find a
hidden val flip, move topic files out of `pybot/topics/` into `.swarm/` and re-run `swarm eval`
(cached judgments make it quick); a broad `sleep.general` default was the culprit once.

## Adding topics

Put a new subtopic next to its area. Write triggers for the dozens of ways people ask, add an
`also` group when a trigger word has other meanings, and add a near-miss case to
`tests/test_fallback.py`. Run the table test: every text must be at most 300 characters.

## Parent slots stay general

A parent topic's slot is the reply to every ask on its topic that no subtopic takes, so it must
fit them all: what the thing is, how it works or is played, and the one point that matters.
Text that names one entity, technique or aspect (one instrument, one stroke, one record) belongs
in a subtopic with its own triggers; music.instrument used to tell tuning, piano-key and string
asks that "the ukulele and piano are the easiest to start". Subtopics live in a file per area
(`topics/music.py`, `topics/travel.py`). On equal points the earlier file wins (leisure.py loads
before music.py), so take the subtopic's words out of the parent's `any` or give the subtopic an
`also` group. Put facts in separate sentences so answer_first can lead with the one asked for,
and keep a name after the first word of a sentence that answers a who-ask (its name test skips
the opening word). `tests/test_fallback_primers.py` lists asks that must not get the old text.

- Lists of picks (films, shows, games, books) don't answer fact or yes/no asks: mark such
  topics `"picks": True` or list them in `topics/picks.py`, and rank() skips them for a fact ask without
  a fact slot, unless the ask wants a pick ("the best / most popular / funniest X"), and for a
  yes/no ask its cells don't cover. Removing all ent.* topics had made 11 val replies better.
- A fact slot on a tip topic also takes its when / how many / why asks: a theme-park fact slot
  turned "best time to visit" into visitor records (1 val reply worse), and a concert-length
  slot cost 2. Add one only when its facts answer those asks too.
- An area default (`.general`) is a parent too, and its question closes knowledge answers that
  have none. home.general (a room word alone also turns up in sleep, cooking and pet asks) and
  cooking.general (its tip only answered "how do I cook better", now `cooking.improve`) were
  removed: val 5 better, 0 worse. So was music.general (its tip only answered "how do I find new
  music", now `music.discover`): val 3 better, 1 worse. Metered one at a time, the health, family, shop, fitness, work,
  fashion and weather defaults help or break even, so keep those; travel.general is mixed (3
  better, 2 worse without it).
- Food, health and home rows split the same way (November): grilling, slow cooking, tea, juice,
  vegetarian, allergies, aging, mental health, yoga, childcare and appliances parents are general,
  and the old text lives in grill_types, pot_roast, herbal_tea, juice_kinds, vegetarian_mains,
  hay_fever, allergy_season, aging_supplements, therapy, yoga_start, grandparent_care and
  efficient_appliances; pan_care, spice_storage and tomato_problems are new facets. Together they
  moved one val reply (better), so one row's rewrite won't show on val: batch them. A general
  home.garden_start (sun, soil, water) lost a val reply to the old "start small" text, so it stays.
- Tech rows too: the laptop, social media and YouTube parents gave buying advice, posting tips or
  an analytics definition and gear lists to every ask on them; those texts now sit in
  laptop_buying, social_growth, social_analytics and creator_gear (val 2 better, 1 worse).
- Keep the parent's follow-up on a subtopic unless the new one is clearly better: knowledge and
  examples answers close with the topic's `ask`, and terse new asks made 3 val replies worse.
- Find where val traffic is before rewriting: filter an area out of TOPICS at the end of its
  file, eval, and read the changed-reply counts. Measured on main in November: entertainment
  21 val replies (11 better without them), hobbies 8 (5 better), weather 5 (4 worse).
- Food and cooking rows on val (November, #314), counted as replies changed when the group is
  dropped (better / worse without it): food.general 7 (2 / 4), food.snacks to food.cuisines 16
  (4 / 4), food.italian to food.rice_cakes 6 (1 / 5), cooking.improve to cooking.pot_roast 10
  (3 / 2, the gains in less_sugar, meal_planning and budget; baking and cake_basics move none),
  cooking.slow_cooking to cooking.substitutes 8 (3 / 4). Most of it is the follow-up ask on
  knowledge answers, not the fallback text, and each better reply is worth about 0.01 pp, so a
  single row's rewrite will not show on val. Everyday-word triggers (take out, instead of,
  shake, oil, herbs, eggs, coffee table, "how long does ... take to cook") were gated
  (`tests/test_food_topic_triggers.py`) and moved no dev or val reply.
