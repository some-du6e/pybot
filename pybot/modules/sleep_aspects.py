"""Sleep asks x aspects: "I'm having trouble sleeping. Do you think stress is affecting it?",
"Is it bad to use my phone in bed?", "How long should a nap be?", "Why do I keep waking up at 3am?"

Most sleep messages open with the same context sentence ("I'm having trouble sleeping lately.")
and put the real question after it, so a catch-all answer (knowledge sleep.fall_asleep_faster)
fits the context and misses the ask. This module finds the aspect the ask clause names (stress,
age, seasons, caffeine, screens, naps, bedtime, waking at night...) and the kind of ask, then
answers from the aspect x ask table in pybot/knowledge/sleep/aspects.py (format there).

Kinds of ask, read from the ask clause: yes/no asks by direction ("is it bad", "could it be the
cause", "does it help", "is it normal", "should I stop"), how much / how long / what time, why,
what is, and how-to (tips, what can I do). A row answers only the kinds it has a cell for: no
cell, no answer, so the glossary, compare and knowledge modules keep the asks they own.

An aspect named only in the context ("I can't sleep because of my noisy neighbors. Any advice?")
answers when the ask itself names nothing ("any advice?", "why does that happen?"), at a lower
score. Babies, kids and pets, and other senses of sleep (sleeping bags, sleep mode), are left to
their own modules. Scores: 0.72 for an aspect in the ask clause, above topical knowledge entries
(0.39 to 0.69) and the verdicts module (0.5 to 0.6); 0.62 for one from the context.
"""

import re

from ..compose.text import pick
from ..core import registry
from ..core.types import Candidate
from ..understanding.common_words import COMMON
from ..understanding.live import is_live
from ..knowledge.sleep.aspect_narrow import INSOMNIA_OR_BAD_PATCH
from . import enough, follow_up

SCORE_ASK = 0.72
SCORE_CONTEXT = 0.62
# The ask points back at the context with a pronoun ("I've started taking magnesium before bed. Does it really
# help?"): the context row answers the ask itself, above general facts about the thing (0.6 to 0.69) but below
# answers to an aspect the ask names.
SCORE_POINTED = 0.70
SCORE_LIST = 0.45  # a list ask on a "lists": False row: below the examples lists (0.52+), above the catch-all
# The ask names something no row knows ("Is it genetic?", "Could low iron be the cause?") after a context sentence
# that names a row ("My legs twitch all night."): that row's answer, above the fallbacks (0.01 to 0.05) and below
# every topical answer, so another module that knows the new aspect still wins.
SCORE_LAST = 0.25


def _rx(body):
    """Whole-word regex on normalized text (lowercase words separated by single spaces)."""
    return re.compile(r"(?:^| )(?:" + body + r")(?= |$)")


