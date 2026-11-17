import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class FamilyMoreTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note or "", want)

    def check_not(self, cases):
        for msg, unwanted in cases:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note or "", unwanted)

    def test_birth_order(self):
        self.check([
            ("I'm the second of three kids. Is it true that middle children get ignored?", "family.birth_order.middle"),
            ("What are oldest siblings usually like?", "family.birth_order.oldest"),
            ("Is it true that firstborns are smarter?", "family.birth_order.oldest"),
            ("Do youngest children get away with more?", "family.birth_order.youngest"),
            ("How does birth order shape who we become?", "family.birth_order.effects"),
            ("My middle daughter feels overlooked. What can I do?", "family.birth_order.middle"),
        ])
        self.assertIn("Eldest daughter syndrome", reply("Is eldest daughter syndrome a real thing?").text)
        self.assertTrue(reply("Are middle children really the peacemakers?").text.startswith("Not as a real"))

    def test_birth_order_near_misses(self):
        self.check([
            ("How can I teach my oldest child to be more responsible?", "family.parenting.responsibility"),
        ])
        self.check_not([
            ("My oldest son is starting kindergarten next week. How can I prepare him?", "family.birth_order.oldest"),
            ("My youngest won't go to bed on time. Any tips?", "family.birth_order.youngest"),
        ])

    def test_communication(self):
        self.check([
            ("Our family keeps misunderstanding each other. How can we communicate better?",
             "family.communication.home"),
            ("What can we do to talk more openly as a family?", "family.communication.home"),
            ("How do I get my son to talk to me about his day?", "family.communication.kids"),
            ("How can I be a better listener for my daughter?", "family.communication.kids"),
        ])
        self.check_not([
            ("How can I communicate better with my team at work?", "family.communication.home"),
            ("My dog doesn't listen to me. What can I do?", "family.communication.kids"),
        ])

    def test_grandparents(self):
        self.check([
            ("Do grandparents have any legal rights to see their grandchildren?", "family.grandparents.rights"),
            ("My daughter-in-law is keeping me from my grandson. What can I do?", "family.grandparents.kept_away"),
            ("My parents keep spoiling my kids with candy. How do I handle grandparents who ignore my rules?",
             "family.grandparents.boundaries"),
            ("We're raising our grandkids. Is there any help for grandparents like us?", "family.grandparents.raising"),
            ("My grandparents moved overseas. How can I keep in touch with them?", "family.grandparents.stay_in_touch"),
            ("My grandma wants to help out more with my kids. How could she help?", "family.grandparents.childcare"),
        ])
        safe = reply("My grandpa lives alone and I worry he might fall. How can we keep him safe?")
        self.assertEqual(safe.note, "family.grandparents.living_alone")
        self.assertIn("his home", safe.text)
        self.check_not([
            ("My grandma loves fall. What can we do together this weekend?", "family.grandparents.living_alone"),
            ("What gift should I get my grandparents for their anniversary?", "family.grandparents.boundaries"),
            ("My grandma and I are estranged. How can we fix things?", "family.grandparents.kept_away"),
        ])

    def test_relatives(self):
        self.check([
            ("What do aunts and uncles do for a family?", "family.relatives.role"),
            ("How can I bond with my cousins?", "family.cousins.close"),
        ])
        thanks = reply("I want to thank my uncle for helping me through college. Any ideas?")
        self.assertEqual(thanks.note, "family.relatives.appreciation")
        self.assertIn("him", thanks.text)
        self.assertIn("grown-up friend", reply("What is the role of an aunt?").text)
        self.check_not([
            ("Is it legal to marry your cousin?", "family.cousins.close"),
            ("What's a second cousin?", "family.cousins.close"),
        ])

    def test_lists_by_age_and_occasion(self):
        self.check([
            ("My twins are turning seven. Any ideas for their birthday party?", "family.kids_birthday_parties"),
            ("My son turns 14 next month. Any party ideas?", "family.teen_birthday_parties"),
            ("What are some fun summer activities for my teenager?", "family.teen_summer"),
            ("What are some New Year's Eve ideas for families with young kids?", "family.new_years_eve"),
            ("Any ideas for a group costume for our family of four?", "family.family_costumes"),
            ("What are some good questions to ask my dad about his life?", "family.parent_questions"),
            ("What are some volunteer ideas we can do with our kids?", "family.volunteering"),
            ("What are some fun ideas for my daughter's preschool graduation?", "family.little_graduation"),
        ])
        self.check_not([
            ("My son is turning 40. Any party ideas?", "family.kids_birthday_parties"),
            ("What are some fun party games for kids?", "family.kids_birthday_parties"),
        ])

    def test_routing_fixes(self):
        self.check([
            ("At what age should my daughter get her own phone?", "family.parenting.first_phone"),
            ("My daughter is graduating from college in May. How should we celebrate?",
             "family.celebrate.graduation_party"),
            ("What should I cook for Easter dinner?", "cooking.host.holiday_dinner"),
        ])
        self.check_not([
            ("We're hosting Christmas this year. What are some fun activities for the family?",
             "cooking.host.holiday_dinner"),
            ("Which phone is best for a teenager?", "family.parenting.first_phone"),
            ("I'm planning a Father's Day surprise for my dad. Any ideas?", "family.surprise_party"),
        ])
        self.assertIn("little graduate", reply("My son is graduating from kindergarten. How can we celebrate?").text)

    def test_family_facts_shared_without_a_question(self):
        self.check([
            ("I'm a twin.", "family_news.twin"),
            ("We have twin boys.", "family_news.twin"),
            ("My parents have been married for 40 years.", "family_news.anniversary"),
            ("My little brother was adopted.", "family_news.adopted"),
            ("My grandmother came from Ireland.", "family_news.heritage"),
            ("My uncle is in the navy.", "family_news.served"),
            ("Our daughter is starting kindergarten.", "family_news.school"),
            ("I'm spending Christmas with my in-laws.", "family_news.time_with"),
            ("My cousin and I are super close.", "family_news.close"),
            ("My brother lives in Canada.", "family_news.far"),
            ("I'm a stay-at-home mom.", "family_news.stay_home"),
            ("My aunt is pregnant.", "family_news.pregnant"),
            ("I'm flying out to see my grandparents next month.", "family_news.visiting"),
        ])
        self.assertIn("silver", reply("My grandparents just celebrated their 25th wedding anniversary.").text)
        self.assertIn("Learning to bake from your grandma", reply("My grandma is teaching me how to bake.").text)
        self.assertIn("his service", reply("My great grandpa served in the Korean War.").text)
        self.assertIn("your in-laws", reply("I'm spending Christmas with my in-laws.").text)

    def test_family_facts_near_misses(self):
        self.check_not([
            ("I have a twin sister and we fight all the time.", "family_news.twin"),
            ("My grandma lives in a nursing home.", "family_news.far"),
            ("My parents live in a small town.", "family_news.far"),
            ("My son is starting kindergarten and he's nervous.", "family_news.school"),
            ("My dad was in the army and now he has PTSD.", "family_news.served"),
            ("I'm staying with my parents because I lost my job.", "family_news.time_with"),
            ("My kids are visiting their grandparents this weekend.", "family_news.visiting"),
            ("How do I teach my son how to ride a bike?", "family_news.teaching"),
        ])
        self.check([
            ("I'm adopted and I want to find my birth parents.", "family.adoption.birth_family"),
        ])

    def test_everyday_parenting(self):
        self.check([
            ("We're starting potty training with our 2 year old. Any advice?", "family.parenting.potty_training"),
            ("Getting my kids out the door for school is chaos. Any tips?", "family.parenting.mornings"),
            ("How many hours of screen time should a 6 year old have?", "family.parenting.screen_time"),
            ("Our whole family is glued to screens. How do we cut down?", "family.parenting.screen_time"),
            ("Some kids at school keep picking on my daughter. What should I do?", "family.parenting.bullying"),
            ("My 15 year old has a terrible temper lately. How should I respond?", "family.parenting.teen_anger"),
            ("As a single dad I never get enough time with my kids. Any ideas?", "family.time.finding"),
            ("How can I make our family dinners less boring?", "family.household.dinner_fun"),
            ("How do I get my grandkids interested in our family history?", "family.history.teach_kids"),
            ("I want to make a scrapbook of our family vacation. Any tips?", "family.history.scrapbook"),
            ("I'm struggling with my mother-in-law. How can we get on with each other better?",
             "family.inlaws.conflict"),
            ("I have trouble connecting with my stepdad.", "family.step.child_side"),
        ])
        self.assertIn("Stay calm, get the full story", reply("My son is bullying other kids at school. Help!").text)
        self.check_not([
            ("My puppy isn't potty trained yet. Any tips?", "family.parenting.potty_training"),
            ("What are some good educational apps for my kids?", "family.parenting.screen_time"),
            ("My kids are fighting over screen time. How do I make it fair?", "family.parenting.screen_time"),
            ("My toddler wakes up at 5 every morning. What can I do?", "family.parenting.mornings"),
        ])

    def test_custody_and_leave_terms(self):
        self.assertIn("12 weeks", reply("What is family leave?").text)
        self.assertIn("legal custody", reply("What does joint custody mean?").text)
        self.assertIn("incomes", reply("I'm reading about divorce. What is child support?").text)

    def test_trouble_and_ways_templates(self):
        self.check([
            ("How do I help my two boys get along with each other?", "family.siblings.fighting"),
            ("How can I make my daughter's birthday extra special this year?", "family.celebrate.kids_birthday"),
            ("We want to announce our pregnancy to our parents in a fun way. Ideas?", "family.baby.announcement"),
            ("How do I keep my kids entertained over the summer break?", "family.parenting.summer_busy"),
            ("My son has no friends at his school. How can I help?", "family.parenting.making_friends"),
            ("It's so hard to get our family to sit down and eat together. Any advice?", "family.meals.together"),
            ("How do we plan a trip the whole family will enjoy?", "family.vacation.everyone"),
            ("I'm struggling to get my 3 year old to sleep at night.", "family.parenting.bedtime"),
            ("How can I keep in touch better with my cousins?", "family.cousins.close"),
            ("My wife and I can't agree on a name for our baby. Any tips?", "family.baby.names"),
            ("How do I tell my parents I failed my math test?", "family.communication.grades"),
            ("How do I get my 14 year old off her phone at night?", "family.parenting.screen_time"),
        ])
        self.check_not([
            ("What are some popular baby names?", "family.baby.names"),
            ("What are some fun summer activities for kids?", "family.parenting.summer_busy"),
            ("My kids want to sleep over at a friend's house. Is that okay?", "family.parenting.bedtime"),
        ])


if __name__ == "__main__":
    unittest.main()
