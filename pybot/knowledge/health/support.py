"""Health: getting help for stress, anxiety and low mood. Finding a therapist (and one your
insurance covers), whether to see a doctor, someone to talk to, crisis lines, online therapy,
support groups, what therapy costs, the first session, whether you need therapy, and employee
assistance programs.

List asks (kinds of therapy, a list of resources) belong to the examples rows health.therapy
and health.mental_health_resources; definitions
("what is CBT?") to the glossary. Physical, speech and massage therapy are other topics, and
"near me" asks are left to the live module."""

from ._shared import KIDS, PETS, has, is_yesno

MENTAL = ["stress", "stressed", "stressful", "anxious", "anxiety", "depress*", "overwhelm*", "feeling down",
          "feeling low", "low mood", "mental health", "panic*", "burned out", "burnt out", "burnout", "lonely",
          "struggl*", "sad", "upset", "hard time", "difficult time", "rough time", "cope", "coping", "therap*",
          "counsel*", "feelings", "emotions", "emotional*", "suicid*", "grief", "grieving", "trauma"]

NOT_TALK_THERAPY = PETS + ["physical therap*", "physiotherap*", "speech therap*", "occupational therap*",
                           "massage therap*", "art therap*", "music therap*", "near me", "nearby", "in my area",
                           "become a therapist", "becoming a therapist", "be a therapist", "career", "degree",
                           "study to be", "therapy dog*", "light therapy", "cold therapy", "heat therapy",
                           "red light", "hormone therapy", "ice bath*"]

# The ask is about talk therapy itself, whatever the wording.
THERAPY_WORDS = ["therapy", "therapist", "therapists", "therapist's", "counseling", "counselling", "counselor",
                 "counselors", "counsellor", "counsellors", "psychologist", "psychologists", "psychotherapy",
                 "talk therapy", "mental health care", "mental health help"]

UK = ("uk", "nhs", "britain", "british", "england", "scotland", "wales", "gp")


def _find(turn, ctx):
    if has(turn, "insurance", "insured", "in network", "covered", "cover", "covers", "copay"):
        return ("Check your insurer's website or call the number on your card for a list of in-network therapists, "
                "then filter Psychology Today's directory by your insurance to read their profiles. Ask about "
                "copays and session limits up front; if cost is a problem, look for sliding-scale fees or a "
                "community mental health center.")
    if turn.wordset & frozenset(UK):
        return ("In the UK you can refer yourself to NHS Talking Therapies online, without seeing your GP first, or "
                "ask your GP for a referral. For private therapy, the BACP and Psychology Today directories list "
                "therapists by area and specialty, and charities like Mind offer low-cost counseling.")
    return ("Your doctor is a good first stop for a referral, and Psychology Today's directory lets you filter "
            "therapists by location, insurance and specialty, like anxiety or stress. Many employers offer free "
            "sessions through an employee assistance program. Have a short call with two or three and pick the one "
            "you feel comfortable with, since that fit matters most.")


def _doctor(turn, ctx):
    body = ("if stress or anxiety has lasted more than a couple of weeks, is hurting your sleep, work or "
            "relationships, or comes with physical symptoms like chest pain, a racing heart or stomach trouble. "
            "They can rule out physical causes like a thyroid problem and refer you to talking therapy, which works "
            "well.")
    if is_yesno(turn):
        return "Yes, it's worth seeing your doctor " + body
    return "See your doctor " + body


def _crisis(turn, ctx):
    if turn.qtype in ("definition", "fact", "explain") and has(turn, "988"):
        return ("988 is the US Suicide and Crisis Lifeline: call or text 988, or chat at 988lifeline.org, for free, "
                "confidential support from trained counselors 24 hours a day, whether you're in crisis yourself or "
                "worried about someone else.")
    return ("I'm really glad you said something. Please reach out right now: in the US, call or text 988, the Suicide "
            "and Crisis Lifeline; in the UK and Ireland, call Samaritans on 116 123; elsewhere, findahelpline.com "
            "lists free lines in your country. If you're in immediate danger, call your local emergency number. You "
            "don't have to go through this alone.")


