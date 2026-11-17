"""Sports asks the live gate must tell apart from everyday ones (used by understanding/live.py).

- Who a team plays next is a schedule ask ("Who do the Lakers play next?", "When do they play
  next?"), but "What should I play next?" or "What game would you play next?" asks for a pick.
- How a team did is a results ask ("How did the Yankees do last night?", "How are the Dodgers
  doing this season?"), but "How are the kids doing at school?", "How did the tomatoes do?" or
  "How are the twins doing?" ask about the user's own family, pets and plants.

A subject counts as a team when it is a nickname nobody uses for anything else (Lakers,
Packers), when it is written as a name ("the Wildcats", "the Twins"), or when the message has a
sports word (game, season, playoffs, league). Family, pet and plant words never count, unless
written as a team name ("the Twins").
"""

import re

# Schedule asks with a team (or they/we) as the subject; "should i", "would you" and
# "what game" are picks, not schedules.
PLAY_NEXT = (r"(?:who|when|where|what time|what day|what team|which team) (?:do|does|did|will|are|is|were)"
             r" (?!i |you |me )(?:\w+ ){0,3}(?:play|playing|face|facing) next|who plays next")
# The need in pybot/live/events.py wants a subject ("who is playing next" is a lineup ask).
PLAY_NEXT_TEAM = (r"(?:who|what team|which team) (?:do|does|did|will|are|is|were) (?!i |you |me )(?:\w+ ){1,3}"
                  r"(?:play|playing|face|facing) next")

# Finals and title games: "Who's playing in the Super Bowl this year?" asks for this season's matchup
# (the matchup need in pybot/live/events.py), not for a band; "Who played in the first Super Bowl?" and
# "...the 1986 World Series?" are history.
FINALS = (r"(?:finals?|super bowl|world series|world cup|stanley cup|championship|playoffs?|play offs?|semi ?finals?"
          r"|quarter ?finals?|march madness|final four|bowl game)")
MATCHUP = (r"who (?:(?:is|are|will be) (?:playing|competing|going) (?:in |to )?|(?:is|are) in "
           r"|will (?:play|face|be) in |(?:has|have) (?:made it|qualified) (?:to |for |into )?"
           r"|(?:is|are) through to |made it (?:to |into ))(?:the )?(?:\w+ ){0,3}" + FINALS)
_MATCHUP = re.compile(r"(?:^| )" + MATCHUP + r"(?= |$|\?)")
_YEAR = re.compile(r"(?:^| )(?:1[89]\d\d|20\d\d|first|last year's)(?= |$|\?)")

# "How did the Yankees do (last night / in the game)?" asks how they fared; "How did the Romans do
# math?" and "How did the Vikings do it?" ask how something was done, so "do" must end the ask or
# come before a time or a preposition.
_HOW_DID = re.compile(r"(?:^| )how(?: did| are| were|'re) the ((?:[\w']+ )?[\w']+) (?:doing|doin"
                      r"|do(?= ?\?|$| (?:last|yesterday|today|tonight|this|so|lately|recently|in|against|at|on|over"
                      r"|during|overall|these|with|for|after|vs|versus|without)(?= |$)))(?= |$|\?)")

# Nicknames that only mean a team.
_TEAMS = frozenset("""
    lakers celtics knicks nets bulls cavaliers cavs mavericks mavs nuggets pistons warriors rockets pacers clippers
    grizzlies timberwolves pelicans 76ers sixers spurs raptors wizards hornets blazers
    yankees dodgers mets cubs braves orioles astros brewers phillies padres mariners rays rockies diamondbacks
    nationals nats marlins guardians sox
    packers steelers cowboys patriots chiefs 49ers niners seahawks bengals browns ravens texans jaguars raiders
    chargers vikings saints buccaneers bucs titans commanders broncos falcons
    bruins canadiens habs leafs oilers flyers penguins blackhawks canucks sabres avalanche avs islanders senators
    predators kraken capitals flames coyotes
    wildcats buckeyes longhorns wolverines seminoles gators jayhawks hoosiers hokies huskers cornhuskers sooners
    razorbacks gamecocks volunteers vols aggies hawkeyes spartans trojans heels
    sounders galaxy springboks wallabies
""".split())
# The user's own people, animals, plants and things.
_OWN = frozenset("""
    kids kid children child boys girls twins triplets babies baby toddlers teens teenagers grandkids grandchildren
    grandsons granddaughters sons daughters nieces nephews cousins siblings parents folks family relatives laws
    neighbors neighbours guests students pupils class classes employees staff hires interns workers volunteers
    colleagues coworkers patients residents trainees members guys ladies ones newborns
    puppies pups puppy kittens kitties kitty cats dogs pets animals chickens chicks hens roosters ducklings fish
    goldfish bees hives birds horses ponies goats sheep lambs rabbits bunnies hamsters pigs tadpoles
    caterpillars cows turtles tortoises snails frogs
    plants seedlings seeds sprouts tomatoes peppers cucumbers strawberries lettuce beans peas potatoes carrots
    squash zucchini pumpkins herbs basil roses tulips orchids succulents cacti ferns bulbs flowers trees shrubs
    bushes vines grapes lemons crops vegetables veggies houseplants cuttings sunflowers hydrangeas daffodils
    cookies cakes brownies photos pictures posts videos renovations repairs preparations plans lessons exams tests
    treatments
""".split())
# Own words that are also team names when written as a name ("How are the Twins doing?").
_NAMED_TEAMS = frozenset(["twins"])
# Router words for modules/live.py, so "How are the Lakers doing?", "Who made the finals?" and "Who
# got voted off?" reach the live module.
KEYWORDS = _TEAMS | frozenset("""doing doin did final finals series cup playoffs championship voted eliminated
                                 nominated nominees nominations winner winners finale league leading division
                                 conference""".split())
_SPORT = re.compile(r"(?:^| )(?:games?|match(?:es)?|season|playoffs?|postseason|league|standings|tournament|series"
                    r"|finals?|championship|conference|division|fans?|scores?|won|win|wins|lost|lose|beat"
                    r"|football|soccer|baseball|basketball|hockey|nfl|nba|mlb|nhl|mls|rugby|cricket)(?= |$|\?)")


def _named(word, raw):
    """The word is written as a name after "the" in the message as typed: "the Wildcats"."""
    if not word[:1].isalpha():
        return False
    return re.search(r"(?:^|\s)the\s+" + re.escape(word[:1].upper() + word[1:]) + r"(?![a-z])", raw) is not None


def matchup_ask(s):
    """True for "Who's playing in the Super Bowl?" and "Who made it to the Stanley Cup final?"
    in the normalized clause s, but not for a past season ("...the 1986 World Series?")."""
    return _MATCHUP.search(s) is not None and _YEAR.search(s) is None


def results_ask(s, text, raw):
    """True for "How did the Yankees do?" and "How are the Wildcats doing this season?" in the
    clause s of the normalized message text; raw is the message as typed."""
    m = _HOW_DID.search(s)
    if not m:
        return False
    words = m.group(1).split()
    named = _named(words[0], raw)
    if any(w in _OWN for w in words) and not (named and words[-1] in _NAMED_TEAMS):
        return False
    return named or any(w in _TEAMS for w in words) or _SPORT.search(text) is not None
