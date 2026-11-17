"""Ask-phrasing matrix (task #219). People word one ask many ways, so each module family is tested
on many phrasings of one ask for several subjects it knows: a cell passes when the phrasing reaches
the module the plain phrasing reaches for that subject. Every message is invented for the test.

A phrasing a family can not answer is listed in its EXCEPTIONS with the reason, so the next agent
sees what is still missing instead of a silent gap."""

import unittest

from pybot import Bot

# family: (plain phrasing, phrasings, subjects, exceptions {phrasing: reason})
# A subject is a string for {x}, or a dict of fields ({a} and {b}; {A} is {a} capitalized).
FAMILIES = {
    "examples": (
        "What are some popular {x}?",
        ["Any {x} you'd recommend?",
         "Any good {x} you would suggest?",
         "Got any {x} you'd recommend?",
         "Can you recommend some {x}?",
         "Can you suggest some {x}?",
         "Do you have any {x} recommendations?",
         "Know any good {x}?",
         "Do you know any good {x}?",
         "Are there any good {x}?",
         "Which {x} are worth trying?",
         "Any {x} worth trying?",
         "What are some must-try {x}?",
         "What {x} would you recommend?",
         "I'm looking for some {x}. Any suggestions?",
         "I'm looking for some new {x}. Got any recommendations?",
         "I'm looking for some new {x}. What are your recommendations?",
         "I'm looking for some new {x}. Suggestions?",
         "Could you name a few {x}?",
         "Recommend me some {x}."],
        ["houseplants", "fantasy books", "podcasts", "dog breeds", "documentaries", "mystery novels"],
        {}),
    "glossary": (
        "What is {x}?",
        ["What exactly is {x}?",
         "What's {x} all about?",
         "Explain {x} to me like I'm five.",
         "Explain {x} to me.",
         "What do people mean by {x}?",
         "What does {x} mean?",
         "What does the term {x} refer to?",
         "Could you define {x} for me?",
         "I keep hearing about {x}. What is it?",
         "Can you explain what {x} is?",
         "I was wondering what {x} is.",
         "I don't really understand what {x} is.",
         "Do you know what {x} is?",
         "I'm curious about {x}. What is it?",
         "I'm confused about {x}. Can you help me understand it?",
         "I came across {x} in a book. What is that?",
         "Someone mentioned {x} at work. Do you know what it is?",
         "My son asked me about {x} and I didn't know what to say. What is it?",
         "I've never really understood {x}. What is it?",
         "I'm writing a report on {x}. Can you give me a simple definition?",
         "I've heard of {x} but I'm not sure what it is.",
         "I read an article about {x}. I'd like to know what it is."],
        ["inflation", "a sonnet", "photosynthesis", "a black hole", "compound interest", "an ecosystem"],
        {}),
    "compare": (
        "What's the difference between {a} and {b}?",
        ["{A} vs {b}?",
         "How is {a} different from {b}?",
         "How do {a} and {b} differ?",
         "Is {a} better than {b}?",
         "Are {a} and {b} the same thing?",
         "I always mix up {a} and {b}.",
         "Which is better, {a} or {b}?",
         "What sets {a} apart from {b}?",
         "Can you compare {a} and {b}?",
         "How does {a} compare to {b}?",
         "What makes {a} different from {b}?",
         "Is there a difference between {a} and {b}?",
         "I can never tell {a} and {b} apart.",
         "{A} or {b}, what's the difference?"],
        [dict(a="a hotel", b="a hostel"), dict(a="weather", b="climate"), dict(a="a virus", b="bacteria"),
         dict(a="a crocodile", b="an alligator"), dict(a="a sedan", b="an SUV"), dict(a="a passport", b="a visa")],
        {}),
    "howto": (
        "How do I {x}?",
        ["What's the best way to {x}?",
         "How should I go about {g}?",
         "What's the trick to {g}?",
         "What's the secret to {g}?",
         "How can I {x}?",
         "Any tips on how to {x}?",
         "Any tips for {g}?",
         "Is there a way to {x}?",
         "I need to {x}. Where do I start?",
         "What's the easiest way to {x}?",
         "Can you tell me how to {x}?",
         "I'm not sure how to {x}.",
         "I don't know how to {x}.",
         "What can I do to {x}?",
         "Do you have any advice on how to {x}?"],
        [dict(x="unclog a drain", g="unclogging a drain"),
         dict(x="stop my cat scratching the sofa", g="stopping my cat scratching the sofa"),
         dict(x="make my bread rise better", g="making my bread rise better"),
         dict(x="clean my oven", g="cleaning my oven"),
         dict(x="train my dog to sit", g="training my dog to sit"),
         dict(x="clean a cast iron pan", g="cleaning a cast iron pan")],
        {}),
    "verdicts": (
        "Is it a good idea to {x}?",
        ["Would it be a good idea to {x}?",
         "Does it make sense to {x}?",
         "Is it smart to {x}?",
         "Is it wise to {x}?",
         "Is it worth it to {x}?",
         "Should I {x}?",
         "Do you think I should {x}?",
         "Do you think it's a good idea to {x}?",
         "Is it a bad idea to {x}?",
         "Would you recommend that I {x}?"],
        ["buy a used car", "get a cat", "buy an electric car", "nap in the afternoon", "get a rabbit",
         "buy a hybrid car"],
        {}),
    "travel": (
        "What should I see in {x}?",
        ["What are the must-see sights in {x}?",
         "What are some must-see places in {x}?",
         "I'm going to {x}. Any tips?",
         "I'm visiting {x} next month. What should I do there?",
         "Things to do in {x}?",
         "What's worth seeing in {x}?",
         "Any recommendations for {x}?",
         "Can you recommend things to do in {x}?",
         "What are the top attractions in {x}?",
         "What are the best places to visit in {x}?",
         "I'm planning a trip to {x}. What do you suggest?",
         "What would you recommend doing in {x}?",
         "Where should I go in {x}?",
         "What can I do in {x}?",
         "When is the best time to visit {x}?",
         "What is {x} known for?"],
        ["Japan", "Rome", "Peru", "Iceland", "Thailand", "Australia"],
        {"What is {x} known for?": "no 'known for' cell: the overview cells are trip-planning tips, and the "
                                   "attractions cells list sights, not what the place is famous for"}),
    "sports": (
        "How does scoring work in {x}?",
        ["How do you score in {x}?",
         "Can you explain the scoring in {x}?",
         "I'm new to {x}. How does scoring work?",
         "What are the basic rules of {x}?",
         "How do you play {x}?",
         "Explain the rules of {x} to me.",
         "What equipment do I need for {x}?",
         "Is {x} hard to learn?",
         "Is {x} a good sport for beginners?",
         "Who are the greatest {x} players of all time?",
         "What's the trick to getting better at {x}?"],
        ["tennis", "cricket", "basketball", "golf", "volleyball", "baseball"],
        {}),
}


