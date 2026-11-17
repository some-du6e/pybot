"""Household pest asks (pybot/knowledge/home/pests.py, task #97) in the ways people ask them, and the
science, tech, sport, garden, first-aid and pet asks that must stay off them. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomePestsTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "knowledge" and (c.note or "").startswith("home.pests.")
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_ants_and_flies(self):
        self.lands("home.pests.ants", [
            "We have a trail of ants along the kitchen counter every morning. How do I stop it?",
            "Why do I keep getting ants in my bathroom?"])
        self.lands("home.pests.carpenter_ants", ["There are big black ants on my porch and little piles of sawdust."])
        self.lands("home.pests.flying_ants", ["Flying ants keep coming out of a crack in my wall. Should I worry?"])
        self.lands("home.pests.fruit_flies", [
            "Fruit flies are taking over my kitchen since I bought bananas. Help!",
            "How can I get rid of gnats around my trash can?"])
        self.lands("home.pests.fungus_gnats", ["Little black flies keep buzzing around my potted plants."])
        self.lands("home.pests.drain_flies", ["Tiny flies keep coming up out of my shower drain. What are they?"])
        self.lands("home.pests.house_flies", ["How do I keep flies out of the house this summer?"])

    def test_rodents_and_roaches(self):
        self.lands("home.pests.mice", [
            "I found mouse droppings in the pantry. What should I do?",
            "We hear scratching in the ceiling at night. Could it be mice?"])
        self.lands("home.pests.rats", ["We found rat droppings in the garage. How do we get rid of the rats?"])
        self.lands("home.pests.cockroaches", ["I saw a cockroach in my apartment kitchen last night. How do I get rid of them?"])
        self.lands("home.pests.attic_animals", ["I think a raccoon is living under our deck. How do I get it out?"])

    def test_bugs_in_beds_closets_and_pantries(self):
        self.lands("home.pests.bed_bugs", ["How can I tell if my mattress has bed bugs?"])
        self.lands("home.pests.bed_bugs_travel", [
            "We're staying in a hotel next week. How do I check the room for bed bugs?",
            "I'm scared I brought bed bugs home in my luggage after my trip."])
        self.lands("home.pests.clothes_moths", ["How do I get rid of clothes moths in my closet?"])
        self.lands("home.pests.pantry_moths", ["There are tiny bugs in my rice and cereal. What should I do?"])
        self.lands("home.pests.silverfish", ["I keep seeing silverfish in the bathroom at night."])
        self.lands("home.pests.damp_bugs", ["We keep finding earwigs and centipedes in the basement. How do we get rid of them?"])

    def test_stinging_and_outdoor_pests(self):
        self.lands("home.pests.wasps", ["Hornets are building a nest under the eaves of our house. What do we do?"])
        self.lands("home.pests.bees", ["A swarm of honey bees moved into the wall of our shed. Can I kill them?"])
        self.lands("home.pests.mosquitoes", ["How can I keep mosquitoes away from our patio in the evening?"])
        self.lands("home.pests.termites", ["I'm worried we have termites. What are the signs I should look for?"])
        self.lands("home.pests.spiders", ["How can I get rid of the spiders in my garage?"])
        self.lands("home.pests.exterminator", ["Is it worth hiring an exterminator, and how much do they cost?"])

    def test_near_misses_stay_off(self):
        self.avoids([
            "How do ants communicate with each other?",
            "How many legs does a spider have?",
            "How do spiders spin their webs?",
            "My wireless mouse keeps disconnecting from my laptop.",
            "What's the best gaming mouse for my computer?",
            "My spider plant has brown tips. What should I do?",
            "How do I keep score in cricket?",
            "How do flies walk on the ceiling?",
            "How do bees make honey?",
            "I got stung by a wasp. What should I do?",
            "How do termites digest wood?",
            "My mosquito bites itch so much. How can I stop the itching?",
            "How can I prevent my dog from getting fleas?",
            "What bugs are eating my tomato plants?",
            "I want to start keeping bees in my backyard.",
            "I'm thinking about getting a pet rat. Are they good pets?"])


if __name__ == "__main__":
    unittest.main()
