"""Arithmetic (pybot/modules/arithmetic.py and pybot/maths/): sums in symbols and words, percents,
fractions, powers and roots, counting, number patterns, and messages whose numbers belong to a
story, a date, a time, a score or a name and must get nothing from the module."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class ArithmeticTest(unittest.TestCase):
    def says(self, msg, *parts):
        c = ask(msg)
        self.assertEqual(c.module, "arithmetic", "%r -> %s: %s" % (msg, c.module, c.text[:80]))
        self.assertGreaterEqual(c.score, 0.95, msg)
        for p in parts:
            self.assertIn(p, c.text, "%r -> %s" % (msg, c.text))
        self.assertLess(len(c.text), 450, msg)
        return c.text

    def silent(self, msg):
        c = ask(msg)
        self.assertNotEqual(c.module, "arithmetic", "%r -> %s" % (msg, c.text))

    def test_addition_and_subtraction(self):
        self.says("What's 7 + 5?", "7 + 5 = 12")
        self.says("what is 38 plus 47", "38 + 47 = 85")
        self.says("Could you add 120 and 35 for me?", "155")
        self.says("how much is 1,250 + 3,750", "5000")
        self.says("what is six plus nine", "6 + 9 = 15")
        self.says("Calculate 345 + 789", "= 1134")
        self.says("what's 9 - 4", "9 - 4 = 5")
        self.says("what is 100 minus 58", "100 - 58 = 42", "100 - 50 = 50")
        self.says("Subtract 17 from 60", "60 - 17 = 43")
        self.says("Take 8 away from 20", "20 - 8 = 12")
        self.says("what is 3 - 10", "= -7", "below zero")
        self.says("What's 4.5 + 2.75?", "= 7.25")
        self.says("What is 5 more than 20?", "25")
        self.says("hey quick question, what's 1000 minus 1?", "= 999")
        self.says("I'm helping my son with homework. What is 46 + 28?", "46 + 28 = 74")

    def test_multiplication_and_division(self):
        self.says("What is 9 times 7?", "9 × 7 = 63", "Count in 9s")
        self.says("what's 12 x 11", "= 132", "10 + 2")
        self.says("multiply 25 by 4", "25 × 4 = 100")
        self.says("what is 15 multiplied by 6", "= 90")
        self.says("what's 8*125", "= 1000")
        self.says("What's 23 × 47?", "= 1081", "20 × 47 = 940")
        self.says("what is 0.5 times 18", "= 9")
        self.says("what's twice 13", "26")
        self.says("What is the product of 6 and 9?", "54")
        self.says("what is 56 divided by 8", "56 ÷ 8 = 7", "8 × 7 = 56")
        self.says("What's 144 ÷ 12?", "= 12")
        self.says("divide 81 by 9", "= 9")
        self.says("what is 22 / 7", "about 3.14", "remainder 1")
        self.says("what's 7 divided by 2", "= 3.5", "remainder 1")
        self.says("What is 9 divided by 0?", "undefined")

    def test_order_of_operations(self):
        self.says("what is 2 + 3 x 4", "= 14", "Multiplication comes before addition")
        self.says("What's (2 + 3) x 4?", "= 20", "Brackets first")
        self.says("what is 10 - 2 * 3 + 1", "= 5")
        self.says("What is 3 squared plus 4 squared?", "= 25")

    def test_percents(self):
        self.says("What's 15% of 200?", "15% of 200 is 30")
        self.says("what is 40 percent of 90", "40% of 90 is 36")
        self.says("How much is 30% off of $50?", "$35")
        self.says("What's an 18% tip on $60?", "$10.80")
        self.says("what percent of 50 is 10", "20%")
        self.says("12 is what percentage of 48?", "25%")
        self.says("what is the percent increase from 80 to 100", "25% increase")
        self.says("what is the percentage decrease from 50 to 40", "20% decrease")
        self.says("increase 200 by 15%", "230")
        self.says("how do I work out 12% of 250?", "is 30", "divide by 100")
        self.says("What is 18 out of 20 as a percentage?", "90%")

    def test_fractions_and_decimals(self):
        self.says("what's 1/3 + 1/6", "= 1/2", "common denominator of 6")
        self.says("What is 2/5 + 1/5?", "= 3/5", "bottom numbers match")
        self.says("what's 5/6 - 1/3", "= 1/2")
        self.says("What is 2/3 times 3/4?", "= 1/2")
        self.says("what is 3/4 divided by 1/2", "= 1 1/2", "flip")
        self.says("What is half of 64?", "Half of 64 is 32")
        self.says("what's a quarter of 80", "A quarter of 80 is 20")
        self.says("What is two thirds of 90?", "Two thirds of 90 is 60")
        self.says("what is half of 3/4", "3/8")
        self.says("what is 1/4 as a decimal", "0.25")
        self.says("convert 0.6 to a fraction", "3/5")
        self.says("what is 40% as a fraction", "2/5")
        self.says("what is 2 1/4 + 1 1/2", "3 3/4")
        self.says("What's 0.1 + 0.2?", "= 0.3")

    def test_powers_and_roots(self):
        self.says("What is 7 squared?", "7 squared is 49")
        self.says("what's 4 cubed", "4 cubed is 64", "4 × 4 × 4")
        self.says("what is 3 to the power of 4", "81")
        self.says("What's 10 to the 6th power?", "1,000,000", "6 zeros")
        self.says("What's the square root of 144?", "is 12", "12 × 12 = 144")
        self.says("what is the cube root of 64", "is 4")
        self.says("square root of 2", "about 1.41", "between 1 and 2")
        self.says("√49", "is 7")
        self.says("what is 2^5", "32")

    def test_counting(self):
        self.says("Can you count to 15?", "1, 2, 3", "14, 15")
        self.says("count from 5 to 12", "5, 6, 7, 8, 9, 10, 11, 12")
        self.says("Count by 2s to 20 please", "2, 4, 6, 8, 10, 12, 14, 16, 18, 20")
        self.says("can you count by tens", "10, 20, 30")
        self.says("count backwards from 5", "5, 4, 3, 2, 1")
        self.says("Can you count to twenty?", "19, 20")
        self.says("count to 5 in French", "un, deux, trois, quatre, cinq")
        self.says("count to ten in German", "eins, zwei")
        self.says("count the even numbers up to 12", "2, 4, 6, 8, 10, 12")
        self.says("I'm teaching my little one numbers. Can you count to 10 with us?", "9, 10")

    def test_patterns(self):
        self.says("What comes next in 5, 10, 15, 20?", "next number is 25", "adds 5")
        self.says("what's the next number: 1, 2, 4, 8, 16", "32", "double the one before")
        self.says("Next number in the sequence 1, 4, 9, 16, 25?", "36", "square numbers")
        self.says("What's next: 81, 27, 9, 3?", "is 1", "divided by 3")
        self.says("complete the pattern 2, 5, 8, 11, __", "14")
        self.says("What number is missing: 3, 6, _, 12, 15", "missing number is 9")
        self.says("1, 3, 6, 10, 15, what comes next?", "21", "triangular")
        self.says("what comes next 2, 3, 5, 7, 11", "13", "prime")
        self.says("what is the next number in the pattern 20, 17, 14, 11", "8", "takes away 3")
        self.says("what comes next: 1, 1, 2, 3, 5, 8", "13", "sum of the two before")

    def test_scores_rules_and_money_words(self):
        self.says("I got 45 out of 50 on my test. What percentage is that?", "45 out of 50 is 90%")
        self.says("If I scored 17/20, what percent is that?", "85%")
        self.says("I got 12 out of 30 on the quiz, what's that as a percentage?", "40%")
        self.says("What's the rule for 5, 9, 13, 17?", "adds 4", "21")
        self.says("What are the next two numbers: 2, 4, 6, 8?", "10 and 12")
        self.says("What is 10 percent of 50 dollars?", "$5")
        self.says("How many is 3 times 4?", "12")
        self.says("what is 2 to the power of 64", "18,446,744,073,709,551,616")
        self.silent("I got 3 out of 4 job interviews, what percentage of people get hired?")
        self.silent("9 out of 10 dentists recommend it, is that true?")

    def story(self, msg, *parts):
        c = ask(msg)
        self.assertEqual(c.module, "arithmetic", "%r -> %s: %s" % (msg, c.module, c.text[:80]))
        for p in parts:
            self.assertIn(p, c.text, "%r -> %s" % (msg, c.text))
        self.assertLess(len(c.text), 450, msg)

    def test_money_stories(self):
        self.story("How much should I tip on a $40 haircut?", "$6 to $8")
        self.story("The meal came to $75, how much is an 18% tip?", "$13.50", "$88.50")
        self.story("Four of us are splitting a $130 dinner bill, how much does each person pay?", "$32.50 each")
        self.story("Can you split $250 between 5 roommates?", "$50 each")
        self.story("These boots cost $120 and they're 25% off this week. How much will I pay?", "$90")
        self.story("How much do I save on a $64 sweater at 50% off?", "You save $32")
        self.story("What will a $30 game cost with 7% sales tax?", "$32.10")
        self.story("I'm buying 4 concert tickets at $35 each, what's the total?", "4 tickets", "$140")
        self.story("If someone makes $18 an hour, how much is that a year?", "$37,440")
        self.story("My job offer is $65,000 a year. What does that work out to per hour?", "$31.25 an hour")
        self.story("I spend $6 a day on coffee, how much is that a year?", "$2,190")
        self.story("If we put away $300 a month, how much will we have in 2 years?", "$7,200")
        self.story("How long will it take me to save $2,000 if I save $100 a week?", "20 weeks")
        self.story("My rent went from $1,200 to $1,350. What percent increase is that?", "12.5% increase")

    def test_trip_stories(self):
        self.story("How long will it take to drive 420 miles at 70 mph?", "6 hours")
        self.story("If I bike 15 miles at 12 mph, how long will it take?", "1 hour 15 minutes")
        self.story("How far will I get in 2 hours at 55 mph?", "110 miles")
        self.story("We covered 180 km in 2 hours. What was our average speed?", "90 km/h")
        self.story("My car gets 25 mpg. How many gallons of gas will a 400 mile road trip take?", "16 gallons")
        self.story("How much gas for 350 miles at 35 mpg if gas is $3.50 a gallon?", "10 gallons", "$35")
        self.story("I ran 5 km in 30 minutes, what's my pace?", "6:00 per kilometer")

    def test_stories_with_numbers_but_no_sum_stay_silent(self):
        for msg in (
                "I drive 300 miles a week for work, any tips for staying comfortable?",
                "My car gets 30 mpg, is that good?",
                "I make $20 an hour, should I ask for a raise?",
                "I spend $200 a month on groceries for 2 people, is that a lot?",
                "Is a 20% tip on $100 too much for a haircut?",
                "The store has 30% off everything this weekend, what should I buy?",
                "How do I split a bill fairly with roommates?",
                "I want to save $5000 for a vacation, any tips?",
                "Tickets are $12 each, is that a good deal?",
                "Is $15 an hour a good wage in Texas?",
                "I walk 3 miles in 45 minutes every day, is that good exercise?",
                "My commute is 20 miles and takes 40 minutes, how can I make it faster?",
                "I tip 20% everywhere, is that too much?",
                "We share a $2,000 apartment, how do we handle chores?",
        ):
            self.silent(msg)

    def test_neighbors(self):
        self.says("What number comes after 49?", "50 comes after 49")
        self.says("what comes before 100", "99 comes just before 100")
        self.says("What number is between 14 and 16?", "15")

    def test_checks_and_comparisons(self):
        self.says("Is 6 x 7 = 42?", "Yes")
        self.says("does 9 + 6 equal 16?", "Not quite", "15")
        self.says("which is bigger, 3/4 or 2/3?", "3/4 is bigger")
        self.says("is 0.5 bigger than 1/3", "Yes")

    def test_statistics(self):
        self.says("what's the mean of 2, 4, 6 and 8", "is 5")
        self.says("What is the median of 7, 1, 3?", "is 3")
        self.says("what is the range of 4, 10, 7", "is 6")
        self.says("Find the average of 10, 20 and 60", "is 30")

    def test_numbers_in_stories_stay_silent(self):
        for msg in (
                "I have 2 kids and 3 dogs, any tips for a road trip?",
                "My son is 7 and my daughter is 10. What chores can they do?",
                "We're celebrating our 25th anniversary next month. Gift ideas?",
                "Should my team play a 4-4-2 or a 3-5-2 this season?",
                "I work a 9-to-5 job and feel exhausted. Any advice?",
                "I wake up at 6 am and go to bed at 10 pm. Is that enough sleep?",
                "Is a 4x4 worth it for camping trips?",
                "What happened on 9/11?",
                "What does 24/7 mean?",
                "My budget is $500 - what laptop should I buy?",
                "Can I count on you for help with my resume?",
                "How many calories should I count per day?",
                "I'm 35 and want to run my first 5k. Any tips?",
                "Is 7-Eleven open on Christmas?",
                "I scored 3 goals in 2 games this week!",
                "We have 2 cats, 1 dog and 3 fish. How do I keep them all happy?",
                "Our team won 3-1 last night!",
                "My grandma turns 90 on 12/05/2025, party ideas?",
                "Should I do 3 sets of 10 reps or 4 sets of 8?",
                "I have a 10 x 12 bedroom. What size rug should I get?",
                "Double the recipe for 8 people, what do I change?",
                "Count to 10 before you react when you're angry, does that work?",
                "I'm counting down to my vacation in 10 days!",
                "What's the next step after 2, 3 or 4 years of dating?",
                "My kids are 2, 4 and 6, what comes next for activities?",
                "What is 20/20 vision?",
                "Is 1 cup of coffee a day too much?",
                "What is the best half marathon plan for a beginner?",
                "Times Square or Central Park first?",
                "I need to add 2 more chairs to my dining table, which style fits?",
        ):
            self.silent(msg)

    def test_replies_are_short(self):
        for msg in ("count to 100", "what is 123456 times 654321", "count to 1000", "what is 2 to the power of 64"):
            c = ask(msg)
            self.assertEqual(c.module, "arithmetic", msg)
            self.assertLess(len(c.text), 450, msg)


if __name__ == "__main__":
    unittest.main()
