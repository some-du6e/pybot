"""Sports as a hobby ("I'm looking for a new hobby, something sporty. <ask>?", "I'm interested in sports
psychology. <ask>?"): common injuries and what to do after one, and sports
psychology: how it helps, its techniques, visualization, flow, mental toughness, self-talk,
choking under pressure and becoming a sports psychologist. Named injuries ("tennis elbow") are
pybot/modules/sports_injuries.py's, sport-by-sport advice is pybot/modules/sports.py's, and
avoiding injuries is pybot/knowledge/fitness/injuries.py's fitness.injury.prevent_general."""

_SPORT = ["sport", "sports", "sporty", "exercise", "exercising", "workout*", "working out", "training", "train",
          "playing", "game", "games", "athlete*", "active", "hobby", "fitness", "gym", "match", "matches",
          "physical activity", "practice", "team"]
# A named sport has its own injury answers (pybot/modules/sports.py, sports_injuries.py).
_NAMED = ["runner*", "running", "run", "jogging", "marathon*", "tennis", "golf*", "soccer", "football", "basketball",
          "baseball", "softball", "swim*", "cycling", "cyclist*", "biking", "climb*", "skiing", "snowboard*", "yoga",
          "pilates", "lifting", "weightlifting", "weights", "crossfit", "hiking", "volleyball", "hockey", "rugby",
          "boxing", "martial arts", "karate", "judo", "dance", "dancing", "gymnastics", "skateboard*", "surfing",
          "pickleball", "badminton", "squash", "cricket", "lacrosse", "rowing", "triathlon*"]
_PSYCH = ["sports psychology", "sport psychology", "sports psychologist*", "sport psychologist*", "mental side",
          "mental game", "mental performance", "psychology of sport*", "mental skills", "mental training"]
_ATHLETE = _SPORT + _PSYCH + ["athletic", "compete", "competing", "competition", "race", "races", "coach*", "player*",
                              "performance", "perform", "olympic*", "tournament*"]

