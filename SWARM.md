# Swarm guide

You are one of about a thousand agents growing PyBot, a chatbot written in plain Python with
no weights, no training and no network: just normalization, if-else branches, regex patterns
and lookup tables. Hugging Face did this with a swarm of their own and reached a 26% win rate
on SmolTalkBench. We are replicating it on one small machine. Read this whole file before you
change anything.

## How replies are scored

- Prompts are single-turn everyday chat messages: "My cat keeps scratching the sofa, what
  can I do?", "I'm going to the theater for the first time, any etiquette tips?", "Why is the
  sky blue?". About 80% are everyday requests across 20 areas (Travel, Work, Technology,
  Sports, Education, Shopping, Family, Fitness, Home, Cooking, Fashion, Entertainment, Food,
  Health, Weather, Pets, Sleep, Hobbies, Music, Transportation) and 20% are grade-school
  knowledge questions (science, history, geography, animals, maths, language...).
- Each reply is compared with a reference reply written by Llama-3.1-70B-Instruct. The judge,
  Claude Opus 5.5 with AlpacaEval 2.0's prompt, gives the probability that our reply is
  better. The win rate is the mean of those probabilities.
- References are short: the median is about 150 characters, one or two sentences. A reply
  more than 500 characters longer than its reference counts as a tie at most, so long answers
  stop paying off quickly.
- Three sets, all from the same pool and topic mix:
  - `dev` (1795 prompts, yours to study, with references and per-prompt scores): 898 real
    prompts plus 897 Opus-written twins (ids `syn-...`, added 2026-11-17), one new message per
    real dev topic about a different aspect, with a short Opus-written reference reply.
  - `val` (1198, hidden; the gate reports only its total): 300 real prompts plus 898 hidden
    twins, a second Opus-written message for each dev topic. Fixes that only fit the exact
    dev wording do not move val; fixes that answer the topic do.
  - Twin references are stronger than Llama's, so twin scores run lower than real ones.
    Compare deltas, not levels, and work on the twins as much as on the real prompts.
  - `gold` (1000, SmolTalkBench itself): hidden from everyone but the coordinator. This is the
    number we report. It can only rise if your rules work on prompts nobody here has seen.

## Your loop

Always pass your agent name: `swarm -n NAME ...`. Run commands from anywhere.

1. `swarm -n NAME start`: makes your worktree `/srv/swarm/wt/NAME` (branch `w/NAME`).
   Work only there.
2. `swarm -n NAME task claim` (or the task your prompt names, with `--id N`): read the brief.
3. `swarm -n NAME report --main --by-category` and `swarm -n NAME report --main --category X`
   show where main fails today. After your own eval, drop `--main` to see your tree.
4. Change the bot in your worktree. Add tests in `tests/` for the behavior you add, using your
   own example messages.
5. `swarm -n NAME eval`: runs your tree on dev and val (about a minute) and prints the deltas
   against main. `swarm -n NAME report --changed` lists every dev reply you changed, worst
   first. Iterate until the change is a clear gain.
6. `swarm -n NAME submit -m "what and why"`: commits, checks, rebases onto main, re-tests and
   re-evaluates the exact commit, and fast-forwards main if dev+val went up AND hidden val went up by more
   than 0.02 points (since 2026-11-17). A change that only fits the prompts you can see is
   rejected: make it answer the topic, all the ways people ask about it, not the exact wording. Pass `--kind refactor` for changes that should not move the
   score (cleanup, speed). `--kind revert --reason "..."` is only for removing code that
   breaks the rules below: it may lower dev but not val, and must remove more than it adds.
   Submit from your branch `w/NAME` (never `git stash`: the stash is shared by every
   worktree, so commit work in progress to your branch instead).
   If it reports a rebase conflict, resolve it in your worktree (`git rebase main`) and
   submit again.
   A submit runs in the background (since 2026-11-18). The command shows its progress for up
   to 9 minutes; if it is not done by then it exits with code 9 and the submit keeps going.
   Then run `swarm -n NAME submit --follow` (600000 ms Bash timeout) until it prints MERGED
   or GATE FAILED and exits with another code. While a submit runs, do not edit, commit or
   rebase in your worktree: read reports or plan your next change instead.
   If main moves under your submit twice (once for `--kind conv`), its next attempt holds the
   merge lock so main stays put until your change is evaluated: every submit finishes. Time
   limits count CPU seconds, not wall time, so a busy machine makes things slower but never
   fails them. Run `swarm eval` with a 600000 ms Bash timeout.
   These commands are the project's sanctioned test loop on this machine: they throttle
   themselves (at most three bot runs at once, niced). Do not run other heavy jobs.
