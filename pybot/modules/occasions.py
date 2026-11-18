"""Occasion x aspect answers: what to write in a card, games, decorations, food, what to bring,
gifts and customs for a named occasion ("What should I write in a sympathy card?", "Any fun
games for a bridal shower?", "What do people eat for Lunar New Year?").

The occasion comes from the whole message and the aspect from the ask clause (turn.focus), or
from the whole message when the ask names none ("Our 50th anniversary party is Saturday. Any
decoration ideas?" finds both). Cells live in pybot/knowledge/occasions/*.py as
CELLS = {(occasion, aspect): text}; a "{n}" in a cell is the milestone number. Cells exist only
where other modules miss, so a pair with no cell returns nothing, and the specific answers
other modules give ("What should I wear to a funeral?", wedding gift amounts) keep their
higher scores. Asks about meaning or history ("Why do graduates turn the tassel?") are left
to the knowledge module.
"""

import re

from ..core.types import Candidate
from ..knowledge.occasions import cards, holidays, parties

SCORE_FOCUS = 0.72   # the aspect is in the ask clause
SCORE_CARD = 0.76    # above shopping.gift.card_message, whose example is a birthday card
SCORE_TEXT = 0.62    # the aspect is only in the context ("...birthday games. Any tips?")

_PERSON = (r"(?:mom|mum|mother|dad|father|parents?|aunt|auntie|uncle|grandma|grandmother|grandpa|"
           r"grandfather|grandparents?|husband|wife|partner|boss|manager|supervisor|coworker|co worker|"
           r"colleague|teacher|principal|coach|mentor|friend|neighbou?r|nurse|doctor|pastor|brother|"
           r"sister|cousin|in laws?|father in law|mother in law|he|she|they|someone|employee)")

