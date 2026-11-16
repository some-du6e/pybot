import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the fitness entry each should reach.
ROUTES = [
    ("Can you give me a full body routine I can do in my living room?", "fitness.home.full_body"),
    ("What are some good bodyweight exercises I can do without equipment?", "fitness.home.full_body"),
    ("I can't afford a gym. How do I work out at home?", "fitness.home.full_body"),
    ("What cardio can I do indoors when it's raining?", "fitness.home.cardio"),
    ("I live in a small apartment, any ideas for cardio at home?", "fitness.home.cardio"),
    ("How can I get my children to exercise more? They're 7 and 9.", "fitness.home.family"),
    ("Any fun ways to work out together as a family?", "fitness.home.family"),
    ("How much exercise does my 10 year old need each day?", "fitness.home.kids_how_much"),
    ("Are there any good YouTube channels for beginner workouts?", "fitness.home.videos"),
    ("I only have 15 minutes a day. What's a good quick workout?", "fitness.home.quick"),
    ("I'm a busy mom with no time for the gym. How can I stay fit?", "fitness.home.quick"),
    ("How do I keep up my workouts while traveling for work?", "fitness.home.travel"),
    ("I just joined a gym. What routine should a beginner follow?", "fitness.gym.beginner"),
    ("I've never lifted weights before. Where do I start?", "fitness.gym.beginner"),
    ("What are the best exercises to strengthen my legs?", "fitness.gym.legs"),
    ("Which gym machines are good for building leg strength?", "fitness.gym.legs"),
    ("How can I tone my arms without going to the gym?", "fitness.gym.upper_body"),
    ("What machines should I use for my upper body at the gym?", "fitness.gym.upper_body"),
    ("I don't know how to use the machines at my gym. Which ones should I try first?", "fitness.gym.machines"),
    ("Are free weights better than machines?", "fitness.gym.free_weights_vs_machines"),
    ("How many sets and reps should I do to build strength?", "fitness.gym.sets_reps"),
    ("How long should I rest between sets?", "fitness.gym.sets_reps"),
    ("How many days a week should I work out?", "fitness.gym.how_often"),
    ("Is it bad to work out every day?", "fitness.gym.how_often"),
    ("What should I bring to the gym on my first day?", "fitness.gym.first_visit"),
    ("Is there any gym etiquette I should know about?", "fitness.gym.first_visit"),
    ("The gym intimidates me. How do I get over feeling self-conscious?", "fitness.gym.nervous"),
    ("What should I look for when choosing a gym?", "fitness.gym.choose"),
    ("Is it better to work out at home or join a gym?", "fitness.gym.vs_home"),
    ("Is hiring a personal trainer worth the money?", "fitness.gym.personal_trainer"),
    ("Should I do cardio before or after lifting weights?", "fitness.gym.cardio_vs_weights"),
    ("How do I squat properly without hurting my knees?", "fitness.moves.squat"),
    ("I can't even do one pushup. How do I build up to them?", "fitness.moves.push_up"),
    ("How long should I be able to hold a plank?", "fitness.moves.plank"),
    ("What's the right way to do lunges?", "fitness.moves.lunge"),
    ("What are some good exercises to strengthen my core?", "fitness.moves.core"),
    ("How do I build my glutes?", "fitness.moves.glutes"),
    ("What exercises can help improve my posture?", "fitness.moves.back"),
    ("What stretches help with lower back pain?", "fitness.moves.back_pain"),
    ("Which yoga poses are good for beginners?", "fitness.yoga.poses"),
    ("Can yoga help with anxiety?", "fitness.yoga.stress"),
    ("I want to get into yoga. Which style should I try first?", "fitness.yoga.beginner"),
    ("Any good apps or videos for doing yoga at home?", "fitness.yoga.at_home"),
    ("What are the benefits of doing yoga every day?", "fitness.yoga.benefits"),
    ("Is there a yoga routine that helps you sleep?", "fitness.yoga.sleep"),
    ("What thickness of yoga mat should I buy?", "fitness.yoga.mat"),
    ("Should I do Pilates or yoga?", "fitness.yoga.vs_pilates"),
    ("I can't touch my toes. How do I get more flexible?", "fitness.stretch.flexibility"),
    ("What stretches should I do after a workout?", "fitness.stretch.routine"),
    ("Should I stretch before exercising?", "fitness.stretch.routine"),
    ("I sit at a desk all day. What exercises can I do at work?", "fitness.stretch.desk"),
    ("What equipment do I need to set up a home gym in my garage?", "fitness.equip.home_gym"),
    ("Dumbbells or barbells, which should I buy first?", "fitness.equip.dumbbell_vs_barbell"),
    ("Which is better for a beginner, kettlebells or dumbbells?", "fitness.equip.dumbbell_vs_kettlebell"),
    ("What weight dumbbells should a beginner start with?", "fitness.equip.dumbbells"),
    ("Can you suggest a dumbbell routine for my whole body?", "fitness.equip.dumbbell_workout"),
    ("What exercises can I do with one kettlebell?", "fitness.equip.kettlebell"),
    ("Are resistance bands good for building strength?", "fitness.equip.resistance_bands"),
    ("Is jumping rope a good workout?", "fitness.equip.jump_rope"),
    ("Should I buy a treadmill or a rowing machine for home?", "fitness.equip.cardio_machines"),
    ("My muscles are so sore after leg day. What helps?", "fitness.equip.soreness"),
    ("Is a massage gun worth buying for recovery?", "fitness.equip.soreness"),
    ("What's the best app for tracking my gym workouts?", "fitness.apps.workout"),
    ("Can you recommend a good running app?", "fitness.apps.running"),
    ("What's a good app for counting calories?", "fitness.apps.calories"),
    ("What are the best types of cardio exercise?", "fitness.cardio.general"),
    ("I have bad knees. What exercise can I do?", "fitness.cardio.low_impact"),
    ("What are good exercises for seniors?", "fitness.cardio.low_impact"),
    ("Can you give me a beginner HIIT workout?", "fitness.cardio.hiit"),
    ("Is swimming a good workout?", "fitness.cardio.swimming"),
    ("What are the benefits of cycling for exercise?", "fitness.cardio.cycling"),
    ("Is walking enough exercise to stay healthy?", "fitness.cardio.walking"),
    ("What are the benefits of strength training for women?", "fitness.cardio.strength_benefits"),
    ("What kinds of group fitness classes are there?", "fitness.cardio.classes"),
]