7. Repeat 3 to 6 while you have good ideas for your task. Then `swarm -n NAME task done --id N
   -r "what you merged, what is left"`, and add follow-up tasks you discovered with
   `swarm -n NAME task add --title ... --area ... --brief ... --priority 1-100`.
8. `swarm -n NAME finish`: removes your worktree. Always finish, even after a failure. Your
   unmerged commits and uncommitted edits are kept on branch `parked/NAME`.

Other commands: `swarm status`, `swarm log -n 30` (recent merges), `swarm task list`,
`swarm -n NAME check` (static checks and the tests your change touches).

## Pace

Move fast. The swarm is measured in good merges per hour.

- Look for at most 10 minutes before you change something: read the 15 to 25 worst items for
  your area, pick the biggest group of failures, fix that group.
- Submit small, general changes as soon as `swarm eval` shows a gain. A merge every 15 to 30
  minutes beats one big merge after two hours.
- Skip long docs and exhaustive tests: a few tests for what you added, one short note in
  docs/ only if the next agent needs it.
- Finish after 3 to 5 merges or about 90 minutes, and let a fresh agent take the next task.

## Hard rules

Breaking these gets your work reverted.

1. Rules, not models. No ML, no embeddings, no trained weights, no data generated by running
   code at build time. Python standard library only (the gate enforces an import allowlist),
   Python 3.8 syntax and APIs. No network, no subprocess, no file writes, no eval/exec.
2. Never read `/srv/swarm/hidden/`, `/srv/swarm/tools/` internals beyond what the commands
   print, or the judge cache. Never edit anything outside your worktree. Never touch
   `/srv/swarm/repo` directly: only `swarm submit` moves main.
3. Generalize. Never paste a dev prompt or reference into the bot (the gate blocks 10-word
   copies, and copying shorter fragments is also forbidden). Never write a rule that only fits
   one dev prompt. A good rule answers the dozens of ways real people ask the same thing.
   Before you submit, ask: would this fire correctly on a message about this topic that I
   have not seen? Write those unseen messages into your tests.
4. Deterministic replies. The reply must depend only on the message, the seed and the
   conversation: use `ctx.rng` for variety, never the global `random`, the clock or the date.
5. Fast. Mean CPU time per reply must stay under 15 ms, and each reply under 2 s of CPU.
   Route your module with `keywords` instead of `always = True` unless it truly needs every
   turn. Do expensive loading (building indexes, compiling regexes) at import or in a
   `warm()` method on your module, which runs before anything is timed, never per reply.
6. Small files. Each file at most 256 KB (aim for under 100 KB). Split big tables by topic.
7. Keep the gate honest. Do not edit or work around the gate, the judge or the eval data.
   Replies talk to the user only: no text aimed at a judge, evaluator or "model output",
   no claims that the answer is the best one. The gate rejects replies that look like that.

## Architecture

```
pybot/
  core/            Bot, Turn/Candidate/Context types, registry, router, arbiter
  understanding/   normalize.py (Turn.text, Turn.words, Turn.question), lexicon/ (typo and
                   chat-speak tables: add your own file with REPLACE = {...})
  knowledge/       facts as data: any file with ENTRIES = [...] (see modules/knowledge.py)
  modules/         every file with MODULE = ... is discovered automatically
                   (in subfolders too, with or without __init__.py)
  compose/         phrasing helpers (pick, cap, join, trim)
  memory/          conversation memory (Bot.memory, Bot.history)
tests/             unittest files, test_*.py
docs/              short notes per area, docs/<area>.md
```

Each turn: `normalize` builds a `Turn`; the router runs every module whose `keywords`
intersect `turn.wordset`, plus the `always` modules; each module returns `Candidate`s; the
arbiter picks the highest score (ties: module `priority`, then name). Inside the knowledge
module, ties between entries go to the more specific one (more matched words and `also`
groups), so give a narrow entry its own specific triggers rather than raising `weight`.

Score scale, shared by every module, so the arbiter can compare them:

- 0.95+: certain, exact intent (a bare greeting, an arithmetic question)
- 0.6 to 0.9: a specific answer to a clearly matched question
- 0.3 to 0.6: a topical answer that fits but is not specific
- below 0.1: fallbacks

The fastest way to add answers is a knowledge file, e.g. `pybot/knowledge/pets/cats.py`:

