import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the fitness entry each should reach.
ROUTES = [
    ("Can you give me a full body routine I can do in my living room?", "fitness.home.full_body"),
    ("Can you give me a workout I can do without any equipment?", "fitness.home.full_body"),
    ("I can't afford a gym. How do I work out at home?", "fitness.home.full_body"),
    ("What cardio can I do indoors when it's raining?", "fitness.home.cardio"),
    ("How do I get my cardio in at home when it's raining?", "fitness.home.cardio"),
    ("How can I get my children to exercise more? They're 7 and 9.", "fitness.home.family"),
    ("Any fun ways to work out together as a family?", "fitness.home.family"),
    ("How much exercise does my 10 year old need each day?", "fitness.home.kids_how_much"),
    ("I want to follow along with workout videos at home. Where should I look?", "fitness.home.videos"),
    ("I only have 15 minutes a day. What's a good quick workout?", "fitness.home.quick"),
    ("I'm a busy mom with no time for the gym. How can I stay fit?", "fitness.home.quick"),
    ("How do I keep up my workouts while traveling for work?", "fitness.home.travel"),
    ("I just joined a gym. What routine should a beginner follow?", "fitness.gym.beginner"),
    ("I've never lifted weights before. Where do I start?", "fitness.gym.beginner"),
    ("How can I make my legs stronger?", "fitness.gym.legs"),
    ("I don't know how to train my legs on the machines at my gym.", "fitness.gym.legs"),
    ("How can I tone my arms without going to the gym?", "fitness.gym.upper_body"),
    ("What machines should I use for my upper body at the gym?", "fitness.gym.upper_body"),
    ("I don't know how to use the machines at my gym. Which ones should I try first?", "fitness.gym.machines"),
    ("How many sets and reps should I do to build strength?", "fitness.gym.sets_reps"),
    ("How long should I rest between sets?", "fitness.gym.sets_reps"),
    ("How many days a week should I work out?", "fitness.gym.how_often"),
    ("Is it bad to work out every day?", "fitness.gym.how_often"),
    ("What should I bring to the gym on my first day?", "fitness.gym.first_visit"),
    ("Is there any gym etiquette I should know about?", "fitness.gym.first_visit"),
    ("The gym intimidates me. How do I get over feeling self-conscious?", "fitness.gym.nervous"),
    ("What should I look for when choosing a gym?", "fitness.gym.choose"),
    ("Is hiring a personal trainer worth the money?", "fitness.gym.personal_trainer"),
    ("Should I do cardio before or after lifting weights?", "fitness.gym.cardio_weights_order"),
    ("How do I figure out how heavy I should lift on squats?", "fitness.gym.how_much_weight"),
    ("Where can I find a gym buddy to keep me accountable?", "fitness.gym.workout_partner"),
    ("I've hit a plateau at the gym. How do I keep progressing?", "fitness.gym.effective"),
    ("Is CrossFit safe for someone who is out of shape?", "fitness.gym.crossfit"),
    ("Is it better to exercise in the morning or evening?", "fitness.gym.best_time"),
    ("How do I get into the habit of morning workouts?", "fitness.gym.morning"),
    ("Is it better to lift first or do cardio first?", "fitness.gym.cardio_weights_order"),
    ("How do I squat properly without hurting my knees?", "fitness.moves.squat"),
    ("I can't even do one pushup. How do I build up to them?", "fitness.moves.push_up"),
    ("How long should I be able to hold a plank?", "fitness.moves.plank"),
    ("What's the right way to do lunges?", "fitness.moves.lunge"),
    ("How do I strengthen my core?", "fitness.moves.core"),
    ("How do I build my glutes?", "fitness.moves.glutes"),
    ("What exercises can help improve my posture?", "fitness.moves.posture"),
    ("I slouch at my computer all the time. How do I fix it?", "fitness.moves.posture"),
    ("How do I get stronger back muscles?", "fitness.moves.back"),
    ("I'm wobbly on one leg. How can I work on my balance?", "fitness.moves.balance"),
    ("Can you walk me through deadlift form?", "fitness.moves.deadlift"),
    ("What stretches help with lower back pain?", "fitness.moves.back_pain"),
    ("How do I do a yoga pose properly as a beginner?", "fitness.yoga.poses"),
    ("Can yoga help with anxiety?", "fitness.yoga.stress"),
    ("I want to get into yoga but have never done it. Any advice?", "fitness.yoga.beginner"),
    ("Any good apps or videos for doing yoga at home?", "fitness.yoga.at_home"),
    ("Is doing yoga every day good for you?", "fitness.yoga.benefits"),
    ("Is there a yoga routine that helps you sleep?", "fitness.yoga.sleep"),
    ("What thickness of yoga mat should I buy?", "fitness.yoga.mat"),
    ("What do people usually wear to a yoga class?", "fitness.yoga.wear"),
    ("Is Pilates good for beginners with a weak core?", "fitness.yoga.pilates"),
    ("I can't touch my toes. How do I get more flexible?", "fitness.stretch.flexibility"),
    ("What stretches should I do after a workout?", "fitness.stretch.routine"),
    ("Should I stretch before exercising?", "fitness.stretch.routine"),
    ("How should I cool down after a hard run?", "fitness.stretch.cool_down"),
    ("I sit at a desk all day. What exercises can I do at work?", "fitness.stretch.desk"),
    ("What equipment do I need to set up a home gym in my garage?", "fitness.equip.home_gym"),
    ("What weight dumbbells should a beginner start with?", "fitness.equip.dumbbells"),
    ("Can you suggest a dumbbell routine for my whole body?", "fitness.equip.dumbbell_workout"),
    ("What exercises can I do with one kettlebell?", "fitness.equip.kettlebell"),
    ("Are resistance bands good for building strength?", "fitness.equip.resistance_bands"),
    ("Is jumping rope a good workout?", "fitness.equip.jump_rope"),
    ("Is a treadmill worth buying for home?", "fitness.equip.cardio_machines"),
    ("My muscles are so sore after leg day. What helps?", "fitness.equip.soreness"),
    ("Is a massage gun worth buying for recovery?", "fitness.equip.soreness"),
    ("I need more cardio in my life. How should I go about it?", "fitness.cardio.general"),
    ("I have bad knees. What exercise can I do?", "fitness.cardio.low_impact"),
    ("I'm over 60 and want to start exercising. How should I begin?", "fitness.cardio.low_impact"),
    ("Can you give me a beginner HIIT workout?", "fitness.cardio.hiit"),
    ("I hate the gym. How else can I stay in shape?", "fitness.cardio.fun"),
    ("How can I build up my stamina? I get winded on the stairs.", "fitness.cardio.endurance"),
    ("Is swimming a good workout?", "fitness.cardio.swimming"),
    ("Is cycling a good workout?", "fitness.cardio.cycling"),
    ("Is walking enough exercise to stay healthy?", "fitness.cardio.walking"),
    ("Should women do strength training?", "fitness.cardio.strength_benefits"),
    ("I want to try a fitness class at my gym but don't know which one to pick.", "fitness.cardio.classes"),
    ("I've never really exercised. How do I start getting in shape?", "fitness.start.get_started"),
    ("I'm a total couch potato. How can I become more active?", "fitness.start.get_started"),
    ("Am I too old to start working out at 58?", "fitness.start.age"),
    ("Should I train by myself or with a group?", "fitness.start.alone_or_group"),
    ("How can I keep exercising when it's freezing outside?", "fitness.home.weather"),
    ("What's a good interval workout on the treadmill?", "fitness.equip.machine_workouts"),
    ("How do I use a stability ball for my core?", "fitness.equip.stability_ball"),
    ("I can't do a single pull-up yet. How do I build up to one?", "fitness.moves.pull_up"),
    ("This is my first yoga class next week. What should I expect?", "fitness.yoga.first_class"),
]

