"""Creative hobbies: the bot's take on a hobby, starter answers for each craft and art (gear,
techniques, facets), hobbies that build on what the user likes, and collections.

    "I want a creative pastime. What's your view on pottery?"          take
    "I'm thinking of taking up knitting. Would it be a good hobby?"    take
    "I'd love to try candle making. What do I need?"                   facet
    "I'm into calligraphy. Is it hard to learn?"                       facet
    "I paint for fun. Which brushes should I buy?"                     gear
    "Photography is my new thing. How do I shoot the night sky?"       skill
    "I need a new pastime, and I adore fashion."                       likes
    "I want a creative hobby. Can you suggest something relaxing?"     kinds
    "My vinyl records are piling up. How should I store them?"         collect

Rows are data in pybot/knowledge/hobbies/ (HOBBIES, GEAR, SKILLS, INTERESTS, KINDS and
COLLECTIONS; formats in that folder's __init__.py). Names are whole-word phrases of the
normalized text. A row's `loose` names ("cooking", "writing", "painting") only count when the
message is about hobbies ("hobby", "creative", "free time"...), so "Any thoughts on cooking
for a crowd?" or "I'm writing a cover letter" stay with their own areas.

Each intent answers only the ask it recognizes and returns nothing otherwise: definitions
("what is macrame") go to the glossary, "X or Y" to compare, "popular X" to examples and the
popular module, camera and lens asks to devices, and local or live asks to the live module.
"""

import re

from ..core import registry
from ..core.types import Candidate
from . import follow_up

SCORE_TAKE_HOBBY = 0.81  # the same take when the message is about taking up a hobby ("I want a sporty pastime"):
                         # over the sports module's fan takes (0.76 to 0.80), which talk about watching the sport
SCORE_SKILL = 0.82    # a technique for the subject named ("portraits at night"): over the devices
                      # module's general photo tips (0.80), which answer every photo how-to alike
SCORE_TAKE = 0.72     # the bot's take on the hobby the ask names: over topical knowledge and list
                      # answers (0.45 to 0.67), level with exact definitions (glossary 0.72+)
SCORE_GEAR = 0.70     # a pick for the item asked ("the best paint for beginners")
SCORE_FACET = 0.68    # a starter cell for the hobby and the facet asked (supplies, first project...)
SCORE_LIKES = 0.66    # hobbies that build on what the user likes, over the generic creative list (0.54-0.64)
SCORE_KINDS = 0.66    # creative hobbies for a stated need (relaxing, cheap, at home), over the generic list
SCORE_COLLECT = 0.66  # keeping, valuing or finding a collection, over the display tip of the fallback

# The message is about taking up a hobby: a loose name counts only with one of these.
_HOBBY = re.compile(r"\b(?:hobby|hobbies|pastimes?|creative|creatively|crafts?|crafty|crafting|free time|"
                    r"spare time|downtime|something new|new activity|new skill|take up|taking up|took up|"
                    r"get into|getting into|pick up|picking up|for fun|as a beginner|beginners?|interested in|curious about)\b")
_CREATIVE = re.compile(r"\b(?:creative|creatively|artistic|artsy|crafty|crafts?|crafting)\b")
# Work, school and money contexts: a take on the hobby would miss the point.
_NOT_HOBBY = re.compile(r"\b(?:career|careers|job|jobs|degree|major|business|for a living|professional\w*|"
                        r"side hustle|salary|income|homework|assignment|essay|resume|cover letter|wedding)\b")

_PRONOUN = frozenset(("", "it", "this", "that", "they", "these", "those", "one", "doing it", "doing that",
                      "trying it", "that idea", "the idea", "this idea"))

# The bot's take. Each branch captures what the ask is about; a pronoun points back at the context.
# Yes/no branches are anchored at the start of the ask and must end on the verdict word or a fit
# ("a good hobby", "fun for a beginner"): "Is drawing good for kids?" or "What instrument should I
# learn?" are other questions.
_ADJ = (r"(?:really |very |pretty |actually |a )?(?:good|great|fun|nice|worthwhile|rewarding|enjoyable|interesting|"
        r"cool|wise|smart|decent|relaxing|creative|fulfilling|therapeutic|calming)")
_FIT = (r"(?: (?:hobby|idea|choice|option|one|pick|fit|activity|pastime|start|thing|instrument|craft|skill|"
        r"way to (?:relax|unwind|spend (?:my |your )?(?:free |spare )?time|be creative|meet people|start)|"
        r"place to start))?(?: to (?:try|learn|start|pick up|take up|get into|do))?"
        r"(?: for (?:me|a beginner|beginners|someone like me|adults|a newbie|a complete beginner))?")