def _fill(template, subject):
    if isinstance(subject, dict):
        fields = dict(subject)
        fields.update((k.upper(), v[0].upper() + v[1:]) for k, v in subject.items())
        return template.format(**fields)
    return template.format(x=subject)


def _module(message):
    return Bot().respond(message).module


class PhrasingMatrix(unittest.TestCase):
    def check(self, family):
        plain, phrasings, subjects, exceptions = FAMILIES[family]
        self.assertGreaterEqual(len(phrasings), 10)
        self.assertGreaterEqual(len(subjects), 6)
        misses = []
        for subject in subjects:
            want = _module(_fill(plain, subject))
            self.assertNotEqual(want, "fallback", "%s: the plain ask for %r is not answered" % (family, subject))
            for p in phrasings:
                if p in exceptions:
                    continue
                msg = _fill(p, subject)
                got = _module(msg)
                if got != want:
                    misses.append("%s -> %s (plain: %s)" % (msg, got, want))
        self.assertEqual(misses, [], "\n".join(misses))

    def test_examples(self):
        self.check("examples")

    def test_glossary(self):
        self.check("glossary")

    def test_compare(self):
        self.check("compare")

    def test_howto(self):
        self.check("howto")

    def test_verdicts(self):
        self.check("verdicts")

    def test_travel(self):
        self.check("travel")

    def test_sports(self):
        self.check("sports")

    def test_exceptions_still_miss(self):
        """A documented exception that starts passing should leave the list."""
        for family, (plain, _, subjects, exceptions) in FAMILIES.items():
            for p in exceptions:
                hits = [s for s in subjects if _module(_fill(p, s)) == _module(_fill(plain, s))]
                self.assertEqual(hits, [], "%s: %r now passes for %s; drop it from EXCEPTIONS" % (family, p, hits))


class NearMisses(unittest.TestCase):
    """Shapes the new phrasings must not swallow."""

    def test_not_definitions(self):
        for msg in ["Explain how to make a budget.", "Describe your perfect weekend.",
                    "I'm not sure what size bike I need.", "What do you mean by that?",
                    "I heard about the stock market on the radio. What is it?"]:
            self.assertNotEqual(Bot().respond(msg).module, "glossary", msg)

    def test_any_asks_that_are_not_requests(self):
        from pybot.understanding.normalize import make_turn
        for msg in ["Any reason you would recommend that?", "Any news?", "Any chance you could help?"]:
            self.assertNotEqual(make_turn(msg).qtype, "advice", msg)

    def test_ambiguous_places_still_need_a_trip(self):
        for msg in ["Any advice for Jordan?", "Sydney is my best friend. Any tips for her birthday?"]:
            self.assertNotEqual(Bot().respond(msg).module, "travel_destinations", msg)

    def test_capital_phrasings(self):
        for msg in ["What exactly is the capital of France?", "I'm not sure what the capital of Australia is.",
                    "I have no idea what the capital of Canada is."]:
            self.assertEqual(Bot().respond(msg).module, "capitals", msg)
        self.assertNotEqual(Bot().respond("What is the capital of France known for?").module, "capitals")


if __name__ == "__main__":
    unittest.main()
