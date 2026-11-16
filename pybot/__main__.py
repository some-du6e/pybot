"""Command line: python -m pybot [-p TEXT] [-i] [-s SEED] [-v]"""

import argparse
import sys
import time

from . import Bot
from .core.bot import warm

BANNER = r"""
    ____        ____        __
   / __ \__  __/ __ )____  / /_
  / /_/ / / / / __  / __ \/ __/
 / ____/ /_/ / /_/ / /_/ / /_
/_/    \__, /_____/\____/\__/
      /____/

A chatbot written in plain Python. No weights, no training, just rules.
Type a message and press Enter. /reset starts a new conversation, /exit quits.
"""


def main(argv=None):
    p = argparse.ArgumentParser(prog="pybot", description="A chatbot written in plain Python.")
    p.add_argument("-p", "--prompt", help="reply to this one message and exit")
    p.add_argument("-i", "--interactive", action="store_true", help="with -p, keep chatting after the first reply")
    p.add_argument("-s", "--seed", type=int, default=0, help="fix the choice of wording")
    p.add_argument("-v", "--verbose", action="store_true", help="show the module that produced each reply")
    a = p.parse_args(argv)
    warm()
    bot = Bot(seed=a.seed)

    def say(text):
        t = time.perf_counter()
        c = bot.respond(text)
        print("pybot: " + c.text)
        if a.verbose:
            print("       [%s %.2f %s, %.0f ms]" % (c.module, c.score, c.note, (time.perf_counter() - t) * 1000))

    if a.prompt is not None:
        say(a.prompt)
        if not a.interactive:
            return 0
    elif not sys.stdin.isatty():
        for line in sys.stdin:
            if line.strip():
                print(Bot(seed=a.seed).reply(line.strip()))
        return 0
    else:
        print(BANNER)
    while True:
        try:
            text = input("user: ")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if text.strip() == "/exit":
            return 0
        if text.strip() == "/reset":
            bot.reset()
            print("\033[2J\033[H" + BANNER)
            continue
        if text.strip():
            say(text)


if __name__ == "__main__":
    sys.exit(main())