ENTRIES = [
    {"id": "hobbies.sporty.common_injuries",
     "any": ["common injur*", "common sports injur*", "most common injur*", "typical injur*", "types of injur*",
             "kinds of injur*", "what injuries", "which injuries", "sports injuries"],
     "also": [_SPORT + ["sports injuries"]],
     "not": ["dog", "dogs", "cat", "cats", "horse*", "workplace", "car accident*", "insurance", "lawyer", "claim"] + _NAMED,
     "answers": ["The most common sports injuries are ankle sprains, muscle strains like a pulled hamstring or groin, "
                 "knee problems such as runner's knee and ACL tears, shin splints, tennis and golfer's elbow, shoulder "
                 "strain in throwing and swimming sports, and concussions in contact sports. Most minor sprains and "
                 "strains heal in one to six weeks with rest, ice and a gradual return."]},
    {"id": "hobbies.sporty.after_injury",
     "any": ["get injured", "got injured", "get hurt", "got hurt", "if i am injured", "if i hurt myself",
             "if i get an injury", "after an injury", "sports injury", "minor injury", "an injury"],
     "also": [_SPORT],
     "not": ["dog", "dogs", "cat", "cats", "horse*", "insurance", "lawyer", "claim", "workplace", "prevent*",
             "avoid*", "common"] + _NAMED,
     "answers": ["For a sprain or strain, follow RICE for the first two days: rest, ice for 15 to 20 minutes every few "
                 "hours, a compression wrap and elevation, then start moving gently as the pain allows. See a doctor if "
                 "you can't put weight on it, it's badly swollen or misshapen, you hit your head, or it isn't getting "
                 "better after a week."]},
    {"id": "hobbies.sports_psych.how_it_helps",
     "any": ["help athletes", "help an athlete", "how can it help", "how does it help", "how will it help",
             "can it help", "help me", "benefit*", "why is it important", "important", "useful", "what can it do",
             "what does it do", "improve performance", "improve my performance", "how is it used",
             "what do sports psychologists do", "what does a sports psychologist do", "what do they do",
             "worth it", "does it work", "really work"],
     "also": [_PSYCH],
     "not": ["become", "becoming", "career", "degree", "salary", "job", "jobs", "study", "major", "motivat*",
             "nervous", "nerves", "anxiety", "anxious"],
     "answers": ["Sports psychology helps athletes perform their best under pressure. Sports psychologists teach "
                 "mental skills like visualization, goal setting, positive self-talk, breathing and pre-performance "
                 "routines to build confidence, manage nerves, stay focused, bounce back from mistakes and injuries, "
                 "and keep motivation up, for weekend players as well as pros."]},
    {"id": "hobbies.sports_psych.techniques",
     "any": ["techniques", "technique", "methods", "strategies", "tools", "skills", "exercises", "tips",
             "what do they use", "how do they work", "examples"],
     "also": [_PSYCH],
     "not": ["become", "becoming", "career", "degree", "salary", "job", "jobs", "study", "major"],
     "answers": ["The core techniques are visualization (rehearsing a performance in your mind), goal setting, positive "
                 "self-talk, slow breathing and muscle relaxation to calm nerves, a consistent pre-performance routine, "
                 "and mindfulness to stay in the present moment. Many athletes also keep a training journal to track "
                 "what helps them perform well."]},
    {"id": "hobbies.sports_psych.become",
     "any": ["become a sports psychologist", "becoming a sports psychologist", "become a sport psychologist",
             "become one", "career", "careers", "degree", "degrees", "study", "studying", "qualifications",
             "certification", "certified", "how do i become", "work as", "job", "jobs", "salary", "major in"],
     "also": [_PSYCH],
     "answers": ["Most sports psychologists start with a bachelor's in psychology or kinesiology, then earn a master's "
                 "or doctorate in sport and exercise psychology or in clinical or counseling psychology, with supervised "
                 "practice working with athletes. In the US, the AASP's Certified Mental Performance Consultant (CMPC) "
                 "credential is common, and calling yourself a psychologist requires a state license."]},
    {"id": "hobbies.sports_psych.visualization",
     "any": ["visualization", "visualisation", "visualize", "visualise", "visualizing", "mental imagery", "imagery",
             "mental rehearsal", "mentally rehearse", "picture myself"],
     "also": [_ATHLETE],
     "not": ["data visualization", "data", "chart*", "graph*", "dashboard*", "software", "manifest*", "vision board*",
             "law of attraction"],
     "answers": ["Visualization, or mental imagery, means rehearsing a skill or performance in your mind in vivid detail: "
                 "seeing it, hearing it and feeling the movement, from the start of a race to a perfect free throw. "
                 "Done for a few minutes a day, it builds confidence and sharpens technique, which is why athletes like "
                 "Michael Phelps used it before every race."]},
    {"id": "hobbies.sports_psych.flow",
     "any": ["flow state", "state of flow", "in the zone", "being in flow", "in a state of flow", "flow"],
     "also": [_ATHLETE + ["psychology", "focus", "concentration"]],
     "not": ["cash flow", "air flow", "airflow", "blood flow", "water flow", "period", "menstrual", "traffic flow",
             "go with the flow", "workflow", "yoga flow", "vinyasa", "lava", "river", "rap", "lyrics"],
     "answers": ["Flow, or being 'in the zone', is a state of complete absorption where a hard task feels effortless and "
                 "time seems to disappear. Psychologist Mihaly Csikszentmihalyi described it; it comes when the "
                 "challenge matches your skill, the goal is clear and you get instant feedback, which is why focused "
                 "routines and well-matched opponents help athletes find it."]},
    {"id": "hobbies.sports_psych.mental_toughness",
     "any": ["mental toughness", "mentally tough", "mental strength", "mentally strong", "mentally stronger",
             "resilience", "resilient", "grit", "tougher mentally"],
     "also": [_ATHLETE],
     "not": ["kids", "child", "children", "grief", "divorce", "work stress", "job"],
     "weight": 0.15,  # 0.74: over the sports module's generic nerves tip (0.70), which does not say what it is
     "answers": ["Mental toughness is the ability to stay focused, confident and determined under pressure and to bounce "
                 "back after mistakes and setbacks. You build it like a muscle: practice in pressure situations, set "
                 "small goals you control, use a reset routine after errors, like a deep breath and a cue word, and "
                 "replace negative self-talk with instructions."]},
    {"id": "hobbies.sports_psych.self_talk",
     "any": ["self talk", "positive self talk", "negative self talk", "negative thoughts", "inner voice",
             "inner critic", "talk to myself"],
     "also": [_ATHLETE],
     "answers": ["Self-talk is the running commentary in your head, and athletes train it on purpose. Swap negative lines "
                 "like 'don't miss' for short, positive instructions such as 'smooth and strong' or 'eyes on the ball', "
                 "use a cue word to reset after a mistake, and talk to yourself as you would to a teammate."]},
    {"id": "hobbies.sports_psych.choking",
     "any": ["choke", "choking", "choked", "under pressure", "pressure situation*", "big moments", "clutch",
             "perform under pressure", "handle pressure", "deal with pressure", "cope with pressure"],
     "also": [_ATHLETE],
     "not": ["blood pressure", "tire pressure", "tyre pressure", "water pressure", "hazard", "heimlich", "first aid",
             "food", "eating", "baby", "toddler", "dog", "cat", "peer pressure", "work", "boss", "exam*", "test*",
             "interview*", "presentation*", "public speaking", "speech", "job"],
     "answers": ["Choking happens when pressure makes you overthink skills that are normally automatic. Practice under "
                 "pressure so it feels familiar, stick to the same pre-performance routine, slow your breathing (in for "
                 "four, out for six), and focus on one simple cue, like your target, instead of the outcome or the "
                 "score."]},
    {"id": "hobbies.sports_psych.famous",
     "any": ["famous sports psychologist*", "well known sports psychologist*", "best sports psychologist*",
             "famous sport psychologist*", "who are some sports psychologists", "sports psychologists to follow",
             "books on sports psychology", "sports psychology books", "books about sports psychology",
             "book on sports psychology", "famous people in sports psychology", "experts in sports psychology",
             "who are some famous", "who are the most famous", "good books", "any books", "recommend a book",
             "recommend some books", "podcasts"],
     "also": [_PSYCH],
     "answers": ["Well-known names include Dr. Bob Rotella, who coached top golfers and wrote Golf Is Not a Game of "
                 "Perfect, Dr. Michael Gervais, who worked with the Seattle Seahawks and hosts the Finding Mastery "
                 "podcast, Dr. Jim Afremow, author of The Champion's Mind, and Dr. Ken Ravizza, who worked with "
                 "baseball teams like the Chicago Cubs. Timothy Gallwey's The Inner Game of Tennis is a classic read."]},
]