# Messages from other areas that share fitness words but must not get an answer from these files.
NEAR_MISSES = [
    "These jeans don't fit me anymore. Where can I buy new ones?",
    "Will this sofa fit through my front door?",
    "Is this job a good fit for my skills?",
    "My boss wants me to have a more flexible schedule. Any tips?",
    "I need a flexible job that lets me work from home.",
    "I'm working on a group project for my history class. Any tips?",
    "My son hates gym class at school. What can I do?",
    "How do I train my puppy to stop biting?",
    "Which train goes from London to Paris?",
    "My washing machine is making a loud noise. What should I do?",
    "I have a sore throat. Should I see a doctor?",
    "What's the core message of this book?",
    "How do I stretch my budget at the end of the month?",
    "I want to start a YouTube channel about cooking. Any tips?",
    "Which push up bra is most comfortable?",
    "What's the best way to lose belly fat?",
    "I'm trying to get back into working out, but I can't stay motivated. Any tips?",
    "How should I store wooden planks in my garage?",
    "What is aerobic respiration?",
    "How does the cardiovascular system work?",
    "Who was Pontius Pilate?",
    "I keep skipping breakfast. Is that bad?",
    "What are some good bands to listen to while I study?",
    "My leg hurts after I fell off my bike. Should I worry?",
    "What should I wear to a job interview?",
    "Can you recommend a good budgeting app?",
    "How do I get my dog to exercise more?",
    "What is a kettlebell?",
    "We're going on a family trip to Spain. Any tips?",
    "My grandmother is moving into a retirement home. How can I help her settle in?",
    "I want to be more flexible with my kids' bedtime. Is that okay?",
    "What knots should I use for tying down a tent?",
    "What are some good brain exercises for kids?",
    "What's the best gym bag for carrying shoes?",
    "How often should I wash my workout clothes?",
    "Which stretch of the coast is best for a road trip?",
    "My chest feels tight during workouts. Should I worry?",
    "I want to open my own gym business. Where do I start?",
    "What are some fun active things to do on vacation in Hawaii?",
    "My company wants better work-life balance. Any tips?",
    "How do I check my bank balance online?",
    "I want to try rock climbing at an indoor gym. Any tips for a beginner?",
    "How much weight can I bring in my carry-on bag?",
    "Can you pull up the results of the last game?",
    "I want to start exercising my dog more. Any tips?",
    "Is it too late to learn the piano at 40?",
    "What should I wear to stay warm in the snow?",
]


class FitnessKnowledgeTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                reply = self.ask(msg)
                self.assertFalse(reply.module == "knowledge" and (reply.note or "").startswith("fitness."))

    def test_machine_question_gets_machines(self):
        text = self.ask("Which machines at the gym work my legs?").text
        self.assertIn("leg press", text)
        self.assertIn("Squats", self.ask("What leg exercises can I do at home?").text)

    def test_yoga_for_stress_opens_with_yes_only_for_yes_no(self):
        self.assertTrue(self.ask("Is yoga good for stress?").text.startswith("Yes"))
        self.assertFalse(self.ask("What kind of yoga is best for stress?").text.startswith("Yes"))

    def test_answers_name_real_things(self):
        self.assertIn("Child's Pose", self.ask("What's an easy yoga pose for a beginner?").text)
        self.assertIn("foam roller", self.ask("How can I ease sore muscles after the gym?").text)

    def test_soreness_normal_question_says_yes(self):
        text = self.ask("I'm sore two days after my first workout. Is that normal?").text
        self.assertTrue(text.startswith("Yes"))
        self.assertIn("DOMS", text)
        self.assertFalse(self.ask("What helps with sore muscles after lifting?").text.startswith("Yes"))

    def test_daily_abs_question_says_not_needed(self):
        self.assertTrue(self.ask("Is it okay to do crunches every day?").text.startswith("You don't need to"))
        self.assertTrue(self.ask("How do I build a stronger core?").text.startswith("Planks"))

    def test_hot_and_cold_weather_answers_differ(self):
        self.assertIn("sunset", self.ask("How do I keep exercising in hot weather?").text)
        self.assertIn("layers", self.ask("How do I keep exercising in the winter?").text)

    def test_home_lifting_routine_uses_dumbbells(self):
        self.assertIn("dumbbells", self.ask("I want to start strength training at home. Where do I start?").text)
        self.assertIn("treadmill", self.ask("I just joined a gym. What routine should a beginner follow?").text)

    def test_spelling_variants(self):
        self.assertEqual(self.ask("How do I do pushups correctly?").note, "fitness.moves.push_up")
        self.assertEqual(self.ask("What excercises can I do with dumbells?").note, "fitness.equip.dumbbell_workout")


if __name__ == "__main__":
    unittest.main()
