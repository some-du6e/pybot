"""Task #145 sweep: invented sports asks (see tests/probes_sports.py) must reach the right sport and
aspect, and near misses must stay away from the new rows."""

import unittest

from pybot import Bot

# (message, note the sports module must give): "<sport>.<aspect>" or "generic.<aspect>".
CASES = [
    # less covered sports
    ("How does fencing work?", "fencing.overview"),
    ("What equipment do I need for fencing?", "fencing.equipment"),
    ("What are the different weapons in fencing?", "fencing.skill"),
    ("Is fencing a safe sport for a 10 year old?", "fencing.safety"),
    ("How do you score in archery?", "archery.scoring"),
    ("Is archery an Olympic sport?", "archery.olympic"),
    ("I want to try archery. What kind of bow should a beginner get?", "archery.equipment"),
    ("How do you play darts?", "darts.rules"),
    ("How long is a darts match?", "darts.format"),
    ("How high should a dartboard be hung?", "darts.dimensions"),
    ("Is rowing a good workout?", "rowing.benefits"),
    ("How do I get started in rowing?", "rowing.beginner"),
    ("How long is an Olympic rowing race?", "rowing.dimensions"),
    ("How do I get into go kart racing?", "karting.beginner"),
    ("How fast do go karts go?", "karting.speed"),
    ("How long is an Ironman triathlon?", "triathlon.dimensions"),
    ("I'm training for my first sprint triathlon. What gear do I need?", "triathlon.equipment"),
    ("What are the rules of wrestling?", "wrestling.rules"),
    ("How long is a high school wrestling match?", "wrestling.format"),
    ("What are the rules of lacrosse?", "lacrosse.rules"),
    ("How do you score in lacrosse?", "lacrosse.scoring"),
    # sizes and gear
    ("How heavy should a bowling ball be?", "bowling.size"),
    ("What size basketball should my son use?", "basketball.size"),
    ("What size bike frame do I need?", "cycling.size"),
    ("How big should my first surfboard be?", "surfing.size"),
    ("What size football does a 10 year old need?", "american_football.size"),
    ("What should I look for in a baseball glove?", "baseball.equipment"),
    # late starters
    ("Is 30 too old to start playing soccer?", "soccer.late_start"),
    ("Is it too late to start golf at 50?", "golf.late_start"),
    ("Can adults learn to ice skate?", "figure_skating.late_start"),
    ("Am I too old to learn to snowboard at 45?", "snowboarding.late_start"),
    ("Can I still learn to swim as an adult?", "swimming.late_start"),
    # watching in person
    ("I'm going to my first baseball game next week. What should I know?", "baseball.spectator"),
    ("I'm going to watch a cricket match for the first time. Any tips?", "cricket.spectator"),
    ("I'm going to Wimbledon this summer. Is there any etiquette I should know?", "tennis.spectator"),
    ("What's the etiquette on a golf course?", "golf.skill"),
    ("Is there any surfing etiquette I should know before paddling out?", "surfing.etiquette"),
    ("I've never watched Formula 1. How does a race weekend work?", "formula1.format"),
    # speed
    ("How fast do Formula 1 cars go?", "formula1.speed"),
    ("How fast can a racehorse run?", "horse_racing.speed"),
    ("How fast do pro tennis players serve?", "tennis.speed"),
    # technique
    ("What are some basic skateboard tricks?", "skateboarding.skill"),
    ("What do the grades mean in rock climbing?", "climbing.skill"),
    ("How can I improve my free throw shooting?", "basketball.skill"),
    ("How do I hit a golf ball farther?", "golf.skill"),
    ("How do I improve my backhand in table tennis?", "table_tennis.skill"),
    ("How does a bowling handicap work?", "bowling.skill"),
    # records and the greats
    ("Who has won the most Tour de France titles?", "cycling.records"),
    ("Who has hit the most home runs ever?", "baseball.records"),
    ("Who is the greatest boxer of all time?", "boxing.goat"),
    ("How long is the Tour de France?", "cycling.dimensions"),
    # kinds, positions, history, training, gear (the sets' own shape)
    ("I'm thinking about wrestling. What are the different styles?", "wrestling.types"),
    ("I'm new to skiing. What kinds of skiing are there?", "skiing.types"),
    ("I'm interested in running races. What are some popular types?", "marathon.types"),
    ("What types of rock climbing are there?", "climbing.types"),
    ("I'm getting into rugby. What do the different positions do?", "rugby.positions"),
    ("I'm learning cricket. What are the fielding positions?", "cricket.positions"),
    ("I'm interested in lacrosse. How long has it been played?", "lacrosse.origin"),
    ("How many weeks should I train for a marathon?", "marathon.training"),
    ("I'm interested in the Olympics. Who is the most decorated Olympian?", "olympics.records"),
    ("I'm thinking about taking up golf. What clubs should a beginner buy?", "golf.equipment"),
    ("I coach a youth soccer team. Any tips for running a good practice?", "soccer.coaching"),
    # "I want to start X, but <worry>": the worry is the ask
    ("I want to learn to swim, but I'm scared of deep water. How do I get over it?", "swimming.fear"),
    ("I'd like to try skateboarding but I'm afraid of falling. Any advice?", "skateboarding.fear"),
    ("I want to start surfing, but I'm not a strong swimmer. Is that okay?", "surfing.swim_skill"),
    ("I want to join a basketball team, but I'm really short. Can I still be good?", "basketball.height"),
    ("My daughter wants to play volleyball but she's small. Is that a problem?", "volleyball.height"),
    ("I'm out of shape but I want to join a basketball league. Can I still do it?", "generic.fitness_level"),
    ("I want to start rock climbing. Is it expensive?", "climbing.cost"),
    ("I want to start boxing for fitness. Do I need to spar?", "boxing.skill"),
    ("I want to start playing volleyball. What are the basic skills I should learn first?", "volleyball.beginner"),
    ("I'm going ice skating for the first time. What should I wear?", "figure_skating.wear"),
    ("Which position should my son play in soccer?", "soccer.position_choice"),
    ("I want to start playing baseball. What position should I try?", "baseball.position_choice"),
    # statements: "I'm looking for information about X.", "I'm a big fan of X."
    ("I'm looking for information about soccer cleats.", "soccer.equipment"),
    ("I'm looking for some info on tennis rackets for kids.", "tennis.equipment"),
    # "I'm interested in learning more about sumo wrestling." is the glossary's "about" ask now.
    ("How do you win a sumo match?", "sumo.scoring"),
    ("I'm looking for information about the Winter Olympics.", "winter_olympics.overview"),
    ("I'm a big fan of Formula 1 racing.", "formula1.fan"),
    ("I'm looking for information about youth soccer leagues.", "soccer.join_league"),
    ("I'm thinking about joining a bowling league.", "bowling.join_league"),
    ("How do I find an adult volleyball league?", "generic.join_league"),
    ("I'm a big fan of rugby.", "rugby.fan"),
    ("I love watching golf on TV.", "golf.fan"),
    ("I'm really into hockey.", "hockey.fan"),
    ("I'm interested in women's soccer.", "soccer.overview"),
    # tryouts, injuries
    ("My daughter has volleyball tryouts next week. How can she prepare?", "generic.tryouts"),
    ("I hurt my knee playing basketball. How long until I can play again?", "generic.injury_time"),
]