# (occasion, regex, not-regex or None), most specific first: the first match wins.
_OCCASIONS = [
    ("baby_shower", r"baby showers?|baby sprinkles?|sip and see", None),
    ("bridal_shower", r"bridal showers?|wedding showers?|bachelorette(?: party)?|hen (?:party|do|night)", None),
    ("sympathy", r"sympathy|condolences?|bereave\w*|grieving|funerals?|memorial service|celebration of life|"
                 r"passed away|has died|just died|lost (?:his|her|their|my|a|our) (?:mom|mum|mother|dad|father|"
                 r"husband|wife|son|daughter|brother|sister|grandma|grandmother|grandpa|grandfather|parent|"
                 r"child|baby|friend|loved one|partner)", r"\b(?:pet|dog|cat|puppy|kitten)s?\b"),
    ("get_well", r"get well|in (?:the )?hospital|(?:had|having|after|recovering from|before) (?:an? |her |his )?"
                 r"(?:surgery|operation)|recovering|chemo\w*|cancer treatment", None),
    ("thank_you", r"thank you (?:cards?|notes?|letters?|messages?)", r"\binterview\w*\b"),
    ("eid_adha", r"eid al adha|eid ul adha|eid ul azha|bakri eid|bakrid|qurbani", None),
    ("eid", r"eid|eid al fitr|eid ul fitr|ramadan|iftar", None),
    ("lunar_new_year", r"lunar new year|chinese new year|spring festival|tet|seollal|year of the \w+|"
                       r"red envelopes?|hongbao|hong bao|lai see|ang pao", None),
    ("new_years_eve", r"new year's eve|new years eve|nye|new year's party|new years party|new year's day|"
                      r"new years day|new year party|ring in the new year", None),
    ("july_4th", r"fourth of july|4th of july|july 4th|july fourth|july 4|independence day", None),
    ("st_patricks", r"st patrick's day|saint patrick's day|st patricks day|st paddy's|st patty's|"
                    r"st paddys|st pattys|paddy's day", None),
    ("mothers_day", r"mother's day|mothers day|mom's day|mum's day|mothering sunday", None),
    ("fathers_day", r"father's day|fathers day|dad's day", None),
    ("valentines", r"valentine's|valentines?|valentine's day", None),
    ("hanukkah", r"hanukkah|chanukah|hanukah|chanukkah", None),
    ("diwali", r"diwali|deepavali", None),
    ("easter", r"easter", None),
    ("halloween", r"halloween", None),
    ("thanksgiving", r"thanksgiving|friendsgiving", None),
    ("christmas", r"christmas|xmas|secret santa|holiday cards?|holiday party|holiday parties|office party", None),
    ("anniversary", r"anniversar(?:y|ies)", r"\b(?:work|job|company|death|passing)\b"),
    ("engagement", r"engagements?|got engaged|getting engaged|just engaged|are engaged|is engaged|newly engaged|"
                   r"recently engaged",
     r"\b(?:employee|employees|customer|customers|social media|engagement rate|students?|community|civic|"
     r"audience|users?|staff|team|military|rules of engagement|speaking engagement)\b"),
    ("wedding", r"weddings?", r"\bwedding (?:planner|planners|planning business|industry|venue business)\b"),
    ("new_baby", r"new baby|newborn|had (?:a|the|her|their|his) baby|baby (?:was|is|has been) born|"
                 r"new parents|became (?:a )?(?:parents|grandparents)|just had (?:a|twins)", None),
    ("retirement", r"retir(?:e|es|ed|ing|ement)", r"\b(?:retirement (?:accounts?|savings|plans?|funds?|age|income|"
                   r"benefits|portfolio|investments?|calculator|community|communities|home|homes|village)|"
                   r"(?:save|saving|plan|planning|invest|investing|ready|prepare|preparing) for (?:my |our |early )?"
                   r"retirement|401k|ira|pension|social security|early retirement)\b"),
    ("graduation", r"graduat(?:e|es|ed|ing|ion|ions)|commencement|grad party|grad card|grad gift",
     r"\b(?:graduate (?:school|degree|degrees|program|programs|student|students|studies|course|courses|level|"
     r"admissions?|scheme|schemes|job|jobs|position|positions|role|roles|assistant)|post ?graduate|"
     r"undergraduate|grad school|graduated cylinder)\b"),
    ("farewell", r"going away|farewell|leaving (?:party|card|gift|present|do|lunch|drinks)|send off|sendoff|"
                 r"moving away|leaving the (?:company|team|job|firm|office|school)|last day (?:at|of) work", None),
    ("promotion", r"(?:got|gets|getting|earned|on (?:his|her|their|your|the|my)) (?:a |the )?promotion|"
                  r"(?:been|got|was|is|being|getting) promoted", None),
    ("housewarming", r"house ?warming|warming party", None),
    ("new_home", r"new home|new house|new apartment|moved into|first home|first house", None),
    ("milestone_birthday", r"(?:30|40|50|60|65|70|75|80|90|100)(?:st|th)? (?:birthday|bday|party|celebration)|"
                           r"(?:turning|turns) (?:30|40|50|60|65|70|75|80|90|100)\b|(?:thirtieth|fortieth|fiftieth|sixtieth|"
                           r"seventieth|eightieth|ninetieth|hundredth) birthday|"
                           r"(?:30|40|50|60|70|80|90|100)(?:st|th) (?:for|of) (?:my|his|her|our)", None),
    ("kids_birthday", r"(?:kid's|kids|child's|children's|son's|daughter's|toddler's|grandson's|granddaughter's|"
                      r"nephew's|niece's|boy's|girl's|twins|(?:[1-9]|1[0-2])(?:st|nd|rd|th)?|first|second|third|"
                      r"fourth|fifth|sixth|seventh|eighth|ninth|tenth|\d+ year old's) (?:birthday|bday)|"
                      r"birthday (?:party )?for (?:my |our |a )?(?:son|daughter|kid|kids|child|children|toddler|"
                      r"twins|grandson|granddaughter|nephew|niece|(?:\d+|five|six|seven|eight|nine|ten) year old)|"
                      r"(?:son|daughter|kid|child|toddler|twins|grandson|granddaughter) (?:is turning|turns|will be "
                      r"turning|is going to be) (?:[1-9]|1[0-2]|one|two|three|four|five|six|seven|eight|nine|ten)",
     None),
]

_RETIRE_PERSON = re.compile(r"\b(?:retirement (?:party|parties|card|cards|gift|gifts|present|presents|"
                            r"celebration|message|speech|lunch|dinner|send off|sendoff|do|wishes|poem|cake)|"
                            + _PERSON + r"(?:'s)? (?:is |are |will be |just |has |have |finally )*retir\w*|"
                            r"retir\w* (?:next|this|after|from|at the end)|(?:his|her|their|my|your) retirement)\b")
_MILESTONE_N = re.compile(r"\b(30|40|50|60|65|70|75|80|90|100)(?:st|th)?\b|\b(thirtieth|fortieth|fiftieth|"
                          r"sixtieth|seventieth|eightieth|ninetieth|hundredth)\b")
_ORDINAL_WORDS = {"thirtieth": "30", "fortieth": "40", "fiftieth": "50", "sixtieth": "60", "seventieth": "70",
                  "eightieth": "80", "ninetieth": "90", "hundredth": "100"}

