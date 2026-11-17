"""Fashion goals, fashion as a subject, style rows and the 'where to start' opener (task #79).

LANDS: invented asks and the note that must answer them. NEAR_MISSES: messages that share a word
with an entry but belong elsewhere (a stylish winter coat to shop for, smartwatches, tailoring a
resume, a model airplane, too many tasks at work)."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


LANDS = [
    ("I'm trying to dress warmly for winter, but I hate looking bulky.", "fashion.goal.warm_not_bulky"),
    ("How can I stay warm in the cold and still look stylish?", "fashion.goal.warm_not_bulky"),
    ("Can I wear sneakers with a dress?", "fashion.goal.sneakers_with_dress"),
    ("Is it okay to wear sneakers with a skirt?", "fashion.goal.sneakers_with_dress"),
    ("I'm a bridesmaid next month and need to know what shoes to wear.", "fashion.goal.bridesmaid"),
    ("I just got a new job and need a whole new work wardrobe.", "fashion.goal.new_job_wardrobe"),
    ("What are some must-have accessories for women?", "fashion.goal.accessories_essentials"),
    ("I'm trying to find a good tailor, but I don't know what to look for.", "fashion.goal.tailor"),
    ("I'm trying to learn more about fashion, but I don't know where to start.", "fashion.subject.learn"),
    ("I'm curious about the history of fashion. How has it changed over time?", "fashion.subject.history"),
    ("I'm looking for information about the fashion industry. How big is it?", "fashion.subject.industry"),
    ("I want to become a fashion designer. What skills do I need?", "fashion.subject.design_career"),
    ("I'm interested in modeling. How do I get started?", "fashion.subject.modeling"),
    ("I'm thinking about starting my own clothing line. Where do I begin?", "fashion.subject.clothing_line"),
    ("Why do old fashion trends keep coming back?", "fashion.subject.trend_cycle"),
    ("Why is cashmere so expensive?", "fashion.subject.cashmere_price"),
    ("I'm looking for a new watch. What are some classic styles?", "fashion.watch_styles"),
    ("I want new sneakers. What styles are popular?", "fashion.sneaker_styles"),
    ("I need some new t-shirts. What styles are popular?", "fashion.tee_styles"),
    ("I'm looking for a new swimsuit. What styles are flattering?", "fashion.shop.swimsuit"),
    ("I'm going to my cousin's graduation. Is a sundress okay?", "fashion.occasion.graduation"),
    ("I'm trying to look good in photos, but I never know what to wear.", "fashion.occasion.photos"),
    ("I'm trying to dress more stylishly, but I always wear the same clothes every day.", "fashion.style.dress_better"),
    ("I'm trying to dress more professionally, but I don't know where to start.", "fashion.wardrobe.professional"),
    ("What is a pashmina?", "glossary.def:pashmina"),
    ("What's the difference between boots and booties?", "clothes.boots_booties"),
    ("I have so much work piling up and I don't know where to start.", "work.productivity.prioritize_start"),
    ("I need a new cocktail dress for a gala. Which styles are trending right now?", "fashion.cocktail_dresses"),
    ("We're heading to Mexico soon and I need resort wear. What's trending?", "fashion.resort_wear"),
    ("What are some popular winter accessories?", "fashion.accessories_winter"),
    ("What accessories are trending this summer?", "fashion.accessories_summer"),
    ("Which accessories are in style for fall?", "fashion.accessories_fall"),
    # clothes named after a sport, a drink or a person are clothes
    ("I want a new golf shirt for the summer. Which styles are in right now?", "fashion.golf_wear"),
    ("I need a ski jacket for my trip. What's trending these days?", "fashion.ski_wear"),
    ("Are retro soccer jerseys still trending right now?", "fashion.jerseys"),
    ("What bike shorts are trendy right now?", "fashion.bike_shorts"),
    ("Which boyfriend jeans are in style right now?", "fashion.jeans"),
    ("Which dress pants are in style right now?", "fashion.pants"),
    ("Are maxi skirts trending right now?", "fashion.skirts"),
    ("I wear a medium in one store and a large in another. Why do sizes vary so much?", "fashion.goal.sizes_vary"),
    ("Why are clothing sizes so inconsistent between brands?", "fashion.goal.sizes_vary"),
    # bags, boots and sport-named clothes with list rows of their own
    ("Can you recommend a good camera bag?", "fashion.camera_bags"),
    ("My baby is due soon. Which diaper bags are good?", "fashion.diaper_bags"),
    ("Any suggestions for a good gym bag?", "fashion.gym_bags"),
    ("What are some good snow boots?", "fashion.snow_boots"),
    ("Which rain boots are worth buying?", "fashion.rain_boots"),
    # categories with trend rows of their own
    ("What's trending in streetwear these days?", "fashion.streetwear"),
    ("What's in style for formal wear this year?", "fashion.formal_wear"),
    ("What vintage clothing is trending right now?", "fashion.vintage_trends"),
    ("What office wear is in style right now?", "fashion.office_wear"),
    ("What spring jackets are trending this year?", "fashion.light_jackets"),
    ("Which sandals are popular this summer?", "fashion.sandal_trends"),
    ("I need a date night outfit. What's trending right now?", "fashion.date_night"),
    ("What graduation dresses are trending this year?", "fashion.graduation_outfits"),
    ("What's trending in kids' clothing lately?", "fashion.kids"),
]

# (message, note prefix that must not answer it)
NEAR_MISSES = [
    ("I'm looking for a stylish winter coat. Any recommendations?", "fashion.goal.warm_not_bulky"),
    ("I want to bulk up this winter. How much protein do I need?", "fashion.goal.warm_not_bulky"),
    ("What color sneakers go with a navy dress?", "fashion.goal.sneakers_with_dress"),
    ("Should I wear sneakers or dress shoes to an interview?", "fashion.goal.sneakers_with_dress"),
    ("I'm looking for a new watch. What are some good brands?", "fashion.watch_styles"),
    ("What are some good styles of movies to watch with friends?", "fashion.watch_styles"),
    ("How do I tailor my resume to a job posting?", "fashion.goal.tailor"),
    ("I'm building a model airplane. How do I get started?", "fashion.subject.modeling"),
    ("What does a fashion designer do all day?", "fashion.subject.design_career"),
    ("What did people wear in the 1920s?", "fashion.subject.history"),
    ("How do I wash a cashmere sweater?", "fashion.subject.cashmere_price"),
    ("I'm trying to find a new job, but I don't know where to start.", "work.productivity.prioritize"),
    ("I'm trying to start my own business, but I don't know where to start.", "work.productivity.prioritize"),
    ("I'm trying to change careers, but I don't know where to start.", "work.productivity.prioritize"),
    ("I'm going to a concert and want to maximize the experience. Any tips?", "fashion.occasion"),
    ("What cocktails are popular right now?", "fashion."),
    ("I'm going to a beach party this weekend. What should I wear?", "fashion.resort_wear"),
    ("What phone accessories are popular right now?", "fashion.accessories"),
    ("Who's winning the NBA game right now?", "fashion."),
    ("What e-bikes are popular right now?", "fashion."),
    ("What are some fun date night ideas right now?", "fashion."),
    ("Why do pizza sizes vary so much between restaurants?", "fashion.goal.sizes_vary"),
    ("What are some popular places to visit in New Jersey?", "fashion.jerseys"),
    ("How much is a signed Michael Jordan jersey worth?", "fashion.jerseys"),
    ("What are the trending graduation party ideas this year?", "fashion."),
]


class FashionGoalsSubjectTest(unittest.TestCase):
    def test_lands(self):
        for msg, note in LANDS:
            with self.subTest(msg=msg):
                self.assertEqual(ask(msg).note, note)

    def test_near_misses(self):
        for msg, prefix in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = ask(msg).note or ""
                self.assertFalse(note.startswith(prefix), note)


if __name__ == "__main__":
    unittest.main()