# Near misses: never these notes (or never the sports module at all, when the note is None).
NEAR_MISSES = [
    ("What type of fencing is best for a backyard with dogs?", None),
    ("How much does vinyl fencing cost per foot?", None),
    ("Is aluminum foil safe to use in the oven?", None),
    ("Should I wear boxers or briefs under my suit?", None),
    ("Is Iron Man a good movie for kids?", None),
    ("How fast can I learn to play the guitar?", None),
    ("We have won five games in a row this season!", "rowing."),
    ("My son is in 4th grade. What climbing gear does he need?", "climbing.skill"),
    ("What's a good tennis racket for an adult beginner?", "tennis.late_start"),
    ("How does the Champions League work?", "soccer.format"),
    ("I'm playing in a soccer tournament this weekend with my team. What should I bring?", "soccer.spectator"),
    ("I'm writing a short story about a tennis player. Any tips?", "tennis.height"),
    ("What are the main strokes in swimming?", "swimming.beginner"),
    ("I'm nervous about my first swim meet. Any advice?", "swimming.fear"),
]


class SportsSweepTest(unittest.TestCase):
    def test_cases(self):
        for msg, note in CASES:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual((c.module, c.note), ("sports", note), c.text[:80])

    def test_near_misses(self):
        for msg, note in NEAR_MISSES:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                if note is None:
                    self.assertNotEqual(c.module, "sports", "%s %s" % (c.note, c.text[:60]))
                else:
                    self.assertFalse(c.module == "sports" and c.note.startswith(note), c.note)

    def test_late_start_verdict(self):
        self.assertTrue(Bot().reply("Is 40 too old to start tennis?").startswith("No, "))
        self.assertTrue(Bot().reply("Can adults learn to ski?").startswith("Yes, "))
        self.assertTrue(Bot().reply("Is it ever too late to learn to box?").startswith("No, "))
        reply = Bot().reply("I'm 52 and want to take up pickleball. Any tips for starting at my age?")
        self.assertTrue(reply[:1].isupper(), reply)

    def test_extensions_fill_gaps_only(self):
        from pybot.modules import sports
        sports._load()
        # an extension adds cells without replacing the sport's own
        self.assertIn("late_start", sports._BY_ID["soccer"])
        self.assertIn("players", sports._BY_ID["soccer"])
        self.assertTrue(sports._BY_ID["soccer"]["size"].startswith("Soccer balls"))
        self.assertIn("bike frame", sports._BY_ID["cycling"]["names"])


if __name__ == "__main__":
    unittest.main()