# (aspect, regex), narrowest first: the first one that matches the ask clause and has a cell wins.
_ASPECTS = [
    ("money", r"how much (?:money |cash )?(?:should|do|to|would|is it (?:normal|customary|polite|appropriate)|"
              r"is (?:normal|customary|appropriate|typical)|can) (?:i |we |you |people |guests )?"
              r"(?:usually |typically |normally )?(?:give|gift|spend|put|tip|contribute|chip in)|"
              r"red envelopes?|hongbao|hong bao|lai see|ang pao|eidi|how much (?:money|cash)"),
    ("card", r"(?:what|how) (?:should|do|can|could|would|might) (?:i|we|you|one) (?:write|say|sign)|"
             r"what to (?:write|say)|(?:write|say|put|sign) (?:in|on|inside) (?:a |an |the |my |his |her |"
             r"their |our |this )?(?:[\w']+ ){0,3}(?:card|cards|note|notes)|(?:card|note) (?:messages?|wording|"
             r"ideas|verse|verses)|messages? (?:for|in|on|to put in|to write in) (?:a |an |the |my |his |her |"
             r"their )?(?:[\w']+ ){0,3}cards?|(?:sympathy|condolence|retirement|graduation|wedding|anniversary|"
             r"congratulations|congratulatory|get well|thank you|farewell|goodbye|going away|christmas|holiday|"
             r"valentine's|valentines|mother's day|father's day|eid|engagement|baby) (?:messages?|wishes|wording|"
             r"quotes?|greetings?)|how (?:do|should|can) (?:i|you|we) (?:word|sign|write)"),
    ("wear", r"(?:what|which) (?:should|do|can|to|would|could) (?:i |we |you |people |guests )?(?:wear|dress)|"
             r"what to wear|dress code|outfits?|attire|how (?:should|do|to) (?:i |we |you |guests )?dress|"
             r"(?:wear|dress) (?:to|for|on) (?:a |an |the |my |his |her |their )?|colou?rs? to wear"),
    ("rsvp", r"rsvp|r s v p|respond to (?:an|the|a|their) (?:wedding |party )?invitation|reply to (?:an|the|a|their) "
             r"(?:wedding |party )?invitation|decline (?:an|the|a|their) (?:wedding |party )?invitation"),
    ("etiquette", r"etiquette|is it (?:rude|ok|okay|appropriate|polite|acceptable|bad manners|tacky)|"
                  r"(?:do|should) (?:i|we|you|guests) (?:need|have) to|am i (?:expected|supposed) to|"
                  r"are (?:guests|we) (?:expected|supposed) to|plus ones?|bring (?:my|our) (?:kids|children|baby|"
                  r"date|partner|boyfriend|girlfriend)"),
    ("timeline", r"how (?:far|long) in advance|how (?:early|far ahead)|when (?:should|do) (?:i|we|you) (?:send|mail|"
                 r"start|book|plan|order)|timeline|checklist"),
    ("favors", r"favou?rs|goody bags?|goodie bags?|party bags?|loot bags?|return gifts?|take home gifts?"),
    ("games", r"games?|activit(?:y|ies)|icebreakers?|things (?:to do|we can do|to play|for (?:the )?(?:kids|guests) "
              r"to do)|entertainment|what (?:can|should|could) (?:we|the kids|kids|guests) (?:do|play)"),
    ("decor", r"decorat\w*|decor|centerpieces?|centrepieces?|balloons?|backdrop|table settings?|"
              r"(?:color|colour) schemes?"),
    # "bring my girlfriend" asks whether a guest may come (etiquette), not what to bring
    ("bring", r"bring(?! (?:my|our|a) (?:new )?(?:kids|children|baby|date|partner|boyfriend|girlfriend|fiancee?|"
              r"husband|wife)\b)|take (?:with me|along|to (?:the|a|their|his|her|my))|show up with|hostess gifts?|"
              r"host gifts?|arrive with"),
    ("food", r"food|foods|menu|menus|dish|dishes|snacks?|appetizers?|nibbles|finger foods?|"
             r"(?:what|which) (?:should|can|could|do|to|would) (?:i|we|you|people|they|families)? ?"
             r"(?:usually |traditionally |typically )?(?:serve|cook|make|eat|bake|have to eat)|serve|eat|eaten|"
             r"(?:do|does) (?:people|families|they|you|we) (?:usually |traditionally |typically )?(?:make|cook|bake)|"
             r"sweets|mithai|cookies|candy|treats|desserts?|drinks|cocktails?|buffet|meals?|recipes?|dinner ideas"),
    ("gift", r"gifts?|presents?|what (?:should|can|could|do) (?:i|we|you|people) (?:give|get|buy)|"
             r"what to (?:give|get|buy)|(?:get|buy) (?:him|her|them|for)|stocking stuffers?|baskets?"),
    ("celebrate", r"celebrat\w*|traditions?|customs?|how (?:do|does|will|should|can|could) (?:people|you|they|we|"
                  r"families|muslims|hindus|christians|americans|chinese families|i) (?:\w+ ){0,2}?(?:celebrate|"
                  r"mark|observe|spend|honou?r)|what (?:do|does) (?:people|families|you|we) (?:usually |typically |"
                  r"normally |traditionally )?do|ways to (?:celebrate|mark|spend|honou?r)|make it special"),
    ("ideas", r"ideas?|plans|how to spend|what to do (?:for|on)|suggestions?"),
]