# The message is about the user's own sleep: one of these somewhere in it.
SLEEP = _rx(r"sleep|sleeps|sleeping|slept|asleep|sleepy|sleepless\w*|sleepiness|insomnia\w*|bedtimes?|bed time"
            r"|(?:in|into|to|before|from|out of|my|go to|get to|going to) bed|naps?|napping|napped|snor\w*|melatonin"
            r"|ambien|zolpidem|unisom|zzzquil|lunesta|doxylamine|narcolep\w*|c ?pap|bipap|apnoea|apnea"
            r"|(?:nod|nods|nodded|nodding|doze|dozes|dozed|dozing) off|jet ?lag\w*"
            r"|wake|wakes|waking|woke|awake|groggy|grogginess|nightmares?"
            r"|(?:over)?night shifts?|graveyard shifts?|stay up|staying up|stayed up|snooz\w*|bruxism|siestas?"
            r"|grind(?:s|ing)? (?:my |his |her |their |your |our |the )?teeth"
            r"|clench(?:es|ed|ing)? (?:my |his |her |their )?(?:teeth|jaw)|(?:share|shares|sharing|shared) (?:a|the|my|our) bed|jaw clench\w*|night ?guards?"
            r"|ambien|zolpidem|zopiclone|eszopiclone|lunesta|temazepam|restless legs?|rls|willis ekbom|count(?:ing)? sheep"
            r"|keep\w* (?:me|us|you|him|her|them) up(?! to)"
            r"|legs? (?:.* )?(?:at night|every night|each night|all night|in bed|lie down|lying down|lay down|bedtime)"
            r"|sleep ?walk\w*|sleep ?talk\w*|stop(?:s|ped|ping)? breathing (?:\w+ ){0,6}at night"
            r"|(?:at night|every night|each night|in bed|lie down|lying down|lay down|bedtime) (?:.* )?legs?"
            r"|body clock|internal clock|circadian\w*|toss(?:ing|es)? and turn(?:ing|s)?"
            r"|(?:light|heavy|deep|sound|side|back|stomach|front|belly|restless|poor|bad|hot|combination|fitful|lousy"
            r"|terrible) sleepers?"
            r"|teeth grinding|racing thoughts|(?:mind|brain|thoughts) (?:keeps |is |are |will not stop )?racing"
            r"|(?:exercis\w*|work(?:ing)? out|workouts?|gym|training)"
            r" (?:at night|late at night|before bed|in the evenings?)"
            r"|up to (?:pee|use the bathroom|go to the bathroom)|(?:get|getting|got) up (?:in|during) the night"
            # what wakes you: "What's the least annoying alarm tone?", "Do sunrise alarm clocks work?"
            r"|alarm (?:clocks?|sounds?|tones?|ringtones?|noises?|songs?|music)|(?:sunrise|vibrating|gentle|loud) alarms?"
            r"|(?:through|past|hear) (?:my |the )?alarms?|wake ?up (?:lights?|lamps?|alarms?)"
            # "What's the best sound to wake up to?", "Is waking up to music better than a beeping alarm?"
            r"|(?:sounds?|tones?|noises?|ringtones?|songs?|music|tunes?) (?:\w+ ){0,2}to wake (?:up )?to"
            r"|wak(?:e|ing) (?:up )?to (?:a |an |the |my |some |soft |gentle |loud )?(?:music|songs?|radio|beep\w*"
            r"|buzz\w*|sounds?|tones?|birdsong|chimes?|nature sounds|alarms?)"
            r"|(?:beeping|buzzing|blaring|harsh|annoying|musical|radio|gradual|phone) alarms?"
            r"|morning (?:person|people)|night owls?|chronotypes?|early risers?|all ?nighters?|pulled an all"
            r"|(?:up|stayed up) all night|built in clocks?|body's (?:internal |natural |own )?clocks?"
            r"|(?:inner|biological|natural) (?:body )?clocks?|morning routines?"
            r"|(?:temperature|thermostat) (?:\w+ ){0,2}(?:for|in) (?:a |the |my |your )?bedrooms?|bedroom temperature"
            r"|(?:how (?:cold|cool|warm|hot)|what temperature) (?:\w+ ){0,4}bedrooms?"
            # "Is 75 degrees too warm for a bedroom?", "My bedroom is 80 degrees at night. Is that too hot?",
            # "Our bedroom hits 85 degrees in summer. How do we cool it down?"
            r"|\d+ ?(?:degrees?|c|f) (?:\w+ ){0,4}(?:for|in) (?:a |the |my |our |your )?bedrooms?"
            r"|bedrooms? (?:\w+ ){0,3}\d+ ?(?:degrees?|c|f)")
# A night-time worry or drink names sleep only when the ask is about it or asks generally: "I overthink
# everything at night. How do I stop?" is this module's, "I worry about money every night. How do I budget
# better?" is not.
NIGHT = _rx(r"(?:overthink\w*|worry\w*|worries|racing thoughts|ruminat\w*|(?:mind|brain|head|thoughts)"
            r" (?:races|race|racing|keeps racing|keep racing|is racing|are racing|will not (?:stop|shut off|switch off"
            r"|turn off|quiet down|slow down)))"
            r" (?:\w+ ){0,3}(?:at night|every night|all night|in the night|when i lie down)"
            r"|(?:can not|cannot|can't|unable to) (?:switch|shut|turn) (?:my brain |my mind |my head )?off (?:\w+ ){0,2}at night"
            r"|(?:drink|drinking) (?:\w+ ){0,2}(?:water|fluids?) (?:\w+ )?at night")
# "Is it bad to have a TV in the bedroom?" asks about sleep with no sleep word; "What size TV fits my bedroom?"
# and "Where should the TV go in a small bedroom?" are shopping and decor asks.
_BEDROOM_TV = _rx(r"(?:tvs?|televisions?) (?:in|for|out of) (?:the |my |our |your |a |his |her |their )?bedrooms?"
                  r"|bedroom (?:tvs?|televisions?)")
