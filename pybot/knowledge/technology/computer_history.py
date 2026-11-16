"""Computer and internet history: the first computers, ENIAC, the first PCs, who made the
internet and the web, the first phones and email."""

_FOUNDERS = (
    ("apple", "Apple was founded in 1976 by Steve Jobs, Steve Wozniak and Ronald Wayne in California, starting "
              "with the Apple I computer that Wozniak built by hand; the Apple II, Macintosh, iPod and iPhone "
              "followed."),
    ("microsoft", "Microsoft was founded in 1975 by childhood friends Bill Gates and Paul Allen in Albuquerque, "
                  "New Mexico, to write software for the Altair computer; MS-DOS and then Windows (1985) made it the "
                  "giant of PC software."),
    ("google", "Google was founded in 1998 by Larry Page and Sergey Brin, two Stanford PhD students, in a rented "
               "garage in Menlo Park, California; their idea of ranking pages by the links pointing to them made its "
               "search far better than rivals."),
    ("facebook", "Facebook was launched in 2004 by Mark Zuckerberg and his Harvard roommates, first for Harvard "
                 "students only, and opened to everyone in 2006; the company renamed itself Meta in 2021."),
    ("amazon", "Amazon was founded by Jeff Bezos in 1994 in his garage in Bellevue, Washington, as an online "
               "bookstore, and grew into the \"everything store\" and the cloud giant AWS."),
    ("youtube", "YouTube was founded in 2005 by three former PayPal employees, Chad Hurley, Steve Chen and Jawed "
                "Karim, whose \"Me at the zoo\" was the first video; Google bought it in 2006 for $1.65 billion."),
)


def founders_answer(turn, ctx):
    for name, text in _FOUNDERS:
        if turn.has(name):
            return text
    return _FOUNDERS[0][1]


