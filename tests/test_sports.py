import unittest

from pybot import Bot

MOD = "sports"


class SportsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def says(self, msg, *needles):
        c = self.ask(msg)
        self.assertEqual(c.module, MOD, msg)
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_ours(self, msg):
        c = self.ask(msg)
        self.assertNotEqual(c.module, MOD, "%s -> %s" % (msg, c.text[:80]))

    def test_athletes(self):
        self.says("My son keeps talking about Serena Williams. Who is she?", "23 Grand Slam")
        self.says("Tell me about Wayne Gretzky.", "2,857")
        self.says("I just watched a documentary on Muhammad Ali. Why was he so famous?", "heavyweight")
        self.says("I'm a big fan of Usain Bolt. How fast did he run?", "9.58")
        self.says("who's messi", "Ballon d'Or")
        self.says("I keep hearing about Pelé. What did he win?", "three World Cups")
        self.says("Who is better, Messi or Ronaldo?", "Messi")

    def test_rules_and_format(self):
        self.says("I'm getting into tennis. How does the scoring work?", "deuce")
        self.says("How many players are on a rugby team?", "15")
        self.says("I'm taking my kids to a hockey game. How long does a game last?", "20-minute periods")
        self.says("How many innings does a baseball game have?", "nine innings")
        self.says("I'm new to American football. How do you score points?", "touchdown")
        self.says("How long does a cricket match take?", "T20")
        self.says("How tall is the hoop in basketball?", "10 feet")
        self.says("How far is a half marathon?", "13.1 miles")

    def test_facts(self):
        self.says("I'm a hockey fan. Which team has won the most Stanley Cups?", "Montreal")
        self.says("Who invented volleyball?", "William G. Morgan")
        self.says("Where did rugby come from?", "Rugby School")
        self.says("Is cricket popular in India?", "India")
        self.says("I love golf. Who is the greatest golfer of all time?", "Nicklaus")
        self.says("Which country has won the most World Cups?", "Brazil")
        self.says("I'm curious about the Olympics. When did they start?", "1896")
        self.says("Where are the next Summer Olympics going to be?", "Los Angeles")
        self.says("Have there been any big scandals in cycling?", "Armstrong")
        self.says("What are tennis balls made of?", "rubber")
        self.says("Is pro wrestling fake?", "scripted")

    def test_skills(self):
        self.says("I'm on my school's basketball team. How can I get better at free throws?", "free throw")
        self.says("Any tips for improving my backhand in tennis?", "backhand")
        self.says("How do I stop slicing the ball in golf?", "slice")
        self.says("I just joined a volleyball club. How do I serve overhand?", "toss")
        self.says("What's the trick to putting well in golf?", "pendulum")
        self.says("I'm a goalkeeper for my soccer team. How can I save more shots?", "goalkeeper")

    def test_advice(self):
        self.says("I'm trying out for the varsity soccer team next week. Any tips?", "Coaches")
        self.says("I have a huge volleyball tournament on Saturday and I'm so nervous. How do I calm down?", "breath")
        self.says("I coach a youth basketball team. Do you have tips for running practice?", "practice")
        self.says("What age can kids start playing ice hockey?", "skate")
        self.says("I want to start playing pickleball. How do I begin?", "kitchen")

    def test_teams(self):
        self.says("My dad is a huge Green Bay Packers fan. What makes them special?", "community-owned")
        self.says("We're Celtics fans. How many titles do they have?", "18")
        self.says("I just started following Liverpool FC. Can you tell me about the club?", "Anfield")
        self.says("I'm a Yankees fan. Who are their greatest players?", "Babe Ruth")
        self.says("My brother is a Bulls fan. Why were they so good in the 90s?", "Jordan")

    def test_team_near_misses(self):
        self.not_ours("I'm visiting Barcelona next month. What should I see?")
        self.not_ours("What should I pack for a trip to Liverpool?")
        # A live ask about a team gets where to look, never the team's bio (the live module didn't take this one,
        # and a knowledge entry about Earth's seasons did).
        c = self.ask("How do the Lakers look this season?")
        self.assertEqual(c.note, "generic.live", c.text[:80])
        self.not_ours("When do the Cowboys play next?")
        self.not_ours("I loved the old cowboys movies. Any westerns you'd recommend?")

    def test_events_and_status(self):
        self.says("Is golf in the Olympics?", "2016")
        self.says("Was cricket ever an Olympic sport?", "1900")
        self.says("What do the Olympic rings mean?", "continents")
        self.says("Which sports are in the Winter Olympics?", "curling")
        self.says("Have there been any controversies in figure skating?", "Kerrigan")
        self.says("Where are the best places to ski in Europe?", "Zermatt")

    def test_comeback_and_learning(self):
        self.says("I haven't played tennis in years. How should I get back into it?", "Ease back")
        self.says("Is golf hard to learn?", "break")
        self.says("How is figure skating scored?", "execution")

    def test_glossary_terms(self):
        for msg, needle in [("What is a first down in football?", "10 yards"),
                            ("What does a point guard do?", "offense"),
                            ("In cricket, what is an over?", "six"),
                            ("What is VAR in soccer?", "video"),
                            ("What does deuce mean in tennis?", "40-40"),
                            ("What is a bogey in golf?", "over par")]:
            c = self.ask(msg)
            self.assertEqual(c.module, "glossary", msg)
            self.assertIn(needle, c.text, msg)

    def test_round_three(self):
        self.says("Can you explain how the NFL draft works?", "seven rounds")
        self.says("My son wants to be a basketball referee. How does he get started?", "certification")
        self.says("I'm a junior on the volleyball team. How do I get recruited for a college scholarship?", "NCAA")
        self.says("I found my grandpa's old baseball cards. How do I find out what they're worth?", "graded")
        self.says("What size soccer ball does a 10 year old use?", "size 4")
        self.says("I'm getting my nephew a baseball bat for his 9th birthday. What size bat should I buy?", "inches")
        self.says("Why do soccer players dive so much?", "simulation")
        self.says("My daughter wants to quit her swim team mid-season. What should I do?", "finish the season")
        self.says("I've been playing travel hockey all year and I'm burned out. Any advice?", "break")
        self.says("How long is an Ironman triathlon?", "112")
        self.says("Is chess actually a sport?", "Olympic")
        self.says("Do Olympic athletes get paid for winning medals?", "37,500")

    def test_context_skills(self):
        self.says("We booked a ski week in Utah but I'm worried there won't be enough snow. Will the runs be open?", "snow guns")
        self.says("Do ski resorts use fake snow?", "make their own snow")
        self.says("Who was Joe DiMaggio?", "56-game")
        self.says("Tell me about Chris Evert.", "French Opens")
        self.not_ours("Should I use snow chains on the way to the ski resort?")
        self.not_ours("I hurt my shoulder serving at tennis. Should I see a doctor?")

    def test_round_three_near_misses(self):
        self.not_ours("Can I play golf year round in Arizona?")
        self.not_ours("What is the best sports car for a new driver?")
        self.not_ours("I need to draft an email to my landlord. Any tips?")
        self.not_ours("Should I let my toddler watch TV before bed?")

    def test_near_misses(self):
        self.not_ours("What's the best sports car under $50,000?")
        self.not_ours("Are sports drinks better than water after a workout?")
        self.not_ours("Which tennis shoes go well with jeans?")
        self.not_ours("How do I wash a baseball cap without ruining it?")
        self.not_ours("What are some good deals to look for on Boxing Day?")
        self.not_ours("There's a cricket in my bedroom chirping all night. How do I get rid of it?")
        self.not_ours("What's the safest way to go surfing the web on public wifi?")
        self.not_ours("We're planning a movie marathon this weekend. Any snack ideas?")
        self.not_ours("My dog loves chasing tennis balls. Is it safe for his teeth?")
        self.not_ours("I'm nervous about my job interview tomorrow. Any advice?")
        self.not_ours("How do I make a butternut squash soup?")
        self.not_ours("I'm nervous about game night with my in-laws. Any tips?")


if __name__ == "__main__":
    unittest.main()