_TV_SHOP = _rx(r"sizes?|inch\w*|mount\w*|walls?|stands?|brands?|buy\w*|cheap\w*|deals?|prices?|resolution|4k|oled|qled"
               r"|smart|which|where|recommend\w*|install\w*|cables?|wires?|wiring|decor\w*|furniture|dressers?|position\w*")
# A bedtime by the clock weighed against another ("Is going to bed at midnight worse than 10pm?"): a
# comparison this module answers (sleep.midnight_myth), unlike other comparisons without an "or"
_CLOCK_CMP = _rx(r"(?:bed|sleep|sleeping|asleep|bedtimes?) (?:\w+ ){0,3}(?:midnight|\d+ ?(?:am|pm)|\d+|one|two|late)"
                 r"(?: \w+){0,3} (?:worse|better|healthier) than"
                 r"|(?:late|early|later|earlier) bedtimes? (?:\w+ ){0,2}(?:worse|better|healthier) than")
# Insomnia against a bad night or patch: a comparison this module answers (sleep.insomnia_signs)
_INSOMNIA_CMP = _rx(INSOMNIA_OR_BAD_PATCH)
# Tiredness alone ("I'm so tired after work. Any easy dinners?") is not about sleep: only rows
# marked "tired" (waking up tired, sleeping too much) answer on it.
TIRED = _rx(r"tired|tiredness|exhausted|exhaustion|drowsy|fatigued?|worn out|sleepy"
            # "Why do I crash every afternoon around 3pm?": sleep.afternoon_dip, a "tired" row
            r"|crash|crashes|crashing|slump|slumps|food coma")
# Someone else's sleep, or another sense of the word: never this module's.
NOT = _rx(r"siesta (?:key|beach|village|resort|hotel|lake|park)|bab(?:y|ies)|newborns?|infants?|toddlers?|kids?|child|children|son|daughter|sons|daughters|teens?"
          r"|teenagers?|preschoolers?|grandchild\w*|grand(?:son|daughter)s?|dogs?|pupp(?:y|ies)|cats?|kittens?"
          r"|pets?|hamsters?|rabbits?|parrots?|my (?:bird|fish|horse|guinea pig)s?|sleeping bags?|sleep mode"
          # sleeper trains, sofas and baby sleepers; "a light sleeper" and "side sleepers" are the user's own sleep
          r"|sleepers? (?:trains?|cars?|carriages?|cabins?|compartments?|berths?|bus\w*|sofas?|couch\w*|chairs?|agents?"
          r"|cells?|hits?|apps?|seats?)|(?:the|railway|railroad|footed|zip up|fleece) sleepers?"
          r"|sleepovers?|put to sleep|sleep on it|sleep train\w*|camping|tent|hammock|sleeping beauty|hibernat\w*"
          r"|(?:smoke|fire|car|burglar|security|house|home|door|intruder|carbon monoxide|co) alarms?|alarm systems?"
          r"|false alarm|biological clock (?:is |keeps )?tick\w*|tick\w* biological clock"
          r"|(?:put|putting|tuck|tucking) (?:my |the |your |our )?(?:garden|vegetable garden|beds|plants|roses) to bed"
          r"|flower beds?|raised beds?|garden beds?|seed beds?"
          r"|tired of|sick and tired|dream (?:job|jobs|vacation|holiday|home|house|car|wedding|trip|team|school|career)"
          r"|dream of (?:becoming|being|owning|opening|starting)|bedtime stor(?:y|ies)|stories"
          r"|(?:good|any|what|which|some|recommend\w*|suggest\w*) (?:\w+ )?(?:books?|novels?|movies?|films?|shows?"
          r"|series)")

# Ask clauses that name nothing of their own: the aspect may come from the context.
_EXTRA_VAGUE = frozenset("""advice tips tip ideas idea suggestions suggestion help helps recommend recommendations
    suggest happen happens happening reason reasons cause causes causing normal okay ok fine anything something else
    do doing done about think know knows tell way ways deal fix solve stop better improve thing things true truth right
    common usual typical unusual weird strange odd wrong
    correct really real accurate case connection link linked related relationship correlation
    bad unhealthy harmful dangerous problem problems serious
    sleep sleeping asleep through supposed still well recover recovery cope manage survive function
    beginner beginners start starting newbie novice first
    actually messing mess messes affecting affect affects hurting hurts ruining ruin ruins harming wrecking
    interfering disrupting impacting break habit habits kick worry worried concerned ease reset adjust handle sort
    take taking find sure helping tested checked diagnosed during""".split())
