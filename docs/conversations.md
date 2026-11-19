# Conversations

`swarm conv` judges every turn after the first. Single-message replies never change from this
layer: it returns nothing when `ctx.history` is empty.

## Follow-up layer: pybot/modules/conversation.py -> pybot/memory/followup.py

An `always` module, so it sees follow-ups that carry no keyword. On a follow-up question it
ranks the other modules' candidates in a fresh Context with the turn's seed (same draws as the
Bot's pass, Bot rng untouched), then re-matches the message with every earlier user message in
front of it, the way one message carries its context (the first message usually sets the
topic, so third turns gained when it stayed in). It proposes that contextual reply at 1.0
only when the plain best ignores the conversation:

- the bare fallback (no topic) gives way to any contextual reply;
- a fallback tip from an area no earlier reply came from gives way to a contextual reply in
  the conversation's areas;
- a confident answer from a new area gives way when it shares fewer words with the new
  message and the conversation than the contextual reply ("Which brands are the most
  reliable?" after laptops got car brands), unless it covers more of the message's new words
  (ones the chat has not used, reactions aside, entry-id words counted) than the contextual
  reply, which then answers the earlier turn ("I'll try drawing. Any tips for a beginner?"
  after lunch-break ideas keeps the drawing answer; `_drops_new`).

Contextual replies that repeat an earlier reply (text or entry id) or are generic fallbacks
are skipped. Statements and thanks (no question, qtype "statement") are left alone; they are
tasks #708 (thanks, wrap-ups) and #710 (facts the user states).

Areas come from `modules.follow_up.family` on the candidate's `note` plus its module name.
Definitions take the areas of the glossary table that holds their term (`glossary.tables`,
`followup._TABLE_AREAS`, else the area of the table name's first word), so a chat whose earlier
replies were all definitions is still read in its area (#874). A new glossary table whose name
does not start with an area word ("sports_", "music_", "family_"...) needs a row there.
`memory["followup.picked"]` keeps {turn: (text, module, note, areas)}; a turn it missed (first
turns, statements) is replayed once with that turn's seed.

The plain ranking includes conv_coref (pronouns rewritten) and no_repeat (fresh reply for a
repeat), so this layer steps in only when those miss the conversation too: one path per case.
A call from inside its own ranking returns nothing (`followup._busy`). relayed_ask runs every
module on its rewrite, this layer among them, and without the guard the two called each other
until the stack ran out ("I was wondering..." follow-ups; the conv runner timed out). Follow-ups
cost about 30 ms of CPU against 9 ms without the layer (12 test follow-ups, 2026-11-18).

Tests: tests/test_followup_context.py runs the real Bot on stub modules patched into
`router.modules_for`. A test file that loads the whole bot spends about 4.6 s of CPU loading
it, and at load 25 that went over the gate's 120 s touched-test limit twice.

## Asks for more: pybot/memory/more.py (#709, #891)

"Any other ideas?", "What else can I do to stay safe?", "Is there anything else I should
consider?": `followup.choose` asks `more.pick` first. Most advice topics have one entry, already
used by the first answer, so the best new reply is a "more" text: a second answer on the same
topic with other items, keyed by the note of the reply it follows (knowledge entry id, fallback
topic id, examples row id, or a module's own note like `sleep.routine:tip`). Tables are
`MORE = {note: text}` in pybot/knowledge/more/ (format in its `__init__.py`), or a `more` field on
a knowledge entry. The more text of the latest earlier reply comes first; it is skipped when it
repeats an earlier reply, misses the ask's own subject, or when none of the ask's words appear
in the earlier messages or the text ("any other tips for appliance shopping?" after energy tips).
Without a more text, a repeat, bare fallback or new-area stray gives way to the first new reply
in the conversation's areas from the contextual ranking (then `Knowledge.ranked` runner-ups,
once #842 lands). "One more thing - how often should I rest?" is a new question, not an ask
for more.

What wins (#891, dev conv +0.36 pp from 87 texts): a more text that names two or three new,
specific items scores 0.8 to 0.9 against references; a more text on the wrong aspect (water
heater checks when the user asks about the whole home) scores about 0.35. Notes are spread thin
(1612 notes for 1795 dev prompts), so hidden conversations rarely land on a covered note: cover
fallback topic ids and broad advice entries first, and add a `more` when you write an entry.

Fallback topics reach unseen conversations (#917): an unseen first message mostly gets a specific
entry with no more text, and the ask's ranking then lands on the matching fallback topic, whose tip
is mostly the same basics again ("start with a sketchbook" after a drawing entry). When that tip
shares at least 12% of its content words with an earlier reply (`BASICS`; unrelated topics share
none), `more._second` gives the topic's more text instead, so a fallback topic's more text answers
every conversation whose ask lands on that topic. pybot/knowledge/more/topics_advice.py covers the
advice topics the fallback module proposes most often over dev prompts (hidden conv +0.032 pp with
#891, against +0.020 without).
A topic tip that repeats what was said counts even when it repeats half of it or sits in another
area (travel.jet_lag after a sleep entry, fashion.interview after a work entry): the layer would
give that tip anyway (#891). pybot/knowledge/more/topics_leisure.py covers films, games, trips,
driving, hobbies, music, sport and clothes; lists_leisure.py points the examples rows that list
the same picks (ent.horror_movies, hobby.books) at those texts.

Open gaps: wrong-sense hijacks the contextual run cannot beat (composting
"food scraps" gets fridge leftovers in both readings) need narrower entries.

## Measuring coref (pybot/understanding/coref.py, #887, 2026-11-18)

Hidden conversation runs do load edits under pybot/understanding/: with `coref.resolve`
returning "" (only coref.py edited), `swarm conv` changed 25 visible follow-ups (-0.25 pp) and
13 hidden ones (-0.66 pp). Coref decides the reply on that few follow-ups, so referent fixes
tuned on visible failures can change none of the hidden ones: parked/L4z-w0 and parked/L5z-w2
changed 8 to 15 visible and 0 hidden in five submits, with or without a modules/ edit. That
is the real result, not a cache bug. To move hidden, widen where coref fires (follow-ups it
leaves alone today) rather than which referent it picks.

## Quantity follow-ups (pybot/modules/quantity_followup.py)

"How long does that take?", "how often should I water them?", "how much salt do I add?", "how
many sets?", "what temperature?" after an answer that already holds the number. The module takes
the clause of the last reply (or the one before) with a quantity of the asked kind and answers
with it; a bare duration ask ("how long does that take?") leads with "It takes about an hour."
and runs on to the next step of the same job ("then pour it out and rinse").

- Score 0.86 when the ask points back ("them", "it", "her") or names nothing; 0.45 when it names
  its subject ("how often should I check my smoke alarm?"), so a knowledge answer made for that
  question wins.
- It steps aside when the ask names something the last two turns never mentioned ("What about
  sleep? How many hours...", "how long does it take to become a pilot?"), and on first turns.
- It also steps aside when the reply the turn gets without it (every other module, layers
  included, ranked on a fresh Context) is specific, new and on topic and already states the
  quantity: the nap, rice-in-the-fridge and sets-and-reps entries, a contextual "3 to 4 times a
  week". A repeated clause of our own reply only beats fallbacks and wrong-topic answers.
- Its note head is the module name, which pybot/memory/followup.py counts as no area of its own,
  so the contextual layer does not swap in a reply of its own because of it.
- The judge scores a plain repeat of our earlier clause only a little above a fallback; a reply
  that adds the topic's own fact wins more. Answers from the topic's knowledge are task #706's
  re-match.
- The quantity must belong to what is asked: an ask that names a thing or step ("how long do
  pancakes take?") never gets a clause about another step ("let the batter rest 5 to 10
  minutes"), and a bare "how long does that take?" never gets a waiting step that a cooking step
  still follows. "Cook" matches the reply's bake/fry/roast; steep, soak, sit and rest match
  "leave it".
- The clause must name what the ask names (or point to it with "it" right after naming it); "how
  long is the Nile?" asks for a length; "how long does it take to get there?" needs a travel
  clause; a message with a second question ("..., and what kind should I use?") is left to the
  plain reply.

## User facts (pybot/memory/user_facts.py, pybot/modules/user_facts.py)

Learns name, place, kids, pets, job, diet and allergy; greets a bare introduction by name and
answers "what's my name?" and the other recall asks. A follow-up that only states facts re-asks
the earlier request with them (score 0.99), so it is guarded (without these guards the
2026-11-18 gate lost on hidden conversations):

- A canned area ask ("What jobs would suit me?") only after a choosing ask ("not sure what
  career", "which pet", "any ideas?").
- A message with its own ask ("I'd like...", "I need...", "I'm not sure what to...") and facts
  about someone else ("My sister lives in Paris") keep their plain reply.
- A re-asked answer that names a food the stated diet or allergy rules out is dropped.
- City search tips only for place, service or outing asks; a plain reply that names the city and
  the request stays. School years, classes, rooms and kinds of place ("the beach", "the city")
  are not places.

Recall asks (the Memory conversations, `conv-mem-*`) usually come after thanks or a lead-in
("Cool. What's my name again?", "Okay, thanks. Remind me, what's my name?", "Quick check, how old
did I say he is?"): `_ask_form` drops acknowledgment sentences and lead-ins before the ask
patterns run. "He" and "she" pick the son or daughter told about. Facts with no slot of their own
(budget, job in "I'm Grace, a nurse...", what was bought, what hurts, where they fly from) are
quoted back by `quote_recall`: the earlier clause that names the asked thing (or a word for the
same fact: budget/$, allergy/allergic, bought/got, bothering/hurt) turned to "you" ("You said your
budget is about $200."). It needs a recall word (again, remind me, did I say, do you remember)
and an ask about the user's own things (my, I, we, our), so "can you explain again how it works
for me?" is left alone.

## Conservation follow-ups (pybot/knowledge/school/conservation_help.py, #906, #937)

"How can I help?" / "What is being done to protect them?" after an environment or species turn.
Per subject one `_entry` row holds a "you can help" half and a "what is being done" half; the ask
picks which leads. Lessons from the gate:
- The contextual re-match reads the last three user messages plus the follow-up, so generic
  trigger words ("laws", "programs", "can I do", "save") fire on any later turn of a chat that
  once named the animal (a safari, a zoo trip, Python's turtle module). Every row has a `focus`
  group (the animal's names, "them"/"they"/"species" and survival words like "poaching"), so an
  ask that names its own subject must name the animal or point back at it.
- "come back" is migration as often as recovery ("When do the whales come back?"); only
  recovery phrasings ("come back from", "how did they come back", "comeback") trigger.
- Equal scores tie-break on fewer `any` triggers, so the general endangered_efforts row sits at
  weight 0.09, below the species rows (0.1).
- Gate record (2026-11-18, #906): school.help.ecosystems carried the hidden gain (about +0.024 pp);
  rewording school.pollution.water_prevent so no_repeat would take it in water chats cost one
  hidden turn (-0.004), so that text stays as it was.

## Picks from the last list: pybot/modules/pick_one.py + pybot/picks/

"Which one is the fastest?", "Which of those would you recommend for a beginner?", "Which type
is best for gaming?" after a reply that listed options (task #879). The ask must point back at
the list (which one / which of those / which <noun from the recent turns> / what's the best one)
and name a trait (`TRAITS`: superlatives, comparatives, "for beginners", "should I get") or a
purpose word ("wildlife", "summer"). Answers, best first: `pybot/picks/*.py` rows keyed by an
item the last two replies named plus a `with` sense guard (built by L2z-w7 from visible lists, so
they rarely meet unseen ones); the `pick` line of the LISTS row that gave the last reply; the rest
of the bot asked again with the list's category in place of "which one" (the words the list ask
and our reply share: "which film festivals is the biggest ?"), kept only when its first sentence
names an item of our reply and says it leads on the asked trait; else the reply's own description
("freestyle (front crawl, the fastest)" -> "Freestyle (front crawl) is the fastest."). A content
word the ask brings that the recent turns never used must be one of the row's traits, so "What
about nuts? Which ones are the healthiest?" after fruits stays with the other modules. Asks that
bring their own options ("X or Y?", "between X and Y") are left to compare. Scores 0.9-0.96, and
`pick_one` is in followup._PLAIN so the follow-up layer keeps its answer. The sources after the
rows about a named item answer only when the reply the turn gets without pick_one is weak
(`plain_is_weak`: none, a fallback, a list, a generic reply, a match under 0.5, or the follow-up
layer's guess from the earlier messages); a pick line or relayed answer that displaced a
specific answer lost on hidden conversations (#982). Without the rows only
the reply's own words fired on visible lists (1 of 19), so unseen lists depend on the relay
finding knowledge and on `pick` lines in LISTS rows: writing pick lines is the cheapest way to
widen it.

Since #879 round 3 (L4z-w13): asks without "which" pick too when the last reply is a list (a
sentence with two commas and three short items, `is_list`): "What would you recommend for a
beginner?", "Do you have a favorite?", "What's a good one to start with?", "What's the fastest?"
(`_RECO`); every source then waits for a weak plain reply. `from_purpose` answers a purpose word
from the reply's own clauses ("BJJ and Krav Maga for self-defense" -> "For self-defense, I'd go
with BJJ and Krav Maga.") or an item's description in parentheses ("chamomile (caffeine-free)").
"Is the front crawl the fastest stroke?" gets "Yes." plus the row or the reply's words when they
name that item as the leader (`_confirm`); a different leader is left to the other modules.
