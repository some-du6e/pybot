"""user_facts without loading the whole bot (the gate's test budget is wall time): the module is
driven directly, and the in-context tests stand in two fake modules for the rest of the bot."""

import unittest
from unittest import mock

from pybot.core.types import Candidate, Context
from pybot.memory import user_facts
from pybot.modules import user_facts as module
from pybot.understanding.normalize import make_turn


def learned(msg):
    memory = {}
    user_facts.learn(memory, make_turn(msg))
    return user_facts.facts(memory)


class Talk(object):
    """One conversation with the user_facts module alone. say() returns its candidate or None;
    when it has none, `other` stands in for the reply another module gave."""

    def __init__(self):
        self.memory, self.history = {}, []

    def say(self, msg, other="Here are a few ideas."):
        got = module.MODULE.propose(make_turn(msg), Context(len(self.history), self.memory, self.history))
        c = got[0] if got else None
        self.history.append((msg, c.text if c else other))
        return c


class Fake(object):
    """A module that answers when all the words of a rule are in the message."""
    priority = 0

    def __init__(self, name, rules):
        self.name, self.rules = name, rules

    def propose(self, turn, ctx):
        for words, text, score in self.rules:
            if all(turn.has(w) for w in words.split("+")):
                return [Candidate(text, score, self.name, words)]
        return []


def with_bot(*rules):
    return mock.patch.object(module.router, "modules_for", lambda turn: [Fake("fake", rules)])