# "Is that bad?", "Is that actually messing with my sleep?", "Is that normal or should I worry?"
# Words that name nothing once the ask points back with a pronoun: "Is it safe to keep using it long term?",
# "Do they actually help you wake up?", "Will it work?"
_POINTER = _rx(r"it|that|this|they|them|those|these")
_POINTED_VAGUE = frozenset("""safe safer healthy healthier long term keep keeps keeping use using wake waking hurt
    worth work works working soon quickly fast calm down night nights evening evenings bed possible
    used adjust adjusting adapt adapting tired watch watching watched""".split())

# An ask about dreams: the general rows (causes of poor sleep, sleeping better) leave it to sleep_dreams.
_DREAM_ASK = _rx(r"dreams?|dreaming|dreamt|dreamed|nightmares?|night terrors?")

# ---- kinds of ask, read from the ask clause
_YESNO = re.compile(r"^(?:is|are|was|were|am|do|does|did|can|could|will|would|should|shall|may|might|must|has|have"
                    r"|had)\b")
_REQUEST = re.compile(r"^(?:can|could|would|will) you (?:please )?(?:recommend|suggest|help|tell|give|share|explain"
                      r"|describe|list|name|provide|offer)\b|^(?:do|does|did|would) (?:you|anyone|anybody) (?:have"
                      r"|know|recommend|suggest|got)\b|^(?:is|are) there (?:any|some|a|an)\b(?! (?:connection|link"
                      r"|relationship|correlation)\b)|^any\b"
                      r"|^(?:is|are) there (?:anything|something) (?:i|we|you|that|which|to)\b")
# "What's going on?", "What could be happening?": a why ask, not a definition
_GOING_ON = re.compile(r"^what (?:is|could be|might be|would be|else could be) (?:going on|happening|wrong)\b")
_THINK = re.compile(r"^(?:do|would|did) you (?:think|say|reckon|believe)(?: that)? "
                    r"|^(?:i )?wonder(?:ing)? (?:if|whether) ")
_NORMAL = _rx(r"normal|common|usual|typical|natural|weird|strange|odd|unusual")
_QUIT = _rx(r"stop|stopping|quit|quitting|cut|cutting|give (?:it )?up|giving (?:it )?up|avoid\w*|skip\w*|limit\w*"
            r"|reduc\w*|less|fewer|no more|without")
_NEG = _rx(r"bad|harm\w*|unhealthy|dangerous|wrong|hurt\w*|damag\w*|ruin\w*|worse|problem|problems|negative\w*"
           r"|disrupt\w*|interfer\w*|mess\w*")
# "Does X affect sleep?" asks what X does; "Is X the reason I can't sleep?" suspects X of hurting it.
_AFFECT = _rx(r"affect\w*|impact\w*|influenc\w*|to do with|linked|connection|connected|link|related|relationship"
              r"|correlation|make a difference")
_BLAME = _rx(r"caus\w*|because|reason|reasons|blame|behind|responsible|why|keep\w* me|keeps? (?:me )?(?:up|awake)"
             r"|stop\w* me|make\w* (?:it )?(?:hard\w*|difficult|worse)|the culprit")
# "Do older people need less sleep?" asks about a group's need, not about cutting back ("Can I train myself
# to need less sleep?" still is)
_NEED = _rx(r"(?:people|adults|men|women|males|females|teens|teenagers|kids|children|seniors|athletes|we|they"
            r"|you) (?:\w+ ){0,2}(?:need|needs|require|requires) (?:\w+ ){0,2}(?:less|fewer|more)")
_POS = _rx(r"help\w*|good|better|improve\w*|benefi\w*|okay|ok|fine|alright|all right|safe|healthy|work|works"
           r"|worth|recommend\w*|try|a good idea|effective|useful")
_WORRY = _rx(r"worr\w*|concern\w*")
_PERMIT = re.compile(r"^(?:can|could|may|should) (?:i|we|you|people) ")
_AMOUNT = _rx(r"how (?:long|much|many|often|early|late|soon)|what time|(?:at )?what temperature|at what age"
              r"|how (?:cold|cool|warm|hot) (?:should|does|do|is|can|must)"
              r"|when (?:should|do|is|can|to|would|does|will|are)|what (?:is|are) (?:a |an |the )?(?:best|ideal|optimal"
              r"|right|recommended|good|normal|healthy|perfect|proper|average) (?:\w+ )?(?:time|times|bedtime|amount"
              r"|temperature|length|dose|number|age|hour|hours|duration)(?! (?:routines?|rituals?|habits?|snacks?"
              r"|stor(?:y|ies)|drinks?|teas?|music|songs?|playlists?|books?|tips?|ideas?|activit\w*))|how many hours")
