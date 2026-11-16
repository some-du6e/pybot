"""Misspelled question words and contractions typed without the apostrophe, so the ask
parser (understanding/asks.py) still sees "what", "how", "should"... Real words are left
out on purpose: "ill", "id", "cud", "hw" (homework), "sum", "ya"."""

REPLACE = {
    "wat": "what", "wut": "what", "wht": "what", "whta": "what", "waht": "what",
    "wats": "what is", "whatre": "what are", "what're": "what are", "hwo": "how",
    "hows": "how is", "wheres": "where is", "wher": "where", "whos": "who is", "whys": "why is",
    "whens": "when is", "wen": "when", "wich": "which", "whcih": "which", "whihc": "which",
    "shud": "should", "shld": "should", "wud": "would", "cn": "can",
    "isnt": "is not", "arent": "are not", "wasnt": "was not", "werent": "were not",
    "shouldnt": "should not", "couldnt": "could not", "wouldnt": "would not",
    "hasnt": "has not", "havent": "have not", "ive": "i have", "youve": "you have",
    "theyre": "they are", "theres": "there is", "lemme": "let me", "gimme": "give me",
    "dunno": "do not know", "yall": "you all",
    "recomend": "recommend", "reccomend": "recommend", "recommed": "recommend",
    "reccommend": "recommend", "recomendation": "recommendation",
    "recomendations": "recommendations", "reccomendations": "recommendations",
    "sugest": "suggest", "sugestion": "suggestion", "sugestions": "suggestions",
    "diffrence": "difference", "differnce": "difference", "diference": "difference",
    "teh": "the", "abt": "about", "becuase": "because", "becasue": "because",
    "thnx": "thanks", "sumthing": "something", "smth": "something", "sth": "something",
    "ppl": "people", "tmrw": "tomorrow", "tmr": "tomorrow", "2day": "today",
    "2morrow": "tomorrow", "b4": "before",
}
