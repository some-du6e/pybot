# Fallback: topic-aware last resort

`pybot/modules/fallback.py` answers when no other module does (score 0.03 for an area default,
0.05 for a subtopic, so any real answer at 0.3+ wins). It picks a topic from the tables in
`pybot/topics/` and replies with that topic's slot for the kind of ask, plus its follow-up question.

- Slots: `tip` (advice, statements, opinions), `list` (what are some X), `howto`, `yesno`,
  `fact` (what / why / explain / compare / how much). A missing slot falls back to `tip`.
  The follow-up `ask` is added except after a `fact`, and only if the reply stays within 300 chars.
- School primers (`topics/school.py`) use one text for every ask and no follow-up.
- Ids ending in `.general` are area defaults and lose to any matching subtopic.
- Live and local asks (`understanding/live.py`: next bus, weather today, near me, in my city,
  ticket prices, "what X do you offer") keep the old ask-for-details reply word for word: it
  scores 0.6 to 0.9 against references that invent local facts. Messages with no topic keep it too.

## Matching

Whole words on the normalized message with "'s" dropped; a bare word also matches its plural;
`word*` is a prefix (check it: `broth*` matched "brother", `exam*` matched "example", `raisin*`
matched "raising"). Score = words covered by `any` matches (words in the ask clause count twice)
+ 1 per `also` group; ties go to the topic that has the slot the ask wants, then to more
characters matched, then file order. Keep `also` words out of `any`, or the topic gates itself.

## Adding topics

Put a new subtopic next to its area. Write triggers for the dozens of ways people ask, add an
`also` group when a trigger word has other meanings, and add a near-miss case to
`tests/test_fallback.py`. Run the table test: every text must be at most 300 characters.
