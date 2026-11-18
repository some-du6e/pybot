# Understanding: what is the user asking?

`make_turn()` (understanding/normalize.py) builds every Turn and calls
`understanding/asks.py:parse()` once per message (about 0.13 ms). Build on these fields
instead of re-parsing the message in your module.

| field            | example for "I'm off to Peru with my mum in May. Any tips for the altitude?" |
|------------------|-----------------------------------------------------------------------|
| `turn.sentences` | `("i am off to peru with my mum in may", "any tips for the altitude ?")`     |
| `turn.focus`     | `"any tips for the altitude ?"`: normalized text of the ask clause    |
| `turn.qtype`     | `"advice"`                                                            |
| `turn.subject`   | `"altitude"`: what the ask is about, articles and filler stripped     |
| `turn.topic`     | `"peru with mum in may"`: what the context clauses are about                  |
| `turn.asks`      | `(("advice", "altitude"),)`: every ask, in message order              |

`turn.text`, `words`, `wordset` and `question` are unchanged. `qtype != "statement"` is a
better "is this an ask?" signal than `turn.question` (it also catches "I was wondering what
X is." and "I'm looking for a winter coat.").

## Question types

| qtype        | typical forms                                                               | subject                 |
|--------------|-----------------------------------------------------------------------------|-------------------------|
| `definition` | what is X, what does X mean, define X, "I was wondering what X is"          | the term                |
| `used_for`   | what is X used for, what does X do, purpose/function of X                   | the thing               |
| `list`       | what are some X, popular/common/main X, types/kinds/examples of X, name some X | the category         |
| `comparison` | difference between X and Y, X vs Y, is X better than Y, should I X or Y     | `"x and y"`             |
| `howto`      | how do I X, how to X, best way to X, where do I start, is there a way to X  | the action              |
| `advice`     | tips/ideas/suggestions/recommendations, can you recommend, what should I X, which X should I get, "I'm looking for X", "my X keeps breaking" | the need |
| `yesno`      | is it safe to X, can dogs X, do I need X, "I was wondering if X"            | the proposition         |
| `why`        | why X, how come X, what causes X, the main reason X                         | the phenomenon          |
| `when`       | when X, what time/season/age X, best time to X                              | the event               |
| `quantity`   | how many/much/long/often/far X, what temperature X, boiling point of X      | the thing measured      |
| `opinion`    | your favorite X, what do you think of X, do you like X, how are you         | the topic               |
| `explain`    | how does X work, tell me about X, explain X, what happens when X            | the thing               |
| `fact`       | other who/where/which/what: capital of X, the tallest X, who invented X     | the fact asked          |
| `request`    | tell me a joke, write a poem                                                | the theme               |
| `statement`  | no ask: "I just adopted a kitten!"                                          | the topic of the news   |

## How it works

1. Sentences are split on `. ! ?` (not after "Dr.", "e.g.", initials or decimals), then
   clauses on commas and on "and/but/so" before a new subject or question.
2. Each clause is classified by ordered regex rules, bucketed by first word. Embedding
   frames ("I was wondering", "do you know", "can you tell me", "I'm not sure",
   "I don't know") are stripped first, so embedded word order works ("what an atom is").
3. The ask is the last sentence holding an explicit question. With no question, it's the
   first request or problem ("I'm looking for X", "I'm worried about my dog"). "I'm having
   trouble understanding X" and "I'm confused about X" are weak asks, so a following "Can you
   explain it?" becomes the ask and X its subject. Within the focus sentence, the first ask
   is the primary one (`qtype`, `subject`).
4. A bare ask ("Do you have any tips?", "Can you help me?", "What should I wear?") takes
   the topic as its subject. A bare "explain it" whose topic is itself a comparison or
   definition takes that type too.

## Extending

- New phrasings: add a rule to the right bucket in asks.py (`_rules("what", [...])`, etc.).
  Rules are tried in order, and the first match wins. Put narrow rules above broad ones.
- New typo or chat-speak spellings of question words: `understanding/lexicon/question_words.py`.
- Add a test case to `tests/test_asks.py` for every rule, using your own example messages.

## Word senses (senses.py)

`View(text).text_for(topic_id)` is the message as one topic sees it: words used in another
sense are blanked for the topic areas of their usual sense ("~deal" in "deal with stress" for
`shop.` topics). The fallback, examples and knowledge matchers use it; any matcher that picks
a topic from trigger words can. Rows are (forms, areas, regex contexts with "@" for the word).
`prefix_exceptions(stem)` lists words a `stem*` trigger must not match ("tent*" not "tenth").

## Ask kinds (ask_kinds.py)

`ask_kinds.kinds(turn)` is the ask's qtype plus derived kinds that cut across qtypes. Knowledge
entries filter on them with `"qtypes": [...]` (answer only these) and `"not_qtypes": [...]`
(skip these); entries without the keys answer every kind (modules/knowledge.py).

- `ideas`: the ask wants options, not a method: ideas, suggestions, kinds or types, popular
  ones, sides, what to serve with or what goes with something. The parser labels these advice,
  list, fact or yesno. Not ideas: howto, quantity, why, when and definition asks, "ideas on how
  to", "a good idea to", "side effects", or kinds the user already has ("two kinds of").
- The words are read in the ask clause (`turn.focus`), so a side dish mentioned in the context
  does not make a how-long ask an ideas ask. A bare ask (any suggestions, what do you think)
  reads the rest of the message instead, and its own "suggestions" counts for nothing.
- Use `not_qtypes: ["ideas"]` on entries whose answer is a method, and `qtypes` or `not_qtypes`
  on list answers that must not take how-long asks (`meals.sides.for_main` skips quantity).

## Framed asks (modules/relayed_ask.py)

"My kid asked me why plants have roots and I blanked", "Do you know why Mars looks red?": the
module turns the framed clause into question order ("why do plants have roots ?"), re-runs the
other modules on that rewrite and offers their best answer 0.02 below its score. Knowledge
triggers are question-order phrases, so the inversion is what makes them match. Add a missing
verb to `_BASES` there when a framed clause does not invert (`question()` is the unit to test).