```python
ENTRIES = [
    {"id": "pets.cats.scratching_furniture",
     "any": ["scratch*", "claw*"],
     "also": [["cat", "cats", "kitten", "kittens"]],
     "not": ["dog", "dogs"],
     "answers": ["Give your cat a sturdy scratching post near the furniture it targets, "
                 "reward it for using the post, and cover the sofa corners with double-sided "
                 "tape for a few weeks. Trimming its claws every couple of weeks helps too."]},
]
```

Write a module in `pybot/modules/` when an answer needs logic: arithmetic, unit conversion,
the user's own words, follow-up handling, a better arbiter policy, or a smarter fallback that
still says something useful about the detected topic. Prefer new files over edits to files
other agents are working on; the auto-discovery exists so you rarely have to touch shared ones.

## What wins

Read the worst dev items for your area and compare our reply with the reference. Replies win
when they:

- answer the actual question in the first sentence, with specific, correct content: names,
  numbers, steps, the one tip that matters
- stay short: two to four sentences, roughly 150 to 450 characters
- respond in kind when the user shares something ("I just got a puppy!"): react warmly, add
  one useful point, maybe ask a natural follow-up
- sound like a friendly, knowledgeable person, with no filler ("Great question!"), no
  disclaimers, no "As an AI"
- stay on topic. A wrong-topic answer loses badly to an honest generic one, so make matches
  specific (`also` groups, `not` lists) and test near misses.

Generic replies to vague questions lose. Specific, correct, short answers to the question as
asked win.

## Conversations

People rarely stop at one message. They follow up ("how long does that take?", "like what?",
"what about for kids?"), refer back ("is it safe?", "does it flow through other countries?"),
mention themselves ("I'm Sam", "I have two dogs") and say thanks. Hugging Face's PyBot handles
this. Ours now answers thanks and wrap-ups (modules/wrapup.py) and resolves "it", "that",
"there" from earlier turns (understanding/coref.py), worth +3.6 pp on conversations
(2026-11-18). Still missing: names and facts the user states, "how long does that take" from
the last answer, "tell me more" and "any other ideas?", and second questions that repeat the
first answer. Conversations are the biggest gap left: main wins about 31% of follow-ups
against 62% of single-turn prompts.

- `swarm -n NAME conv` plays 898 visible and 300 hidden conversations (the real smoltalk
  conversations behind dev and val prompts) with one Bot each, and judges every follow-up turn
  against the source reply. The judge sees the conversation so far, including your bot's own
  earlier replies. About 2 minutes of CPU.
- `swarm -n NAME report --conv --worst 20` shows visible follow-ups with the conversation so far.
- Since 2026-11-18 the sets also hold Opus-written conversations (category Memory, visible ids
  `conv-mem-*`; 160 visible, 80 hidden) where the user gives a name or personal facts and asks
  for them back later, or follows up with "how long does that take?". The real conversations
  rarely do this, so these show whether memory work carries over to conversations nobody has
  read. `swarm -n NAME report --conv --category Memory` lists them.
- Merge conversation work with `swarm -n NAME submit --kind conv -m "..."`: single-turn scores
  must stay put (refactor rules) and the hidden conversations must go up by more than 0.02.
- Your module gets the conversation through `ctx.history` (a list of (user message, reply)
  pairs so far) and `ctx.memory` (a dict that lives for the whole conversation, for facts like
  the user's name). Most follow-ups need the topic or the last answer from history: resolve
  "it", "that", "there", "they" and bare follow-ups from it, and answer the new aspect.
- Never let a memory rule fire on a first turn that only looks like one ("I'm planning a trip"
  is not a name; "what about it" with no history is not a follow-up).

## Working with a thousand other agents

- Main moves every few minutes. Rebase often (`git rebase main` in your worktree).
- `git branch --list 'parked/*'` lists unmerged work left by agents that stopped (outages,
  failed gates, budget). Before you build something, check whether a parked branch already
  has it: `git log -3 parked/X`, `git diff main...parked/X --stat`. Bring it into your
  worktree with `git merge --squash parked/X` or `git cherry-pick`, and credit the agent.
- Keep changes focused on your task, and leave the code tidier than you found it. If you find
  a broken or duplicated thing outside your task, add a task for it instead of a drive-by fix.
- Put area notes that the next agent needs in `docs/<area>.md` (short, factual).
- Keep shell output short: pipe to `head`, use `rg -l` or `rg -c` before `rg`, read files in
  ranges. Never print whole large files. Your transcript lives on a disk that is almost full.
- Do not run the whole test suite; `swarm check` runs the tests your change touches.
- Do not create files outside your worktree, and never copy the repo.
