"""pybot/modules/occasions.py: occasion x aspect cells (task #111). Invented messages only.
The module is tested directly (no Bot warm-up), plus a few end-to-end checks."""

import unittest

from pybot import Bot
from pybot.modules.occasions import CELLS, MODULE
from pybot.understanding.normalize import make_turn


def cell(msg):
    turn = make_turn(msg)
    if not MODULE.keywords & turn.wordset:
        return None
    found = MODULE.answer(turn)
    return found[0] if found else None


class OccasionsTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(cell(msg), want)

    def test_cards(self):
        self.check([
            ("My neighbor's husband died last week. What do I write in a condolence card?", "sympathy.card"),
            ("What can I say in a sympathy note to my boss?", "sympathy.card"),
            ("Need a short message for my aunt's retirement card", "retirement.card"),
            ("What should I put in my nephew's graduation card?", "graduation.card"),
            ("What do you write in a wedding card for a cousin you barely know?", "wedding.card"),
            ("My best friend just got engaged, what should I write in her card?", "engagement.card"),
            ("How do I word a card for a coworker who just had a baby?", "new_baby.card"),
            ("What to write in a get well soon card for my grandpa after his surgery?", "get_well.card"),
            ("What should we write in our wedding thank you cards?", "thank_you.card"),
            ("Any ideas for what to write in a Father's Day card?", "fathers_day.card"),
            ("What should I write in my mom's Mother's Day card this year?", "mothers_day.card"),
            ("Cute things to write in a valentine for my boyfriend?", None),
            ("What do I write in a Christmas card to my neighbors?", "christmas.card"),
            ("My colleague is leaving the company. What should I write in her farewell card?", "farewell.card"),
            ("Eid card message for my coworkers?", "eid.card"),
            ("What should I write in a card for my grandma's 90th birthday?", "milestone_birthday.card"),
        ])

    def test_party_aspects(self):
        self.check([
            ("We're throwing my sister a baby shower. What games could we play?", "baby_shower.games"),
            ("Baby shower decoration ideas for a boy?", "baby_shower.decor"),
            ("What should I serve at a baby shower brunch?", "baby_shower.food"),
            ("I'm the maid of honor. What are some fun bridal shower games?", "bridal_shower.games"),
            ("Help me plan the food for my best friend's bridal shower", "bridal_shower.food"),
            ("My husband turns 50 in May. How should I decorate for his party?", "milestone_birthday.decor"),
            ("What games can we play at my mom's 70th birthday party?", "milestone_birthday.games"),
            ("What food should we have at my brother's graduation party?", "graduation.food"),
            ("How do I decorate for a graduation party on a budget?", "graduation.decor"),
            ("What activities can we do at my dad's retirement party?", "retirement.games"),
            ("What snacks should I serve at my son's 6th birthday party?", "kids_birthday.food"),
            ("What should I put in goody bags for my daughter's birthday party?", "kids_birthday.favors"),
            ("What's an appropriate engagement gift for my cousin?", "engagement.gift"),
            ("What can I send to a friend who just lost her dad?", None),
            ("What gift should I give a friend whose father passed away?", "sympathy.gift"),
        ])

    def test_holidays(self):
        self.check([
            ("How do people in China celebrate the Spring Festival?", "lunar_new_year.celebrate"),
            ("What dishes do families eat for Chinese New Year?", "lunar_new_year.food"),
            ("How much should I put in a red envelope for my niece?", "lunar_new_year.money"),
            ("What are some nice gifts to give for Eid?", "eid.gift"),
            ("What foods are popular at Eid?", "eid.food"),
            ("What happens on Eid al-Adha?", None),
            ("How do Americans celebrate Independence Day?", "july_4th.celebrate"),
            ("What should I cook for a 4th of July cookout?", "july_4th.food"),
            ("Fun games for kids on the Fourth of July?", "july_4th.games"),
            ("What are some fun Easter games for little kids?", "easter.games"),
            ("What do people usually eat for Easter dinner?", "easter.food"),
            ("What should I put in my toddler's Easter basket?", "easter.gift"),
            ("What sweets do people make for Diwali?", "diwali.food"),
            ("What should I wear to a Diwali party?", "diwali.wear"),
            ("What should I bring to my friend's Diwali dinner?", "diwali.bring"),
            ("Halloween party games for adults?", "halloween.games"),
            ("How can I decorate my porch for Halloween?", "halloween.decor"),
            ("What can I bring to Thanksgiving at my in-laws' house?", "thanksgiving.bring"),
            ("What's a good gift for my wife on Valentine's Day?", "valentines.gift"),
            ("What should I get my mom for Mother's Day?", "mothers_day.gift"),
            ("What do people eat on St. Patrick's Day?", "st_patricks.food"),
            ("What New Year's Eve party food is easy to make?", "new_years_eve.food"),
        ])

    def test_etiquette(self):
        self.check([
            ("Is it OK to bring my girlfriend to a wedding if the invite only has my name?", "wedding.etiquette"),
            ("How do I RSVP to my cousin's wedding?", "wedding.rsvp"),
            ("How far in advance should we send our wedding invitations?", "wedding.timeline"),
            ("Do I have to bring a gift to the bridal shower if I'm also going to the wedding?",
             "bridal_shower.etiquette"),
        ])

    def test_near_misses(self):
        self.check([
            ("What does a wedding planner do all day?", None),
            ("Should I go to graduate school or get a job?", None),
            ("How do I plan for retirement in my 30s?", None),
            ("How much should I save for retirement each month?", None),
            ("I'm retiring my old laptop. What should I do with it?", None),
            ("How do I clean the mold in my shower?", None),
            ("What should I write in a cover letter for a wedding planner job?", None),
            ("Why do graduates wear a cap and gown?", None),
            ("How do I decorate a birthday cake for my son?", None),
            ("What is the history of Halloween?", None),
            ("When is Chinese New Year this year?", None),
            ("What games are good for my kid's birthday?", None),
            ("How can I improve employee engagement on my team?", None),
            ("Should I get a credit card for Christmas shopping?", None),
            ("What should I feed my dog on Thanksgiving?", None),
            ("How do you celebrate a 30th wedding anniversary?", None),
        ])

    def test_cells_short(self):
        for key, text in CELLS.items():
            with self.subTest(cell=key):
                self.assertLessEqual(len(text), 400)
                self.assertNotIn("  ", text)

    def test_end_to_end(self):
        for msg, want in [
            ("What should I write in a sympathy card for my coworker?", "occasions.sympathy.card"),
            ("What are some fun games for a baby shower?", "occasions.baby_shower.games"),
            ("What should I wear to a funeral?", None),
        ]:
            with self.subTest(msg=msg):
                note = Bot(seed=1).respond(msg).note
                if want is None:
                    self.assertFalse(note.startswith("occasions."))
                else:
                    self.assertEqual(note, want)


if __name__ == "__main__":
    unittest.main()
