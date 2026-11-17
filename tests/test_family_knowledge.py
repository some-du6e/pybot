import unittest

from pybot import Bot


def entry(msg):
    return Bot(seed=3).respond(msg).note or ""


class FamilyKnowledgeTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(entry(msg), want)

    def check_not(self, cases):
        for msg, unwanted in cases:
            with self.subTest(msg=msg):
                self.assertNotEqual(entry(msg), unwanted)

    def test_siblings(self):
        self.check([
            ("Me and my older sister argue constantly. Is that normal at our age?", "family.siblings.fighting"),
            ("My twins bicker all day long. How do I stop it?", "family.siblings.fighting"),
            ("My little sister copies everything I do and it drives me crazy.", "family.siblings.copying"),
            ("I want to be a better big sister to my brother. Any advice?", "family.siblings.big_sibling"),
            ("Is it bad to be an only child?", "family.siblings.only_child"),
            ("My brother and I drifted apart after college. How do we reconnect?", "family.reconnect"),
            ("Our mom just had a baby. I have a new baby brother! How can I help out?", "family.new_baby_sibling"),
        ])

    def test_sibling_reply_matches_the_ask(self):
        bot = Bot(seed=3)
        self.assertTrue(bot.respond("My sister and I fight a lot. Is that normal?").text.startswith("Yes"))
        self.assertIn("one-on-one time with each child",
                      Bot(seed=3).respond("My son and daughter fight every day. Help!").text)
        self.assertIn("causes", Bot(seed=3).respond("What usually causes sibling rivalry?").text)

    def test_parents_and_relatives(self):
        self.check([
            ("My mom keeps dropping by unannounced. How do I set boundaries?", "family.boundaries"),
            ("My father is getting old and lives alone. How can I take care of him?", "family.parents.aging"),
            ("My nana was diagnosed with Alzheimer's. How do I support her?", "family.parents.dementia"),
            ("I moved back home with my parents after graduating. Any tips?", "family.parents.living_with"),
            ("My aunt is coming to stay with us next month. How do I make her feel at home?", "family.visit.welcome"),
            ("My in-laws are visiting for a week. What can we do with them?", "family.visit.activities"),
            ("My mother-in-law criticizes everything I do. How do I deal with her?", "family.inlaws.conflict"),
            ("I don't get along with my stepmom. What should I do?", "family.step.child_side"),
            ("I'm a new stepdad. How can I bond with my stepkids?", "family.step.parent_side"),
            ("My mom and dad are getting a divorce. How do I deal with it?", "family.divorce.child_side"),
            ("How do we tell our kids we're separating?", "family.divorce.tell_kids"),
            ("My cousin keeps asking me for money. What should I do?", "family.money_lending"),
            ("Thanksgiving dinner always turns into a fight about politics. Any advice?", "family.holiday_conflict"),
            ("My grandpa passed away yesterday. How do I cope with this?", "family.grief"),
        ])

    def test_grandparents(self):
        self.check([
            ("My grandma lives across the country. How can we keep in touch?", "family.grandparents.stay_in_touch"),
            ("Can my parents babysit my son twice a week? How should we set it up with the grandparents?",
             "family.grandparents.childcare"),
            ("What can I give my grandpa for Christmas? Any gift ideas?", "family.grandparent_gifts"),
            ("What should I get my grandma for her birthday?", "family.grandparents.gift"),
            ("Why are grandparents so important for kids?", "family.grandparents.role"),
        ])

    def test_parenting(self):
        self.check([
            ("How much pocket money should a 9 year old get?", "family.parenting.allowance"),
            ("Is 10 too young for my daughter to have her own phone?", "family.parenting.first_phone"),
            ("At what age can kids be left home alone?", "family.parenting.home_alone"),
            ("What chores can a 4 year old help with?", "family.parenting.chores_by_age"),
            ("My 3 year old has meltdowns at the store. What do I do?", "family.parenting.tantrums"),
            ("My toddler keeps waking up at night. How do I fix it?", "family.parenting.sleep_through"),
            ("My son is a really picky eater. How can I get him to eat vegetables?", "family.parenting.picky_eaters"),
            ("My son starts preschool next week and he's nervous. How can I help him?",
             "family.parenting.school_start"),
            ("How do I explain death to my 5 year old?", "family.parenting.talk_death"),
            ("We have a new baby coming. How do I prepare my 3 year old to be a big sister?",
             "family.parenting.new_sibling"),
            ("How can I get my kids to clean their room without a fight?", "family.parenting.kids_help"),
            ("My wife and I disagree on discipline. How do we get on the same page?", "family.parenting.disagree"),
        ])

    def test_celebrations(self):
        self.check([
            ("What do you get someone for their fifth anniversary?", "family.celebrate.anniversary_gift"),
            ("My grandpa is retiring after 40 years. How can we celebrate?", "family.celebrate.retirement"),
            ("I'm throwing a baby shower for my best friend. Where do I start?",
             "family.celebrate.baby_shower_plan"),
            ("What should I do for my mum on Mother's Day?", "family.celebrate.mothers_day"),
            ("My husband is turning 40. How should we celebrate?", "family.celebrate.big_birthday"),
            ("We're organizing our first family reunion. Any tips?", "family.celebrate.reunion_plan"),
            ("My nephew graduates in May. How much money should I give him?",
             "family.celebrate.graduation_gift"),
        ])

    def test_anniversary_year(self):
        self.assertIn("silver", Bot(seed=3).respond("What's the traditional gift for a 25th anniversary?").text)
        self.assertIn("tin", Bot(seed=3).respond("Our tenth wedding anniversary is soon. Gift ideas?").text)

    def test_heritage_and_home(self):
        self.check([
            ("How can I trace my ancestry? I don't know where my family came from.", "family.history.genealogy"),
            ("I'd like to start building our family tree. Any tips?", "family.history.family_tree"),
            ("How do I digitize a box of old photos from my grandparents?", "family.history.old_photos"),
            ("How can we keep our Christmas traditions going now that we live in different states?",
             "family.traditions.distance"),
            ("How do we set up a family calendar for three busy kids?", "family.household.calendar"),
            ("What should go in a family emergency kit?", "family.household.emergency_plan"),
        ])

    def test_list_rows(self):
        self.check([
            ("Snow day and the kids are stuck inside. What are some indoor activities?", "family.indoor_activities"),
            ("What are some outdoor activities for families with toddlers?", "family.outdoor_activities"),
            ("What are some fun activities for a family reunion?", "family.reunion_activities"),
            ("What are some Thanksgiving traditions families love?", "family.thanksgiving_traditions"),
            ("What are some good conversation starters for dinner with the kids?", "family.conversation_starters"),
            ("What games can we play at our family game night?", "family.game_night"),
        ])

    def test_near_misses(self):
        self.check_not([
            ("My dog and my cat fight all the time. Is that normal?", "family.siblings.fighting"),
            ("My husband and I argue about the kids. What should we do?", "family.siblings.fighting"),
            ("What's the checked baggage allowance on most flights?", "family.parenting.allowance"),
            ("My family has a history of heart disease. Should I get checked?", "family.history.genealogy"),
            ("How do I introduce my new baby to my dog?", "family.parenting.new_sibling"),
            ("I'm having trouble balancing work and family time. Any suggestions?",
             "family.household.quality_time"),
            ("How much should I save for retirement?", "family.celebrate.retirement"),
            ("What should I wear to my high school reunion?", "family.celebrate.reunion_plan"),
            ("What are some fun games for a kids birthday party?", "family.game_night"),
            ("My phone died and I lost my mom's number.", "family.grief"),
            ("Name a few good tabletop games for a game night with friends.", "family.game_night"),
        ])

    def test_round_two(self):
        self.check([
            ("How do I get my 3 month old into a routine?", "family.parenting.baby_schedule"),
            ("We just found out we're expecting twins! Any advice?", "family.parenting.twins"),
            ("How many years apart should siblings be?", "family.planning.sibling_gap"),
            ("How do we know if we're ready to have a baby?", "family.planning.ready"),
            ("We're thinking about adopting a child. How do we start?", "family.adoption"),
            ("How do I keep a 4 year old busy on a long drive?", "family.parenting.car_ride"),
            ("I'm the maid of honor for my sister. How do I write a good toast?",
             "family.celebrate.wedding_speech"),
            ("How often should a big family hold a reunion?", "family.celebrate.reunion_frequency"),
            ("How do we split Christmas between my parents and my husband's parents?", "family.holidays.split"),
            ("Is a 529 plan the best way to save for my kids' college?", "family.household.college_savings"),
            ("My nana won't write down her secret recipe. How can I learn it?", "family.history.recipes"),
            ("Would family counseling help us? We argue all the time.", "family.household.therapy"),
        ])
        self.check([
            ("What are some anniversary gift ideas for my wife?", "family.anniversary_gifts"),
            ("What are some traditions at a wedding?", "family.wedding_traditions"),
            ("What are some party games for a 7 year old's birthday?", "family.kids_party_games"),
            ("My daughter is turning 13. What are some birthday party ideas?", "family.teen_birthday"),
            ("We're going camping with the kids. What are some fun activities?", "family.camping_activities"),
            ("What are some parenting tips for raising a teenager?", "family.teen_parenting"),
        ])

    def test_family_terms(self):
        self.check([
            ("What is a great aunt?", "glossary.def:great aunt"),
            ("What does cousin once removed mean?", "glossary.def:first cousin once removed"),
            ("What is a coat of arms?", "glossary.def:coat of arms"),
            ("What is next of kin?", "glossary.def:next of kin"),
            ("What are fraternal twins?", "glossary.def:fraternal twins"),
        ])
        self.check_not([
            ("What are some fun games for teenagers at a sleepover?", "family.teen_parenting"),
            ("What are some tips for teenagers looking for a first job?", "family.teen_parenting"),
            ("We want to adopt a rescue dog for the kids. Where do we start?", "family.adoption"),
            ("What's the age gap between my boyfriend and me, is 8 years too much?", "family.planning.sibling_gap"),
        ])

    def test_round_three_lists(self):
        self.check([
            ("What are some fun summer traditions for a family?", "family.summer_traditions"),
            ("What are some birthday customs in different countries?", "family.world_birthday_traditions"),
            ("What are the typical roles in the family?", "family.roles"),
            ("What are some good house rules for kids?", "family.rules"),
            ("Any ideas for a family fun night? What are some things to do at home?", "family.family_night"),
            ("What are some good day trip ideas for families?", "family.day_out"),
            ("What are some fun Easter games for the kids?", "family.easter_activities"),
            ("What are some fun things to do with my brother?", "family.siblings.bond"),
            ("What are some cute names for grandparents?", "family.grandparent_names"),
            ("What are some fun things to do with my cousins this summer?", "family.cousin_activities"),
            ("What are some ideas for my son's 1st birthday?", "family.first_birthday"),
            ("What are some good chapter books to read aloud as a family?", "family.read_aloud_books"),
            ("What are some ways to celebrate my daughter's good report card?", "family.achievement"),
            ("What are some good questions to ask my grandma about her childhood?", "family.grandparent_questions"),
            ("What are the hardest parts of being a single dad?", "family.parenting.single_parent"),
            ("What are the most common parenting mistakes?", "family.parenting_mistakes"),
        ])
        self.check([
            ("How do I help my kids cope with moving to a new city?", "family.parenting.move"),
            ("I'm about to be a grandma for the first time. How can I be a good grandparent?",
             "family.grandparents.involved"),
        ])
        self.check_not([
            ("What are some traditional foods for a family gathering?", "family.reunion_activities"),
            ("What are some good books about parenting?", "family.read_aloud_books"),
            ("We're moving our dog to a new house. How do we help him adjust?", "family.parenting.move"),
        ])


if __name__ == "__main__":
    unittest.main()