class LearnTest(unittest.TestCase):
    def test_names(self):
        for msg, name in [
            ("Hey there, I'm Tomas!", "Tomas"),
            ("hi im olivia", "Olivia"),
            ("My name's Deepak, nice to meet you.", "Deepak"),
            ("you can call me Bea", "Bea"),
            ("Hello, this is Margaret.", "Margaret"),
            ("Kevin here, got a minute?", "Kevin"),
            ("I go by Sasha at work.", "Sasha"),
            ("I'm Ingrid and I need ideas for a birthday party.", "Ingrid"),
            ("Hi, I'm Aoife.", "Aoife"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(learned(msg).get("name"), name)

    def test_not_names(self):
        for msg in ["I'm planning a trip to Peru.", "I'm tired.", "i am fine thanks", "I'm a teacher.",
                    "I'm Canadian.", "Call me back after lunch.", "I'm in a hurry.", "I am so excited!",
                    "Hi I Am Fine", "Anyone here know how to fix a zipper?", "This is great.",
                    "I'm frank with my boss.", "I'm new to cooking.", "I'm from work."]:
            with self.subTest(msg=msg):
                self.assertNotIn("name", learned(msg))

    def test_places(self):
        self.assertEqual(learned("We live in Portland, Oregon.").get("place"), "Portland, Oregon")
        self.assertEqual(learned("I'm in Mexico City this week.").get("place"), "Mexico City")
        got = learned("I grew up in Ghana but I live in Leeds now.")
        self.assertEqual((got.get("place"), got.get("origin")), ("Leeds", "Ghana"))
        for msg in ["I'm in love with this show.", "I'm in charge of snacks.", "I'm in high school."]:
            with self.subTest(msg=msg):
                self.assertNotIn("place", learned(msg))

    def test_kids_pets_job(self):
        self.assertEqual(learned("My youngest daughter just turned six.").get("kids"), [("daughter", 6)])
        self.assertEqual(learned("our kids are 3 and 10").get("kids"), [("kid", 3), ("kid", 10)])
        self.assertEqual(learned("We just adopted a beagle named Biscuit.").get("pets"), [("beagle", "Biscuit")])
        self.assertEqual(learned("I work as a pharmacist.").get("job"), "pharmacist")
        self.assertNotIn("kids", learned("My son is 10 minutes late."))


class RecallTest(unittest.TestCase):
    def test_intro_then_name(self):
        talk = Talk()
        intro = talk.say("Hello! I'm Tomas.")
        self.assertEqual(intro.note, "user_facts.intro")
        self.assertIn("Tomas", intro.text)
        self.assertIsNone(talk.say("What's a good stretch for my back?"))
        self.assertIn("Tomas", talk.say("Do you remember my name?").text)

    def test_intro_with_how_are_you(self):
        reply = Talk().say("Hi, my name is Leila. How are you?")
        self.assertIn("Leila", reply.text)
        self.assertIn("doing", reply.text)

    def test_name_not_given(self):
        self.assertEqual(Talk().say("what's my name?").note, "user_facts.name_unknown")
        talk = Talk()
        talk.say("I'm exhausted today.")
        self.assertEqual(talk.say("What's my name?").note, "user_facts.name_unknown")

    def test_other_questions_about_my_things_left_alone(self):
        for msg in ["What is my zodiac sign called?", "What's my body type called?", "What is my style called?",
                    "Who am I supposed to ask about parking?", "What kind of pet do I have to register?"]:
            with self.subTest(msg=msg):
                self.assertIsNone(Talk().say(msg))
        talk = Talk()
        talk.say("We have a corgi named Waffles.")
        self.assertIn("Waffles", talk.say("What's my dog called again?").text)

    def test_intro_with_request_left_to_others(self):
        talk = Talk()
        self.assertIsNone(talk.say("Hi, I'm Ingrid and I need ideas for a birthday party."))
        self.assertIn("Ingrid", talk.say("what is my name again?").text)

    def test_place_kids_pets(self):
        talk = Talk()
        talk.say("I live in Leeds with my two kids, who are 4 and 9.")
        self.assertIn("Leeds", talk.say("Where do I live?").text)
        self.assertIn("4 and 9", talk.say("How old are my kids?").text)
        talk = Talk()
        talk.say("We got a kitten called Pepper last week.")
        self.assertIn("Pepper", talk.say("What's my cat's name?").text)
        self.assertIn("kitten named Pepper", talk.say("What do you know about me?").text)


class InContextTest(unittest.TestCase):
    """A follow-up that only states facts answers the earlier request with them."""
    PETS = ("Popular pets are dogs, cats, rabbits and fish.", 0.6)
    CAT = ("A cat is the classic pick for long days: independent and fine alone.", 0.7)

    def test_facts_answer_the_earlier_ask(self):
        talk = Talk()
        talk.say("What pet should I get?", other=self.PETS[0])
        with with_bot(("long hours+pet",) + self.CAT, ("pet",) + self.PETS):
            reply = talk.say("I work long hours, so I am not home much.")
        self.assertEqual((reply.note, reply.text), ("user_facts.context", self.CAT[0]))

    def test_never_repeats_or_ignores_the_facts(self):
        talk = Talk()
        talk.say("What pet should I get?", other=self.PETS[0])
        with with_bot(("pet",) + self.PETS):  # same as the earlier reply
            self.assertIsNone(talk.say("I work long hours, so I am not home much."))
        talk = Talk()
        talk.say("What pet should I get?", other="Here are a few ideas.")
        with with_bot(("pet",) + self.PETS):  # the facts change nothing
            self.assertIsNone(talk.say("I work long hours, so I am not home much."))

    def test_keeps_a_clearly_stronger_plain_answer(self):
        talk = Talk()
        talk.say("What pet should I get?", other=self.PETS[0])
        with with_bot(("pet+long hours",) + self.CAT, ("long hours",) + ("Long hours: take breaks.", 0.95)):
            self.assertIsNone(talk.say("I work long hours, so I am not home much."))

    def test_place_after_local_request(self):
        talk = Talk()
        talk.say("Are there any good hiking trails near me?")
        with with_bot():
            reply = talk.say("I live in Portland, Oregon.")
        self.assertEqual(reply.note, "user_facts.local")
        self.assertIn("Portland's parks", reply.text)
        talk = Talk()
        talk.say("Can you recommend a cooking class in my area?")
        with with_bot():
            self.assertIn("Chicago", talk.say("I'm in Chicago.").text)

    def test_reactions_and_first_turns_left_alone(self):
        for msgs in [("What should I cook tonight?", "I'll give that a try."),
                     ("What should I cook tonight?", "I like that idea."),
                     ("I love animals and spending time outdoors.",)]:
            with self.subTest(msgs=msgs):
                talk = Talk()
                with with_bot(("cook",) + self.CAT, ("animals",) + self.CAT):
                    replies = [talk.say(m) for m in msgs]
                self.assertIsNone(replies[-1])



class GuardTest(unittest.TestCase):
    """Facts that would make a re-asked answer worse than the plain one."""

    def test_school_years_rooms_and_kinds_of_place_are_not_places(self):
        for msg in ("I'm in Grade 9 and I need help with algebra.", "I'm in Year 10.", "We live near the beach.",
                    "I live in the city.", "We just moved to the suburbs.", "I'm in the living room.",
                    "I'm in art class right now.", "I live in the countryside."):
            self.assertNotIn("place", learned(msg), msg)
        for msg, place in (("I live in Long Beach.", "Long Beach"), ("I'm in New York City.", "New York City"),
                           ("We moved to Mexico City last year.", "Mexico City")):
            self.assertEqual(learned(msg).get("place"), place, msg)

    def test_canned_area_ask_needs_a_choosing_ask(self):
        jobs = ("jobs+people", "With people skills and a love of learning, look at teaching or HR.", 0.7)
        talk = Talk()
        talk.say("I'm not sure what career path to choose.")
        with with_bot(jobs):
            self.assertEqual(talk.say("I really like working with people.").note, "user_facts.context")
        talk = Talk()
        talk.say("How do I write a cover letter for a job?")
        with with_bot(jobs):
            self.assertIsNone(talk.say("I really like working with people."))

    def test_answer_the_diet_or_allergy_rules_out_is_dropped(self):
        for fact, word, bad, good in (
                ("I'm vegetarian.", "vegetarian", "Try a chicken stir-fry.", "Try a chickpea curry with spinach."),
                ("I'm vegan.", "vegan", "Make a cheese omelette with herbs.", "Make a tofu scramble with oat milk."),
                ("I'm allergic to peanuts.", "peanuts", "A Thai peanut noodle salad is quick.", "A lentil soup."),
                ("I'm allergic to nuts.", "nuts", "Blend a smoothie with almond milk.", "Blend it with oat milk.")):
            for text, note in ((bad, None), (good, "user_facts.context")):
                talk = Talk()
                talk.say("What should I make for dinner tonight?")
                with with_bot(("dinner+" + word, text, 0.7)):
                    got = talk.say(fact)
                self.assertEqual(got and got.note, note, (fact, text))

    def test_statements_with_their_own_ask_and_others_facts_keep_the_plain_reply(self):
        for msg in ("I'd like to get outside more.", "I'm not sure which snack to pack for the hike.",
                    "I need something cheap and quick.", "My sister lives in Paris.",
                    "Our son is five and loves trains.", "No, I've never tried it."):
            talk = Talk()
            talk.say("What should I do this weekend?")
            with with_bot(("weekend", "Try a hike, a museum or a picnic.", 0.7)):
                self.assertIsNone(talk.say(msg), msg)

    def test_city_tips_only_for_places_services_and_outings(self):
        talk = Talk()
        talk.say("When should I plant tomatoes in my area?")
        with with_bot():
            self.assertIsNone(talk.say("I live in Austin, Texas."))
        talk = Talk()
        talk.say("Where can I buy dog food near me?")
        with with_bot():
            self.assertIn("Google Maps for options in Boston", talk.say("I'm in Boston.").text)
        talk = Talk()
        talk.say("Are there any good restaurants near me?")
        with with_bot():
            self.assertIn("good spots in Boston", talk.say("I'm in Boston.").text)

    def test_plain_city_answer_that_covers_the_ask_stays(self):
        talk = Talk()
        talk.say("Are there any good hiking trails near me?")
        with with_bot(("am+boston", "Around Boston, the Blue Hills and Middlesex Fells have great trails.", 0.6)):
            self.assertIsNone(talk.say("I'm in Boston."))

if __name__ == "__main__":
    unittest.main()
