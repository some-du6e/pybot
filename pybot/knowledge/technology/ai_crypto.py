"""AI and crypto beyond the definition (the glossary has "what is AI / bitcoin"): will AI take
jobs, using AI tools day to day, AI risks and accuracy, how AI and chatbots work, and whether
crypto is a good investment."""

AI = ["ai", "artificial intelligence", "chatgpt", "chat gpt", "chatbot", "chatbots", "ai chatbot*",
      "machine learning", "large language model*", "llm", "llms", "generative ai", "neural network*"]
AI_OR_ROBOTS = AI + ["robots", "automation"]
JOBS = ["take my job", "take our jobs", "take over jobs", "take jobs", "take away jobs", "replace my job",
        "replace jobs", "replace workers", "replace humans", "replace people", "replace me", "steal jobs",
        "jobs at risk", "job at risk", "lose my job", "future of work", "affect jobs", "affect my job",
        "impact on jobs", "jobs safe", "job safe", "take over our jobs", "take people's jobs", "replace teachers",
        "replace doctors", "replace artists", "replace writers", "replace programmers", "jobs disappear",
        "put people out of work", "out of work", "unemployment", "jobs will", "job market"]

ENTRIES = [
    {"id": "technology.ai.jobs",
     "any": JOBS,
     "also": [AI_OR_ROBOTS],
     "answers": ["AI is more likely to change most jobs than to erase them: it's taking over repetitive tasks like "
                 "drafting routine text, sorting data and answering simple customer questions, while work built "
                 "on judgment, hands-on skill and dealing with people holds up best. The best protection is to "
                 "learn the AI tools used in your field, since people who use them well tend to replace people "
                 "who don't."]},
    {"id": "technology.ai.everyday_use",
     "any": ["use ai", "using ai", "ai tools", "ai tool", "ai apps", "ai app", "use chatgpt", "using chatgpt",
             "ai assistant*", "ai can help", "ai help me", "use artificial intelligence", "ai for",
             "chatgpt for", "chatbot for", "ai to help", "ai to write", "ai to plan"],
     "not": JOBS + ["dangerous", "safe", "risk", "risks", "cheat*", "kid", "kids", "child", "children"],
     "answers": ["Chat assistants like ChatGPT, Claude, Gemini and Microsoft Copilot are good at drafting emails, "
                 "summarizing long documents, brainstorming, explaining a topic in plain words and planning trips "
                 "or meals. Treat them like a smart but sometimes overconfident helper: check important facts, "
                 "dates and numbers yourself, and don't paste in passwords or private details."]},
    {"id": "technology.ai.risks",
     "any": ["dangerous", "danger", "dangers", "safe", "risks", "risk", "scary", "scared", "worried", "worry",
             "concerned", "trust", "accurate", "accuracy", "reliable", "wrong", "mistakes", "lie", "lies",
             "make things up", "makes things up", "threat", "ethical", "ethics", "take over the world",
             "bad for", "harmful", "good or bad", "hallucinat*"],
     "also": [AI],
     "not": JOBS + ["kid", "kids", "child", "children", "homework", "cheat*", "robot vacuum*", "vacuum"],
     "answers": ["Today's AI is a tool, not a mind of its own, and the practical risks are down to earth: chatbots "
                 "sometimes state wrong facts with confidence, deepfakes and AI-written scams are getting "
                 "convincing, and some systems pick up bias from their training data. Use it for drafts and "
                 "ideas, double-check anything important, and be skeptical of shocking videos or urgent voice "
                 "messages asking for money."]},
    {"id": "technology.ai.how_it_works",
     "any": ["how does", "how do", "how it works", "how they work", "how is it trained", "trained",
             "how does it learn", "how do they learn", "how does it know", "where does it get", "learn from"],
     "also": [AI],
     "not": JOBS + ["robot vacuum*", "vacuum", "lawn", "mower", "use ai", "using ai", "ai tools", "help me"],
     "answers": ["Machine learning means a program learns patterns from huge numbers of examples instead of "
                 "following rules someone wrote; that's how phones recognize faces and Netflix picks shows. "
                 "Chatbots like ChatGPT are large language models trained on vast amounts of text to predict the "
                 "next word, and doing that billions of times taught them grammar, facts and reasoning patterns. "
                 "That's also why they sound fluent but can still be confidently wrong."]},
    {"id": "technology.crypto.investing",
     "any": ["bitcoin", "cryptocurrency", "cryptocurrencies", "crypto", "ethereum", "dogecoin", "nft", "nfts"],
     "also": [["invest", "investing", "investment", "investments", "buy", "buying", "safe", "worth it",
               "good idea", "risky", "risk", "should i", "start", "get into", "get started", "wallet",
               "exchange", "lose", "money", "worth", "future", "profit", "rich"]],
     "not": ["scam", "scams", "scammed", "scammer*", "fraud"],
     "answers": ["Treat crypto as a high-risk bet rather than savings: Bitcoin has lost more than half its value "
                 "several times within a single year, so only put in money you could afford to lose. If you go "
                 "ahead, use a large regulated exchange such as Coinbase or Kraken, turn on two-factor "
                 "authentication, and never share your wallet's recovery phrase; anyone promising guaranteed "
                 "returns is running a scam."]},
    {"id": "technology.ai.learn_ai",
     "any": ["learn about ai", "learn ai", "learning ai", "learn about artificial intelligence",
             "learning about artificial intelligence", "learn machine learning", "learning machine learning",
             "study ai", "get into ai", "get started with ai", "ai course*", "machine learning course*",
             "learn more about ai", "learn more about artificial intelligence", "learning about ai",
             "learn artificial intelligence", "understand ai", "understand artificial intelligence"],
     "not": ["kid", "kids", "child", "children", "job", "jobs", "career", "degree"],
     "answers": ["For a gentle start, Andrew Ng's free AI for Everyone course on Coursera and Elements of AI from the "
                 "University of Helsinki explain the ideas without any math or code. If you want to build things, "
                 "learn Python first, then try Google's free Machine Learning Crash Course or fast.ai's Practical "
                 "Deep Learning. Using a chatbot like ChatGPT or Claude yourself is the quickest way to get a feel "
                 "for what AI can and can't do."]},
    {"id": "technology.crypto.blockchain_how",
     "any": ["blockchain", "blockchains", "block chain"],
     "also": [["how does", "how do", "how it works", "work", "works", "explain", "used for", "uses", "secure",
               "safe", "why"]],
     "answers": ["A blockchain is a shared record book copied across thousands of computers. New transactions are "
                 "grouped into blocks, and each block is locked to the one before it with a cryptographic "
                 "fingerprint, so changing an old entry would mean redoing every later block on most of those "
                 "computers at once. That's what lets Bitcoin keep track of who owns what without a bank keeping "
                 "the ledger."]},
]
