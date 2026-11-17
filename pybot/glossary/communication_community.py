"""Glossary: language technology, kinds of communication, community life and culture terms (task #14).

Plain "what is X" asks that reached the ask-for-details fallback: kinds of communication (digital,
mass, interpersonal), the language side of AI (NLP, speech recognition, machine translation), and
community and culture words (community diversity, civic engagement, social norms, culture shock).
A bare "diversity" is left out on purpose: the glossary drops "in an ecosystem" as a qualifier, so a
people-sense entry would answer ecology asks.
"""

TERMS = [
    # Language and technology
    {"term": "natural language processing", "aka": ["nlp", "natural language processing nlp"],
     "def": "Natural language processing (NLP) is the branch of artificial intelligence that teaches computers to "
            "understand, interpret and produce human language, written or spoken. It's what lets you talk to Siri "
            "or Alexa, translate a sign with your phone, or get a spam email filtered out.",
     "use": "Natural language processing lets computers understand and respond to human language, so people can "
            "talk to machines in everyday words. It powers voice assistants, translation apps, spam filters, "
            "autocorrect, grammar checkers and customer-service chatbots."},
    {"term": "speech recognition", "aka": ["voice recognition", "speech to text", "automatic speech recognition"],
     "def": "Speech recognition is technology that turns spoken words into text or commands, so you can dictate a "
            "message or ask a smart speaker for the weather. Siri, Alexa, Google Assistant and live captions on "
            "video calls all use it.",
     "use": "Speech recognition is used for voice assistants, dictating texts and documents, live captions, "
            "hands-free car controls and helping people who can't easily type."},
    {"term": "text to speech", "aka": ["tts", "speech synthesis"],
     "def": "Text-to-speech is technology that reads written text aloud in a computer voice, like a GPS calling "
            "out directions or an e-reader reading a book to you. It's a big help for people with low vision or "
            "dyslexia."},
    {"term": "machine translation", "aka": ["automatic translation", "translation software", "computer translation"],
     "def": "Machine translation is software that translates text or speech from one language to another "
            "automatically, like Google Translate or DeepL. It's great for getting the gist fast, but it can miss "
            "idioms, tone and context, so important documents still need a human translator."},
    {"term": "computer vision",
     "def": "Computer vision is the field of AI that lets computers understand images and video, like recognizing "
            "your face to unlock a phone, reading license plates or helping self-driving cars spot pedestrians."},
    {"term": "large language model", "aka": ["large language models"],
     "def": "A large language model is an AI system trained on huge amounts of text to predict the next word, "
            "which lets it answer questions, write, summarize and translate. Chatbots like ChatGPT and Gemini are "
            "built on them, and they can sound confident even when they're wrong, so check important facts."},

    # Kinds of communication
    {"term": "digital communication",
     "aka": ["electronic communication", "online communication", "digital communications"],
     "def": "Digital communication is sharing information through electronic devices like phones, computers and "
            "tablets, using the internet or mobile networks: email, texts, video calls, social media and "
            "messaging apps such as WhatsApp. It's fast and reaches people anywhere, but tone is easy to misread, "
            "so keep messages clear and friendly."},
    {"term": "mass communication",
     "def": "Mass communication is sending one message to a huge audience at once through channels like TV, "
            "radio, newspapers, websites and social media. A nightly news broadcast, a billboard or a viral ad "
            "campaign are all examples."},
    {"term": "interpersonal communication",
     "def": "Interpersonal communication is the exchange of messages between two people or a small group, face "
            "to face or by phone, text or video, like chatting with a friend or talking with a teacher. Listening, "
            "tone of voice and body language matter as much as the words."},
    {"term": "intrapersonal communication",
     "def": "Intrapersonal communication is communicating with yourself: your inner voice, self-talk, thinking a "
            "problem through or writing in a journal. Positive self-talk, like telling yourself 'I can handle "
            "this', can calm nerves and build confidence."},
    {"term": "visual communication",
     "def": "Visual communication is sharing information through images instead of words, like signs, symbols, "
            "charts, maps, logos, icons and videos. A red stop sign or a no-smoking symbol gets its message across "
            "instantly, in any language."},
    {"term": "telecommunication", "aka": ["telecommunications", "telecom"],
     "def": "Telecommunication is sending information over a distance electronically, by telephone, radio, TV, "
            "satellite or the internet. It began with the telegraph in the 1840s and the telephone in 1876, and "
            "today mobile networks and fiber-optic cables carry most of it."},
    {"term": "texting", "aka": ["text messaging", "text message", "sms"],
     "def": "Texting is sending short written messages between phones, either as SMS texts through your mobile "
            "carrier or through apps like iMessage and WhatsApp. The first text message, 'Merry Christmas', was "
            "sent in 1992."},
    {"term": "emoji",
     "def": "An emoji is a small picture, like a smiley face, a heart or a thumbs-up, that you add to texts and "
            "posts to show a feeling or an idea. They first appeared on Japanese phones in 1999, and the word comes "
            "from the Japanese e (picture) and moji (character)."},
    {"term": "emoticon",
     "def": "An emoticon is a face made from keyboard characters, like :-) for a smile, :-( for sad or ;-) for a "
            "wink. They date from 1982 and came before emoji, the small picture icons phones use today."},
    {"term": "netiquette",
     "def": "Netiquette is good manners online: be kind and respectful, don't type in ALL CAPS (it reads as "
            "shouting), think before you post, respect other people's privacy and keep messages clear and on "
            "topic."},

    # Community life
    {"term": "community diversity",
     "aka": ["diversity in a community", "diversity in the community", "diversity in communities",
             "diversity in my community", "diversity in our community", "neighborhood diversity"],
     "def": "Community diversity means the mix of different people living in one community: different cultures, "
            "ethnicities, languages, religions, ages, abilities and lifestyles. It's what gives a neighborhood its "
            "variety of foods, festivals and ideas, and it works best when everyone feels welcome and included."},
    {"term": "civic engagement", "aka": ["civic participation", "civic involvement"],
     "def": "Civic engagement means taking part in your community's public life: voting, volunteering, going to "
            "town meetings, contacting local officials, joining a cleanup or serving on a jury. Even small acts, "
            "like reporting a broken streetlight, count."},
    {"term": "civic duty", "aka": ["civic duties", "civic responsibility", "civic responsibilities"],
     "def": "Civic duties are the responsibilities citizens have to their community and country, like obeying "
            "laws, paying taxes, serving on a jury when called and, in most democracies, voting. Volunteering and "
            "staying informed are civic responsibilities too, even though they're not required."},
    {"term": "community service",
     "def": "Community service is unpaid work that helps the people or places around you, like serving meals at a "
            "shelter, tutoring kids, picking up litter in a park or sorting donations at a food bank. Many schools "
            "ask students for service hours, and courts sometimes assign it instead of a fine."},
    {"term": "community center",
     "aka": ["community centre", "recreation center", "recreation centre", "rec center", "civic center"],
     "def": "A community center is a public building where neighbors gather for activities and services, like "
            "fitness and art classes, after-school programs, senior lunches, club meetings and local events. Many "
            "have a gym and meeting rooms, and most programs are free or low-cost."},
    {"term": "local government", "aka": ["municipal government", "city government", "town government"],
     "def": "Local government runs a city, town or county: an elected mayor and council make local laws, set the "
            "budget and property taxes, and run services like police, fire, schools, parks, roads, water and "
            "trash pickup. It's the level of government closest to your daily life."},
    {"term": "nonprofit",
     "aka": ["nonprofit organization", "non profit", "non profit organization", "not for profit", "charity",
             "charitable organization"],
     "def": "A nonprofit is an organization that spends its money on a mission, like feeding people, protecting "
            "animals or funding research, instead of paying profits to owners. The Red Cross, food banks and "
            "animal shelters are examples, and donations to registered charities are often tax-deductible."},

    # Culture
    {"term": "cultural appropriation",
     "def": "Cultural appropriation is taking clothing, symbols, hairstyles or rituals from another culture, often "
            "a minority one, without understanding or respecting what they mean, like wearing a sacred Native "
            "American headdress as a costume. Appreciation looks different: learning the history, giving credit "
            "and buying from people of that culture."},
    {"term": "ethnicity", "aka": ["ethnic group"],
     "def": "Ethnicity is a shared cultural identity: a group's common ancestry, language, traditions, religion or "
            "homeland, like being Irish, Han Chinese or Yoruba. Race is usually about physical traits such as skin "
            "color, while ethnicity is about culture and heritage."},
    {"term": "cultural identity",
     "def": "Cultural identity is your sense of belonging to a culture or group, shaped by your family's heritage, "
            "language, religion, food, holidays and where you grew up. Many people have more than one, like a "
            "Korean American who celebrates both Chuseok and Thanksgiving."},
    {"term": "cultural exchange", "aka": ["cultural exchange program", "exchange program", "student exchange"],
     "def": "A cultural exchange is people from different countries sharing their ways of life, through student "
            "exchange programs, pen pals, international festivals, music, food or travel. On a typical high "
            "school exchange, a student lives with a host family abroad for a semester or a year."},
    {"term": "folklore",
     "def": "Folklore is the traditional stories, beliefs, songs, sayings and customs a community passes down by "
            "word of mouth, like fairy tales, legends, superstitions and nursery rhymes. Robin Hood, Anansi the "
            "spider and the tooth fairy all come from folklore."},
    {"term": "ritual",
     "def": "A ritual is a set of actions done the same way each time for a special meaning, like a wedding "
            "ceremony, blowing out birthday candles, lighting Hanukkah candles or a graduation. Rituals mark big "
            "moments in life and bring people together."},
    {"term": "social norm", "aka": ["cultural norm", "societal norm"],
     "def": "Social norms are the unwritten rules for how people are expected to behave in a group, like shaking "
            "hands when you meet, waiting your turn in line or keeping your voice down in a library. They differ "
            "by culture: bowing is the norm in Japan, while a kiss on the cheek is common in France."},
    {"term": "taboo",
     "def": "A taboo is something a culture treats as off-limits to do or talk about, like eating certain foods, "
            "asking someone's salary, or pointing the soles of your feet at someone in Thailand. Taboos vary a lot "
            "between cultures and change over time."},
    {"term": "culture shock",
     "def": "Culture shock is the confusion, stress and homesickness people feel when they move somewhere with an "
            "unfamiliar culture, language and customs. It usually passes in stages, from excitement to frustration "
            "to feeling at home, and learning the language and making a local friend help most."},
]