_WHY = re.compile(r"^why\b|^how (?:does|do|can|could|would|might|is|are) .*\b(?:affect\w*|impact\w*|influenc\w*"
                  r"|chang\w*|disrupt\w*|interfer\w*|caus\w*|ruin\w*|help|helps"
                  # "How does melatonin work?", not "How do I stay awake at work?"
                  r"|(?<!at )(?<!to )(?<!for )(?<!after )(?<!before )(?<!from )(?<!during )(?<!of )(?<!my )"
                  r"(?<!make it )(?<!make this )(?<!make that )works?)\b"
                  r"|\b(?:effects?|impact) (?:of|on)\b"
                  # "What factors affect sleep quality?", "What affects how well you sleep?"
                  r"|\b(?:factors|things) (?:that |which )?(?:can |could |might |may |often |usually |commonly |most )?"
                  r"(?:affect\w*|impact\w*|influenc\w*|disrupt\w*|interfer\w*|hurt\w*|ruin\w*|worsen\w*|determin\w*)\b"
                  r"|^what does it mean (?:if|when|that)\b"
                  r"|^what (?:can |could |might |may |will |would |else )?(?:affects?|impacts?|influences?|disrupts?"
                  r"|determines?|ruins?|worsens?|interferes?)\b"
                  r"|^what (?:causes|makes|happens)\b|^what (?:could|might|may|would|can|is|are) (?:be )?(?:the )?"
                  r"(?:caus\w*|reasons?|behind)")
_WHAT = re.compile(r"^(?:what|whats) (?:is|are|does) |^(?:tell me|do you know (?:anything|much)|can you tell me"
                   r"|what do you know) (?:about|of) |^(?:can you )?explain ")
# List-shaped asks ("Can you recommend some relaxing music?", "What are some good bedtime drinks?"):
# rows marked "lists": False answer them at SCORE_LIST, so the examples and knowledge lists, which
# name things, win where they have a row.
_LISTY = re.compile(r"^(?:can|could|would) you (?:please )?(?:recommend|suggest|name|list)|recommend\w*"
                    r"|what (?:kind|type|sort|brand)s? of|what are (?:some|good|the best|a few|any)|^(?:any|some) good")
_BEST = _rx(r"best|good|ideal|optimal|right|recommended|normal|healthy|healthiest|perfect|proper|regular|typical"
            r"|average|better|good amount")

# Which cells answer each kind of ask, in order; a yes/no ask reads the row's kind ("harm":
# the row's main question is whether it hurts sleep; "help": whether it helps).
_CHAINS = {
    "normal": ("normal", "yes", "why"),
    "quit": ("quit", "tip"),
    "neg": {"harm": ("bad", "yes", "why"), "help": ("no", "why")},
    "affect": ("yes", "why"),
    "blame": {"harm": ("yes", "why"), "help": ("bad", "no", "yes")},
    "pos": {"harm": ("no", "why"), "help": ("yes", "tip")},
    "plain": ("yes", "why"),
    "amount": ("amount",),
    "why": ("why", "yes"),
    "what": ("what",),
    "best": ("what", "amount", "tip"),
    "tip": ("tip",),
    "choice": (),  # "Is it better to wake up to music or a beep?": only keyed cells tagged "choice" answer
    # a choice no row weighs ("Should I sleep on my back or my side?"): the named row's advice, at SCORE_LAST
    "pick": ("tip", "yes", "why", "what"),
}
_NOT_WHAT = frozenset(k for k in _CHAINS if k not in ("what", "choice"))  # choices are opt-in
_YESNO_ASKS = frozenset(("normal", "quit", "neg", "affect", "blame", "pos", "plain"))
# "Does it help or hurt?", "Is that good or bad for my sleep?": an effect ask, not a choice
_BOTH = _rx(r"(?:help\w*|good|better|benefi\w*) or (?:hurt\w*|harm\w*|bad|worse|hinder\w*)"
            r"|(?:hurt\w*|harm\w*|bad|worse) or (?:help\w*|good|better)"
            # "Does a hot bath help me sleep or wake me up more?", "Does reading help or does the screen keep me awake?"
            r"|help(?:s|ed)? (?:\w+ ){0,4}or (?:\w+ ){0,4}(?:hurt\w*|harm\w*|worse|hinder\w*|ruin\w*|mess\w*"
            r"|disrupt\w*|interfer\w*|harder|keep\w* (?:\w+ )?(?:up|awake)|wak(?:e|es|ing) (?:\w+ )?up|stimulat\w*)")
