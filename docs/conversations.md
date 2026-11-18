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

Open gaps: "what else?" / "any other tips?" (#709) still hit the bare fallback when the topic's
only entry was already used; wrong-sense hijacks the contextual run cannot beat (composting
"food scraps" gets fridge leftovers in both readings) need narrower entries.

## Measuring coref (pybot/understanding/coref.py, #887, 2026-11-18)

Hidden conversation runs do load edits under pybot/understanding/: with `coref.resolve`
returning "" (only coref.py edited), `swarm conv` changed 25 visible follow-ups (-0.25 pp) and
13 hidden ones (-0.66 pp). Coref decides the reply on that few follow-ups, so referent fixes
tuned on visible failures can change none of the hidden ones: parked/L4z-w0 and parked/L5z-w2
changed 8 to 15 visible and 0 hidden in five submits, with or without a modules/ edit. That
is the real result, not a cache bug. To move hidden, widen where coref fires (follow-ups it
leaves alone today) rather than which referent it picks.
