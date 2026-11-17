"""Glossary: answer "what is X?" definition questions from term tables.

Tables live in pybot/glossary/ (any .py file, subfolders too) as TERMS = [...]:

    {"term": "kettlebell",                   # the headword, as people type it
     "aka": ["kettle bell"],                 # optional other names (plurals are added for you)
     "def": "A kettlebell is ...",           # one or two sentences with one concrete example
     "use": "A kettlebell is used for ...",  # optional answer to "what is X used for?"
     "sense": ["gym", "workout"]}            # optional: this entry fires only when one of these
                                             # words is in the message (for names with two meanings)

The module finds the thing being asked about ("what is a X", "what's X", "what does X mean",
"have you heard of X", "can you tell me what X is", "<sentence about X>. What is it?"), drops
articles and qualifiers ("in simple terms", "in school", "in a food chain"), and answers only
when that exact name is in a table. A miss returns nothing, so other modules can answer.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding.normalize import normalize

# Not after one letter and a period, so "What does e.g. mean?" and "P.S." stay one sentence.
_SENTENCES = re.compile(r"(?<=[.!?;:])(?<!\b[A-Za-z]\.)\s+|\n+")

# Frames that embed "what X is": "I don't really understand what X is", "I'm not quite sure what it means".
_NOT_KNOW = (r"(?:i (?:do not|did not|never) (?:really |quite |fully |exactly |even )?(?:know|knew|understand|understood"
             r"|get|got)|i have (?:never )?(?:really )?(?:no idea|no clue|understood|known)|no idea|not (?:really |quite "
             r"|exactly |entirely |totally |too |so )?sure|i (?:still )?wonder|wondering|i can not remember|i do not remember"
             r"|i forgot|i forget|(?:i am )?trying to (?:understand|figure out|work out))")
# Every frame that embeds "what it is" or "what the purpose of it is": "can you tell me", "do you know", "I'd like to
# know", "I'm curious", and the not-knowing frames above.
_ASK_FRAME = (r"(?:(?:can|could|would) you (?:please )?(?:tell me|explain(?: to me)?|describe)|(?:do|does) (?:you|anyone)"
              r" know|tell me|explain(?: to me)?|i would (?:like|love) to know|i (?:want|need) to know|(?:i am )?curious"
              r"|asked me|asked us|asked|" + _NOT_KNOW + r")")
# "Explain X like I'm five", "in plain language": the user wants it simple, which a definition is.
_SIMPLY = (r"(?:(?:like|as if) i (?:am|was|were) (?:a |an )?(?:five|5|six|6|ten|10|kid|little kid|child|toddler|beginner"
           r"|complete beginner|total beginner|(?:five|5|six|6|ten|10) year old)|(?:to|for) (?:a |an )?(?:five|5|six|6|ten"
           r"|10) year old|for dummies|eli5|in (?:simple|simpler|plain|easy|lay|layman|laymans|layman's|everyday|basic"
           r"|kid friendly) (?:terms|words|language|english)|in (?:a|an) (?:simple|easy|basic) way|in a few words"
           r"|in one sentence|simply)")
# Cause and process asks ("what causes X", "why do we get X", "how do X form", "how is X made") are answered
# only from an entry's `cause` text. Who the "why do ... get X" asks are about:
_WHO = (r"(?:we|people|humans|you|i|kids|children|babies|toddlers|teenagers|teens|some people|most people|everyone"
        r"|everybody|our bodies|our body|your body|the body|my body|animals)")
# ... and whom "what makes ... yawn" asks are about.
_WHOM = (r"(?:us|people|humans|you|me|kids|children|babies|toddlers|someone|a person|our bodies|your body|the body"
         r"|my body|animals)")
_OFTEN = (r"(?:(?:exactly|actually|really|usually|typically|normally|mainly|mostly|generally|commonly|often|sometimes"
          r"|even|ever|still|all|always|suddenly) )?")
_CAUSE_VERB = (r"(?:(?:can|could|might|would|will|does|did|do|is|are|was|were) )?(?:be )?(?:causes?|caused|causing"
               r"|creates?|created|produces?|produced|triggers?|triggered|leads? to|led to|brings? on|brought on"
               r"|starts|started|is behind|are behind|was behind)")
_REASON = (r"(?:the |some (?:of the )?)?(?:(?:main|primary|biggest|leading|real|usual|common|most common|actual|root"
           r"|underlying|major|key|basic|scientific|exact|true|natural) )*(?:causes? of|causes? behind|reasons? for"
           r"|reasons? behind|science behind)")
_HAPPEN_WORDS = "happen|happens|occur|occurs|form|forms|develop|develops|exist|exists|appear|appears|start|starts|begin|begins"
_HAPPEN = r"(?:" + _HAPPEN_WORDS + r")"
_FORMED = r"(?:formed|made|created|produced|developed|caused|born|carved|started)"
_IT = r"(?:it|they|them|this|that|these|those)"

# Patterns run on one normalized sentence with any trailing "?" removed. The leading ".*"
# makes each one take the last ask in the sentence ("i was wondering what is a lever").
_ASKS = (
    # Before the "it" asks, which would take the "what it is" at its end.
    ("def", re.compile(r".*(?:^| )(?:heard|read|seen|hearing|reading) (?:of|about) (?P<s>.+?)(?: lately| recently)?"
                       r"(?: but| and) (?:i )?(?:am |i am )?(?:do not know|not sure|have no idea|wonder|was wondering)"
                       r" (?:exactly )?(?:what (?:it is|they are|that is|it means|those are)|how (?:it works|they work|that works))$")),
    ("it", re.compile(r"(?:^| )what (?:exactly |actually |really )?(?:is|are|was|were) (?:it|that|this|they|those|these)"
                      r"(?: exactly| actually| really| again)?$")),
    # "What does that even mean?", "what does that genre mean?", "what do they mean by that?". Not "what does it
    # actually mean?", which asks for more than the definition (music.genre.world_music_label).
    ("it", re.compile(r"(?:^| )what (?:does|do) (?:it|that|this|they|those)(?: (?:term|word|phrase|genre|label|name"
                      r"|one))? (?:even )?(?:mean|stand for)(?: exactly| though)?$")),
    ("it", re.compile(r"(?:^| )what (?:does|do|did) (?:he|she|they|people|(?:my|your|his|her|our|their) \w+) "
                      r"(?:even )?mean by (?:it|that|this)$")),
    # "it_does" and "it_for" answer with the entry's use text: "My son wants to be a pilot. What do they do?"
    ("it_does", re.compile(r"(?:^| )what (?:exactly |actually |really )?is the (?:main |real |actual |primary |basic )?"
                           r"(?:purpose|point|use|function|job|role) of (?:it|that|this|them|those|these)$")),
    ("it_does", re.compile(r"(?:^| )what (?:exactly |actually |really )?is (?:its|their) (?:main |real |actual |primary "
                           r"|basic )?(?:purpose|point|use|function|job|role)$")),
    ("it_does", re.compile(r"(?:^| )" + _ASK_FRAME + r" what (?:the (?:main |real |actual |primary |basic )?(?:purpose|point"
                           r"|use|function|job|role) of (?:it|that|this|them|those|these)|(?:its|their) (?:main |real "
                           r"|actual |primary |basic )?(?:purpose|point|use|function|job|role)) (?:is|are)$")),
    ("it", re.compile(r"(?:^| )" + _ASK_FRAME + r" what (?:it|that|this|they) (?:is|are|means|mean|was|were)"
                      r"(?: exactly| actually)?$")),
    # "I'm confused about X. Can you help me understand it?", "... Can you give me a simple definition?"
    ("it", re.compile(r"(?:^| )(?:(?:can|could|would) you (?:please )?)?help me (?:to )?(?:understand|make sense of)"
                      r" (?:it|that|this|them)(?: better| more| a bit| a little)?$")),
    ("it", re.compile(r"(?:^| )(?:(?:can|could|would) you (?:please )?)?(?:give|tell|offer) me (?:a |an |the )?"
                      r"(?:(?:simple|quick|short|basic|brief|clear|easy|good|plain|rough) )*(?:definition|explanation"
                      r"|meaning)(?: of (?:it|that|this|them))?$")),
    ("it", re.compile(r"(?:^| )what (?:is|are) (?:the|its|a) (?:(?:simple|quick|short|basic|brief|clear|easy|plain"
                      r"|actual|exact|real) )*(?:definition|meaning)(?: of (?:it|that|this|them))?$")),
    ("it", re.compile(r"(?:^| )what (?:does|do) (?:it|that|this|they|those) (?:refer to|refers to)$")),
    ("it_does", re.compile(r"(?:^| )what (?:exactly )?(?:does|do) (?:it|that|this|they|those|these) (?:actually )?do"
                           r"(?: exactly)?$")),
    ("it_for", re.compile(r"(?:^| )what (?:is|are) (?:it|that|this|they|those|these) (?:mainly |mostly |usually |"
                          r"actually |really )?(?:used for|good for|for)$")),
    ("it_for", re.compile(r"(?:^| )what (?:do|does|can|would|should) (?:you|people|we|i|someone|one) (?:use|do with) "
                          r"(?:it|them|that|this|those|these) for$")),
    # Only as a sentence of its own: "what is a vpn and how does it work" is a definition ask for "vpn".
    ("it", re.compile(r"^(?:so |and |but |ok |okay )?how (?:does|do) (?:it|that|this|they) (?:work|works)"
                      r"(?: exactly)?$")),
    ("it", re.compile(r"(?:^| )(?:(?:can|could|would) you (?:please )?)?(?:explain|describe) (?:it|that|this|them)"
                      r"(?: to me| more| a bit| a little| further| in more detail| simply| please|" + _SIMPLY + r")*$")),
    ("it", re.compile(r"(?:^| )(?:(?:can|could|would) you (?:please )?)?tell me (?:a bit |a little |more |something )?"
                      r"about (?:it|that|this|them)$")),
    # "I'm worried about soil erosion. What causes it?", "... Why does that happen?", "How do they form?"
    ("cause_it", re.compile(r"(?:^| )what " + _OFTEN + _CAUSE_VERB + r" " + _IT + r"(?: to)?(?: " + _HAPPEN + r")?$")),
    ("cause_it", re.compile(r"(?:^| )what (?:makes|made) " + _IT + r" " + _HAPPEN + r"$")),
    ("cause_it", re.compile(r"(?:^| )what (?:is|are|was|were) " + _REASON + r" " + _IT + r"$")),
    ("cause_it", re.compile(r"(?:^| )what (?:is|are|was|were) " + _IT + r" " + _OFTEN + r"caused by$")),
    ("cause_it", re.compile(r"(?:^| )(?:why|how) (?:does|do|did) " + _IT + r" " + _OFTEN + _HAPPEN + r"(?: .+)?$")),
    ("cause_it", re.compile(r"(?:^| )how (?:is|are|was|were) " + _IT + r" " + _OFTEN + _FORMED + r"(?: .+)?$")),
    # "What makes a game a roguelike?", "what makes something a cult classic?": the name after the second article.
    ("def", re.compile(r".*(?:^| )what (?:exactly |actually |really )?makes (?:something|anything|it|this|that|them"
                       r"|(?:a|an|the|any) (?:\w+ ){0,2}?\w+) (?:count as |qualify as |considered )?(?:a|an) (?P<s>.+)$")),
    # Direct cause asks. The name must match exactly; a name without a cause text lets later patterns try.
    ("cause", re.compile(r".*(?:^| )what " + _OFTEN + r"(?:causes?|caused|makes?|made|triggers?) " + _WHOM
                         + r" (?:to )?(?:get |have |catch )?(?P<s>.+)$")),
    ("cause", re.compile(r".*(?:^| )what " + _OFTEN + _CAUSE_VERB + r" (?P<s>.+?)(?:(?: to)? " + _HAPPEN + r")?$")),
    ("cause", re.compile(r".*(?:^| )what (?:makes|made) (?P<s>.+?) " + _HAPPEN + r"$")),
    ("cause", re.compile(r".*(?:^| )what (?:is|are|was|were) " + _REASON + r" (?P<s>.+)$")),
    ("cause", re.compile(r".*(?:^| )what the (?:main |real |actual )?(?:causes?|reasons? for) (?P<s>.+?) (?:is|are|was|were)$")),
    ("cause", re.compile(r".*(?:^| )what (?:is|are|was|were) (?P<s>.+?) " + _OFTEN + r"caused by$")),
    ("cause", re.compile(r".*(?:^| )why (?:do|does|did|would|can|could) " + _WHO + r" " + _OFTEN
                         + r"(?:(?:have|get|experience|develop|catch|need) )?(?:so many |so much |a lot of |lots of )?"
                         r"(?P<s>.+)$")),
    ("cause", re.compile(r".*(?:^| )(?:why|how) (?:do|does|did) (?P<s>.+?) " + _OFTEN + _HAPPEN + r"(?: .+)?$")),
    ("cause", re.compile(r".*(?:^| )why (?:is|are|was|were) there (?:so much |so many |any |a |an )?(?P<s>.+)$")),
    ("cause", re.compile(r".*(?:^| )how (?:do|does|did) (?P<s>.+?) (?:get (?:formed|made|created)|come to be|come about)"
                         r"(?: .+)?$")),
    ("cause", re.compile(r".*(?:^| )how (?:is|are|was|were) (?P<s>.+?) " + _OFTEN + _FORMED + r"(?: .+)?$")),
    ("cause", re.compile(r".*(?:^| )how (?:do|does|did) (?:they|you|we|people|factories|farmers|companies|bees"
                         r"|silkworms|oysters) (?:make|produce|get) (?P<s>.+)$")),
    # Embedded: "I want to know why earthquakes happen", "not sure how hail forms", "explain how glass is made".
    ("cause", re.compile(r".*(?:^| )(?:know|wonder|wondering|wondered|sure|curious|explain|tell me|understand|idea|learn"
                         r"|learning|figure out|remember) (?:why|how) (?P<s>.+?) " + _OFTEN
                         + r"(?:" + _HAPPEN_WORDS + r"|(?:is|are|was|were|get|gets) " + _FORMED + r")(?: .+)?$")),
    ("cause", re.compile(r".*(?:^| )(?:know|wonder|wondering|wondered|sure|curious|explain|tell me|understand|idea|learn"
                         r"|learning|figure out) why " + _WHO + r" " + _OFTEN + r"(?:(?:have|get|need) )?(?P<s>.+)$")),
    # "Why do zebras have stripes?", "why can't penguins fly?", "what makes cats purr?": the rest of the question
    # is the name, so only a row that lists that phrase answers (causes_why.py).
    ("cause", re.compile(r".*(?:^| )why (?:do not|does not|did not|is not|are not|can not|cannot|do|does|did|is|are"
                         r"|was|were|can) (?P<s>.+)$")),
    ("cause", re.compile(r".*(?:^| )what (?:makes|made) (?P<s>.+)$")),
    ("use", re.compile(r".*(?:^| )what (?:exactly |actually |really |usually |mainly )?(?:is|are) (?P<s>.+?) (?:used for"
                       r"|used in|good for|for)$")),
    ("use", re.compile(r".*(?:^| )what (?:do|does|can|would) (?:you|people|we|i|someone|one) use (?P<s>.+?) for$")),
    # "What's the main goal of natural language processing?" asks what it is for, like its purpose.
    ("does", re.compile(r".*(?:^| )what (?:exactly |actually |really )?is the (?:main |real |actual |primary |basic "
                        r"|overall |ultimate )?(?:purpose|point|use|function|job|role|goal|aim|objective) of (?P<s>.+)$")),
    ("does", re.compile(r".*(?:^| )what (?:the )?(?:main |real |actual |primary |basic |overall |ultimate )?(?:purpose"
                        r"|point|use|function|job|role|goal|aim|objective) of (?P<s>.+?) (?:is|are)$")),
    ("does", re.compile(r".*(?:^| )(?:i was wondering|i wonder|wondering|do you know|can you tell me|i want to know|"
                        r"not sure|curious about) what (?P<s>.+?) (?:does|do)$")),
    ("does", re.compile(r".*(?:^| )what (?:does|do) (?P<s>.+?) do(?: (?P<q>(?:in|on|at|during|within|inside) .+))?$")),
    ("def", re.compile(r".*(?:^| )what (?:does|do) (?P<s>.+?) (?:mean|stand for|refer to|refers to)"
                       r"(?: (?:in|at|for|when|to|exactly) .+)?$")),
    ("def", re.compile(r".*(?:^| )what is (?:meant by|the meaning of|the definition of) (?P<s>.+)$")),
    ("def", re.compile(r".*(?:^| )what is (?P<s>the (?:term|word) .+)$")),
    # "What does it mean when someone says it's raining cats and dogs?", "what does it mean to call it a day?"
    ("def", re.compile(r".*(?:^| )what (?:does|do) (?:it|that) mean (?:when|if) (?:someone|somebody|people|you|they|"
                       r"a person|he|she|my \w+) (?:says?|tells? (?:you|me|someone) (?:to )?)(?P<s>.+)$")),
    ("def", re.compile(r".*(?:^| )what (?:does|do) (?:it|that) mean to (?P<s>.+)$")),
    # "What do people mean by X?", "what does my teacher mean by X?"
    ("def", re.compile(r".*(?:^| )what (?:do|does|did) (?!(?:it|that|this) )(?:\w+ ){1,2}?mean by (?P<s>.+)$")),
    ("def", re.compile(r"^(?:please )?(?:(?:can|could|would|will) you (?:please )?)?(?:define|(?:(?:give|tell) me )?"
                       r"(?:the |a )?(?:(?:simple|quick|short|basic|brief) )?(?:definition|meaning) of) (?P<s>.+)$")),
    ("heard", re.compile(r".*(?:^| )(?:(?:have|has|did) you (?:ever )?|^ever )(?:heard|hear) (?:of|about) (?P<s>.+)$")),
    ("heard", re.compile(r".*(?:^| )(?:do|did) you know (?:about|of) (?P<s>.+)$")),
    ("heard", re.compile(r".*(?:^| )are you familiar with (?P<s>.+)$")),
    ("def", re.compile(r".*(?:^| )(?:can|could|would|will) you (?:please )?(?:tell me|explain|explain to me|describe)"
                       r" what (?P<s>.+?) (?:is|are|means|mean)$")),
    ("def", re.compile(r".*(?:^| )(?:do you know|i do not know|i am not sure|not sure|i wonder|wondering|"
                       r"i would like to know|i want to know|i need to know|curious|asked me|asked us|asked|"
                       r"explain(?: to me)?|" + _NOT_KNOW + r")"
                       r" what (?P<s>.+?) (?:is|are|means|mean|was|were)(?: and .+)?$")),
    ("def", re.compile(r".*(?:^| )what (?:exactly |actually |really )?is the (?:significance|symbolism|importance|origin)"
                       r" of (?P<s>.+)$")),
    ("def", re.compile(r".*(?:^| )what the (?:significance|symbolism|importance|origin) of (?P<s>.+?) (?:is|was)$")),
    # "What do cherry blossoms symbolize in Japan?", "Why are cows sacred in India?": answered only by a
    # definition that says what the thing stands for (_SAYS_MEANING), and only for the whole name.
    ("symbol", re.compile(r".*(?:^| )what (?:does|do|did) (?P<s>.+?) (?:symboli[sz]e|represent|signify)"
                          r"(?: (?:in|to|for|at|during|among) .+)?$")),
    ("symbol", re.compile(r".*(?:^| )(?:do you know|not sure|i wonder|wondering|want to know|curious|asked me|asked us|"
                          r"asked) what (?P<s>.+?) (?:symboli[sz]es?|represents?|signif(?:y|ies))"
                          r"(?: (?:in|to|for|at|during|among) .+)?$")),
    ("symbol", re.compile(r".*(?:^| )what (?:is|are) (?P<s>.+?) (?:a )?symbols? of(?: (?:in|to|for|among) .+)?$")),
    ("symbol", re.compile(r".*(?:^| )why (?:is|are|was|were) (?P<s>.+?) (?:so |such |really |very |considered |seen as )?"
                          r"(?:important|significant|special|sacred|symbolic|meaningful|revered|celebrated)"
                          r"(?: (?:in|to|among) .+)?$")),
    ("explain", re.compile(r".*(?:^| )(?:(?:can|could|would) you (?:please )?)?(?:tell me|teach me) (?:a bit |a little |"
                           r"something |more |all )?about (?P<s>.+)$")),
    ("explain", re.compile(r".*(?:^| )(?:do|did) you know (?:anything|much|something|a lot) about (?P<s>.+)$")),
    ("explain", re.compile(r".*(?:^| )how (?:does|do) (?P<s>.+?) (?:work|works|function)(?: exactly)?"
                           r"(?: (?P<q>(?:in|on|at|during|within|inside) .+))?$")),
    ("explain", re.compile(r".*(?:^| )(?:can|could|would) you (?:please )?explain (?P<s>.+?)(?: to me)?$")),
    # "Can you explain how compound interest works?", "I'm not sure how a vaccine works."
    ("explain", re.compile(r".*(?:^| )(?:explain|describe|tell me|show me|understand|know|wondering|wondered|wonder|sure|curious"
                           r"|idea|learn|figure out)(?: to me)? how (?P<s>.+?) (?:works|work|functions|function)"
                           r"(?: exactly)?$")),
    # The bare imperative: "Explain photosynthesis to me like I'm five."
    ("explain", re.compile(r"^(?:please |so |ok |okay )?(?:explain|describe) (?:to me )?(?P<s>.+?)(?: to me)?$")),
    ("def", re.compile(r".*(?:^| )what (?:exactly |actually |really )?(?:is|are|was|were) (?P<s>.+)$")),
    # A closing statement: "I'm a teacher and I'm interested in learning more about blended learning."
    ("about", re.compile(r".*(?:^| )(?:interested in|want to learn|wanted to learn|would like to learn|"
                         r"wanting to learn|hoping to learn|keen to learn|curious to learn)(?: learning)?"
                         r"(?: more| a bit| a little| something)? about (?P<s>.+)$")),
    ("about", re.compile(r".*(?:^| )curious about (?P<s>.+)$")),
)

# A pattern that starts with ".*" matches from the start of the sentence whenever it matches
# at all (sentences hold no newline), so match() finds the same span as search() would. It
# skips search()'s retry from every position, which made each miss quadratic in its length.
_FINDERS = tuple((mode, rx.match if rx.pattern.startswith(".*") else rx.search) for mode, rx in _ASKS)
_IT_MODES = frozenset(("it", "it_does", "it_for", "cause_it"))
_SCORE_CAP = {"explain": 0.70, "about": 0.70, "symbol": 0.74, "cause": 0.76}

_LEAD = re.compile(r"^(?:(?:a|an|the|exactly|actually|really|so called|concept of|idea of|notion of|process of|"
                   r"topic of|basics of)\s+)+")
# "the word serendipity", "the idiom piece of cake", "the french word merci": words that name the
# next one. See _drop_lead.
_META = re.compile(r"^(?:(?:english|french|spanish|italian|german|japanese|chinese|latin|greek|hawaiian|hindi|"
                   r"arabic|hebrew|swahili|korean|portuguese|russian|old) )?(?:words?|terms?|phrases?|"
                   r"expressions?|idioms?|sayings?)\s+")
_TRAIL = re.compile(r"(?:\s+(?:exactly|actually|really|again|anyway|though|then|please|for me|briefly|in short|"
                    r"in simple terms|in simple words|in plain english|in a nutshell|in layman's terms|in general|"
                    r"for kids|for a kid|for children|for a child|for beginners|for a beginner|to me|to a kid|"
                    r"to a child|to a beginner|all about|anyways|in the classroom|in my classroom|in classrooms|"
                    r"in education|in schools|in teaching|for my students|for my classroom|in my class|" + _SIMPLY + r"))+$")
# Where a qualifier starts after the name: "producers in a food chain", "magnetism and how does it work".
_QUALIFIER = re.compile(r" (?:in|on|at|during|within|when|while|inside|among|for|according to|"
                        r"and (?:how|why|what|where|when|who|which|is|are|can|could|does|do|should|would|will)) ")
# "What is the time/the weather/the matter" are not definition questions.
_NOT_AFTER_THE = frozenset(("time", "weather", "matter", "date", "day", "temperature", "forecast", "score", "news",
                            "point", "answer", "problem", "deal", "plan", "catch", "rush", "difference", "price",
                            "cost", "population", "capital", "result", "word", "story", "year", "month",
                            "week", "eta"))
# "I'm riding the bus every day now. What's the etiquette?" asks for that place's manners, not what
# etiquette means: with "the", the definition only backs up answers that know the place (0.5, below
# transport_modes cells and knowledge entries about it, above the ask-for-details fallback).
_SITUATIONAL = frozenset(("etiquette", "manners"))
_SITUATIONAL_SCORE = 0.5
# Names people ask about for a current value ("what's the weather forecast for tomorrow", "the
# exchange rate for euros", "the time zone in tokyo"): with "the" and a qualifier, that is not a definition ask.
_LIVE = frozenset(("weather forecast", "forecast", "air quality", "air quality index", "aqi", "uv index", "pollen count",
                   "heat index", "wind chill", "humidity", "wind speed", "dew point", "exchange rate",
                   "currency exchange rate", "interest rate", "time zone", "tide", "tides", "high tide", "low tide",
                   "rush hour", "weather", "temperature", "air pressure", "barometric pressure"))
# Words that may come right before a name the user mentioned earlier ("i am worried about climate change").
_INTRO = frozenset("about of on in into with called named try trying tried doing using use learning learn studying study "
                   "practicing practising started starting start considering consider heard hearing read reading seen saw "
                   "watching playing buying buy getting get taking take joining join is are was were like love enjoy "
                   "discovered mentioned recommended suggested for exploring explore curious understand understanding "
                   "research researching into tried joined bought got found watched noticed be become becoming as "
                   "write writing wrote uses celebrate celebrates celebrated celebrating understood across explained "
                   "taught covered covering discussed discussing learned learnt encountered introduced "
                   "saying says said texting texted texts seeing".split())
# "I keep hearing the term inflation": a word naming the name ("term", "word") is skipped like an article,
# but only after "the", "this" or "that": in "a word cloud" or "word art" it is part of the name.
_NAMING = frozenset(("term", "word", "phrase", "expression", "concept", "acronym", "abbreviation"))
# Verbs that put a label on something named before it: "calling the office a mockumentary".
_CALLING = frozenset("call calls calling called dub dubs dubbed dubbing label labels labeled labelled labeling "
                     "labelling describe describes described describing consider considers considered "
                     "nickname nicknamed".split())
_SKIP_BEFORE = frozenset(("a", "an", "the", "this", "these", "that", "those", "some", "something", "so",
                          "thing")) | _NAMING
_CONTEXT_TRAIL = re.compile(r"(?:\s+(?:in school|at school|in class|in my class|in science class|in my science class|"
                            r"lately|recently|a lot|these days|right now|for a while|online|on the news|on tv|"
                            r"on social media|from a friend|from my friend|from friends|everywhere|so much|a bit|"
                            r"a little|more|today|this year|this week|at the moment|better|further|properly|"
                            r"for (?:taking notes|note taking|studying|my studies|school|exams|my exams|tests|"
                            r"my tests|class|my class|my classes|my students|teaching|revision|memorizing)|"
                            # where or when they met the name: "I came across X in a book", "someone mentioned X at work"
                            r"in (?:a|an|the|my|our|his|her|their) (?:book|article|magazine|novel|newspaper|paper|podcast|"
                            r"video|movie|film|show|documentary|lecture|meeting|textbook|game|song|story|news story|blog|"
                            r"post|email|report|conversation|discussion|lesson|museum)|at work|at the office|at dinner|"
                            r"at lunch|on (?:a|an|the) (?:podcast|show|website|blog|forum|video|documentary|radio)|"
                            r"on youtube|on tiktok|on reddit|on instagram|the other day|yesterday|last week|last night|"
                            r"this morning|earlier|earlier today|all the time|more and more))+$")
# A school subject after the name is a qualifier: "the concept of slope in algebra".
_SUBJECT_TRAIL = re.compile(r" (?:in|for) (?:my |our )?(?:science|biology|chemistry|physics|math|maths|algebra|geometry|"
                            r"calculus|statistics|graphing|history|geography|english|grammar|literature|art|music|"
                            r"economics|spanish|french|computer science)(?: class| lessons?| homework)?$")
# A sport word in front of one of its terms: "a hockey goalie", "a basketball rebound", "an nba referee".
_SPORT_WORD = frozenset("hockey nhl basketball nba wnba soccer football nfl baseball mlb softball tennis golf cricket "
                        "rugby volleyball lacrosse boxing".split())
# Generic last words dropped when the whole phrase is not a name: "park and ride options", "hiit workouts",
# "a hooking penalty", "a traveling violation".
_HEAD_NOUN = re.compile(r" (?:options?|services?|programs?|programmes?|apps?|methods?|techniques?|systems?|"
                        r"platforms?|classes|class|lessons?|workouts?|exercises?|sessions?|things?|stuff|concept|"
                        r"idea|term|word|approach|strategy|style|trend|movement|lifestyle|cooking|training|practice|dance|"
                        r"music|genre|sport|game|penalty|penalties|fouls?|violations?|infractions?)$")
_COMPARE = re.compile(r" (?:difference|differences|between|versus|vs|compared|compare|or) ")
_CLAUSE_SPLIT = re.compile(r" (?:and|but|so|because) (?=i |we |he |she |they |it |my |our |now )")
# A definition that already says what the thing is for can answer "what is X used for?".
_SAYS_USE = re.compile(r"\b(?:used|use|uses|tool|device|instrument|machine|appliance|app|helps|lets|for|track|"
                       r"tracks|measures|stores|protects|keeps|makes|carries|controls|shows)\b")
# A definition that says what a thing means to people can answer "what does X symbolize?".
# "What is a dictionary used for?" when the definition does not spell out a use ("lists words in
# alphabetical order with their meanings"): it still says what the thing does, so it beats the
# ask-for-details reply, but any module with a real answer about the thing wins.
_PLAIN_USE_SCORE = 0.45
_SAYS_MEANING = re.compile(r"\b(?:symbol\w*|represent\w*|stands? for|sacred|holy|honou?r\w*|celebrat\w*|tradition\w*|"
                           r"spiritual|luck|lucky|fortune|blessings?|remember\w*|heritage|national|signif\w*|pride|"
                           r"worship\w*|ritual\w*|mark|marks|marking)\b", re.I)


def _plurals(phrase):
    words = phrase.split()
    last = words[-1]
    if last.endswith(("s", "x", "z", "ch", "sh")):
        forms = (last + "es",)
    elif last.endswith("y") and len(last) > 2 and last[-2] not in "aeiou":
        forms = (last[:-1] + "ies",)
    elif last.endswith("o"):
        forms = (last + "s", last + "es")
    else:
        forms = (last + "s",)
    return [" ".join(words[:-1] + [f]) for f in forms]


def _names(raw):
    """Every normalized name of a table row: the term, its aka list and their plurals."""
    names = [normalize(n) for n in [raw["term"]] + list(raw.get("aka", ()))]
    for n in list(names):
        if n and not raw.get("no_plural"):
            names.extend(_plurals(n))
    return [n for n in names if n]


class _Term(object):
    __slots__ = ("term", "definition", "use", "cause", "sense", "exact")

    def __init__(self, raw):
        self.term = raw["term"]
        self.definition = raw.get("def", "")
        self.use = raw.get("use", "")
        self.cause = raw.get("cause", "")
        self.sense = frozenset(normalize(w) for w in raw.get("sense", ()))
        # Answers only the name as asked, never after a qualifier or generic last word was dropped:
        # "a day on Mars" and "spring training" are not "day" and "spring".
        self.exact = bool(raw.get("exact"))


def _add_cause(raw, index, heads):
    """Attach a CAUSES row to the entry it explains: the entry with that headword (the one sharing a
    sense word, else the plain one, else the first), else the plain entry under that name, else a new
    entry with no definition. Its names are added wherever they would not give a name two plain entries."""
    head = normalize(raw["term"])
    sense = frozenset(normalize(w) for w in raw.get("sense", ()))
    found = heads.get(head) or [t for t in index.get(head, ()) if not t.sense]
    target = None
    for t in found:
        if (t.sense & sense) if sense else not t.sense:
            target = t
            break
    if target is None:
        target = found[0] if found else _Term({"term": raw["term"], "sense": raw.get("sense", ())})
    if not target.cause:
        target.cause = raw["cause"]
    listed = set(normalize(n) for n in [raw["term"]] + list(raw.get("aka", ())))
    for n in _names(raw):
        entries = index.setdefault(n, [])
        plain = [t for t in entries if not t.sense]
        if target in entries:
            continue
        if target.sense or not plain:
            entries.append(target)
        elif n in listed and not plain[0].cause:
            plain[0].cause = raw["cause"]  # a listed alias with its own entry ("stalagmite") shares the text


class Glossary(object):
    name = "glossary"
    # Every ask pattern contains one of these words.
    keywords = frozenset(("what", "heard", "hear", "hearing", "read", "reading", "seen", "define", "definition",
                          "meaning", "know", "familiar", "explain", "describe", "tell", "teach", "how", "does",
                          "purpose", "function", "interested", "learn", "curious", "why", "understand"))
    priority = 3

    def __init__(self):
        self._index = None
        self._longest = 1

    def warm(self):
        if self._index is None:
            self._load()

    def _load(self):
        index, heads = {}, {}
        mods = list(registry.data_modules("pybot.glossary"))
        for mod in mods:
            for raw in getattr(mod, "TERMS", ()):
                t = _Term(raw)
                heads.setdefault(normalize(raw["term"]), []).append(t)
                for n in _names(raw):
                    entries = index.setdefault(n, [])
                    if t not in entries:
                        entries.append(t)
        for mod in mods:
            for raw in getattr(mod, "CAUSES", ()):
                _add_cause(raw, index, heads)
        self._longest = max([len(k.split()) for k in index] or [1])
        self._index = index

    # -- lookup -------------------------------------------------------------------------

    def _pick(self, name, wordset, cause=False):
        """The entry for `name`: the one whose sense words appear most, else the plain one.
        A name of several words that only one entry uses ("electric current") needs no sense words.
        With `cause`, only entries with a cause text count, and one such entry needs no sense words:
        "what causes mold?" is about the fungus even though "mold" has other meanings."""
        entries = self._index.get(name)
        if not entries:
            return None
        if cause:
            entries = [t for t in entries if t.cause]
            if len(entries) == 1:
                return entries[0]
        else:
            entries = [t for t in entries if t.definition]
        if not entries:
            return None
        if len(entries) == 1 and " " in name:
            return entries[0]
        best, best_hits, plain = None, 0, None
        for t in entries:
            if not t.sense:
                plain = plain or t
                continue
            hits = len(t.sense & wordset)
            if hits > best_hits:
                best, best_hits = t, hits
        return best or plain

    def _resolve(self, subject, wordset, qualifiers=True, cause=False):
        """Entry for an asked-about phrase, trying the whole phrase, then the part before a qualifier
        (when `qualifiers`), the phrase without a generic last word, and two names joined by "and"."""
        s = _TRAIL.sub("", subject.strip())
        if cause and s.startswith(("a ", "an ")):
            t = self._pick(s, wordset, cause)  # "what causes a cold?" is not "why do i get cold?"
            if t:
                return t, 0.78
        had_the = s.startswith("the ")
        if had_the:
            t = self._pick(s, wordset, cause)  # names that keep their article: "the cloud", "the renaissance"
            if t:
                return t, 0.78
        s = self._drop_lead(s)
        if not s or (had_the and (s in _NOT_AFTER_THE or s in _LIVE)):
            return None, 0.0
        t = self._pick(s, wordset, cause)
        if t:
            return t, (_SITUATIONAL_SCORE if had_the and s in _SITUATIONAL else 0.78)
        sport, _, rest = s.partition(" ")
        if sport in _SPORT_WORD and rest:
            # "What does a hockey goalie do?": the sport word qualifies a term of that sport, so only an
            # entry about that sport answers ("a hockey period" must not get the punctuation mark).
            t = self._pick(rest, wordset, cause)
            if t and (sport in t.sense or sport in normalize(t.definition).split()):
                return t, 0.74
        m = _QUALIFIER.search(" " + s + " ") if qualifiers else None
        if m and m.start() > 0:
            head = _TRAIL.sub("", s[:m.start() - 1].strip())
            if had_the and (head in _NOT_AFTER_THE or head in _LIVE):
                return None, 0.0
            if head:
                t = self._pick(head, wordset, cause)
                hm = None if t else _HEAD_NOUN.search(head)
                if hm and hm.start() > 0:
                    # "a tripping penalty in hockey": the qualifier and then the head noun go.
                    t = self._pick(head[:hm.start()], wordset, cause)
                if t and not t.exact:
                    return t, (_SITUATIONAL_SCORE if had_the and head in _SITUATIONAL else 0.74)
        m = _HEAD_NOUN.search(s)
        if m and m.start() > 0:
            t = self._pick(s[:m.start()], wordset, cause)
            if t and not t.exact:
                return t, 0.74
        if " and " in s:
            left, right = s.split(" and ", 1)
            a, b = self._pick(self._drop_lead(left), wordset, cause), self._pick(self._drop_lead(right), wordset, cause)
            if a and b and a is not b:
                return (a, b), 0.72
        return None, 0.0

    def _drop_lead(self, s):
        """`s` without leading articles and qualifiers ("a", "the concept of"). After "the", a word that
        names the next one goes too ("the word serendipity" asks about "serendipity"), unless the phrase
        starts with a name of its own ("the word processor on my laptop"). Without "the" it stays, since
        "a word wall", "word of mouth" and "a term paper" are names, not words about words."""
        m = _LEAD.match(s)
        lead, s = (m.group(0).split(), s[m.end():]) if m else ([], s)
        meta = _META.match(s)
        if meta and lead and lead[-1] == "the" and not self._starts_with_name(s):
            s = _LEAD.sub("", s[meta.end():])
        return s.strip()

    def _starts_with_name(self, s):
        words = s.split()
        return any(" ".join(words[:n]) in self._index for n in range(2, min(self._longest, len(words)) + 1))

    def _mentioned(self, sentence, wordset, cause=False):
        """A name the user mentioned at the end of a context sentence ("i am interested in smart clothing")."""
        if _COMPARE.search(" " + sentence + " "):
            return None
        sentence = _CONTEXT_TRAIL.sub("", sentence)
        t = None
        m = _SUBJECT_TRAIL.search(sentence)
        if m:
            t = self._name_at_end(sentence[:m.start()].split(), wordset, cause)
        if t is None:
            t = self._name_at_end(sentence.split(), wordset, cause)
        if t is None and " for " in sentence:
            # "i read about the jigsaw method for group work": the name comes before its purpose.
            t = self._name_at_end(sentence.rsplit(" for ", 1)[0].split(), wordset, cause)
        if t is None:
            # "my son asked me about inflation and i did not know what to say": the name ends a clause.
            parts = _CLAUSE_SPLIT.split(sentence)
            for part in parts[:-1] if len(parts) > 1 else ():
                t = self._name_at_end(_CONTEXT_TRAIL.sub("", part).split(), wordset, cause)
                if t is not None:
                    break
        if t is None and cause:
            t = self._only_cause_name(sentence.split(), wordset)
        return t

    def _only_cause_name(self, words, wordset):
        """The one entry with a cause text named anywhere in the words ("i saw a mirage on the highway"
        before "how does that happen?"), or None when there are none or several."""
        found, i = None, 0
        while i < len(words):
            for n in range(min(self._longest, len(words) - i), 0, -1):
                name = " ".join(words[i:i + n])
                t = self._pick(name, wordset, True) if name in self._index else None
                if t:
                    if found is not None and t is not found:
                        return None
                    found, i = t, i + n - 1
                    break
            i += 1
        return found

    def _name_at_end(self, words, wordset, cause=False):
        for n in range(min(self._longest, len(words)), 0, -1):
            name = " ".join(words[-n:])
            if name not in self._index:
                continue
            i = len(words) - n - 1
            while i >= 0 and words[i] in _SKIP_BEFORE:
                if words[i] in _NAMING and (i == 0 or words[i - 1] not in ("the", "this", "that")):
                    break
                i -= 1
            # "my friend keeps calling twin peaks a cult classic": a naming verb a few words back.
            if i < 0 or words[i] in _INTRO or not _CALLING.isdisjoint(words[max(0, i - 4):i + 1]):
                t = self._pick(name, wordset, cause)
                if t:
                    return t
        return None

    # -- answering ----------------------------------------------------------------------

    def propose(self, turn, ctx):
        if self._index is None:
            self._load()
        if not turn.words:
            return []
        sentences = [normalize(s) for s in _SENTENCES.split(turn.raw.strip()) if s.strip()]
        sentences = [s.replace(" ?", "").replace("?", "").strip() for s in sentences]
        sentences = [s for s in sentences if s]
        wordset = turn.wordset
        found = self._from_sentences(sentences, wordset)
        return [found] if found else []

    def _answer(self, t, mode, score):
        score = min(score, _SCORE_CAP.get(mode, score))
        if mode == "cause":
            return Candidate(t.cause, score, self.name, "glossary.cause:" + t.term)
        if mode in ("use", "does"):
            # "What is X used for?" needs a definition that says what X is for; "what does X do?" and
            # "the function of X" are answered by any definition, since it says what X is and does.
            if t.use:
                return Candidate(t.use, score, self.name, "glossary.use:" + t.term)
            if mode == "use" and not _SAYS_USE.search(t.definition):
                return Candidate(t.definition, _PLAIN_USE_SCORE, self.name, "glossary.use_def:" + t.term)
            return Candidate(t.definition, score - 0.04, self.name, "glossary." + mode + ":" + t.term)
        if mode == "symbol" and not _SAYS_MEANING.search(t.definition):
            return None
        text = "Yes! " + t.definition if mode == "heard" else t.definition
        return Candidate(text, score, self.name, "glossary." + mode + ":" + t.term)

    def _answer_it(self, t, mode):
        """An ask about a name from an earlier sentence. "What do they do?" and "what is the purpose of
        it?" take the use text when the entry has one, else the definition, which says what it is and
        does; "what is it used for?" takes a definition that says what the thing is for at full score,
        and any other definition at _PLAIN_USE_SCORE."""
        if mode == "cause_it":
            return Candidate(t.cause, 0.72, self.name, "glossary.cause_it:" + t.term)
        if mode != "it" and t.use:
            return Candidate(t.use, 0.72, self.name, "glossary.it_use:" + t.term)
        if mode == "it_for":
            if not _SAYS_USE.search(t.definition):
                return Candidate(t.definition, _PLAIN_USE_SCORE, self.name, "glossary.it_use_def:" + t.term)
            return Candidate(t.definition, 0.68, self.name, "glossary.it_for:" + t.term)
        return Candidate(t.definition, 0.72, self.name, "glossary.it:" + t.term)

    def _from_sentences(self, sentences, wordset):
        for i in range(len(sentences) - 1, -1, -1):
            s = sentences[i]
            for mode, find in _FINDERS:
                m = find(s)
                if not m:
                    continue
                if mode in _IT_MODES:
                    before = [s[:m.start()].strip()] + sentences[:i][::-1]
                    for c in before:
                        t = self._mentioned(c, wordset, mode == "cause_it") if c else None
                        if t:
                            answer = self._answer_it(t, mode)
                            if answer:
                                return answer
                            break
                    break
                if mode == "about" and i != len(sentences) - 1:
                    continue  # a statement followed by a real question: answer the question
                # "Tell me about X in Y": Y is part of what they want, so a bare definition of X won't do.
                found, score = self._resolve(m.group("s"), wordset,
                                             qualifiers=(mode not in ("explain", "about", "symbol")),
                                             cause=(mode == "cause"))
                if not found or (mode == "symbol" and isinstance(found, tuple)):
                    continue
                # "What does a point guard do in basketball?": a trailing "in Y" may only name X's own field.
                q = m.groupdict().get("q")
                if q and (isinstance(found, tuple) or not _names_field(found, q)):
                    continue
                if isinstance(found, tuple):
                    text = " ".join(_first_sentence(t.cause if mode == "cause" else t.definition) for t in found)
                    return Candidate(text, min(score, _SCORE_CAP.get(mode, score)), self.name, "glossary.pair")
                c = self._answer(found, mode, score)
                if c is None:
                    break
                return c
        return None


# Words a field qualifier may hold besides the field itself: "in a game of tennis", "in the body".
_FIELD_FILLER = frozenset("a an the of my your our his her their its this that game games match matches sport sports "
                          "team teams class school".split())


def _names_field(t, qualifier):
    """True when every content word of `qualifier` ("in basketball", "in a cell") is in the term's
    definition or its sense words, so the definition still answers the question."""
    words = [w for w in qualifier.split()[1:] if w not in _FIELD_FILLER]
    known = set(w[:-2] if w.endswith("'s") else w for w in normalize(t.definition).split()) | t.sense
    return bool(words) and all(w in known or w.rstrip("s") in known or w + "s" in known for w in words)


def _first_sentence(text):
    m = re.search(r"(?<=[.!?])\s+(?=[A-Z])", text)
    return text[:m.start()] if m else text


MODULE = Glossary()