ENTRIES = [
    {"id": "technology.history.first_computer",
     "any": ["first computer", "first computers", "first electronic computer", "eniac", "earliest computer*",
             "first ever computer", "invented the computer", "invent the computer", "invented computers",
             "invented the first computer", "history of computers", "history of the computer",
             "computer history", "first digital computer", "first programmable computer", "babbage",
             "analytical engine", "who made the computer", "who created the computer", "computer invented",
             "computers invented", "computers were invented", "computer was invented", "father of the computer",
             "father of computers", "father of computing", "father of modern computers", "father of the modern computer"],
     "answers": ["Charles Babbage designed the first general-purpose mechanical computer, the Analytical Engine, in "
                 "the 1830s, and Ada Lovelace wrote what's considered the first program for it. The first "
                 "general-purpose electronic computer was ENIAC, completed in 1945 at the University of "
                 "Pennsylvania: it filled a large room, weighed about 30 tons and used some 18,000 vacuum tubes."]},
    {"id": "technology.history.first_pc",
     "any": ["first personal computer*", "first pc", "first home computer*", "first apple computer",
             "first mac", "first macintosh", "ibm pc", "altair", "apple ii", "history of personal computers",
             "personal computers invented", "personal computer invented", "first laptop", "first laptops"],
     "answers": ["The Altair 8800 kit of 1975 is usually called the first personal computer, and it inspired Bill "
                 "Gates and Paul Allen to found Microsoft. The Apple II (1977) brought computers into homes and "
                 "schools, the IBM PC (1981) set the standard most Windows PCs still follow, and the Macintosh "
                 "(1984) popularized the mouse and on-screen windows. The first portable, the Osborne 1, also "
                 "arrived in 1981."]},
    {"id": "technology.history.internet_invented",
     "any": ["invented the internet", "invent the internet", "inventor of the internet", "created the internet",
             "create the internet", "history of the internet", "internet invented", "internet was invented",
             "internet start", "internet started", "internet begin", "internet began", "internet created",
             "internet was created", "origin of the internet", "origins of the internet", "arpanet",
             "father of the internet", "internet come from", "made the internet", "internet first"],
     "answers": ["The internet grew out of ARPANET, a US Defense Department research network that sent its first "
                 "message in 1969. Vint Cerf and Bob Kahn designed TCP/IP, the shared language that let separate "
                 "networks join into one \"internet\", and ARPANET switched to it on January 1, 1983, often called "
                 "the internet's birthday. The World Wide Web came later: Tim Berners-Lee invented it in 1989."]},
    {"id": "technology.history.web_invented",
     "any": ["invented the web", "invented the world wide web", "invent the world wide web", "first website",
             "first web page", "first webpage", "tim berners lee", "berners lee", "world wide web invented",
             "web was invented", "created the world wide web", "created the web", "history of the web",
             "first web browser", "first browser", "first internet browser"],
     "answers": ["Tim Berners-Lee, a British scientist at CERN in Switzerland, invented the World Wide Web in 1989 "
                 "so researchers could share documents. He wrote the first web browser and web server, and the "
                 "first website, info.cern.ch, went live in 1991 explaining the project. CERN made the "
                 "technology free for anyone to use in 1993, which is why the web spread so fast."]},
    {"id": "technology.history.first_phone",
     "any": ["first smartphone", "first smart phone", "first iphone", "first cell phone", "first mobile phone",
             "first cellphone", "invented the cell phone", "invented the mobile phone", "invented the smartphone",
             "invented the cellphone", "history of the smartphone", "history of smartphones",
             "history of cell phones", "history of mobile phones", "first android phone", "first android"],
     "answers": ["Martin Cooper of Motorola made the first handheld mobile phone call in 1973, and IBM's Simon "
                 "(1994), with a touchscreen, email and simple apps, is usually called the first smartphone. "
                 "BlackBerry made smartphones popular for work in the early 2000s, then Apple's iPhone (2007) and "
                 "the first Android phone, the HTC Dream (2008), created the touchscreen app phones we use today."]},
    {"id": "technology.history.first_email",
     "any": ["first email", "first e mail", "invented email", "invented e mail", "email invented",
             "email was invented", "history of email", "who invented email"],
     "answers": ["Ray Tomlinson sent the first email between two computers on ARPANET in 1971, and he chose the @ "
                 "sign to separate the user's name from the computer's. Email became the network's most popular "
                 "use within a couple of years, and free webmail like Hotmail (1996) and Gmail (2004) brought it "
                 "to everyone."]},
    {"id": "technology.history.computer_mouse",
     "any": ["invented the mouse", "invented the computer mouse", "first computer mouse", "first mouse",
             "computer mouse invented", "mouse was invented", "history of the mouse", "invent the mouse",
             "douglas engelbart", "engelbart"],
     "answers": ["Douglas Engelbart invented the computer mouse at the Stanford Research Institute; the first one, "
                 "built in 1964, was a wooden box with two metal wheels, and he showed it off in his famous 1968 "
                 "\"Mother of All Demos\". Apple's Lisa and Macintosh made it mainstream in the 1980s, and optical "
                 "mice replaced the rolling ball in the late 1990s."]},
    {"id": "technology.history.founders",
     "any": ["founded apple", "founder of apple", "founders of apple", "started apple", "apple founded",
             "apple was founded", "founded microsoft", "founder of microsoft", "founders of microsoft",
             "microsoft founded", "microsoft was founded", "started microsoft", "founded google",
             "founders of google", "founder of google", "google founded", "google was founded", "started google",
             "founded facebook", "facebook founded", "facebook was founded", "founder of facebook",
             "started facebook", "founded amazon", "amazon founded", "amazon was founded", "founder of amazon",
             "started amazon", "founded youtube", "youtube founded", "youtube was founded", "founder of youtube",
             "started youtube", "who created google", "who created facebook", "who made google",
             "who made facebook", "who created youtube", "who invented google", "who invented facebook",
             "who invented youtube", "history of apple", "history of microsoft", "history of google"],
     "answers": [founders_answer]},
    {"id": "technology.history.first_social_media",
     "any": ["first social media", "first social network*", "history of social media", "social media start",
             "social media started", "social media begin", "social media began", "social media invented",
             "invented social media", "social media was invented", "social media come from", "origin of social media",
             "oldest social media"],
     "answers": ["Six Degrees, launched in 1997, is usually called the first social media site: you made a profile "
                 "and listed your friends. Friendster (2002) and MySpace (2003) came next, then Facebook (2004), "
                 "YouTube (2005), Twitter (2006) and Instagram (2010), with TikTok going global in 2018."]},
    {"id": "technology.history.turing",
     "any": ["alan turing", "turing test", "turing machine", "turing"],
     "answers": ["Alan Turing was a British mathematician who laid the foundations of computer science: his 1936 "
                 "\"Turing machine\" described how any computer works, and during World War II he helped break "
                 "Germany's Enigma code at Bletchley Park. In 1950 he proposed the Turing test, which asks whether "
                 "a machine can chat so convincingly that you can't tell it from a person."]},
    {"id": "technology.history.first_program",
     "any": ["first programming language", "first coding language", "oldest programming language",
             "first computer program", "first programmer", "first computer programmer", "ada lovelace",
             "first program ever", "history of programming"],
     "answers": ["Ada Lovelace wrote the first published computer program in 1843, for Babbage's Analytical Engine, "
                 "which is why she's called the first programmer. The first widely used programming language was "
                 "FORTRAN, created by John Backus's team at IBM in 1957 for scientific calculations, and COBOL "
                 "followed for business in 1959."]},
    {"id": "technology.history.first_video_game",
     "any": ["first video game", "first video games", "first computer game", "oldest video game",
             "history of video games", "video games invented", "video game was invented", "invented video games",
             "first arcade game", "first game console", "first gaming console", "first console"],
     "answers": ["Tennis for Two, made by physicist William Higinbotham in 1958 on a lab oscilloscope, is often "
                 "called the first video game, and Spacewar! (1962) was the first played on several computers. "
                 "Pong (1972) was the first big arcade hit, and the Magnavox Odyssey (1972) was the first home "
                 "console, followed by the Atari 2600 (1977) and the Nintendo Entertainment System (1985)."]},
]
