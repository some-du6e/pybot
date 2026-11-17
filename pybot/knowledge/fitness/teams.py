"""Team sports as an adult: finding a team or league to join, and being a good teammate. Lists of
team sports are the examples module's; nerves, team building and motivating a team are the
sports module's GENERIC answers (pybot/modules/sports.py); local or live asks ("near me",
"this weekend") are the live module's.
"""

# "team" and "club" alone also mean work teams and book clubs, so a sport word must say which kind.
_SPORT = ["league", "leagues", "sport", "sports", "sports team", "sports club", "soccer", "basketball", "volleyball",
          "softball", "baseball", "football", "hockey", "rugby", "netball", "frisbee", "ultimate frisbee", "kickball",
          "dodgeball", "cricket", "lacrosse", "water polo", "handball", "flag football", "pickleball", "tennis",
          "badminton", "athletic", "athletics", "rec", "pickup"]

_NOT = ["at work", "work team", "my job", "workplace", "office", "coworker*", "colleague*", "boss", "project",
        "company", "manager", "employee*", "staff", "new job", "intern*", "book club", "book", "chess", "trivia", "quiz", "debate", "band", "choir", "orchestra", "esports", "video game*", "online game*",
        "gym membership", "fantasy", "near me", "nearby", "tonight", "this weekend", "today"]

ENTRIES = [
    {"id": "fitness.teams.join_adult",
     "any": ["join a team", "join a sports team", "join a league", "join a local team", "join a local league",
             "join a club", "join a sports club", "find a team", "find a league", "find a sports team",
             "find a local team", "find a local league", "rec league", "recreational league", "adult league",
             "adult leagues", "social league", "sign up for a team", "play on a team", "get on a team",
             "pickup game*", "pick up game*", "free agent", "join an adult", "adult team", "adult teams",
             "team sport as an adult", "team sports as an adult", "play sports as an adult", "team to join",
             "sports team to join", "league to join", "teams to join", "leagues to join"],
     "also": [_SPORT],
     "not": _NOT + ["kid", "kids", "child", "children", "my son", "my daughter", "toddler", "school team", "tryout*",
                    "try out", "make the team", "varsity", "college", "running club", "run club", "for beginners",
                    "good for beginners", "beginner friendly", "not very athletic", "not athletic", "easiest"],
     "answers": ["Check your city's parks and recreation department, community centers and local social sports "
                 "leagues (search adult rec league plus your sport and town), as well as Meetup and Facebook groups. "
                 "Most leagues let you sign up alone as a free agent and place you on a team, social or beginner "
                 "divisions are relaxed and welcoming, and pickup games at local courts and fields are a free way to "
                 "start."]},

    {"id": "fitness.teams.teammate",
     "any": ["good teammate", "better teammate", "great teammate", "be a team player", "team player",
             "fit in with my team", "fit in on the team", "fit in on my team", "fit in with the team",
             "get along with my teammates", "get along with teammates", "get along with the team",
             "make friends on my team", "make friends on the team", "new to the team", "new on the team",
             "new player on", "just joined a", "joined a new team", "my new team", "my new teammates",
             "earn respect", "earn their respect", "earn the respect"],
     "also": [_SPORT + ["teammate", "teammates", "coach", "practice", "practices", "season"]],
     "not": _NOT + ["captain", "coaching", "i coach", "as a coach", "motivat*", "nervous", "anxious", "tryout*"],
     "answers": ["Show up on time and ready to work, give full effort in every drill, and talk on the field: call for "
                 "the ball, warn teammates and cheer them on, especially after a mistake. Accept the role you're "
                 "given, take feedback from the coach without sulking, and celebrate other people's goals as much as "
                 "your own; that's what makes teammates and coaches trust you."]},

    {"id": "fitness.teams.beginner_sports",
     "any": ["for beginners", "good for beginners", "beginner friendly", "easy to learn", "easiest", "not very athletic",
             "not athletic", "unathletic", "not sporty", "not very sporty", "not good at sports", "bad at sports",
             "never played", "never played sports", "out of shape", "for adults", "to start with", "to try"],
     "also": [["team sport", "team sports", "sports team", "sports teams", "league", "leagues", "team to join",
               "teams to join"],
              ["what", "which", "any", "good", "suggest*", "recommend*", "ideas", "options"]],
     "not": _NOT + ["kid", "kids", "child", "children", "my son", "my daughter", "toddler", "watch", "watching", "tv",
                    "fan", "bet", "betting", "fantasy", "bar", "drinks", "car", "cars"],
     "answers": ["Volleyball, kickball, ultimate frisbee, softball and dodgeball are the most forgiving team sports for "
                 "beginners: the rules are simple, you need little gear, and social leagues welcome newcomers. Soccer "
                 "and basketball are great too if you want more running, and many cities run beginner or social "
                 "divisions so you play people at your level."]},
]