_LEAD = r"^(?:and |so |but |also |then )?"
_TAKE = re.compile(
    r"\bwhat do you (?:think|reckon|feel) (?:about|of) (?P<a>.*)|\bwhat do you think\b(?P<a2>)"
    r"|" + _LEAD + r"(?:how|what) about (?P<b>.*)"
    r"|\b(?:any )?thoughts (?:on|about) (?P<c>.*)|^(?:any )?thoughts ?\?(?P<c2>)"
    r"|\byour (?:opinion|thoughts|take|view|views) (?:on|of|about) (?P<d>.*)"
    r"|\bhow do you feel about (?P<e>.*)"
    r"|" + _LEAD + r"should i (?:try|take up|get into|start|learn|pick up|go for|give) (?P<f>.*)"
    r"|" + _LEAD + r"(?:do|would) you (?:recommend|suggest) (?P<g>.*)"
    r"|" + _LEAD + r"do you (?:like|enjoy|love) (?P<h>.*)"
    r"|\bwhat (?:are|is) (?:the |some )?(?:benefits?|advantages?|pros|good things|appeal) (?:of|about|to) (?P<i>.*)"
    r"|^(?:and |so )?what (?:are|is) (?:the |some )?(?:benefits?|advantages?|pros|good things|appeal) ?\?? ?$(?P<i2>)"
    r"|" + _LEAD + r"(?:is|would|could|will) (?P<j>[a-z0-9 ]+?) (?:be )?(?:a |an )?" + _ADJ + _FIT + r" ?\?? ?$"
    r"|" + _LEAD + r"(?:is|would) (?P<k>[a-z0-9 ]+?) (?:be )?(?:worth (?:it|trying|learning|doing|a try|a shot|"
    r"getting into|picking up|taking up)|right for me|for me|a good fit)\b"
    r"|^(?:do you think|would you say) (?:that )?(?P<l>[a-z0-9 ]+?) (?:is|would be|could be|will be|are|might be) "
    r"(?:a |an )?" + _ADJ + _FIT + r" ?\?? ?$"
    # A stated plan is an ask for the take too: "I'm thinking about trying pottery."
    r"|^(?:so |and |but )?(?:i am |i have been |i was )?(?:thinking|considering) (?:about |of )?(?:(?:trying|taking up|"
    r"starting|learning|getting into|picking up|doing) )?(?P<m>[a-z0-9 ]+?) ?$"
    r"|^(?:so |and |but )?i (?:have )?(?:always |really |long |been )?(?:want|wanted|wanting|would like|would love|might|"
    r"plan|am planning) to (?:try|take up|start|learn|get into|pick up)(?: how to)? (?P<n>[a-z0-9 ]+?) ?$")
_TAKE_GROUPS = ("a", "a2", "b", "c", "c2", "d", "e", "f", "g", "h", "i", "i2", "j", "k", "l", "m", "n")
_YES_GROUPS = frozenset(("f", "j", "k", "l"))   # yes/no asks: the take opens with "Yes,"

_MAKE = r"(?:make|knit|crochet|sew|paint|draw|build|carve|stitch|fold|bake|write|sketch|photograph|shoot)"

