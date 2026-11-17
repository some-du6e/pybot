import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry each should reach: running,
# injuries, weight loss, muscle gain, recovery and team sports.
ROUTES = [
    ("What's the right form when I run?", "fitness.running.form"),
    ("My technique feels clumsy when I run. What should I change?", "fitness.running.form"),
    ("How should I be breathing when I run?", "fitness.running.breathing"),
    ("Every time I run I get a stitch in my side. Why?", "fitness.running.side_stitch"),
    ("How many days a week should a new runner run?", "fitness.running.how_often"),
    ("How far should I be running as a total beginner?", "fitness.running.how_far"),
    ("What pace should I run at as a beginner?", "fitness.running.pace"),
    ("Which shoes should I buy to run on roads?", "fitness.running.shoes"),
    ("Is it okay to go running on an empty stomach?", "fitness.running.eat_before"),
    ("What's a good snack after my morning run?", "fitness.running.eat_after"),
    ("What should I eat after I run on the weekend?", "fitness.running.eat_after"),
    ("How should I warm up before I run?", "fitness.running.warmup"),
    ("Do I stretch before or after running?", "fitness.running.stretch"),
    ("Any tips to run in the summer heat?", "fitness.running.heat"),
    ("What should I wear to run in the winter?", "fitness.running.cold_wear"),
    ("I stopped running two years ago. How do I start running again?", "fitness.running.comeback"),
    ("How do I find a running group to join?", "fitness.running.club"),
    ("Running uphill kills me. Any advice?", "fitness.running.hills"),
    ("I can only run for five minutes before I'm wiped out. How do I build stamina?", "fitness.running.stamina"),
    ("Is it better to run on the treadmill or outdoors?", "fitness.running.treadmill_or_outside"),
    ("My legs feel like lead when I run. What's wrong?", "fitness.running.heavy_legs"),
    ("How do I get rid of shin splints?", "fitness.injury.shin_splints"),
    # "jogging" names the sport, so the running row answers, with the same shin splints text.
    ("My shins ache after I go jogging. What can I do?", "running.skill"),
    ("I have knee pain whenever I run more than a few miles.", "fitness.injury.runners_knee"),
    ("My IT band is really tight. How do I fix it?", "fitness.injury.it_band"),
    ("How long does plantar fasciitis take to heal?", "fitness.injury.plantar_fasciitis"),
    ("I've got heel pain after running in the mornings.", "fitness.injury.heel_pain"),
    ("My Achilles tendon is sore after my runs.", "fitness.injury.achilles"),
    ("How can I stop getting blisters on my feet when I run?", "fitness.injury.blisters"),
    ("I've got bad knees. Is it a bad idea to run?", "fitness.injury.bad_knees"),
    ("How do I avoid getting hurt when I start running?", "fitness.injury.prevent_running"),
    ("How can I lift weights without hurting myself?", "fitness.injury.prevent_lifting"),
    ("How do I get back to the gym after an injury?", "fitness.injury.comeback"),
    ("I need to lose 15 pounds. Where do I begin?", "fitness.weight.goal"),
    ("How long does it take to lose weight?", "fitness.weight.how_long"),
    ("How do I get a flat stomach?", "fitness.weight.belly_fat"),
    ("What's the quickest way to lose belly fat?", "fitness.weight.belly_fat"),
    ("How can I lose arm fat?", "fitness.weight.spot_fat"),
    ("I'm dieting but the scale won't budge. What am I doing wrong?", "fitness.weight.plateau"),
    ("How many calories a day should I eat to lose weight?", "fitness.weight.calories"),
    ("Which exercises help you lose weight fastest?", "fitness.weight.best_exercise"),
    ("Is walking enough to lose weight?", "fitness.weight.walking"),
    ("Is it a good idea to run to lose weight?", "fitness.weight.running"),
    ("I'm on a diet and the cravings are killing me. Any advice?", "fitness.weight.hunger"),
    ("What foods should I eat if I want to lose weight?", "fitness.weight.diet"),
    ("Can I burn fat and build muscle at the same time?", "fitness.weight.recomp"),
    ("I want to lose weight quickly before my vacation. Any ideas?", "fitness.weight.fast"),
    ("Does intermittent fasting help with fat loss?", "fitness.weight.fasting"),
    ("How often should I exercise to lose weight?", "fitness.weight.cardio_amount"),
    ("I keep giving up on losing weight. How do I stick with it?", "fitness.weight.motivation"),
    ("How can I speed up my metabolism?", "fitness.weight.metabolism"),
    ("How many grams of protein do I need for building muscle?", "fitness.muscle.protein"),
    ("Is creatine worth taking for the gym?", "fitness.muscle.creatine"),
    ("When will I start to see results from lifting weights?", "fitness.muscle.results"),
    ("I'm really thin and can't gain weight. What should I do?", "fitness.muscle.gain_weight"),
    ("How often should I lift weights as a beginner?", "fitness.muscle.how_often"),
    ("Can you build muscle with just bodyweight exercises?", "fitness.muscle.no_gym"),
    ("Is it better to lift heavy weights or do high reps to build muscle?", "fitness.muscle.heavy_or_light"),
    ("What's a good meal after the gym?", "fitness.muscle.eat_after"),
    ("What should I eat before my morning workout?", "fitness.muscle.eat_before"),
    ("What's the best protein powder for a beginner?", "fitness.muscle.protein_powder"),
    ("Will lifting weights make me look bulky?", "fitness.muscle.bulky"),
    ("Do I really need rest days?", "fitness.recovery.rest_days"),
    ("What are the signs of overtraining?", "fitness.recovery.overtraining"),
    ("Can I go to the gym with a sore throat?", "fitness.recovery.when_sick"),
    ("What helps muscle recovery after a hard workout?", "fitness.recovery.faster"),
    ("How should I warm up before squats?", "fitness.recovery.warmup_lifting"),
    ("I'm too tired to exercise after a long day at work. Help?", "fitness.recovery.tired_after_work"),
    ("How much water should I drink during a workout?", "fitness.recovery.hydration"),
    ("Will exercising at night mess up my sleep?", "fitness.recovery.evening_sleep"),
    ("I've been going to the gym for two weeks. When will I notice a difference?", "fitness.muscle.results"),
    ("I need a weekly exercise plan to lose weight. What do you suggest?", "fitness.weight.routine"),
    ("Do I have to cut out bread to lose weight?", "fitness.weight.carbs"),
    ("Is counting calories the best way to lose weight?", "fitness.weight.count_calories"),
    ("I want to lose weight, but I really don't like running. What are my options?", "fitness.weight.no_running"),
    ("Will cardio kill my gains if I'm trying to build muscle?", "fitness.muscle.cardio"),
    ("I want to become a faster runner. What should I change?", "fitness.running.speed"),
    ("What clothes should I get to run in?", "fitness.running.clothes"),
    ("How can I avoid injuries during HIIT classes?", "fitness.injury.prevent_general"),
    ("Why am I so exhausted after the gym?", "fitness.recovery.tired_after_workout"),
    ("Which team sports are easiest for adults who've never played?", "fitness.teams.beginner_sports"),
    ("How soon can I exercise after giving birth?", "fitness.pregnancy.after_baby"),
    ("Is it safe to keep running while I'm pregnant?", "fitness.pregnancy.exercise"),
    ("How do I convince my partner to work out with me?", "fitness.motivation.partner"),
    ("Does exercise actually help with anxiety?", "fitness.cardio.stress"),
    ("Where can I get more protein in my diet?", "fitness.muscle.protein_sources"),
    ("Should I weigh myself every morning?", "fitness.weight.weigh_in"),
    ("Which app is best for counting calories to lose weight?", "fitness.weight.apps"),
    ("Do I need a gym membership to lose weight?", "fitness.weight.gym"),
    ("I sit at a desk all day. How can I stay active?", "fitness.home.work_from_home"),
    ("What's a good post-workout meal?", "fitness.muscle.eat_after"),
    ("What's the best way to track my progress at the gym?", "fitness.motivation.track_progress"),
    ("I'm 35 and want to join a rec league for volleyball. Where do I look?", "fitness.teams.join_adult"),
    ("I'm the new player on my basketball team. How do I fit in with my teammates?", "fitness.teams.teammate"),
]