# "once or twice a night", "two or three times", "an hour or two": a count, not a choice between two things
_COUNT_OR = re.compile(r"(?:^| )(?:once|one|two|three|four|five|six|seven|eight|nine|ten|\d+|a|an)(?: \w+)? or "
                       r"(?:twice|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)(?= |$)")
# "Is it safe every night, or will my body stop making its own?" adds a yes/no ask, unless it weighs options
_CHOICE = re.compile(r" or (?!not(?: |$)|no(?: |$)|so(?: |$)|off(?: |$)|(?:will|could|can|might|does|would) (?:it|that|this"
                     r"|they|my body|the body|your body|i) (?!be (?:better|best|smarter|wiser|easier))|(?:should i |do i )?(?:just )?wait\b|(?:leave|take|keep) (?:it |them )?off\b|should (?:i|we) (?:be )?(?:worr\w*|concerned|see|call"
                     r"|talk|get|check|ask)|(?:should (?:i|we) )?(?:try |do |use )?(?:something|anything) (?:else|different)"
                     r"|(?:is|are) (?:it|that|this|there) (?:something|anything) "
                     # "Is a navy bedroom too gloomy, or is it actually good for sleep?" asks for a verdict
                     r"|(?:is|are) (?:it|that|this|they) (?:actually |really |still |even |just |totally |perfectly )?"
                     r"(?:good|fine|okay|ok|alright|healthy|safe|normal|helpful|beneficial|harmless|bad|harmful"
                     r"|unhealthy|dangerous|a problem)(?: |$)"
                     # "Does counting sheep work, or is that just an old saying?" is a yes/no ask
                     r"|(?:is|are|was) (?:it|that|this|they|those|these) (?:just |all |only |really |simply |more of )?"
                     r"(?:a |an )?(?:myths?|old wives|old saying|saying|placebo|hype|gimmicks?|marketing|scams?"
                     r"|in (?:my|your) head|made up|nonsense|exaggerat\w*|overrated|urban legends?))"
                     # "Do women need more sleep than men?" asks about a claim, not a choice
                     r"|(?<!more sleep)(?<!less sleep) than ")


class _Row(object):
    __slots__ = ("id", "kind", "rx", "not_", "cells", "keyed", "follow", "general", "tired", "amount_for", "lists")

    def __init__(self, row):
        self.id = row["id"]
        self.kind = row.get("kind", "harm")
        self.rx = _rx(row["ask"])
        self.not_ = _rx(row["not"]) if row.get("not") else None
        self.cells = dict((k, row[k]) for k in ("yes", "no", "bad", "quit", "normal", "why", "amount", "what", "tip")
                          if row.get(k))
        # A keyed cell answers every kind of ask but a bare "what is X" unless it lists its kinds.
        self.keyed = [(_rx(k[0]), k[1], _kinds(k[2]) if len(k) > 2 else _NOT_WHAT) for k in row.get("keyed", ())]
        self.follow = row.get("follow", "")
        self.general = bool(row.get("general"))  # names no aspect: a specific one in the context wins
        self.tired = bool(row.get("tired"))      # answers when tiredness is the only sleep word
        # The how-much / how-long / when asks the amount cell answers: "How long does melatonin take to work?"
        # is not a dose ask.
        self.amount_for = _rx(row["amount_for"]) if row.get("amount_for") else None
        self.lists = row.get("lists", True)

    def cell(self, intent, text, focus=""):
        """(cell name, wordings) for this kind of ask, or None when the row has no cell for it."""
        if self.not_ is not None and self.not_.search(text):
            return None
        chain = _CHAINS[intent]
        if isinstance(chain, dict):
            chain = chain[self.kind]
        for rx, texts, kinds in self.keyed:
            if intent in kinds and rx.search(text):
                return "keyed", texts
        for name in chain:
            if name == "amount" and self.amount_for is not None and not self.amount_for.search(focus):
                continue
            if name in self.cells:
                return name, self.cells[name]
        return None


def _kinds(names):
    """A keyed cell's kinds of ask; "cause" stands for both "affect" and "blame"."""
    out = set(names)
    if "cause" in out:
        out.update(("affect", "blame"))
    return frozenset(out)


