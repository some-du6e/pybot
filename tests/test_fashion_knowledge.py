import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the fashion entry each should reach.
ROUTES = [
    ("What do I wear to my uncle's funeral on Saturday?", "fashion.occasion.funeral"),
    ("Is it disrespectful to wear jeans to a memorial service?", "fashion.occasion.funeral"),
    ("Is a charcoal outfit fine for a funeral?", "fashion.occasion.funeral"),
    ("We got an invite to a black-tie gala. What should my husband wear?", "fashion.occasion.black_tie"),
    ("Is a regular suit okay for a black tie dinner?", "fashion.occasion.black_tie"),
    ("My company is hosting an awards ceremony. What's appropriate to wear?", "fashion.occasion.formal"),
    ("The invitation says semi-formal. What outfit works for that?", "fashion.occasion.cocktail"),
    ("I've been invited to a dinner party at my boss's house. What should I wear?", "fashion.occasion.cocktail"),
    ("What do people usually wear to a work Christmas party?", "fashion.occasion.holiday_party"),
    ("What's a good outfit for a coffee date?", "fashion.occasion.date"),
    ("Are sneakers okay for a first date?", "fashion.occasion.date"),
    ("What should I wear to an outdoor rock concert?", "fashion.occasion.concert"),
    ("What do you wear to a music festival like Coachella?", "fashion.occasion.concert"),
    ("My daughter graduates next week. What should I wear to the commencement?", "fashion.occasion.graduation"),
    ("What do guys usually wear to homecoming?", "fashion.occasion.prom"),
    ("My friend is having a destination wedding in Mexico. What do I wear?", "fashion.occasion.wedding_guest"),
    ("What dress should I wear to my coworker's wedding?", "fashion.occasion.wedding_guest"),
    ("Is wearing a white dress to a wedding rude?", "fashion.occasion.wedding_white"),
    ("Is it okay to wear all black to a summer wedding?", "fashion.occasion.wedding_black"),
    ("Can men wear dark jeans to a wedding reception?", "fashion.occasion.wedding_jeans"),
    ("Is wearing red to an Indian wedding a bad idea?", "fashion.occasion.wedding_red"),
    ("I'm visiting a mosque for the first time. What should I wear?", "fashion.occasion.religious"),
    ("What should a guest wear to a bar mitzvah?", "fashion.occasion.religious"),
    ("Any outfit ideas for a garden party?", "fashion.occasion.daytime"),
    ("What do I wear to a nightclub in Miami?", "fashion.occasion.night_out"),
    ("What should I wear to a house party?", "fashion.occasion.party"),
    ("How dressy should I be for the ballet?", "fashion.occasion.theater"),
    ("What colors should our family wear for holiday photos?", "fashion.occasion.photos"),
    ("Is there a dress code at a fine dining restaurant?", "fashion.occasion.restaurant"),
    ("Which tie works with a grey suit and a white shirt?", "fashion.style.tie_color"),
    ("I have a navy blue suit. What color tie should I get?", "fashion.style.tie_color"),
    ("What tie looks good with a light blue shirt?", "fashion.style.tie_color"),
    ("Do brown shoes go with a charcoal suit?", "fashion.style.shoes_with"),
    ("What shoes look good with khaki chinos?", "fashion.style.shoes_with"),
    ("Should my belt be the same color as my shoes?", "fashion.style.belt"),
    ("Do socks need to match my trousers or my shoes?", "fashion.style.socks"),
    ("What colors look good with a mustard yellow top?", "fashion.style.colors_with"),
    ("What color pants go with a burgundy shirt?", "fashion.style.colors_with"),
    ("Can you wear brown and black together?", "fashion.style.color_pair"),
    ("Can you teach me how to tie a Windsor knot?", "fashion.style.tie_knot"),
    ("What's the trick to tying a bow tie?", "fashion.style.bow_tie_knot"),
    ("How should I tie a silk scarf?", "fashion.style.scarf"),
    ("Is it okay to wear stripes and florals together, or is mixing prints a bad idea?", "fashion.style.patterns"),
    ("Is mixing metals in jewelry still a fashion faux pas?", "fashion.style.metals"),
    ("How do I figure out which colors flatter my complexion?", "fashion.style.skin_tone"),
    ("How can I keep up with fashion trends without losing my own style?", "fashion.style.trends_into_style"),
    ("How can I make my wardrobe more eco-friendly?", "fashion.style.sustainable"),
    ("I want to look more put together at work. Where do I start?", "fashion.style.dress_better"),
]

MINE = ("fashion.occasion.", "fashion.style.")

# Messages from other areas that share fashion words but must not get an answer from these files.
NEAR_MISSES = [
    "My grandmother passed away. How do I write a eulogy for her funeral?",
    "I'm going to a funeral tomorrow. How can I comfort my friend?",
    "What should I bring to a baby shower as a gift?",
    "How do I plan a cocktail party for 20 people?",
    "What snacks should I bring to my son's birthday party?",
    "How do you make an old fashioned cocktail?",
    "I want to study fashion design. Which degree should I get?",
    "My kid's soccer team tied the game. How do I cheer them up?",
    "How do I tie my shoelaces so they don't come undone?",
    "What colors go well together in a living room?",
    "What color should I paint my bedroom to go with gray furniture?",
    "Does red wine go with fish?",
    "What's the safest car seat belt for a toddler?",
    "How long does it take to get a black belt in karate?",
    "Which socks keep your feet warm on long hikes?",
    "How do I make a bow tie pasta salad?",
    "What should I wear to my job interview?",
    "What should I wear on my first day at a new job?",
    "What's the history of the opera?",
    "I'm going to a concert next week. How early should I get there?",
    "Can you recommend some songs for a party playlist?",
    "What does black tie mean?",
    "What are we doing for Memorial Day weekend?",
    "My kids have a playdate this afternoon. What games can they play?",
    "Does this green go with that blue in my logo design?",
    "What foods match well with a cabernet?",
    "How do I tie up my tomato plants?",
    "I'm going to the theater for the first time, any etiquette tips?",
]


class FashionKnowledgeTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(MINE), note)

    def test_tie_color_follows_the_suit(self):
        navy = self.ask("What color tie goes with a navy suit?").text
        black = self.ask("What color tie goes with a black suit?").text
        self.assertIn("navy suit", navy)
        self.assertIn("black suit", black)

    def test_yes_no_opens_with_the_answer(self):
        self.assertTrue(self.ask("Can I wear jeans to a funeral?").text.startswith("Usually not"))
        self.assertTrue(self.ask("Is it okay to wear navy to a funeral?").text.startswith("Yes"))
        self.assertTrue(self.ask("Can I wear black to a wedding?").text.startswith("Yes"))

    def test_answers_stay_short(self):
        for msg, _ in ROUTES:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(self.ask(msg).text), 450)


if __name__ == "__main__":
    unittest.main()