def _online(turn, ctx):
    lead = "Yes, for most people " if is_yesno(turn) else "For most people "
    return (lead + "online therapy works about as well as meeting in person, especially for anxiety, stress and "
            "depression, and it's easier to fit into a busy week. Services like BetterHelp and Talkspace match you "
            "with a licensed therapist, and many local therapists offer video sessions too, sometimes covered by "
            "insurance.")


ENTRIES = [
    {"id": "health.help.find_therapist",
     "any": ["find a therapist", "finding a therapist", "find a good therapist", "find a counselor",
             "find a counsellor", "find a psychologist", "find one", "search for a therapist", "look for a therapist",
             "looking for a therapist", "choose a therapist", "choosing a therapist", "pick a therapist",
             "a therapist who", "therapist that takes", "therapist who takes", "takes my insurance",
             "see a therapist", "seeing a therapist", "start therapy", "starting therapy", "get a therapist",
             "get therapy", "see a counselor", "see a counsellor", "a good therapist", "right therapist"],
     "also": [["therap*", "counsel*", "psycholog*"]],
     "not": NOT_TALK_THERAPY + ["should i see", "should i go", "do i need", "worth it", "first session",
                                "first appointment", "online", "cost*", "how much", "afford", "expensive"],
     "answers": [_find],
     "ask": ""},

    {"id": "health.help.see_doctor",
     "any": ["see a doctor", "see my doctor", "see the doctor", "see a gp", "see my gp", "talk to my doctor",
             "talk to a doctor", "tell my doctor", "go to the doctor", "visit a doctor", "call my doctor",
             "need a doctor", "see a professional", "get it checked"],
     "also": [["stress", "stressed", "anxious", "anxiety", "depress*", "overwhelm*", "feeling down", "feeling low",
               "low mood", "mental health", "panic*", "burned out", "burnt out", "burnout", "sad all the time"]],
     "not": PETS + KIDS + ["appointment tomorrow", "insurance", "prepare", "what should i ask", "questions to ask"],
     "answers": [_doctor],
     "ask": ""},

    {"id": "health.help.talk",
     "any": ["talk to someone", "talk to somebody", "someone to talk to", "somebody to talk to", "who can i talk to",
             "who should i talk to", "who do i talk to", "need to talk", "talk to a professional",
             "talk to a counselor", "talk to a counsellor", "talk to a therapist", "vent to", "open up to",
             "who can i call", "who should i call", "where can i find support", "where can i get support",
             "where can i get help", "where can i find help", "where do i get help", "where should i go for help"],
     "also": [MENTAL],
     "not": PETS + KIDS + ["my boss", "manager", "hr", "coworker*", "teacher", "insurance", "bank", "landlord",
                           "lawyer", "suicid*", "kill myself", "end my life", "want to die"],
     "answers": ["Start with someone you trust, like a friend, partner or family member, since just saying it out "
                 "loud helps. For professional support, your doctor can refer you to a counselor or therapist, and "
                 "many employers and schools offer free counseling. If you ever feel unsafe or in crisis, call or "
                 "text 988 in the US, or Samaritans on 116 123 in the UK, any time."],
     "ask": ""},

    {"id": "health.help.hotline",
     "any": ["hotline", "hotlines", "helpline", "helplines", "warmline*", "warm line*", "crisis line*", "crisis text",
             "number i can call", "number to call", "line i can call", "text line", "someone i can call",
             "call just to talk", "call to talk", "anyone i can call", "somewhere i can call", "text someone"],
     "not": PETS + ["customer service", "bank", "airline", "tech support", "insurance", "poison", "swallowed",
                    "abuse hotline", "domestic", "suicid*", "kill myself", "end my life", "want to die"],
     "weight": 0.05,
     "answers": ["Yes. In the US you can call or text 988 any time, day or night, and you don't need to be in crisis; "
                 "they talk with people who are just overwhelmed too. You can also text HOME to 741741 for the Crisis "
                 "Text Line, or call Samaritans on 116 123 in the UK. Many US states also run free warmlines staffed "
                 "by peers for when you just want to talk."],
     "ask": ""},
    {"id": "health.help.free_apps",
     "any": ["app", "apps"],
     "also": [["free", "no subscription", "without paying", "cheap"],
              ["anxiety", "anxious", "stress", "stressed", "mental health", "panic", "depression", "low mood", "mood",
               "worry", "worrying", "overthinking", "calm down"]],
     "not": PETS + ["dating", "budget*", "bank*", "game*", "kids", "child*"],
     "answers": ["A few good free ones: MindShift CBT teaches anxiety skills step by step, Insight Timer has thousands of "
                 "free guided meditations, Medito is completely free with no ads, and UCLA Mindful has short guided "
                 "sessions. Headspace and Calm are good too, but they need a subscription after the free trial."],
     "ask": ""},
    {"id": "health.help.crisis",
     "any": ["suicid*", "kill myself", "end my life", "ending my life", "want to die", "self harm", "harm myself",
             "harming myself", "want to hurt myself", "cutting myself", "crisis line*", "crisis hotline*",
             "988 hotline", "988 lifeline", "988 number", "call 988", "the 988", "crisis text line", "samaritans"],
     "not": ["suicide squad", "squad", "song*", "lyrics", "movie*", "film*", "book*", "novel*", "character*",
             "history", "statistic*", "rate", "rates", "game", "bomber*", "doors"],
     "weight": 0.2,  # safety first: a crisis message outranks any topical answer
     "answers": [_crisis],
     "ask": ""},

    {"id": "health.help.online_therapy",
     "any": ["online therapy", "online therapist*", "online counseling", "online counselling", "therapy online",
             "virtual therapy", "teletherapy", "therapy app*", "betterhelp", "talkspace", "video therapy",
             "text therapy"],
     "not": NOT_TALK_THERAPY + ["cost*", "how much", "price*"],
     "weight": 0.05,
     "answers": [_online],
     "ask": ""},

    {"id": "health.help.support_group",
     "any": ["support group*", "peer support", "group therapy"],
     "not": PETS + ["grief", "grieving", "cancer", "caregiver*", "dementia", "alzheimer*", "addiction", "alcohol*",
                    "aa", "drug*", "parents of", "new parents", "new moms", "infertility", "what is group therapy"],
     "weight": 0.05,
     "answers": ["NAMI runs free peer support groups across the US, in person and online, and the Anxiety and "
                 "Depression Association of America (ADAA) lists more on its website; in the UK, try Mind or Anxiety "
                 "UK. Your doctor, a local hospital or a community center may know of groups nearby, and many now "
                 "meet on Zoom."],
     "ask": ""},

    {"id": "health.help.therapy_cost",
     "any": ["cost", "costs", "how much", "price", "prices", "pricey", "expensive", "per session", "pay for",
             "charge", "charges"],
     "also": [THERAPY_WORDS],
     "not": NOT_TALK_THERAPY,
     "weight": 0.05,
     "answers": ["In the US, a therapy session usually costs $100 to $200 without insurance, or a $20 to $50 copay "
                 "with it. For cheaper options, ask therapists about sliding-scale fees, try a community mental "
                 "health center or a university training clinic, or see whether your employer's assistance program "
                 "covers a few free sessions. In the UK, NHS talking therapies are free."],
     "ask": ""},

    # Cheaper options, for an ask that names money trouble or affordability; it outranks the price
    # entry above when both match.
    {"id": "health.help.therapy_affordable",
     # Bare "tight" and "free" are feelings and idioms in therapy talk ("tight in my chest after a session",
     # "feel free to tell my therapist"), so only their money senses count.
     "any": ["afford", "affordable", "cheap", "cheaper", "low cost", "free therapy", "free counseling",
             "free counselling", "free session*", "for free", "free or cheap", "free or low cost", "free options",
             "free help", "free services", "free clinic*", "free mental health", "any free", "money", "budget",
             "broke", "sliding scale", "money is tight", "money's tight", "money tight", "tight on money",
             "tight on cash", "cash is tight", "budget is tight", "budget's tight", "tight budget",
             "finances are tight", "low income", "on a budget", "can not pay", "without insurance",
             "no insurance", "uninsured", "lower cost"],
     "also": [THERAPY_WORDS],
     "not": NOT_TALK_THERAPY,
     "weight": 0.1,
     "answers": ["Yes, quite a few. Ask therapists whether they have a sliding scale tied to income, look up Open "
                 "Path Collective, where sessions run roughly $30 to $80, and try a community mental health center "
                 "or a university clinic where supervised trainees see clients cheaply. Your employer's assistance "
                 "program may cover a few free sessions, and insurance can cut it to a copay."],
     "ask": ""},
    {"id": "health.help.therapist_fit",
     "any": ["good fit", "right fit", "a fit", "switch", "switching", "change therapist*", "changing therapist*",
             "new therapist", "different therapist", "another therapist", "not clicking", "do not click",
             "not helping", "is it working", "not working", "not getting better", "do not like my", "fire my",
             "break up with my"],
     "also": [THERAPY_WORDS],
     "not": NOT_TALK_THERAPY + ["insurance", "cost*", "afford*"],
     "weight": 0.05,
     "answers": ["Give it three or four sessions, since the first few are mostly getting to know each other, but if you "
                 "still don't feel heard, safe being honest or like you're getting anywhere, it's fine to switch. Tell "
                 "your therapist what isn't working first; they hear it often, may change their approach, and can "
                 "refer you to someone who suits you better."],
     "ask": ""},
    {"id": "health.help.first_session",
     "any": ["first session", "first therapy session", "first appointment", "first time seeing a therapist",
             "first time in therapy", "first therapy appointment", "first counseling session",
             "first counselling session", "first visit"],
     "also": [["therap*", "counsel*", "psycholog*", "psychiatrist*"]],
     "not": NOT_TALK_THERAPY,
     "answers": ["The first session is mostly getting to know each other: the therapist will ask what brings you in, "
                 "how long it's been going on and a bit about your life, health and goals, and you can ask about "
                 "their approach. It's normal to feel nervous, and you don't have to share everything at once. "
                 "Jotting down a few points beforehand helps."],
     "ask": ""},

    {"id": "health.help.need_therapy",
     "any": ["need therapy", "need a therapist", "should i see a therapist", "should i go to therapy",
             "should i get therapy", "is therapy right for me", "do i need to see a therapist", "worth going to therapy",
             "therapy worth it", "is therapy worth", "does therapy help", "does therapy work", "will therapy help",
             "would therapy help", "can therapy help", "is therapy good"],
     "not": NOT_TALK_THERAPY + ["couples", "marriage", "family therapy", "my kid", "my son", "my daughter",
                                "my child", "my partner", "my husband", "my wife"],
     "weight": 0.05,
     "answers": ["If stress, worry or low mood has lasted a few weeks, keeps you from sleeping, working or enjoying "
                 "things, or you're leaning on alcohol or avoidance to cope, therapy is worth trying. You don't need "
                 "to be in crisis to go: plenty of people use it for stress, big changes or relationships, and a few "
                 "sessions of CBT can make a real difference."],
     "ask": ""},

    {"id": "health.help.eap",
     "any": ["employee assistance program*", "employee assistance programme*", "an eap", "the eap", "my eap",
             "our eap"],
     "weight": 0.05,
     "answers": ["An employee assistance program (EAP) is a free, confidential service many employers offer: usually "
                 "a phone line plus a few short-term counseling sessions for stress, mental health, money, legal or "
                 "family problems. Your employer isn't told who uses it, and the number is usually on your HR portal "
                 "or in your benefits booklet."],
     "ask": ""},
]
