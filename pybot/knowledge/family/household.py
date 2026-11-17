"""Family life at home: calendars, meetings, quality time, game nights, photos, emergency plans, trips."""

import re

from .words import FAMILY, GRAND, KIDS

_TOGETHER = FAMILY + KIDS + ["together"]
GAME_NIGHT = ("Great family game night picks are Uno, Ticket to Ride, Sushi Go!, Codenames, Dixit, Exploding Kittens "
              "and Jenga, plus classics like charades or Pictionary that need no box. Choose games that play in under "
              "45 minutes so younger kids stay in, add snacks, and let the winner pick next week's game.")

_TONIGHT = re.compile(r"\b(?:tonight|this evening|today|this weekend|tomorrow)\b")


def _dinner_fun(turn, ctx):
    theme = ("Give tonight a theme, like breakfast for dinner, build-your-own tacos or a picnic on the living-room "
             "floor" if _TONIGHT.search(turn.text) else
             "Try a weekly theme night, like taco Tuesday, breakfast for dinner or a picnic on the living-room floor")
    return (theme + ", and let the kids help cook or pick the menu. At the table, play 'rose and thorn' (everyone "
            "shares a high and a low of their day), Would You Rather or 20 Questions, or pull a card from a jar of "
            "conversation starters. Phones in a basket keep everyone present.")


