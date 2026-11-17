"""Exercise with other people, asked about one narrow aspect: training with a friend at a different
fitness level, getting a reluctant teen to move with the family, quick bonding activities for a
team, connecting with new teammates off the field, and handling a loss or a temper at the ref.
teams.py keeps the broad asks (joining a league, being a good teammate on the field)."""

from ._shared import EXERCISE

_SPORT = ["soccer", "basketball", "football", "baseball", "softball", "volleyball", "hockey", "rugby", "netball",
          "lacrosse", "kickball", "ultimate", "frisbee", "cricket", "water polo", "handball", "rec league",
          "league", "pickup", "sport", "sports"]
_NOT_SOCIAL = ["at work", "workplace", "my work", "job", "office", "coworker*", "employee*", "staff", "company", "corporate", "remote",
               "zoom", "classroom", "classmates", "students", "college", "university", "dorm", "neighborhood",
               "video game*", "gaming", "online", "discord", "dog", "dogs", "puppy", "baby"]


def _buddy(turn, ctx):
    return ("Pick workouts where each of you sets your own effort: intervals on side-by-side treadmills or bikes, "
            "circuits done for time instead of reps, or a run where the fitter one adds an extra loop. Do the "
            "warm-up and stretching side by side and take turns choosing the session, so it feels like a team "
            "effort rather than a race.")


def _teen(turn, ctx):
    return ("Let your teen choose the activity, even if it's a TikTok dance, a bike ride to get bubble tea, "
            "climbing or a boxing class, and follow their lead. Teens care more about skill, independence and "
            "friends than family fitness, so a goal like a climbing grade or a 5K, or letting them bring a friend, "
            "beats a workout video.")


