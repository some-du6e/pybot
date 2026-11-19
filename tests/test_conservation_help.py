"""Helping wildlife and what is being done to protect it (task #906): "What can I do to help?"
after an environment problem, and "What is being done to protect them?" after an endangered
species. Messages are written fresh, not taken from the eval sets."""

import unittest

from pybot import Bot


def chat(*msgs):
    bot = Bot(seed=5)
    out = None
    for m in msgs:
        out = bot.respond(m)
    return out


class ConservationHelpTest(unittest.TestCase):
    def check(self, cases):
        for msgs, note, want in cases:
            with self.subTest(msg=msgs):
                r = chat(*msgs)
                self.assertEqual(r.note, note)
                self.assertIn(want, r.text)

    def test_help_follow_ups(self):
        self.check([
            (("Is the Great Barrier Reef really dying?", "Is there anything I can do?"),
             "school.help.coral_reefs", "reef-safe sunscreen"),
            (("Honeybee colonies keep collapsing, why?", "How can my family help them?"),
             "school.help.bees", "nest in the ground"),
            (("Where have all the monarch butterflies gone?", "What could we do to help?"),
             "school.help.monarchs", "milkweed"),
            (("Why are there fewer songbirds every year?", "Is there a way to help them?"),
             "school.help.birds", "cat indoors"),
            (("Do sea turtles still lay eggs on Florida beaches?", "How can kids help them?"),
             "school.help.sea_turtles", "hatchlings"),
            (("What is water pollution exactly?", "How can students help?"),
             "school.pollution.water_prevent", "storm drains"),
            (("What exactly is an ecosystem?", "How do we protect them?"),
             "school.eco.protect", "native"),
        ])

    def test_efforts_follow_ups(self):
        self.check([
            (("How many giant pandas live in the wild?", "Is anything being done to protect them?"),
             "school.conservation.pandas", "Giant Panda National Park"),
            (("Are Bengal tigers in danger?", "What are conservationists doing for them?"),
             "school.conservation.tigers", "Project Tiger"),
            (("Is the ivory trade still a problem?", "How are elephants being protected?"),
             "school.conservation.elephants", "1989"),
            (("Why do people hunt rhinos?", "What is being done to stop poaching?"),
             "school.conservation.rhinos", "horn"),
            (("Do people still hunt whales?", "What has been done to protect them?"),
             "school.conservation.whales", "1986"),
            (("Is the polar bear population shrinking?", "What are countries doing to protect them?"),
             "school.conservation.polar_bears", "1973"),
            (("Were bald eagles ever endangered?", "How did they come back?"),
             "school.conservation.bald_eagles", "DDT"),
            (("Where do mountain gorillas live?", "Are they still endangered?"),
             "school.conservation.gorillas", "1,000"),
            (("Are koalas losing their homes?", "What is the government doing to help them?"),
             "school.conservation.koalas", "endangered"),
            (("What are conservation programs doing for endangered animals?",),
             "school.conservation.endangered_efforts", "California condor"),
        ])

    def test_more_species_and_habitats(self):
        self.check([
            (("Is shark fin soup the reason sharks are in trouble?", "What's being done about it?"),
             "school.conservation.sharks", "fins"),
            (("Did wolves almost disappear from America?", "How did they come back?"),
             "school.conservation.wolves", "Yellowstone"),
            (("How many wild lions are left?", "How can we help them?"),
             "school.conservation.lions", "Lion Guardians"),
            (("Cheetahs look so rare now.", "Is anyone trying to save them?"),
             "school.conservation.cheetahs", "guard dogs"),
            (("Are snow leopards still in danger?", "What is being done to protect them?"),
             "school.conservation.snow_leopards", "vulnerable"),
            (("Are chimps endangered?", "What are people doing to protect them?"),
             "school.conservation.chimpanzees", "Gombe"),
            (("Why are manatees struggling in Florida?", "How can I help them?"),
             "school.conservation.manatees", "slow-speed"),
            (("Why are so many frogs vanishing?", "What can we do to help them?"),
             "school.conservation.frogs", "pond"),
            (("What is killing all the bats?", "How can I help?"),
             "school.conservation.bats", "bat house"),
            (("Why is the Amazon being cleared?", "What can we do to stop it?"),
             "school.help.rainforests", "beef"),
            (("Is it true the glaciers are shrinking?", "What can we do about it?"),
             "school.help.glaciers", "carbon"),
            (("What good are marshes anyway?", "How can we protect them?"),
             "school.help.wetlands", "fertilizer"),
        ])

    def test_context_only_mentions_stay_out(self):
        # The animal was named in an earlier turn, but the new ask is about something else.
        for msgs in [("We're doing a safari in Tanzania. Will we see elephants?",
                      "Are there laws about flying a drone in the parks?"),
                     ("I'm drawing shapes with Python's turtle module.", "How do I save my program?"),
                     ("Where's the best whale watching near Boston?", "When do the whales come back each year?"),
                     ("When do humpback whales come back to Maui?",),
                     ("Pigeons keep landing on my balcony. What can I do to keep the birds away?",),
                     ("I hung a new feeder. What can I do to attract more birds?",),
                     ("Are aluminum bats banned in high school baseball?",),
                     ("Our beagle chases the birds in the yard.", "What can I do to stop it?"),
                     ("My cat keeps catching frogs by the creek.", "What can I do?"),
                     ("I found a turtle crossing the road near my house.", "How can I help it?")]:
            with self.subTest(msg=msgs):
                note = chat(*msgs).note or ""
                self.assertFalse(note.startswith(("school.help.", "school.conservation.")), note)

    def test_lead_follows_the_ask(self):
        self.assertTrue(chat("We saw pandas at the zoo!", "How could I help them?").text.startswith("From home"))
        self.assertTrue(chat("Pandas are so cute.", "What has been done to save them?").text.startswith("Pandas are recovering"))

    def test_near_misses(self):
        for msgs in [("How do honeybees help apple trees grow?",),
                     ("How do mother elephants protect their babies?",),
                     ("What adaptations help whales hold their breath?",),
                     ("Why should we care about saving the bees?",),
                     ("How can I help my python script read pandas dataframes faster?",),
                     ("My budgie won't eat. How can I help her?",),
                     ("How do I set up a reef tank for clownfish?",),
                     ("Can you help me pick a tiger costume for Halloween?",)]:
            with self.subTest(msg=msgs):
                note = chat(*msgs).note or ""
                self.assertFalse(note.startswith(("school.help.", "school.conservation.")), note)


if __name__ == "__main__":
    unittest.main()