ENTRIES = [
    {"id": "family.household.calendar",
     "any": ["family calendar", "family schedule", "shared calendar", "family planner", "family organiz*",
             "keep track of everyone", "everyone's schedule", "family's schedule", "busy family schedule",
             "kids' schedules", "kids schedules"],
     "answers": ["Use one shared digital calendar, like Google Calendar, Apple's Family Sharing calendar or Cozi, "
                 "with a color for each person, so school events, practices and appointments show up on everyone's "
                 "phone. Add a wall calendar or whiteboard in the kitchen for younger kids, and do a 10-minute "
                 "Sunday check-in to go over the week."]},
    {"id": "family.household.meeting",
     "any": ["family meeting*", "family council", "family check in"],
     "answers": ["Keep it short and regular, about 15 to 20 minutes once a week at a set time, like Sunday after "
                 "dinner. Start with appreciations, where everyone says one nice thing about someone, then go over "
                 "the week's schedule and one or two problems to solve together, and end by planning something fun. "
                 "Let the kids take turns leading."]},
    {"id": "family.household.quality_time",
     "any": ["quality time", "spend time together", "spend more time together", "more time together",
             "family time", "bond as a family", "closer as a family", "family bonding", "bond together"],
     "also": [_TOGETHER],
     "not": GRAND + ["dog", "cat", "pet", "work", "job", "balance", "balancing", "career", "office",
                      # the user is the child: family.parents.closer
                      "with my parents", "with my mom", "with my mum", "with my dad", "with my mother",
                      "with my father", "with my folks",
                      # siblings: family.siblings.bond
                      "with my siblings", "with my brother", "with my brothers", "with my sister",
                      "with my sisters", "my sister and i", "my brother and i", "my siblings and i"],
     "answers": ["Quality time is mostly regular, phone-free moments: family dinners a few nights a week, a weekly "
                 "game or movie night, bedtime chats, and weekend walks, bike rides or cooking together. Short "
                 "one-on-one dates with each child, even 20 minutes doing what they choose, make everyone feel "
                 "seen."]},
    {"id": "family.household.game_night",
     "any": ["game night", "games should we play", "games to play", "family games", "games for the family",
             "games we can play", "game to play", "games for family", "games for my family"],
     "not": ["video game*", "xbox", "playstation", "nintendo", "switch", "console", "drinking"],
     "answers": [GAME_NIGHT]},
    {"id": "family.household.photo_ideas",
     "any": ["ideas", "idea", "pose*", "location*", "theme*", "tips", "suggestions", "props", "how do i plan",
             "plan a"],
     "also": [["family photo shoot", "family photoshoot", "family photo session", "family photos", "family pictures",
               "family portrait*", "family pics", "christmas card photo*"]],
     "not": ["wear", "wearing", "outfit*", "clothes", "dress", "old photo*", "preserve*", "scan*", "store",
             "album*", "frame*", "digitiz*"],
     "answers": ["Popular ideas are golden-hour shots in a park, field or beach, a cozy at-home session cuddled on "
                 "the bed or baking together, seasonal themes like fall leaves or holiday pajamas, and candid moments "
                 "like piggyback rides or walking hand in hand. Coordinate outfits in two or three colors, and bring "
                 "snacks to keep the kids happy."]},
    {"id": "family.household.college_savings",
     "any": ["college fund", "save for college", "saving for college", "saving for my kids", "save for my kids",
             "college savings", "529", "education savings", "pay for college", "kids' college", "kids college",
             "children's education", "university fund", "save for their education"],
     "answers": ["A 529 plan is the most popular choice: the money grows tax-free when spent on education, many "
                 "states give a tax deduction, and grandparents can chip in. Starting early matters most; $50 a "
                 "month from birth grows to about $19,000 by 18 at 6% a year, so set up automatic contributions."]},
    {"id": "family.household.therapy",
     "any": ["family therapy", "family therapist", "family counseling", "family counselor", "family counselling",
             "family counsellor"],
     # The exact phrase is specific; without this the mental-health verdict (0.60) answered "Would family
     # counseling help us?" with talk about CBT for anxiety.
     "weight": 0.15,
     "answers": ["A family therapist helps relatives talk and solve problems together, like conflict, divorce, a "
                 "blended family, grief or a child's behavior, by spotting unhelpful patterns and teaching better "
                 "ways to communicate. Sessions are usually weekly for a few months; look for a licensed marriage "
                 "and family therapist (LMFT), and many accept insurance."]},
    {"id": "family.household.emergency_plan",
     "any": ["emergency plan", "family emergency", "disaster plan", "fire escape plan", "evacuation plan",
             "emergency preparedness", "go bag", "emergency supplies", "emergency kit"],
     "not": ["car", "road trip", "hiking", "first aid kit"],
     "answers": ["Pick two meeting places, one right outside home and one outside the neighborhood, plus an "
                 "out-of-town contact everyone can call. Write down key numbers, medical needs and two ways out of "
                 "each room, and keep a 72-hour kit with water (a gallon per person per day), food, a flashlight, "
                 "a radio, medicines and copies of documents. Practice it twice a year."]},
    {"id": "family.household.multigen_trip",
     "any": ["three generations", "3 generations", "multigenerational", "multi generational",
             "with my grandparents", "with the grandparents", "with grandparents", "with my parents and kids",
             "with my parents and my kids", "with the whole extended family", "with my extended family"],
     "also": [["trip", "vacation", "holiday", "travel*", "cruise", "getaway"]],
     "answers": ["Choose a base that works for every age, like a rental house, a cruise or an all-inclusive resort, "
                 "so everyone can come and go. Plan one main activity a day with options for different energy "
                 "levels, book ground-floor rooms or elevators for grandparents, keep the kids' nap and meal times, "
                 "and leave free time so no one gets worn out."]},
    {"id": "family.household.dinner_fun",
     "any": ["more fun", "fun", "interesting", "enjoyable", "special", "less boring", "boring", "exciting", "games",
             "game"],
     "also": [["family dinner", "family dinners", "family meal", "family meals", "dinner time", "dinnertime",
               "mealtime", "mealtimes", "meal time", "meal times", "dinner table", "family supper", "family suppers"]],
     "not": ["recipe*", "cook", "cooking", "make for", "what to make", "what should i make", "dish*", "menu",
             "topics", "questions", "conversation starter*", "restaurant*", "game night"],
     "answers": [_dinner_fun],
     "ask": "How old are your kids?"},
    {"id": "family.meals.together",
     "any": ["eat together", "eating together", "family dinner", "family dinners", "family meal", "family meals",
             "dinner together", "meals together", "sit down together", "eat as a family", "eat dinner as a family"],
     "also": [["trouble", "hard", "get my family", "get everyone", "more often", "never", "rarely", "busy",
               "schedule*", "start", "how can we", "more"]],
     "not": ["recipe*", "cook", "what to make", "what should i make", "dish*", "menu", "fun", "boring", "games",
             "why", "important", "benefit*", "restaurant*"],
     "answers": ["Start small: pick two or three nights a week that work for everyone and treat them like "
                 "appointments, even if it's breakfast or a late snack instead of dinner. Keep the food simple, give "
                 "each person a job, like setting the table or choosing the menu, and make it phone-free so it's "
                 "worth showing up for."],
     "ask": "What usually gets in the way?"},
    {"id": "family.vacation.everyone",
     "any": ["everyone will enjoy", "everyone can enjoy", "everyone enjoys", "everyone would enjoy", "works for everyone",
             "keep everyone happy", "everyone happy", "for all ages", "all ages", "whole family", "for everyone",
             "please everyone", "everyone wants"],
     "also": [["vacation*", "trip*", "holiday", "getaway*", "travel*"]],
     "not": ["pack*", "budget", "cheap", "afford*", "flight*", "car sick*", "dinner", "dinners", "meal", "meals",
             "feast", "potluck", "menu", "cook*", "food", "party", "parties", "gift*", "present*"],
     "answers": ["Let everyone pick one must-do, then choose a place with something for each age, like a beach town, a "
                 "national park lodge or a resort with a kids' club. Book a rental with a kitchen and separate "
                 "bedrooms, plan one big activity a day with downtime in between, and keep little ones' nap and meal "
                 "times."],
     "ask": "How old are the kids?"},
]
