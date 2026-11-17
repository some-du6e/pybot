"""School fundraising: bake sales, fundraisers for a club, team or class trip, the big earners for an
elementary school or PTA, money for a teacher's own classroom, and how to run one. A plain "any ideas
for a school fundraiser?" keeps the fallback topic edu.fundraiser's list (topics/work_tech.py), and
charity drives outside school (a friend's medical bills) match none of these: every entry needs a
school, club or classroom word."""

from .words import HOWTO

FUND = ["fundrais*", "raise money", "raising money", "raise funds", "raising funds", "raise some money",
        "make money for", "earn money for"]
_IDEAS = HOWTO + ["idea", "ideas", "good", "easy", "fun", "best", "what are some", "options", "ways"]

ENTRIES = [
    {"id": "education.fund.bake_sale",
     "any": ["bake sale*", "bake sales"],
     "also": [_IDEAS + ["sell", "sells", "selling", "sold", "price", "prices", "pricing", "charge", "make", "bake",
                        "bring", "organize", "organizing", "organise", "run", "running", "set up", "plan",
                        "planning", "having"]],
     "answers": ["Bake sale best-sellers are brownies, chocolate chip cookies, cupcakes, Rice Krispie treats, lemon "
                 "bars and banana bread, wrapped in single portions and priced at $1 to $3. Have families sign up "
                 "for items ahead so you don't get 40 trays of cookies, label anything with nuts, set up where "
                 "crowds pass, like pickup time or a game, and take card payments on a phone as well as cash."],
     "ask": "What's the money going toward?"},
    {"id": "education.fund.club_team_trip",
     "any": FUND + ["fundraiser", "fundraisers", "fundraising"],
     "also": [["club", "clubs", "team", "teams", "class trip", "school trip", "field trip", "band", "choir",
               "orchestra", "senior class", "student council", "drama", "theater club", "robotics", "cheer",
               "cheerleading", "debate", "yearbook", "prom", "graduation", "our trip", "the trip", "high school"]],
     "not": ["work team", "at work", "coworker*", "colleague*", "my company", "our company", "employees",
             "workplace", "office", "charity run", "cancer", "medical bills"],
     "answers": ["Fundraisers that work well for a club, team or class trip are a car wash, running the concession "
                 "stand at games, a restaurant night where a local spot donates part of the evening's sales, a "
                 "raffle with donated prizes, selling custom T-shirts or candy bars, and an online crowdfunding "
                 "page. Pick one or two and give every member a goal, since a few big pushes beat many small ones."],
     "ask": "How much do you need to raise?"},
    {"id": "education.fund.elementary",
     "any": FUND + ["fundraiser", "fundraisers", "fundraising"],
     "also": [["elementary", "pta", "pto", "primary school", "kindergarten", "playground", "school library",
               "parent council", "parents association", "parent association", "booster club"]],
     "not": ["work team", "office"],
     "answers": ["For an elementary school, the big earners are a fun run or walk-a-thon where kids collect pledges "
                 "per lap, a read-a-thon, a spring fair or carnival, a book fair, a raffle or silent auction with "
                 "donated prizes, and restaurant spirit nights. Fun runs and read-a-thons usually raise the most for "
                 "the least work, since there are no products to sort and deliver."],
     "ask": "What are you raising money for?"},
    {"id": "education.fund.classroom",
     "any": FUND + ["fundraiser", "fundraisers", "fundraising", "funding", "donations", "grants", "grant",
                    "money for", "pay for", "funds for", "fund my", "funding for"],
     "also": [["classroom", "my class", "my students", "class supplies", "classroom supplies", "for my class",
               "for my classroom", "teacher supplies", "school supplies for my"]],
     "answers": ["Teachers often fund their classrooms through DonorsChoose, where you post a project and the public "
                 "pays for it, an Amazon wish list shared with families, small grants from local businesses, the "
                 "PTA or an education foundation, and class events like a popcorn sale or a student-run store. "
                 "Asking families at back-to-school night for specific items works well too."],
     "ask": "What do you need the money for?"},
    {"id": "education.fund.organize",
     "any": ["organize a fundraiser", "organizing a fundraiser", "organise a fundraiser", "organising a fundraiser",
             "run a fundraiser", "running a fundraiser", "plan a fundraiser", "planning a fundraiser",
             "host a fundraiser", "hosting a fundraiser", "successful fundraiser", "fundraiser successful",
             "in charge of the fundraiser", "in charge of a fundraiser", "fundraising committee"],
     "also": [["school", "class", "pta", "pto", "club", "team", "students", "parents", "booster"]],
     "not": ["idea", "ideas", "suggest", "suggestions", "what are some", "what kind"],
     "answers": ["Set a clear goal and deadline, like '$2,000 for library books by March', pick one fundraiser that "
                 "suits your families, and give a few volunteers set jobs. Promote it through the newsletter, "
                 "flyers and social media for two weeks, show progress with a thermometer chart, and thank "
                 "everyone afterward with what the money bought."],
     "ask": "What are you raising money for?"},
]