ENTRIES = [
    {"id": "fitness.together.different_levels",
     "any": ["fitter than me", "more fit than me", "in better shape than me", "way fitter", "much fitter",
             "stronger than me", "faster than me", "fitness levels", "different levels", "different fitness levels",
             "holding her back", "holding him back", "hold her back", "hold him back", "hold them back",
             "holding them back", "keep up with her", "keep up with him", "keep up with them",
             "keep up with my friend*", "keep up with my partner", "keep up with my husband", "keep up with my wife",
             "keep up with my boyfriend", "keep up with my girlfriend", "keep up with my buddy", "slow him down", "slow her down", "slowing her down",
             "slowing him down", "slow them down", "less fit than", "not as fit"],
     "also": [["friend", "friends", "buddy", "buddies", "partner", "partners", "girlfriend", "boyfriend", "husband",
               "wife", "sister", "brother", "mom", "dad", "roommate", "together", "with me", "each other", "we"],
              EXERCISE + ["run", "running", "runs", "jog", "jogging", "hike", "hiking", "cycling", "lift", "lifting",
                          "class", "classes", "gym buddy", "gym buddies"]],
     "not": ["dog", "dogs", "puppy", "horse", "kid", "kids", "child", "children", "toddler", "baby", "team",
             "teams", "school", "at work", "workplace", "job", "salary", "grades"],
     "answers": [_buddy],
     "ask": ""},

    {"id": "fitness.together.teen",
     "any": ["teen", "teens", "teenager", "teenagers", "teenage", "tween", "tweens", "adolescent", "adolescents",
             "high schooler"],
     "also": [EXERCISE + ["active", "move more", "moving", "walk", "walks", "hike", "hikes", "bike", "biking",
                          "sport", "sports", "couch", "lazy"],
              ["together", "family", "with me", "with us", "join us", "us", "we", "our", "get her", "get him",
               "get them", "motivate", "encourage", "convince", "rolls her eyes", "rolls his eyes", "cringe*",
               "embarrass*", "boring", "refuses", "hates", "will not"]],
     "not": ["pregnan*", "driving", "drive", "car", "doctor", "eating disorder*", "anorex*", "bulimi*", "diet",
             "dieting", "steroid*", "protein powder", "supplement*", "creatine", "safe", "safely", "too young",
             "how old", "age", "injur*", "pain", "depress*", "anxiety", "acne", "weight loss", "lose weight",
             "overweight", "obese", "bmi", "job", "allowance", "chores", "homework"],
     "answers": [_teen],
     "ask": ""},

    {"id": "fitness.together.team_bonding",
     "any": ["bond", "bonding", "team building", "team-building", "get to know each other", "icebreaker*",
             "ice breaker*", "talk to each other", "camaraderie", "team chemistry", "closer as a team",
             "come together", "gel", "gel as a team"],
     "also": [["team", "teams", "teammates", "squad", "players", "kids", "club"],
              _SPORT + ["practice", "practices", "coach", "coaching", "court", "field", "season", "game", "games"]],
     "not": _NOT_SOCIAL + ["family", "families", "parents", "siblings", "toddler", "bond with my", "bonds",
                           "stocks", "james bond", "hair gel", "gel nails"],
     "answers": ["Open practice with a 5-minute game that needs teamwork: lining up by birthday without talking, "
                 "rock-paper-scissors where each loser becomes the winner's cheering squad, or a passing drill where "
                 "players call a teammate's name before every pass. Switch up pairs for each drill and let a "
                 "different player lead warm-ups each week."],
     "ask": ""},

    {"id": "fitness.together.new_teammates",
     "any": ["fit in with", "fit in on", "fit in and", "fitting in with", "fitting in on", "fit in socially",
             "connect with", "make friends", "making friends", "get to know my", "get to know the team",
             "get to know people", "get to know everyone", "get to know them",
             "barely know anyone", "do not know anyone", "know nobody", "new teammates", "bond with", "socially",
             "off the field", "off the court"],
     "also": [["team", "teammates", "teammate", "league", "squad", "club", "rec league"],
              _SPORT + ["run club", "running club", "climbing", "cycling club", "rowing", "crew"]],
     "not": _NOT_SOCIAL + ["kid", "kids", "son", "daughter", "child", "children", "coach", "coaching", "i coach",
                           "fantasy"],
     "answers": ["Get there 10 minutes early, introduce yourself and use people's names, and be the one who praises a "
                 "good pass or hustles back on defense. Most of the bonding happens off the field, so say yes to "
                 "post-game drinks or the group chat, or suggest grabbing food after a match. A reliable, positive "
                 "teammate fits in faster than a star."],
     "ask": ""},

    {"id": "fitness.together.losing_temper",
     "any": ["lose gracefully", "losing gracefully", "handle losing", "deal with losing", "handle a loss",
             "handle losses", "handle the loss", "sore loser", "bad loser", "temper", "lost my temper",
             "lose my temper", "lose my cool", "lost my cool", "got heated", "get heated", "getting heated",
             "at the ref", "at the refs", "at the referee", "at the umpire", "at the official*", "yelled at the ref*",
             "angry at the ref*", "mad at the ref*", "after a loss", "after losing", "when we lose", "when i lose"],
     "also": [["game", "games", "match", "matches", "team", "lost", "lose", "losing", "loss", "ref", "refs",
               "referee", "referees", "umpire", "opponent", "opponents", "league", "tournament", "played",
               "sport", "sports"] + _SPORT],
     "not": ["video game*", "board game*", "card game*", "chess", "son", "daughter", "kid", "kids", "child",
             "children", "toddler", "boyfriend", "girlfriend", "husband", "wife", "boss", "at work", "workplace", "coworker*",
             "fortnite", "online", "gaming", "console", "weight", "lose weight", "lost weight", "bet", "betting",
             "money", "lottery", "election", "court case", "lawsuit", "job"],
     "answers": ["Have a reset ready before your next game: when a call or a loss stings, take two slow breaths, turn "
                 "away from the ref and say a cue word like 'next play'. At the final whistle, shake hands with the "
                 "other team and thank the officials, and save any complaint for your captain or coach once you've "
                 "cooled off. Reading up on the rule you thought was wrong helps too."],
     "ask": ""},
]
