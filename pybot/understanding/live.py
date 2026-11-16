"""Is the user asking for live or local facts we can not know?

"When is the next bus?", "What's the weather like today?", "Any festivals near me?",
"What airlines fly from my city?", "What classes do you offer?". References for these
make facts up; an honest "tell me where you are / what you need" reply beats them, so
modules should not invent an answer when is_live(turn) is true.

The test looks at the ask clause (turn.focus). When the ask is bare ("Do you have any
recommendations?") its subject comes from the context, so the whole message is checked.
Time words alone ("tonight", "this weekend") are not enough: "I'm cooking for friends
tonight, any tips?" is an ordinary request. They count only next to a live noun.
"""

import re


def _rx(body):
    return re.compile(r"(?:^| )(?:" + body + r")(?= |$|\?)")


# Places that only make sense relative to where the user is.
_LOCAL = _rx(r"near me|nearby|nearest|closest|around here|in town|downtown|city cent(?:er|re)s?|town cent(?:er|re)"
             r"|in (?:my|our|the) (?:area|city|town|neighbou?rhood|region|state)|(?:my|our) (?:city|town|area|neighbou?rhood)"
             r"|public transport(?:ation)? options|being built|available on (?:regular )?(?:tv|netflix|streaming)"
             r"|what channel|on (?:tv|television) tonight")
# "local" is the user's locality unless the message is about a trip ("local crafts in Japan").
_LOCAL_WORD = _rx(r"local")
_TRAVEL = _rx(r"trip|travel\w*|visit\w*|vacation|holiday|abroad|souvenirs?|tourists?|japan|italy|france|spain|mexico|china|india")
# Facts that change by the hour or are only known to a business or to the user's own accounts.
_ALWAYS = _rx(r"forecast\w*|weather like|current weather|weather (?:today|tomorrow|tonight|this weekend|this week)"
              r"|temperature (?:outside|today|tomorrow|tonight|right now)|outside today|out today"
              r"|how (?:hot|cold|warm) (?:is it|will it)|is it (?:going to be )?(?:hot|cold|warm|chilly|humid|windy|sunny|cloudy|nice|raining|snowing) (?:today|tonight|tomorrow|outside|out|this weekend)"
              r"|(?:storm|weather|flood|heat|tornado|hurricane|wind|winter storm|frost) (?:warning|watch|alert|advisory)s?|uv index|pollen count|air quality (?:today|index|right now)"
              r"|when will (?:the )?(?:rain|snow|storm|heat|wind)\w*|umbrella (?:today|tonight|tomorrow)|jacket (?:today|tonight|tomorrow)"
              r"|traffic (?:like|today|right now|now)|current traffic|traffic report|road closures?|is the (?:road|highway|bridge|airport|station) (?:closed|open)"
              r"|bus fare|train fare|fares?|admission|ticket prices?|tickets? cost|price of (?:the )?tickets?|how much (?:are|is|do|does)(?: the)? tickets?"
              r"|showtimes?|opening hours|opening times?|open today|still open|open late|in stock|still available|sold out"
              r"|what time does (?:the )?\w+(?: \w+)? (?:open|close|leave|arrive|depart|start)|(?:open|close)s? on (?:sundays?|saturdays?|holidays|weekends)"
              r"|next (?:bus|train|game|match|show|flight|tram|ferry|episode|home game)|when is the next|when does the next|last (?:bus|train|ferry|tram|subway)"
              r"|(?:subway|trains?|bus|buses|metro|ferry|line|service|flights?) (?:running|operating|on time|delayed|cancelled|canceled)|any delays|delays? on"
              r"|which (?:bus|train|tram|subway|line) (?:goes|should i take|do i take)|what (?:bus|train) (?:goes|should i take|do i take)"
              r"|gas prices?|fuel prices?|price of gas"
              r"|is it going to (?:rain|snow|storm|be sunny|be hot|be cold)|will it (?:rain|snow|be)|is (?:a|the) storm coming|storm coming"
              r"|upcoming|coming soon|out yet|release date|on tv tonight|what is on tv|lineup|who is performing|who is playing at"
              r"|who won|final score|what (?:is|was) the score|score of the|standings|(?:play|playing) next"
              r"|what time is the (?:game|show|concert|parade|fireworks|match|event)"
              r"|how busy is|how long is the (?:wait|line|queue)|wait times?"
              r"|where is my (?:order|package|parcel|delivery|refund)|track my|status of my|when will my|check my (?:order|account|balance|booking|reservation)"
              r"|my (?:order|package|parcel|delivery|flight|booking|reservation|refund|payment) (?:status|arrive|arriving|be delivered|ship|shipped|go through|confirmed|delayed|on time)"
              r"|do you (?:offer|sell|carry|ship|deliver|provide|accept|stock)|what \w+(?: \w+)? do you (?:have|offer|sell|carry|provide)")
_NOW = _rx(r"upcoming|coming up|happening|this (?:weekend|week|evening|afternoon|morning|month|summer|winter|spring|fall|autumn|year|season)"
           r"|tonight|today|tomorrow|later today|right now|currently|at the moment|now|soon|last night|yesterday")
_LIVE_NOUN = _rx(r"weather|forecast\w*|rain\w*|snow\w*|storms?|temperature|wind|windy|sunny|traffic|events?|festivals?"
                 r"|concerts?|shows?|playing|showing|open|sales?|deals?|games?|match(?:es)?|tickets?|delay\w*|cancel\w*"
                 r"|score|results?|won|lineup")
# Asks for advice or explanations are answerable anywhere, even about tonight's storm or tomorrow's game.
_GENERAL_ASKS = frozenset(("advice", "howto", "opinion", "request", "explain", "why", "definition", "used_for"))


# "Are there any big ones?", "Do you know any?": an availability ask about something named earlier.
_EXISTS = re.compile(r"^(?:are there|is there|do you know|do you have any|know of|where can i|any (?:good|big|popular) ones)")


def scope(turn):
    """The text the ask is about: the ask clause, or the whole message for a bare ask or an
    availability ask that points back at the context."""
    if turn.subject and turn.subject == turn.topic:
        return turn.text
    focus = turn.focus or turn.text
    if _EXISTS.match(focus):
        return turn.text
    return focus


def is_live(turn):
    s = scope(turn)
    if _ALWAYS.search(s) or _LOCAL.search(s):
        return True
    if _LOCAL_WORD.search(s) and not _TRAVEL.search(turn.text):
        return True
    if turn.qtype in _GENERAL_ASKS and not _EXISTS.match(turn.focus or ""):
        return False
    return bool(_NOW.search(s) and _LIVE_NOUN.search(s))
