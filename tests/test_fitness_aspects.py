import unittest

from pybot import Bot

# Invented messages (none taken from eval data) asking one narrow aspect of a fitness topic:
# machine setup, spotting, sets and reps, rest between sessions, soreness, progress off the scale,
# home gear (kettlebell, bands, ball, foam roller, adjustable dumbbells, yoga props) and calm-down
# techniques (bedtime poses, breathing before an event, visualization).
ROUTES = [
    ("How high should the seat be on the leg press machine?", "fitness.lift.machine_setup"),
    ("What's the right seat height for the shoulder press machine?", "fitness.lift.machine_setup"),
    ("My wife is going to spot me on squats. What should she do?", "fitness.lift.spotting"),
    ("How do I spot someone on the bench press without getting in the way?", "fitness.lift.spotting"),
    ("How many sets and reps should I do to build bigger legs?", "fitness.muscle.sets_reps_growth"),
    ("How often should I do a full body workout as a beginner?", "fitness.lift.full_body_often"),
    ("How many rest days do I need between leg workouts?", "fitness.recovery.same_muscle"),
    ("My arms are sore from yesterday. Should I still work out today?", "fitness.recovery.sore_train_or_rest"),
    ("I started lifting six weeks ago and the scale is stuck. How else can I track progress?",
     "fitness.progress.beyond_scale"),
    ("What weight kettlebell should a beginner man buy?", "fitness.gear.kettlebell_weight"),
    ("Which resistance band color should I start with for glute bridges?", "fitness.gear.band_level"),
    ("How much air should I put in my stability ball?", "fitness.gear.ball_inflation"),
    ("How long should I foam roll my calves after a run?", "fitness.gear.foam_roller"),
    ("Are adjustable dumbbells worth the money or should I buy fixed ones?", "fitness.gear.adjustable_dumbbells"),
    ("Do I really need a yoga strap and blocks as a beginner?", "fitness.yoga.props"),
    ("What yoga poses can I do in bed to wind down at night?", "fitness.yoga.bedtime_poses"),
    ("Is there a breathing trick to calm my nerves before a job interview?", "fitness.calm.breathing_before_event"),
    ("How should I visualize my race the night before?", "fitness.mind.visualize_how"),
    ("Which cardio moves are quiet enough for a second floor apartment?", "fitness.cardio.quiet_no_jump"),
    ("Can you recommend a workout video with no jumping? My baby naps in the next room.",
     "fitness.cardio.quiet_no_jump"),
    ("Is there an app that makes walking feel like a game?", "fitness.apps.game_like"),
    ("Is HIIT or steady jogging better for losing belly fat?", "fitness.cardio.hiit_vs_steady"),
    ("How much can I safely increase my weekly mileage before a marathon?", "fitness.running.mileage_increase"),
    ("Should I stop heel striking when I jog?", "fitness.running.foot_strike"),
    ("My vertical jump is weak. What exercises help you jump higher?", "fitness.jump.vertical"),
    ("My sister is way fitter than me but wants to work out together. How do we make it fair?",
     "fitness.together.different_levels"),
    ("How do I get my teenage son to exercise with the family?", "fitness.together.teen"),
    ("My under-10 soccer kids never talk to each other. Any quick games to help them bond at practice?",
     "fitness.together.team_bonding"),
    ("I joined a softball league where I don't know anyone. How do I make friends with the team?",
     "fitness.together.new_teammates"),
    ("I always lose my temper at the umpire during softball games. How do I stay calm?",
     "fitness.together.losing_temper"),
    ("Is it okay to sit on a stability ball at my desk all day?", "fitness.gear.ball_as_chair"),
    ("What's the best way to clean a sweaty yoga mat?", "fitness.yoga.mat_care"),
    ("My new yoga mat is so slippery. How do I fix it?", "fitness.yoga.mat_care"),
    ("Can resistance bands replace free weights for building muscle?", "fitness.gear.bands_vs_weights"),
    ("How do I attach my resistance band to a door?", "fitness.gear.band_door_anchor"),
    ("What weight dumbbells should a beginner woman buy?", "fitness.gear.dumbbell_weight"),
    ("Are massage guns worth it for runners?", "fitness.gear.massage_gun"),
    ("Do I need a spotter for dumbbell presses?", "fitness.lift.need_spotter"),
    ("Is it safe to bench press alone at home?", "fitness.lift.need_spotter"),
    ("How much cardio should I do each week to stay healthy?", "fitness.dose.weekly_minutes"),
    ("Should I stretch before or after lifting weights?", "fitness.stretch.before_after"),
    ("Are paid workout apps worth it or are the free ones enough?", "fitness.apps.paid_worth"),
    ("Which app should I use to log my lifts at the gym?", "fitness.apps.lifting_log"),
    ("Which muscles do burpees work?", "fitness.moves.muscles_worked"),
    ("What muscles do push-ups target?", "fitness.moves.muscles_worked"),
    ("How am I supposed to breathe during squats?", "fitness.lift.breathing"),
    ("How can I tell if my dumbbells are too heavy?", "fitness.lift.too_heavy"),
    ("I keep comparing myself to the strong guys at my gym. How do I stop?", "fitness.gym.comparing"),
    ("Is a heating pad or an ice pack better for sore legs after leg day?", "fitness.recovery.heat_or_ice"),
    ("Do I need lifting shoes for squats?", "fitness.gear.lifting_shoes"),
    ("Is it bad to work out every day?", "fitness.gym.every_day"),
    ("How soon can I work out after the flu?", "fitness.return.after_illness"),
    ("How do I ease back into the gym after being sick for two weeks?", "fitness.return.after_illness"),
    ("What's a good stretch for tight hips?", "fitness.stretch.body_part"),
    ("My hamstrings are super tight. How can I loosen them up?", "fitness.stretch.body_part"),
    ("Any good stretches for a stiff neck?", "fitness.stretch.body_part"),
]

