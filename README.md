# PyBot (swarm replication)

A chatbot written in plain Python by a swarm of Claude Opus 5.5 agents: no weights, no
training, just rules. A replication of Hugging Face's [PyBot](https://github.com/huggingface/pybot)
experiment, scored on [SmolTalkBench](https://huggingface.co/datasets/HuggingFaceSwarms/SmolTalkBench)
(held out from the agents) with Claude Opus 5.5 as the judge.

    python3 -m pybot                       # chat in the terminal
    python3 -m pybot -p "Why do onions make you cry?"
    echo "how long should i boil an egg" | python3 -m pybot

Python 3.8 or newer, standard library only. Agents: read SWARM.md first.