# Facets of a hobby, tried in order: the first that matches the ask decides, so "What should I buy
# to begin?" is a supplies ask, never a start ask. A row without a class cell answers "Where can
# I learn pottery?" with its start cell (_FALL).
_FACETS = (
    ("supplies", re.compile(
        r"\b(?:what|which) (?:\w+ ){0,3}?(?:supplies|materials|tools|equipment|gear|stuff|things|kit|kits|items|"
        r"essentials|basics)\b(?! (?:to|should i) " + _MAKE + r")"
        r"|\bwhat (?:do|would|will|should|does) (?:i|you|we|one|a beginner|beginners|he|she|they) (?:really |actually )?"
        r"(?:need|have to buy|need to buy|need to get|buy|get)\b(?! (?:to )?" + _MAKE + r"\b)"
        r"|\b(?:supplies|materials|tools|equipment|gear|starter kit|kit) (?:do i need|i need|for (?:a )?beginners?|"
        r"to (?:get started|start|begin))\b"
        r"|^(?:and |so |but |also |then )?do i (?:really )?need (?!to (?!buy\b|get\b))(?:a |an |any |special |expensive |my own |to (?:buy|get) (?:a |an )?)?"
        r"\w+(?: \w+){0,3}"
        r" \?$"
        r"|\bneed to (?:buy|get) to (?:start|begin|get started)\b|\bshopping list\b")),
    ("phone", re.compile(
        r"\b(?:can|could|should) i (?:just |really )?(?:use|start with|shoot with|learn on|learn with|stick with|"
        r"get by with) (?:my |a |an |the )?(?:phone|smartphone|iphone|android|cell phone|mobile)\b"
        r"|\b(?:is|are) (?:my |a |an )?(?:phone|smartphone|iphone|phones|smartphones) (?:camera |cameras )?"
        r"(?:good )?enough\b")),
    ("code", re.compile(
        r"\b(?:need to|have to|must|should i) (?:know|learn) (?:how to )?(?:code|coding|program|programming)\b"
        r"|\bwithout (?:coding|code|programming|knowing how to code)\b|\bno code\b"
        r"|\b(?:need|require|requires) (?:coding|programming)\b")),
    ("class", re.compile(
        r"\b(?:take|taking|sign up for|join|enroll in|go to) (?:a |an |some )?(?:\w+ )?(?:class|classes|course|courses|"
        r"lessons?|workshops?)\b"
        r"|\b(?:lessons|classes|class|a teacher|a tutor|an instructor)\b.*\bor\b.*\b(?:teach myself|self taught|"
        r"on my own|online|youtube|by myself)\b|\bteach myself\b|\bself taught\b"
        r"|\bonline (?:classes|courses|lessons|tutorials|resources)\b|\b(?:classes|courses|lessons|tutorials) online\b"
        r"|\b(?:youtube channels|tutorials|online resources|resources|courses|books|websites) "
        r"(?:for(?! (?:a |an |the |my |our )?book (?:club|group))|to (?:learn|help))\b"
        r"|\bwhere (?:can|do|should) i (?:learn|take lessons|find (?:a |good )?(?:class|classes|lessons|tutorials|"
        r"teacher|course))\b")),
    ("first", re.compile(
        r"\b(?:first|beginner|beginners|easy|easiest|simple|starter|good|fun|quick) (?:\w+ )?(?:projects?|patterns?|"
        r"models?|pieces?|designs?)\b"
        # "good tabletop games for game night" is a list ask (examples); only a beginner word makes it this one
        r"|\b(?:first|beginner|beginners|easy|easiest|simple|starter) (?:\w+ )?games?\b"
        r"|\b(?:projects?|patterns?|things) (?:for|to try as) (?:a |an )?(?:beginners?|novices?|newbies?)\b"
        r"|\bwhat (?:should|can|could) (?:i|a beginner) (?:" + _MAKE[3:-1] + r"|try making)"
        r"(?: first| as a beginner| to start| to begin)?\b"
        r"|\bwhat (?:to|should i) " + _MAKE + r" first\b|\bwhat should my first \w+(?: \w+)? be\b"
        r"|\b(?:good|easy|simple|fun|nice|best|great) (?:first )?subjects?\b"
        r"|\b(?:good|easy|simple|fun|nice) (?:subjects?|things?|ideas?|scenes?|objects?) (?:to|for) " + _MAKE + r"\b"
        r"|\b(?:subjects?|ideas?) (?:for|to) (?:painting|drawing|sketching|photograph\w*)\b"
        r"|\bwhat to " + _MAKE + r"\b|\b(?:painting|drawing|sketching|craft|diy) (?:ideas|projects)\b"
        r"|\b(?:what|which) (?:\w+ ){0,2}(?:songs?|chords?|pieces?|tunes?|riffs?) (?:should|can|could|do|would) "
        r"(?:i|beginners?|a beginner) (?:learn|play|start with|practi[cs]e|try)\b"
        r"|\b(?:easy|simple|beginner|first|good|basic) (?:\w+ )?(?:songs?|chords?|pieces?|tunes?|riffs?)\b"
        r"|\b(?:songs?|chords?|pieces?|tunes?|riffs?) (?:that )?(?:are |is )?(?:good|easy|best|great|fun) (?:for|to start)\b"
        r"|\b(?:songs?|chords?|pieces?|tunes?) (?:for|to start) (?:a )?(?:beginners?|novices?)\b")),
    ("famous", re.compile(
        r"\b(?:famous|well known|greatest|best known|most influential|iconic|legendary) (?:painters?|artists?|"
        r"paintings?|photographers?|photos|photographs|works|potters|guitarists|pianists|musicians|writers|authors|"
        r"poets|sculptors)\b|\bmasterpieces\b")),
    ("improve", re.compile(
        r"\bhow (?:can|do|could|should|would) i (?:get better|improve|become better|become a better|level up|"
        r"progress|grow|keep improving)\b|\bimprov(?:e|ing) my\b|\bget better at\b|\bbecome (?:a )?better\b"
        r"|\bnext level\b|\bimprove (?:at|in|faster|quickly)\b"
        r"|\bnot (?:improving|getting (?:any )?better|progressing|making (?:any )?progress)\b|\bplateau\w*"
        r"|\bstopped (?:improving|getting better|progressing)\b|\b(?:in|stuck in) a rut\b"
        r"|\btake (?:it|this|my \w+) (?:more )?seriously\b|\bmore serious about\b")),
    ("techniques", re.compile(
        r"\btechniques?\b|\b(?:basic|beginner|essential|main) (?:\w+ )?(?:skills|strokes|stitches|methods)\b"
        r"|\bwhat (?:stitches|strokes|knots|methods) should i (?:learn|know)\b")),
    # Solving a puzzle: only puzzle rows have this cell, and rows without it let the later facets try (_SOFT).
    ("solve", re.compile(
        r"\bstrateg(?:y|ies)\b|\bhow (?:do|can|should|would|could) (?:i|you|one|we|people) (?:solve|crack)\b"
        r"|\b(?:tips|tricks|advice) (?:for|on|to) (?:solve|solving)\b|\bsolving (?:tips|tricks|methods?)\b"
        r"|\bwhen (?:i am|i get) stuck\b|\bget(?:ting)? unstuck\b")),
    ("practice", re.compile(
        r"\bwhat should i practi[cs]e\b|\bpracti[cs]e (?:routine|schedule|plan)\b"
        r"|\bpracti[cs]e (?:more )?(?:effectively|efficiently|better|smarter)\b"
        r"|\bhow (?:should|do|can) i (?:structure my )?practi[cs]e\b(?! (?:for|before))")),
    ("time", re.compile(
        r"\bhow long\b|\bhow (?:much|often)\b.*\b(?:time|practi[cs]e|spend|take|takes|hours?|minutes?|days?|week)\b"
        r"|\bhow many (?:years|months|weeks)\b.*\b(?:take|takes|until|till|before|to (?:learn|get|become|sound|be"
        r"|play|master))\b"
        r"|\bhow (?:quickly|fast|soon) (?:can|will|could|would|do|does|should) (?:i|you|we|someone|a beginner"
        r"|beginners|an adult|adults|a child|kids|most people|people) (?:learn|get good|get better|pick up|become|master|be able"
        r"|play (?:songs|a song|real songs|simple songs))\b")),
    ("hard", re.compile(
        r"\b(?:is|are) (?!there )(?:it|they|that|this|[a-z]+(?: [a-z]+)?) (?:really |very |too |that |so |actually |"
        r"generally )?(?:hard|difficult|easy|tricky|complicated|challenging)(?: to (?:learn|pick up|get into|"
        r"start|master|do|get the hang of))?\b(?! than)"
        r"|\bhow (?:hard|difficult|easy|tricky) (?:is|are|would it be)\b"
        r"|\b(?:hard|difficult|easy) (?:is it )?to (?:learn|pick up|get into|master)\b(?!.* than)"
        r"|\blearning curve\b|\bcan anyone (?:learn|do)\b")),
    ("cost", re.compile(
        r"\b(?:is|are) (?!there )(?:it|they|that|this|[a-z]+(?: [a-z]+)?) (?:an |a )?(?:really |very |too )?"
        r"(?:expensive|costly|pricey|cheap)\b"
        r"|\bhow much (?:does|do|will|would|did) (?:it|that|this|[a-z]+(?: [a-z]+){0,2}) (?:usually |typically )?cost\b"
        r"|\bhow much (?:money )?(?:do|would|will|should) i (?:need|spend|have to spend|expect to spend)\b"
        r"|\b(?:an )?expensive hobby\b|\bon a budget\b|\bstartup cost\w*|\bcost to (?:start|get started|begin)\b")),
    # Selling what you make: no row has this cell, so "How can I start selling them?" is left to the
    # selling entries (knowledge/hobbies/hobby_life.py) instead of getting the start cell.
    ("sell", re.compile(r"\b(?:sell|selling|resell|reselling)\b")),
    ("start", re.compile(
        r"\bhow (?:do|can|should|would|could|does) (?:i|you|one|a beginner|beginners?|someone) (?:even )?"
        r"(?:get started|start|begin|learn|get into|pick up|take up|try|get going)\b"
        r"|\bwhere (?:do|should|can|could|would) (?:i|you|a beginner|beginners|one) (?:even )?(?:start|begin|learn)\b"
        r"|\bhow to (?:get started|start|begin|learn|get into)\b|\b(?:getting|get) started\b"
        r"|\b(?:tips|advice|pointers|suggestions|recommendations) (?:for|on) (?:a |an )?(?:complete |total |absolute )?"
        r"(?:beginners?|newbies?|novices?|someone (?:new|starting|just starting)|getting started|starting out|"
        r"starting|first timers?)\b"
        r"|\bbeginner (?:tips|advice)\b|\bfirst steps?\b|\bwhat should i know\b|\bbest way to (?:start|begin|learn)\b"
        r"|^(?:do you have )?any (?:tips|advice|pointers)\b|^(?:what are )?some tips\b")),
)
_FALL = {"class": "start"}
_SOFT = frozenset(("solve",))   # facets a row may lack without ending the search
# A short ask with a pronoun points back at its context: "How should I be cleaning and storing them?"
_POINTS_BACK = re.compile(r"\b(?:it|them|these|those)\b")
# A bare ask after a context that names the facet: "I've been painting for years but I'm not improving.
# What should I do?" is an improve ask.
_BARE_ASK = re.compile(r"^(?:so |and |but |ok |okay )?(?:what (?:should|can|could|do) i do(?: about it| now| next)?|"
                       r"what is next|what next|what now|where do i go from here|what do you (?:suggest|recommend)|"
                       r"(?:do you have |got )?any (?:tips|advice|ideas|suggestions|pointers))(?: for me)? ?\?? ?$")