# The ask is about meaning, origin or dates: not ours.
_SKIP = re.compile(r"\b(?:why|significance|meaning|mean|means|history|historical|origins?|originate\w*|"
                   r"symboli[sz]e|symbol|stand for|when is|what date|what day)\b")
# "Decorate the cake", "card games" and "a gift card": a different thing than the occasion's aspect.
_NOT_ASPECT = {
    "decor": re.compile(r"\b(?:cake|cakes|cupcakes?|cookies?|gingerbread|eggs?)\b"),
    "games": re.compile(r"\b(?:video games?|game console|gaming|card games?|board game gifts?)\b"),
    "card": re.compile(r"\b(?:speech|toast|eulogy|vows|essay|e ?mail|cover letter|resume|caption|invitations?|"
                       r"invites?|post|tweet|gift cards?|credit cards?|business cards?)\b"),
    "food": re.compile(r"\b(?:dog|cat|pet|puppy|kitten)\b"),
}


def _rx(body):
    return re.compile(r"(?:^| )(?:" + body + r")(?= |$|\?|'s)")


_OCC = [(oid, _rx(body), re.compile(nb) if nb else None) for oid, body, nb in _OCCASIONS]
_ASP = [(aid, _rx(body)) for aid, body in _ASPECTS]
CELLS = {}
for _table in (cards, parties, holidays):
    CELLS.update(_table.CELLS)
KEYWORDS = frozenset("""
    shower showers sprinkle bachelorette hen sympathy condolence condolences bereavement bereaved grieving
    funeral funerals memorial passed died lost well hospital surgery operation recovering chemo thank eid
    ramadan iftar bakri bakrid qurbani lunar chinese festival tet seollal year new nye fourth 4th july
    independence patrick's patricks paddy's patty's paddys pattys mother's mothers mom's mum's mothering
    father's fathers dad's valentine valentine's valentines hanukkah chanukah hanukah chanukkah diwali
    deepavali easter halloween thanksgiving friendsgiving christmas xmas santa holiday office anniversary
    anniversaries engagement engaged wedding weddings baby newborn parents grandparents retire retires
    retired retiring retirement graduate graduates graduated graduating graduation graduations commencement
    grad going farewell leaving send sendoff moving last promotion promoted housewarming house home
    apartment place moved first birthday bday turning thirtieth fortieth fiftieth sixtieth seventieth
    eightieth ninetieth hundredth turns envelope envelopes hongbao
""".split())


def occasion(text):
    """The occasion a normalized message names, or None: ("retirement", None) or
    ("milestone_birthday", "50")."""
    for oid, rx, not_rx in _OCC:
        if not rx.search(text) or (not_rx is not None and not_rx.search(text)):
            continue
        if oid == "retirement" and not _RETIRE_PERSON.search(text):
            continue
        n = None
        if oid == "milestone_birthday":
            m = _MILESTONE_N.search(text)
            n = m.group(1) or _ORDINAL_WORDS.get(m.group(2)) if m else None
        return oid, n
    return None


def aspects(text):
    """The aspects the text asks about, narrowest first."""
    return [aid for aid, rx in _ASP
            if rx.search(text) and not (aid in _NOT_ASPECT and _NOT_ASPECT[aid].search(text))]


class Occasions(object):
    name = "occasions"
    keywords = KEYWORDS
    priority = 4

    def answer(self, turn):
        """(cell id, text, score) for the message, or None."""
        text = turn.text
        focus = turn.focus or text
        if _SKIP.search(focus):
            return None
        found = occasion(text)
        if found is None:
            return None
        oid, n = found
        asp = cell = None
        for where, score in ((focus, SCORE_FOCUS), (text, SCORE_TEXT)):
            asp = next((a for a in aspects(where) if (oid, a) in CELLS), None)
            if asp is not None:
                cell = CELLS[(oid, asp)]
                break
        if cell is None:
            return None
        if asp == "card" and score == SCORE_FOCUS:
            score = SCORE_CARD
        if "{n}" in cell:
            if not n:
                return None
            cell = cell.replace("{n}", n)
        return "%s.%s" % (oid, asp), cell, score

    def propose(self, turn, ctx):
        found = self.answer(turn)
        if found is None:
            return []
        return [Candidate(found[1], found[2], self.name, "occasions." + found[0])]


MODULE = Occasions()