def _vague(focus):
    words = focus.split()
    if all(w in COMMON or w in _EXTRA_VAGUE or not w.isalpha() for w in words):
        return True
    return _POINTER.search(focus) is not None and all(
        w in COMMON or w in _EXTRA_VAGUE or w in _POINTED_VAGUE or not w.isalpha() for w in words)


def _choice(focus):
    """A real choice between two things ("Should I nap or go to bed early?"), not "Does it help or hurt?"."""
    return _CHOICE.search(_COUNT_OR.sub(" ", focus)) is not None and _BOTH.search(focus) is None


def intent(turn, focus):
    """The kind of ask in the ask clause: one of the _CHAINS keys."""
    f = focus.replace(" ?", "").strip()
    m = _THINK.match(f)
    core = f[m.end():] if m else f
    yesno = turn.qtype in ("yesno", "opinion") or (_YESNO.match(f) is not None and not _REQUEST.match(f))
    if yesno and not _REQUEST.match(f) and not _AMOUNT.search(f):
        if _BOTH.search(core):
            return "affect"
        if _NORMAL.search(core):
            return "normal"
        if _BLAME.search(core):
            return "blame"
        if _AFFECT.search(core):
            return "affect"
        if _WORRY.search(core):
            return "neg"    # "Should I be worried?" asks whether it's bad, not for permission
        if _QUIT.search(core) and not _NEED.search(core):
            return "quit"   # "Would cutting out caffeine help?" is about giving it up, not taking it
        if _NEG.search(core):
            return "neg"
        if _POS.search(core) or _PERMIT.match(core):
            return "pos"
        return "plain"
    if _AMOUNT.search(f):
        return "amount"
    if turn.qtype == "why" or _WHY.search(f) or _GOING_ON.match(f):
        return "why"
    if turn.qtype in ("definition", "used_for", "explain", "fact") and _WHAT.match(f):
        return "best" if _BEST.search(f) else "what"
    return "tip"


