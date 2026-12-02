<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.svg">
    <img alt="PyBot: no weights, no training, just Python rules" src="docs/assets/banner-light.svg" width="100%">
  </picture>
</p>

<div align="center">
  <p>
    <a href="https://huggingface.co/spaces/some-du6e/PyBot"><img alt="Live Demo on Hugging Face Spaces" src="https://img.shields.io/badge/%F0%9F%A4%97_Live_Demo-Hugging_Face_Space-ffc107?style=flat-square&logoColor=white" /></a>
    <img alt="Gold winrate 62.4%" src="https://img.shields.io/badge/SmolTalkBench_gold-62.4%25-2f81f7?style=flat-square" />
    <img alt="Direct vs HF PyBot 85%" src="https://img.shields.io/badge/vs_HF_PyBot-85%25_wins-2da44e?style=flat-square" />
    <img alt="Codebase 243k LOC" src="https://img.shields.io/badge/pybot-243k_LOC-8957e5?style=flat-square" />
    <img alt="Latency 4.6 ms" src="https://img.shields.io/badge/latency-4.6_ms-d29922?style=flat-square" />
    <img alt="Python 3.8+ stdlib only" src="https://img.shields.io/badge/python-3.8%2B_stdlib-6e7681?style=flat-square" />
  </p>
</div>

This started as a replication of Hugging Face's [PyBot](https://github.com/huggingface/pybot) experiment on [SmolTalkBench](https://huggingface.co/datasets/HuggingFaceSwarms/SmolTalkBench), scored against Llama-3.1-70B-Instruct references with Claude Opus 5.5 as the judge. The swarm ran for 64.8 hours on one small box, ran ~568 agents out of a 1,000-agent budget, and landed 477 merges into `main`.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/gold-progress-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/gold-progress-light.svg">
    <img alt="Held-out SmolTalkBench gold progression across 494 merges" src="docs/assets/gold-progress-light.svg" width="100%">
  </picture>
</p>

## Run it

Needs Python 3.8+ and nothing else. Startup takes a few seconds to warm the index, then replies take ~4.6 ms.

```sh
git clone https://github.com/some-du6e/pybot
cd pybot
python3 -m pybot
```

Or one-shot from the shell:

```sh
python3 -m pybot -p "Why do onions make you cry?"
echo "how long should i boil an egg" | python3 -m pybot
```

Real session:

```text
user: hi, i'm Sam
pybot: Hi Sam, nice to meet you! What's on your mind today?

user: my kettle is full of limescale, how do i get rid of it?
pybot: Fill the kettle halfway with equal parts white vinegar and water, or water with a couple of tablespoons of citric acid, bring it to a boil and let it sit for an hour. Pour it out, scrub off any leftover scale with a soft brush, and boil fresh water two or three times to rinse away the taste. In a hard-water area, do it every month or so.

user: what's my name?
pybot: Your name is Sam.

user: What are some common family traditions?
pybot: Fun family traditions include a weekly pizza or game night, Sunday pancakes, birthday breakfasts in bed, a yearly camping trip or vacation spot, first-day-of-school photos, holiday baking, and a family movie marathon. The best ones are simple enough to repeat every year. Are you hoping to start a new tradition or keep an old one going?
```

## Scores vs OG PyBot

Everything below uses the same held-out SmolTalkBench prompts, the same Opus 5.5 judge, and the WildBench 500-character length cap. The head-to-head against [huggingface/pybot](https://github.com/huggingface/pybot) was run around merge #450, just before the final stretch.

| Metric | This repo | HF PyBot |
| --- | --- | --- |
| Held-out single-turn gold (final, 1,000 prompts) | **62.4%** winrate (**69.5%** win share) | 25.0% winrate (22.6% win share) |
| Held-out multi-turn gold (final, 1,000 convs / 1,829 turns) | **33.1%** winrate (**30.8%** win share) | n/a |
| Multi-turn head-to-head subset (120 convs / 219 turns) | **36.1%** (35.2% win share) | 15.2% (8.7% win share) |
| Direct head-to-head (ours vs HF) | **78.4%** prob (**85.0%** win share) | won 1 of 63 categories |
| Bot code size | **243k LOC** (1,279 files, 19 MB) | 637k LOC (528 files, 41 MB) |
| Mean reply time (same host) | **4.6 ms** | 2,491 ms |
| Crashes / empty / length-penalized replies | **0 / 0 / 0** | n/a |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/head-to-head-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/head-to-head-light.svg">
    <img alt="Score distribution and side-by-side engineering stats vs HF PyBot" src="docs/assets/head-to-head-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/category-comparison-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/category-comparison-light.svg">
    <img alt="Winrate vs Llama-3.1-70B across all 20 everyday categories" src="docs/assets/category-comparison-light.svg" width="100%">
  </picture>
</p>

## Why it came out ahead

Opus 5.5 is a big part of it, obviously. The swarm wrote tighter rules, better prose, and cleaner regexes than the earlier models behind OG PyBot.

The gate mattered just as much. Agents could not merge a feature unless a hidden validation set rose by at least `+0.02 pp`. At merge 319 we added 898 fresh synthetic twin prompts to hidden `val`, plus a 10-word shingle check to block copying benchmark text. Memorizing dev wording stopped paying off, so agents had to cover whole topics.

The structure held up better too. Every merge had to stay under 15 ms/reply mean CPU time and 256 KB per file. Our knowledge engine builds a rarest-word inverted index with precompiled regexes, and separate packages handle comparisons (`pybot/compare`), definitions (`pybot/glossary`), recommendations and list follow-ups (`pybot/picks`), typical numbers (`pybot/usual`), examples (`pybot/examples_of`), math (`pybot/maths`), and sense disambiguation (`pybot/understanding`). Our largest file is 119 KB; HF's top five files are 916 KB to 1,035 KB each.

That shows up right in the replies. On the 1,000 unseen gold prompts, this bot gave 805 unique answers and only fell back to a generic prompt 40 times (4.0%), falling back to topic-aware tips in `pybot/topics` when no narrow rule fired. HF PyBot gave 503 unique answers, punted with "I don't know / search online" 143 times (14.3%), and hit nasty keyword collisions. Asking *"What are some **common** family traditions?"* or *"What are some **common** materials used in set design?"* fired its UK House of Commons entry 23 times out of 1,000.

## Repo layout

| Path | Contents |
| --- | --- |
| `pybot/` | The bot itself: 1,279 files, 243k lines of stdlib Python |
| `tests/` | 445 test files (50.6k lines), including near-miss routing tests |
| `docs/` | Domain notes written by the swarm and the charts above |
| `SWARM.md` | The instructions and scoring rules every agent read before touching the repo |