_CONTEXT_FACETS = frozenset(("improve",))
# A bare "Any tips?" after a problem ("my hands hurt after knitting") asks about the problem, not how to start.
_BARE_TIPS = re.compile(r"^(?:do you have |got )?(?:any|some) (?:tips|advice|pointers|suggestions|ideas)\b|^(?:what are )?some tips\b")
_TROUBLE = re.compile(r"\b(?:hurts?|hurting|pain|painful|sore|aches?|aching|trouble|struggl\w*|problems?|issues?|keeps?|"
                      r"will not|can not|cannot|frustrat\w*|mess|messy|stuck|fail\w*|broke|broken|mistakes?|wrong)\b")
_NO_ASK_FACETS = frozenset(("hard", "cost", "phone", "code", "famous", "time", "practice"))   # answers, not invitations

# A pick asked for: "What's the best paint for beginners?", "What kind of brushes should I buy?",
# "Do I need an easel?", "Can you recommend a guitar?"
_GEAR = re.compile(
    r"\b(?:what|which) (?:is |are |would be )?(?:the |a |some |any )?(?:best|good|great|recommended|right|ideal|"
    r"decent|cheap|affordable|first|beginner|starter|nice|quality)\b"
    r"|\b(?:what|which) (?:kind|kinds|type|types|sort|sorts|brand|brands|size|sizes|model|models) of\b"
    r"|\b(?:what|which) (?:\w+ ){1,2}(?:is|are) (?:the )?(?:best|good|recommended|ideal|easiest|right)\b"
    r"|\b(?:what|which) (?:\w+ ){1,2}(?:should|do|would|could|can) (?:i|you|we) (?:buy|get|use|start with|choose|"
    r"pick|recommend|go for|look for)\b"
    r"|\bdo i (?:really |actually )?need (?:a|an|any|to buy|my own|special|expensive)\b"
    r"|\b(?:can|could) you (?:recommend|suggest)\b|\brecommend (?:a|an|some|any)\b|\brecommendations? (?:for|on)\b"
    r"|\bany (?:\w+ )?recommendations\b|\bshould i (?:buy|get|invest in)\b")
