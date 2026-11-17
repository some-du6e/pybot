# Live and local asks

`pybot/understanding/live.py` (`is_live`) decides whether a message asks for facts we can not
know: the weather today, the next bus, fares, traffic, events near me, showtimes, opening hours,
stock, a store's policies, ticket availability, prices that move daily, today's news.
`pybot/modules/live.py` then picks a need from the tables in `pybot/live/` (`NEEDS`, format in
`pybot/live/__init__.py`) and replies with where to check plus one concrete tip, at 0.85. A live
ask with no matching need keeps the fallback's ask-for-details reply.

## Detection

- Each sentence is tested on its own; the ask clause (`turn.focus`) is the scope unless the ask is
  bare ("Do you have any recommendations?", "Any details?"), which takes the whole message.
- Not live: climate asks ("weather in Paris in May"; weather needs a now-cue or a bare ask), trend
  asks ("a popular show right now", unless "tonight", "in theaters" or "near me"), concept asks
  ("how do forecasts work", "what is an exchange rate", "how do airlines decide ticket prices"),
  tips and advice asks with a date in them ("tips for my game tomorrow"), and a stated weather
  sentence next to another ask ("It's snowing today. Any ideas?").

## What the evals showed

- "I can't see X, but Y shows it, plus one tip" took live asks from 0.6-0.8 (the bare
  ask-for-details reply) to 0.85-0.97 on dev, against references that invent facts.
- Lead with the honest line. The route reply ("It depends on where you're starting...") won a val
  item in only one judge order; the same content opening with "I can't see where you're
  starting from" passed. The school-event reply needed the same fix.
- Leave list asks to the list modules: "popular movies in theaters" (trends) and "what shipping
  options do you have" (examples) scored better as named examples than as a pointer.
- An airport-route need cost about 0.07 on val and was dropped; airport asks fall through.
- Tightening detection alone helped: tips asks and the "what i read do you have" cross-sentence
  match had been getting the ask-for-details reply (0.05 to 0.15 on dev).
- "who won" and "what is the score" are live only for games and recent dates: "Who won the
  Battle of Hastings?" and "the score of a perfect game in bowling" are knowledge questions.
- A guard that treated "usually", months and seasons as not live cost 0.14 on val: people ask
  "what time does the store usually close?". Only the bare "Will the weather be nice?" form is
  live; "...nice in Lisbon in October?" is a climate ask and stays out.
- A catch-all pointer for live asks no table covers ("check the official website or Google Maps")
  lost on val (-0.02, 2 better and 2 worse) against the fallback's ask-for-details reply: only a
  specific pointer and tip wins, so add a need instead.

## Adding needs

Put a need in the table for its area, with regexes for the dozens of ways people ask, a `not`
list for near misses, and an unseen case in `tests/test_live.py` (the routing test there checks
that `KEYWORDS` in the module covers it). Never put a time, price, date or local name in an answer.

- Matching tries the ask clause first, then the whole message. Ids ending in `.general` (weather,
  events, places) are area defaults and lose to any specific need, so a broad pattern like "where
  can I get" belongs there, not in a specific need where its length would win ties.
- A pattern must not end in a space: `_rx` adds a word-end lookahead, so it would never match.

Order tracking needs a parcel word: "track my order / package / parcel" and "tracking number" are live
(`shop.order`), but "track my steps / runs / progress / calories" is a fitness or apps ask and stays with
those modules (understanding/live.py and live/shopping.py, task #40: one val reply better).

Store-policy asks put to us as the store ("Do you offer gift wrapping / price matching / student discounts /
financing / installation / alterations / a loyalty program / free returns / a warranty?", "What payment
methods do you accept?") get what big stores typically do from `live/store_policy.py` (task #274). The
policy is the entry's `any`, matched on the ask clause first, and the store-directed ask is an `also`
group, so these outrank `shop.offer`, whose pointer now answers only asks naming no policy. No dev or val
prompt asks one (0 of 1198 replies changed, 2026-11-17), so they are for unseen prompts.