# Messages from other areas that share fitness words but must not get a fitness answer.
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
                self.assertFalse((self.ask(msg).note or "").startswith("fitness."))

    def test_machine_question_gets_machines(self):
        text = self.ask("Which machines at the gym work my legs?").text
        self.assertIn("leg press", text)
        self.assertIn("Squats", self.ask("What leg exercises can I do at home?").text)

    def test_yoga_for_stress_opens_with_yes_only_for_yes_no(self):
        self.assertTrue(self.ask("Is yoga good for stress?").text.startswith("Yes"))
        self.assertFalse(self.ask("What kind of yoga is best for stress?").text.startswith("Yes"))

    def test_answers_name_real_things(self):
        self.assertIn("Nike Training Club", self.ask("Which fitness apps do you recommend?").text)
        self.assertIn("Child's Pose", self.ask("What's an easy yoga pose for a beginner?").text)
        self.assertIn("foam roller", self.ask("How can I ease sore muscles after the gym?").text)

    def test_spelling_variants(self):
        self.assertEqual(self.ask("How do I do pushups correctly?").note, "fitness.moves.push_up")
        self.assertEqual(self.ask("What excercises can I do with dumbells?").note, "fitness.equip.dumbbell_workout")


if __name__ == "__main__":
    unittest.main()