# A technique asked for: "How do I take portraits?", "Any tips for drawing faces?"
_HOWTO = re.compile(
    r"\bhow (?:do|can|should|would|could|does) (?:i|you|one|we|people|a beginner)\b|\bhow to\b|\btips?\b|\badvice\b"
    r"|\bbest way to\b|\bany (?:tricks|secrets|pointers)\b|\btricks?\b|\bwhat (?:is|are) the (?:secret|secrets|key|trick)\b"
    r"|\bget better at\b|\bimprove my\b|\bstruggl\w+ (?:with|to)\b|\bhaving trouble\b|\bwhat is the right way\b"
    r"|\bis (?:that|this|it) (?:normal|okay|ok|bad)\b|\bwhat (?:can|should) i do\b|\bshould i (?:stop|keep going)\b")

# A liking clause: "I've always loved music", "I'm really into fashion", "people who like gardening".
_LIKES = re.compile(
    r"\b(?:i|we)(?: (?:really|also|just|always|do|still|absolutely|totally|genuinely|truly|especially|have|"
    r"have always|have really|have also|kind of|sort of|mostly))* (?:like|liked|love|loved|enjoy|enjoyed|adore|"
    r"adored|am (?:really |also |very |quite |pretty |kind of |a bit )?(?:into|passionate about|keen on|fond of|"
    r"good at|drawn to|obsessed with|a (?:big |huge )?fan of)|have (?:a |an )?(?:passion|love|interest) (?:for|in))"
    r"\b(?P<rest>.*)"
    r"|\b(?:people|someone|somebody|those|a person|anyone|folks|me) (?:who|that) (?:like|likes|love|loves|"
    r"enjoy|enjoys|is into|are into|am into|is interested in|are interested in|is passionate about)\b(?P<rest2>.*)"
    r"|\b(?:related to|involving|that involves?|something with|connected to|to do with|combines?) (?P<rest3>.*)")
# What a generic ask for hobby ideas may say besides the interest itself.
_GENERIC = frozenset("""
    ? a about activities activity also am an and any anything are as be can could creative creatively do else
    few for fun give good great have hobbies hobby i idea ideas in interesting is it just kind kinds like
    looking maybe me might more my new of on one ones option options or other people person perhaps please
    recommend recommendation recommendations related similar so some someone something somebody sort that the
    there these thing things this those think to try type types want what which who would you your with folks
    anyone combine combines involving involves enjoy enjoys love loves likes suggest suggestion suggestions
    could pick hobbie pastime pastimes outlet outlets get into take up out check consider fit suit suits
    possibly well too them their its should start choose not no very really crafts craft adults adult
    projects project diy but though although however because since if when
""".split())