# Same words, other topics: none of these may reach the entries above.
NEAR_MISSES = [
    "How do I adjust the seat height on my office chair?",
    "My rubber bands keep snapping. Which color is the strongest?",
    "I noticed some spotting between periods. Is that normal?",
    "What's the best way to visualize sales data in Excel?",
    "My dog is sore after a long hike. Should he still go for walks?",
    "Which marching band should my son join at school?",
    "My upstairs neighbors are so noisy at night. How do I ask them to be quiet?",
    "What's the best board game for a family game night?",
    "How many miles a week should I drive to keep my car battery healthy?",
    "How do I fit in a workout when my soccer practice runs late?",
    "My teen wants a part-time job. How do we help her find one?",
    "How do I lose weight after losing my job?",
    "Is James Bond a good team player in the films?",
    "How do I clean my bath mat?",
    "How do I cancel my fitness app subscription?",
    "How many hours a week should I work at my job?",
    "Should I stretch before bed?",
    "Are personal trainers at the gym worth the money?",
    "I keep comparing myself to my classmates at school.",
    "What's a good daily workout routine?",
    "How do I breathe better when I run?",
    "Should I put ice on my sprained ankle?",
    "How do I loosen a tight screw on my chest of drawers?",
    "My jeans feel tight around the hips. Should I size up?",
    "My chest feels tight when I breathe. What should I do?",
]

ENTRIES = {entry for _, entry in ROUTES}


class FitnessAspectsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(self.ask(msg).note, ENTRIES)

    def test_machine_setup_names_the_machine(self):
        self.assertIn("knees", self.ask("Where should the seat be on the leg press machine?").text)

    def test_stuck_scale_reassures_and_checks_food(self):
        reply = self.ask("I've been dieting and working out for six weeks and the scale won't budge. "
                         "Am I doing something wrong?")
        self.assertEqual(reply.note, "fitness.progress.beyond_scale")
        self.assertTrue(reply.text.startswith("Probably not."))
        self.assertIn("log your food", reply.text)

    def test_massage_gun_how_long_gets_minutes(self):
        self.assertIn("30 seconds", self.ask("How long should I use a massage gun on my calves?").text)

    def test_muscles_worked_names_the_move(self):
        self.assertIn("lats", self.ask("What muscles do pull-ups work?").text)
        self.assertIn("quads", self.ask("Which muscles do squats work?").text)

    def test_while_sick_keeps_the_neck_check(self):
        self.assertEqual(self.ask("Can I go to the gym with a cold?").note, "fitness.recovery.when_sick")

    def test_stretch_names_the_part(self):
        self.assertIn("kneeling lunge", self.ask("What stretches help tight hip flexors?").text)
        self.assertIn("wall", self.ask("What's a good stretch for tight calves?").text)

    def test_kettlebell_weight_follows_who_asks(self):
        self.assertIn("16 kg", self.ask("What kettlebell weight should my husband start with?").text)
        self.assertIn("8 kg", self.ask("What kettlebell weight should a woman start with?").text)


if __name__ == "__main__":
    unittest.main()
