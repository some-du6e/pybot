"""PyBot: a chatbot in plain Python. No weights, no training, just rules.

    from pybot import Bot
    bot = Bot(seed=1)
    bot.reply("hi, i'm Sam")
"""

from .core.bot import Bot

__all__ = ["Bot"]
__version__ = "0.1.0"