# Collections. Collecting data, rainwater, debts or donations is not a hobby collection, and display
# asks stay with the topic fallback's display tip.
_COLLECTION = re.compile(r"\b(?:collector|collectors|collectibles?|collectables?|philatel\w*|numismat\w*|"
                         r"collections?|collecting|i collect)\b")
_NOT_COLLECTION = re.compile(r"\b(?:data|rain ?water|garbage|trash|waste|recycling|debts?|tax|taxes|fees?|"
                             r"payments?|donations?|samples?|evidence|feedback|information|info|points|rewards|"
                             r"miles|museum|library|bills?|rent)\b")
_COLLECT_FACETS = (
    ("value", re.compile(r"\b(?:worth|valuable|value|values|valuing|appraise\w*|apprais\w*|price guide|"
                         r"how much (?:is|are|money|can i (?:get|sell))|sell for)\b")),
    ("find", re.compile(r"\bwhere (?:can|do|should|could|would) i (?:find|buy|get|look for|shop for|search for|"
                        r"hunt for|pick up|trade)\b|\bfind (?:more|new|rare|good)\b|\badd to my collection\b"
                        r"|\b(?:grow|expand|build) my collection\b|\bbest places? to (?:find|buy|look)\b")),
    ("start", re.compile(r"\b(?:start|begin|starting|beginning) (?:a |my |collecting|to collect)\b"
                         r"|\bget(?:ting)? started\b|\bnew collector\b|\bjust started collecting\b"
                         r"|\bhow (?:do|can|should) i (?:start|begin)\b")),
    ("store", re.compile(r"\b(?:organi[sz]\w*|stor(?:e|es|ed|ing|age)|keep(?:ing)? (?:\w+ ){0,3}?(?:organi[sz]ed|"
                         r"safe|in (?:good |great |mint |top )?(?:condition|shape|order)|tidy|neat|track|protected|"
                         r"clean|from)|protect\w*|preserv\w*|sort(?:ing)?|catalog\w*|inventory|track of|arrang\w*|"
                         r"clutter\w*|messy|mess|condition|clean(?:ing)?)\b")),
)
_DISPLAY = re.compile(r"\b(?:display\w*|show (?:it|them|off)|showcas\w*|exhibit\w*|hang|frame|framing)\b")
# A choice between things ("knitting or crochet?") is the compare module's.
_CHOICE = re.compile(r"\b(?:or|than|versus|vs|instead of|compared to|compared with|difference)\b")


def _open_ask(focus, skip):
    """True when the ask clause only asks for ideas, or states the need for a hobby, so a reply built
    from the rest of the message answers it: "Any ideas?", "I need a hobby that lets me make
    things." `skip` holds words the reply already covers (the interest or need itself)."""
    if "?" not in focus and _HOBBY.search(focus):
        return True
    return not [w for w in focus.split() if w not in _GENERIC and w not in skip]


def _phrase_rx(phrases):
    return re.compile(r"(?:^| )(?:" + "|".join(re.escape(p) for p in phrases) + r")(?= |$)") if phrases else None


class _Rows(object):
    """Rows of one table with every name in one alternation, longest first, so "creative writing"
    wins over "writing" at the same place."""

    def __init__(self, rows):
        self.rows = rows
        self.by_name = {}
        for row in rows:
            for n in row.get("names", ()):
                self.by_name.setdefault(n, []).append((row, False))
            for n in row.get("loose", ()):
                self.by_name.setdefault(n, []).append((row, True))
            row["_not"] = _phrase_rx(row.get("not", ()))
        names = sorted(self.by_name, key=lambda n: (-len(n), n))
        # A lookahead tests every word position, so overlapping names are all seen: "learning music
        # theory" holds both "learning music" and "music theory".
        self.rx = (re.compile(r"(?:^| )(?=(" + "|".join(re.escape(n) for n in names) + r")(?= |$))")
                   if names else None)

    def all(self, text, hobby, whole):
        """Rows named in `text`, in order of appearance: loose names need a hobby context, and a
        row's `not` phrases are checked on the whole message."""
        out = []
        for m in (self.rx.finditer(text) if self.rx is not None else ()):
            for row, loose in self.by_name[m.group(1)]:
                if loose and not hobby or row in out:
                    continue
                if row["_not"] is not None and row["_not"].search(whole):
                    continue
                out.append(row)
        return out

    def first(self, text, hobby, whole):
        rows = self.all(text, hobby, whole)
        return rows[0] if rows else None