class SleepAspects(object):
    name = "sleep_aspects"
    priority = 0

    def __init__(self):
        self._rows = None
        self.keywords = frozenset("""sleep sleeps sleeping slept asleep sleepy sleepless sleeplessness sleepiness
            insomnia insomniac bedtime bedtimes bed nap naps napping snore snores snoring snored melatonin jet jetlag
            lag wake wakes waking woke awake tired tiredness exhausted drowsy groggy grogginess nightmare nightmares
            night shift shifts stay staying stayed snooze snoozing bruxism grind grinding racing evening evenings
            pee clock circadian toss tossing sleeper sleepers alarm alarms bedroom bedrooms morning owl owls
            chronotype chronotypes riser risers nighter nighters clock clocks napped dozed dozing doze dozes nod
            nods nodded nodding narcolepsy narcoleptic unisom zzzquil doxylamine ambien zolpidem zopiclone eszopiclone
            lunesta temazepam legs leg rls restless sheep clench clenching jaw guard guards sleepwalk sleepwalking
            sleepwalks sleepwalker sleeptalking siesta siestas crash crashes crashing slump slumps coma
            deprivation deprived cpap bipap apnea apnoea""".split())

    def warm(self):
        if self._rows is None:
            rows = []
            for mod in registry.data_modules("pybot.knowledge.sleep"):
                rows.extend(_Row(r) for r in getattr(mod, "ASPECTS", ()))
            self._rows = rows

    def find(self, turn):
        """(row, cell name, wordings, score) for this turn, or None."""
        self.warm()
        text = turn.text
        f = turn.focus or text
        strong = SLEEP.search(text) is not None or (
            NIGHT.search(text) is not None and (NIGHT.search(f) is not None or _vague(f))) or (
            _BEDROOM_TV.search(text) is not None and _TV_SHOP.search(text) is None)
        if not (strong or TIRED.search(text)) or NOT.search(text) or is_live(turn) or (
                turn.qtype == "comparison" and " or " not in f and _CLOCK_CMP.search(f) is None
                and _INSOMNIA_CMP.search(f) is None):
            return None
        focus = turn.focus or text
        kind = intent(turn, focus)
        listy = turn.qtype == "list" or _LISTY.search(focus) is not None
        if (kind in _YESNO_ASKS or turn.qtype == "comparison") and _choice(focus):
            kind = "choice"  # "Should I nap or go to bed early?" is a choice, not a verdict
        rest = text.replace(focus, " ") if focus != text else ""
        vague = bool(rest) and _vague(focus)
        rows = [r for r in self._rows if strong or r.tired]
        specific = [r for r in rows if not r.general]
        general = [r for r in rows if r.general]
        # A specific aspect in the ask; then one from the context when the ask names nothing or only
        # asks generally ("I keep waking up exhausted. What could be the reason?"); then a general row.
        passes = [(specific, focus, True)]
        # a row the message rules out with its own "not" names nothing ("Since I started melatonin my dreams
        # are wild. Is it the pills?" is not sleep.medication's ask)
        named = any(r.rx.search(focus) and not (r.not_ is not None and r.not_.search(text)) for r in specific)
        if named:
            passes = passes[:1]  # the ask names an aspect with no cell for it: another module's ask
        else:
            if rest and (vague or any(r.rx.search(focus) for r in general)):
                passes.append((specific, rest, False))
            passes.append((general, focus, True))
            if vague:
                passes.append((general, rest, False))
        dreamy = _DREAM_ASK.search(focus) is not None
        for group, where, in_ask in passes:
            for row in group:
                if row.general and dreamy:
                    continue  # "What causes nightmares?" is the dream module's, not the poor-sleep causes
                if row.rx.search(where):
                    found = row.cell(kind, text, focus)
                    if found:
                        score = SCORE_ASK if in_ask else (
                            SCORE_POINTED if _POINTER.search(focus) else SCORE_CONTEXT)
                        if listy and not row.lists and kind == "tip":
                            score = SCORE_LIST
                        return row, found[0], found[1], score
        if kind == "choice":
            # No row weighs the two options: the first row the ask names gives its advice, which usually says
            # which option is better, below every topical answer so a module that compares them still wins.
            for group, where, in_ask in passes:
                for row in group:
                    if row.rx.search(where):
                        found = row.cell("pick", text, focus)
                        if found:
                            return row, found[0], found[1], SCORE_LAST
        elif named and (kind in _YESNO_ASKS or kind == "why"):
            # A yes/no or why ask names a row with no cell for its kind ("We got a white noise machine. Will it
            # help us sleep through traffic?" names sleep.noise, which has no pos cell): that row's advice, below
            # every topical answer, so a module that answers the ask itself still wins and the bare fallback does
            # not. Tip and amount asks stay out: "I stayed up late studying. Any tips for the exam?" names
            # sleep.learning but wants exam tips.
            for row in specific:
                if row.rx.search(focus) and not (row.not_ is not None and row.not_.search(text)):
                    found = row.cell("pick", text, focus)
                    if found:
                        return row, found[0], found[1], SCORE_LAST
        if rest and not named:
            return self._last_resort(kind, text, focus, rest, specific + general)
        return None

    @staticmethod
    def _last_resort(kind, text, focus, rest, rows):
        """The context names a row and the ask names something new ("My legs twitch all night. Is it
        genetic?"): a keyed cell of that row answers at the context score, else the
        row's cell for this kind of ask at SCORE_LAST. Amount asks need their own amount cell."""
        for row in rows:
            if not row.rx.search(rest) or (row.not_ is not None and row.not_.search(text)):
                continue
            for rx, texts, kinds in row.keyed:
                if kind in kinds and rx.search(focus):
                    return row, "keyed", texts, SCORE_CONTEXT
            found = row.cell(kind, text, focus)
            # an amount ask takes the row's amount cell, or a keyed cell that lists amount asks itself ("Flying to
            # Tokyo with melatonin in my bag. What time do I take it?"), never a keyed cell by default
            if found and kind == "amount" and found[0] == "keyed":
                found = found if any(t is found[1] and k is not _NOT_WHAT for _, t, k in row.keyed) else None
            if found and (kind != "amount" or found[0] in ("amount", "keyed")):
                # a keyed cell fits the situation the user told ("Daylight saving always throws me off. How
                # can I adjust faster?"), so it answers at the context score
                return row, found[0], found[1], SCORE_CONTEXT if found[0] == "keyed" else SCORE_LAST
        return None

    def propose(self, turn, ctx):
        found = self.find(turn)
        if found is None or enough.MODULE.propose(turn, ctx):
            return []  # a verdict computed on the user's own hours beats a general answer
        row, name, texts, score = found
        ans = pick(ctx.rng, texts)
        if name == "tip" and row.follow:
            ans = follow_up.close(turn, ctx, ans, row.follow)
        return [Candidate(ans, score, self.name, row.id + ":" + name)]


MODULE = SleepAspects()