# Messages that share a trigger word but are not about these topics: no fitness entry may answer.
NEAR_MISSES = [
    "I'm running a small bakery. How do I attract more customers?",
    "I keep running late in the mornings. Any tips?",
    "In the long run, is it smarter to lease or buy a car?",
    "My dog is overweight. How do I help him lose weight?",
    "How do I lose 5 pounds from my suitcase before the flight?",
    "How can I motivate my team at work?",
    "I'm a new manager. How do I become a better team player?",
    "I want to join a book club. Where can I find one?",
    "My stitches from surgery itch. Is that normal?",
    "I'm learning to sew. How do I make neat stitches?",
    "How do I get a grass stain out of my running shoes?",
    "Who was Achilles in Greek mythology?",
    "What is an Achilles heel?",
    "How heavy is a gallon of water?",
    "How much protein does my baby need?",
    "I'm running for student council. How do I win?",
    "My nose won't stop running. What should I do?",
    "I want to run my own business someday. Where do I start?",
    "How do I gain weight on my skinny puppy?",
    "My toddler is too thin. Should I be worried?",
    "I'm baking bread for the first time. How long should the dough rise?",
    "What's a good morning routine for being productive?",
    "I'm looking for gear for my first camping trip.",
    "My sister is a new mom. What gift should I get her?",
    "My wife is pregnant. What gift should I get her?",
    "I'm stressed at work. How do I cope?",
    "I work from home. How do I stay productive?",
    "How much does a bag of flour weigh?",
    "I don't want to bulk up my budget this month. How do I cut spending?",
]


class FitnessGoalsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=1).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                reply = self.ask(msg)
                self.assertFalse(reply.module == "knowledge" and (reply.note or "").startswith("fitness."), reply.note)

    def test_weight_goal_uses_the_users_number(self):
        self.assertIn("20 pounds takes about 10 to 20 weeks", self.ask("I want to lose 20 pounds. How long?").text)
        self.assertIn("5 kg takes about 5 to 10 weeks", self.ask("How quickly can I lose 5 kg?").text)
        self.assertIn("doctor", self.ask("I need to lose 80 pounds. How do I start?").text)

    def test_protein_uses_the_users_weight(self):
        self.assertIn("110 to 155 g", self.ask("I weigh 70 kg and lift weights. How much protein do I need?").text)
        self.assertIn("1.6 g of protein per kg", self.ask("How much protein should I eat to build muscle?").text)

    def test_warmup_before_lifting_opens_with_yes_only_for_yes_no(self):
        self.assertTrue(self.ask("Do I need to warm up before lifting?").text.startswith("Yes"))
        self.assertTrue(self.ask("How do I warm up before lifting?").text.startswith("Spend"))

    def test_race_distances_have_their_own_plans(self):
        self.assertEqual(self.ask("I'm training for a 5K next month. Any tips?").note, "5k.training")
        self.assertEqual(self.ask("How should I train for a 10K?").note, "10k.training")
        self.assertEqual(self.ask("How should I prepare for my first half marathon?").note, "half_marathon.training")
        self.assertEqual(self.ask("How long does it take to train for a marathon?").note, "marathon.training")
        self.assertIn("3.1 miles", self.ask("How many miles is a 5K?").text)

    def test_tracking_workouts_is_not_an_order(self):
        for msg in ["Is there an app that can track my runs?", "What's a good app to track my steps?",
                    "How do I track my workouts at home?"]:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).note, "shop.order")
        self.assertEqual(self.ask("Can you track my package for me?").note, "shop.order")
        self.assertEqual(self.ask("Where do I find the tracking number for my parcel?").note, "shop.order")

    def test_captain_gets_team_motivation(self):
        reply = self.ask("I'm captain of our hockey team. How can I motivate everyone?")
        self.assertEqual(reply.note, "generic.motivation_team")
        self.assertEqual(self.ask("I coach a soccer team. How do I help the kids bounce back after a loss?").note,
                         "generic.bounce_back_team")


if __name__ == "__main__":
    unittest.main()