def _gather(attr):
    rows = []
    for mod in registry.data_modules("pybot.knowledge.hobbies"):
        rows.extend(getattr(mod, attr, ()))
    return rows


# Function words in multi-word names do not route: every name keeps a content word.
_STOP = frozenset("a an the to my your our of in on as with for and or at from up out own i me is it be".split())


def _words(rows):
    out = set()
    for row in rows:
        for n in list(row.get("names", ())) + list(row.get("loose", ())):
            out.update(w for w in n.split() if w not in _STOP)
    return out


def _yes(text):
    """ "Knitting is a great..." -> "Yes, knitting is a great..." (keeps "LEGO" as it is)."""
    head = text[:2]
    if len(head) == 2 and head[1].islower():
        text = text[0].lower() + text[1:]
    return "Yes, " + text


class HobbyTalk(object):
    name = "hobby_talk"
    priority = 0

    def __init__(self):
        self.hobbies = _Rows(_gather("HOBBIES"))
        self.gear = _Rows(_gather("GEAR"))
        self.skills = _Rows(_gather("SKILLS"))
        self.interests = _Rows(_gather("INTERESTS"))
        self.kinds = _Rows(_gather("KINDS"))
        self.collections = _Rows(_gather("COLLECTIONS"))
        self.collect_alone = _Rows([{"id": r["id"], "names": r["alone"], "row": r}
                                    for r in self.collections.rows if r.get("alone")])
        generic = [r for r in self.collections.rows if r.get("generic")]
        self.any_collection = generic[0] if generic else None
        # Likes and needs ("I love music", "something relaxing") count only in a hobby context, so
        # the context words route them; hobby, item and collection names route the other intents.
        self.keywords = frozenset(_words(self.hobbies.rows) | _words(self.gear.rows) | _words(self.skills.rows)
                                  | _words(self.collections.rows) | _words(self.collect_alone.rows) | set("""
            hobby hobbies pastime pastimes creative creatively crafts craft crafty crafting artistic artsy free
            spare downtime skill activity beginner beginners fun collect collects collected collecting collection
            collections collector collectors collectible collectibles collectable collectables philately
        """.split()))

    def propose(self, turn, ctx):
        text = turn.text
        focus = " ".join((turn.focus or text).replace("?", " ?").split())
        hobby = _HOBBY.search(text) is not None
        others = " ".join(s for s in turn.sentences if " ".join(s.replace("?", " ?").split()) != focus) or text
        for intent in (self._collect, self._skill, self._gear, self._facet, self._likes, self._take, self._kinds):
            found = intent(turn, ctx, focus, others, hobby)
            if found:
                return [found]
        return []

    def _hobby(self, focus, others, hobby, text):
        """The hobby the ask is about: named in the ask clause, else in the rest of the message. The
        catch-all row ("something creative") counts only when no specific hobby is named."""
        for part in (focus, others):
            rows = self.hobbies.all(part, hobby, text)
            if rows:
                specific = [r for r in rows if not r.get("generic")]
                return (specific or rows)[0]
        return None

    def _item(self, table, focus, others, hobby, turn):
        """The first row of `table` named in the ask that fits the message's hobby or stands alone
        ("sewing machine", "easel")."""
        rows = table.all(focus, True, turn.text)
        if not rows:
            return None
        about = self._hobby(focus, others, hobby, turn.text)
        for row in rows:
            if row.get("alone") or about is not None and about["id"] in row.get("hobby", ()):
                return row
        return None

    def _skill(self, turn, ctx, focus, others, hobby):
        if not _HOWTO.search(focus):
            return None
        row = self._item(self.skills, focus, others, hobby, turn)
        n = len(focus.split())
        if row is None and (n <= 6 or n <= 12 and _POINTS_BACK.search(focus)):
            # "My fingers hurt. Is that normal?": the trouble is named before a bare ask.
            row = self._item(self.skills, others, others, hobby, turn)
            if row is not None and row.get("focus_only"):
                row = None
        if row is None:
            return None
        return Candidate(follow_up.close(turn, ctx, row["text"], ""), SCORE_SKILL, self.name, "hobby.skill.%s" % row["id"])

    def _gear(self, turn, ctx, focus, others, hobby):
        if not _GEAR.search(focus):
            return None
        row = self._item(self.gear, focus, others, hobby, turn)
        if row is None:
            return None
        return Candidate(follow_up.close(turn, ctx, row["text"], ""), SCORE_GEAR, self.name, "hobby.gear.%s" % row["id"])

    def _facet(self, turn, ctx, focus, others, hobby):
        for facet, rx in _FACETS:
            borrowed = not rx.search(focus)
            if borrowed and not (facet in _CONTEXT_FACETS and others and _BARE_ASK.search(focus)
                                 and rx.search(others)):
                continue
            row = self._hobby(focus, others, hobby, turn.text)
            if row is None:
                return None
            if borrowed and not row.get(facet):
                continue   # a facet read from the context answers only where the row has it
            if facet == "start" and _BARE_TIPS.search(focus) and _TROUBLE.search(others):
                return None
            if facet in _SOFT and not row.get(facet):
                continue
            facet = facet if row.get(facet) else _FALL.get(facet)
            if facet is None or not row.get(facet):
                return None   # the first facet asked decides: a supplies ask is not a start ask
            ask = "" if facet in _NO_ASK_FACETS else row.get("ask", "")
            return Candidate(follow_up.close(turn, ctx, row[facet], ask), SCORE_FACET, self.name,
                             "hobby.%s.%s" % (row["id"], facet))
        return None

    def _take(self, turn, ctx, focus, others, hobby):
        m = _TAKE.search(focus)
        if m is None and len(turn.sentences) > 1:
            # "I'm looking for a new hobby. I'm thinking about trying pottery.": the parser's focus is the
            # stated need, and the plan that names the hobby comes last.
            last = " ".join(turn.sentences[-1].replace("?", " ?").split())
            m = _TAKE.search(last)
            if m is not None and m.group("m") is None and m.group("n") is None:
                m = None
            elif m is not None:
                focus = last
        if m is None or _NOT_HOBBY.search(turn.text) or _CHOICE.search(focus):
            return None
        group = next(g for g in _TAKE_GROUPS if m.group(g) is not None)
        about = m.group(group).replace("?", " ").strip()
        named = self.hobbies.all(focus, hobby, turn.text)
        if not named and about not in _PRONOUN and not about.startswith(("it ", "this ", "that ", "doing it",
                                                                           "trying it")):
            return None   # the ask names something that is not a hobby in the table
        row = self._hobby(focus, others, hobby, turn.text)
        if row is None or not row.get("take"):
            return None
        reply = _yes(row["take"]) if group in _YES_GROUPS else row["take"]
        return Candidate(follow_up.close(turn, ctx, reply, row.get("ask", "")),
                         SCORE_TAKE_HOBBY if hobby else SCORE_TAKE, self.name, "hobby.%s.take" % row["id"])

    def _likes(self, turn, ctx, focus, others, hobby):
        if not hobby or _NOT_HOBBY.search(turn.text):
            return None
        row = None
        for sentence in turn.sentences:
            m = _LIKES.search(sentence)
            if m is None:
                continue
            rest = m.group("rest") or m.group("rest2") or m.group("rest3") or ""
            row = self.interests.first(rest.replace("?", " ").strip(), True, turn.text)
            if row is not None:
                break
        if row is None:
            return None
        names = set()
        for n in row.get("names", ()):
            names.update(n.split())
        if not _open_ask(focus, names) and _LIKES.search(focus) is None:
            return None   # a specific ask ("What instrument should I learn?") wants its own answer
        return Candidate(follow_up.close(turn, ctx, row["text"], row.get("ask", "")), SCORE_LIKES, self.name,
                         "hobby.likes.%s" % row["id"])

    def _kinds(self, turn, ctx, focus, others, hobby):
        if not hobby or _NOT_HOBBY.search(turn.text):
            return None
        creative = _CREATIVE.search(turn.text) is not None
        rows = [r for r in self.kinds.all(turn.text, True, turn.text) if r.get("creative", True) == creative]
        if not rows:
            return None
        row = rows[0]
        if not _open_ask(focus, set(w for n in row["names"] for w in n.split())):
            return None   # the ask wants something else ("What supplies do I need?")
        return Candidate(follow_up.close(turn, ctx, row["text"], ""), SCORE_KINDS, self.name,
                         "hobby.kinds.%s" % row["id"])

    def _collect(self, turn, ctx, focus, others, hobby):
        if _NOT_COLLECTION.search(turn.text):
            return None
        named = None
        if not _COLLECTION.search(turn.text):
            named = self.collect_alone.first(turn.text, True, turn.text)
            if named is None:
                return None
            named = named["row"]
        for facet, rx in _COLLECT_FACETS:
            # The value, find and start facets must be asked; keeping things in order may be the context,
            # and so may starting one before a bare "Any tips?" ("I want to start collecting vinyl. Any tips?").
            whole = facet == "store" or facet == "start" and _BARE_TIPS.search(focus) is not None
            if not rx.search(turn.text if whole else focus):
                continue
            if facet == "store" and _DISPLAY.search(focus) and not rx.search(focus):
                return None
            row = named or self.collections.first(turn.text, True, turn.text)
            text = (row or {}).get(facet) or (self.any_collection or {}).get(facet)
            if not text:
                return None
            ask = row.get("ask", "") if row is not None and facet == "store" else ""
            return Candidate(follow_up.close(turn, ctx, text, ask), SCORE_COLLECT, self.name,
                             "hobby.collect.%s.%s" % ((row or self.any_collection)["id"], facet))
        return None


MODULE = HobbyTalk()
