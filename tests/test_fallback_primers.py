"""Topic primers stay general (task #146): a parent topic's slot must fit every ask on its
topic, and one-question specifics live in subtopics with their own triggers. All messages are
invented, never dev prompts."""

import unittest

from pybot import Bot
from tests.test_fallback import propose, topic_id

# (old one-question text, asks that used to get it and must not any more)
OLD_SPECIFICS = [
    ("easiest instruments to start", [
        "How many keys does a piano have?",
        "How often should I change the strings on my acoustic guitar?",
        "What's in a standard drum kit?",
        "My guitar sounds weird. How do I tune it properly?"]),
    ("cruise at about 10 to 12 km", [
        "It's my first time on a plane next week. Any advice?",
        "I'm taking a plane to see my grandparents. How do I stay comfortable?",
        "What's the best seat on a plane for a long flight?"]),
    ("economy, compact, midsize", [
        "How old do you have to be to rent a car?",
        "Any tips for renting a car in Italy?",
        "I'm picking up a rental car tomorrow. What should I check?"]),
    ("Arrive 2 hours early", [
        "I have a nine hour layover in Doha. Any ideas?",
        "What happens if I miss my connecting flight?",
        "Is a two hour layover enough time?"]),
    ("Roll your clothes", [
        "We're going camping next weekend. What should we bring?",
        "What gear do I need for my first camping trip?",
        "My luggage got lost on the way to Rome. What do I do?"]),
    ("Display a collection where it's protected", [
        "I want to start collecting coins with my son. Where do we begin?",
        "I collect old postcards. How do I find out what they're worth?",
        "Is collecting stamps still a popular hobby?"]),
    ("Arrive 20 to 30 minutes early, switch your phone", [
        "What's the longest-running show on Broadway?",
        "How can we get cheaper tickets to a Broadway musical?",
        "We love musicals. What should we see in London's West End?"]),
    ("Small habits keep a home in good shape", [
        "I want to make my home feel more welcoming. Any ideas?",
        "What plants are safe to keep in the house with cats?",
        "We're hosting a big family dinner at our house on Sunday. What should I cook?"]),
    ("The biggest upgrades for home cooking", [
        "What should I keep in my kitchen for emergencies?",
        "My kitchen is tiny. How can I cook more efficiently?",
        "We eat dinner really late most nights. Is that bad?"]),
    ("Gas grills heat up fast", [
        "How do I keep fish from sticking to the grill?",
        "What temperature should burgers reach on the grill?",
        "How long do I grill corn on the cob?"]),
    ("Choose a tough, marbled cut like chuck", [
        "Can I put frozen chicken in a slow cooker?",
        "What vegetables can go in a crockpot?",
        "How long do I cook chili in a slow cooker?"]),
    ("Popular herbal teas are chamomile", [
        "How much caffeine is in green tea?",
        "How long should I steep black tea?",
        "Is matcha healthier than regular green tea?"]),
    ("Orange and apple are the classics", [
        "Is orange juice actually healthy?",
        "How much juice should my toddler drink a day?",
        "Should I buy a juicer or a blender?"]),
    ("Popular vegetarian mains include", [
        "How do vegetarians get enough protein?",
        "Do vegans need to take a B12 supplement?",
        "Is tofu a good source of iron?"]),
    ("For hay fever, antihistamines", [
        "My son was just diagnosed with a peanut allergy. What should we do?",
        "Can you develop an allergy as an adult?",
        "I think I'm allergic to my new laundry detergent."]),
    ("After 50, vitamin D, calcium, B12", [
        "How can I stay healthy as I age?",
        "What's the best diet for healthy aging?",
        "I'm getting older and worried about staying active. What helps?"]),
    ("Your doctor can refer you to a therapist", [
        "What are some simple ways to look after my mental health?",
        "I've been feeling lonely since I moved. What can I do?",
        "How can I tell if I'm depressed or just sad?"]),
    ("Great beginner poses are", [
        "Is yoga good for back pain?",
        "How often should I do yoga to see results?",
        "What's the difference between hatha and vinyasa yoga?"]),
    ("Stainless steel pans handle high heat", [
        "How do I clean a burnt pan?",
        "My non-stick pan is peeling. Is it still safe?",
        "How do I get rust off my cast iron skillet?"]),
    ("A good starter spice rack", [
        "Do spices ever go bad?",
        "How should I store my spices?",
        "How long do dried spices keep their flavor?"]),
    ("Grandparents and relatives can help", [
        "How do I choose a good daycare for my toddler?",
        "How much does a nanny usually cost?",
        "What should I ask a new babysitter before hiring her?"]),
    ("Look for an Energy Star label", [
        "How long do major appliances usually last?",
        "How often should I clean my kitchen appliances?",
        "Is it worth repairing an old appliance?"]),
    ("Plant tomatoes after the last frost", [
        "Why are the leaves on my tomato plants turning yellow?",
        "My tomatoes keep splitting before they ripen. Why?",
        "What causes black spots on the bottom of my tomatoes?"]),
    ("To find new music, start from an artist", [
        "I love going to concerts with my friends.",
        "How do I make a good playlist for a party?",
        "I want to get into college for music. What do I need?"]),
    ("Decide on use and budget first", [
        "My laptop gets really hot when I use it. What should I do?",
        "How long do laptops usually last?",
        "Should I shut my laptop down every night?"]),
    ("Social media analytics are the numbers", [
        "What is the most popular social media platform?",
        "Why is TikTok so addictive?",
        "When did Facebook start?"]),
    ("Pick one or two platforms where your audience", [
        "How much time do teenagers spend on social media?",
        "How can I take a break from Instagram?",
        "Should I make my Facebook account private?"]),
    ("Start with your phone, a clip-on lavalier", [
        "How do YouTubers make money?",
        "How do I grow my YouTube channel?",
        "How often should I post on my vlog?"]),
    ("Keep your system and apps updated", [
        "Can I take snacks through airport security?",
        "How long are the security lines at airports usually?",
        "Are there rules for liquids in carry-on bags at airport security?"]),
]

ROUTES = [
    ("I want to pick up an instrument but don't know which one to choose.", "music.instrument_choice"),
    ("Is the violin harder than the cello for an adult beginner?", "music.instrument_choice"),
    ("I just got an electric guitar for my birthday. Where do I start?", "music.guitar"),
    ("How many frets does a guitar have?", "music.guitar"),
    ("I'm switching from guitar to bass guitar. How is it different?", "music.bass_guitar"),
    ("Should my daughter learn on a digital piano?", "music.piano"),
    ("A few keys on our old piano are sticky. How do I clean them?", "music.piano_care"),
    ("My son wants a drum kit for his birthday. What should we get?", "music.drums"),
    ("How do you tune a ukulele?", "music.tuning"),
    ("What chords does a ukulele beginner learn?", "music.ukulele"),
    ("I'm thinking about learning the trumpet. Any tips?", "music.wind"),
    ("When should I put new strings on my guitar?", "music.strings"),
    ("What was the earliest musical instrument?", "music.history"),
    ("Who composed Fur Elise?", "music.classical"),
    ("Where did jazz music come from?", "music.jazz"),
    ("When did rap music start?", "music.hip_hop"),
    ("My ears were ringing after a rock concert. Is that bad?", "music.hearing"),
    ("I'd like to join a local choir. What's it like?", "music.choir"),
    ("How do I get a song out of my head? It's been stuck in my head all day.", "music.earworm"),
    ("What mic should I buy to record my songs at home?", "music.recording"),
    ("I've got a long layover in Amsterdam. Can I leave the airport?", "travel.layover"),
    ("Can I bring my own food on the plane through airport security?", "travel.airport_security"),
    ("Where is the cheapest place to exchange currency?", "travel.currency"),
    ("Should I use my debit card or cash when traveling in Europe?", "travel.money"),
    ("How can we take a vacation on a tight budget?", "travel.budget"),
    ("Do I need an eSIM for my trip to Japan?", "travel.phone_abroad"),
    ("I get really anxious about flying. How can I calm down on the plane?", "travel.fear_of_flying"),
    ("Is a window seat or an aisle seat better on a long flight?", "travel.plane_seat"),
    ("How much should I tip in restaurants when traveling in France?", "travel.tipping"),
    ("What should I pack for a weekend at a campsite?", "travel.camping_gear"),
    ("What kind of car should I rent for a family of five?", "travel.rental_car_types"),
    ("How long does it take to get a passport for the first time?", "travel.passport_apply"),
    ("Where can I find cheap hotels in London?", "travel.cheap_stays"),
    ("How do I become a pilot?", "transport.pilot"),
    ("I want to backpack across South America for three months. Any advice?", "travel.backpacking"),
    ("How should I display my grandmother's teacup collection?", "hobbies.collection_display"),
    ("How do I sell my old comic book collection?", "hobbies.collection_value"),
    ("I used to love reading but can't focus anymore. How do I get back into reading?", "hobbies.read_more"),
    ("We're starting a book club at work. Any tips?", "hobbies.book_club"),
    ("The hem on my skirt came loose. How do I fix it?", "hobbies.sewing_repair"),
    ("My niece wants to write a poem for her mom. Where should she start?", "hobbies.poetry"),
    ("Any tips for making my meals taste better?", "cooking.improve"),
    ("I want to be a better cook for my family. What matters most?", "cooking.improve"),
    ("My home-cooked food always comes out bland. Any advice?", "cooking.improve"),
    ("Should I get a gas grill or a charcoal one?", "cooking.grill_types"),
    ("Is a pellet grill worth buying?", "cooking.grill_types"),
    ("How long does a pot roast take in the oven?", "cooking.pot_roast"),
    ("What's the best way to braise short ribs?", "cooking.pot_roast"),
    ("Which herbal tea is good before bed?", "food.herbal_tea"),
    ("Is rooibos tea caffeine free?", "food.herbal_tea"),
    ("What are some good kinds of juice for kids?", "food.juice_kinds"),
    ("What's a good vegetarian main course for a dinner party?", "food.vegetarian_mains"),
    ("My hay fever is terrible this spring. What helps?", "health.hay_fever"),
    ("What season is the worst for allergies?", "health.allergy_season"),
    ("What supplements should I take over 50?", "health.aging_supplements"),
    ("How do I find a good therapist?", "health.therapy"),
    ("I'm new to yoga. What poses should I start with?", "fitness.yoga_start"),
    ("How do I get burnt food off the bottom of my pot?", "cooking.pan_care"),
    ("Where's the best place to store spices?", "cooking.spice_storage"),
    ("My mom offered to watch the kids two days a week. How do we make it work?", "family.grandparent_care"),
    ("Why are the leaves on my tomato plants turning yellow?", "home.tomato_problems"),
    ("What are the most energy efficient appliances for a kitchen?", "home.efficient_appliances"),
    ("I'm a smoker and I want to quit. Any tips?", "health.smoking"),
    ("Can you recommend some music similar to Coldplay?", "music.discover"),
    ("I've been listening to the same songs for years. How do I broaden my taste?", "music.discover"),
    ("I'm bored of my playlists. How do I discover new artists?", "music.discover"),
    ("I need a new laptop for college. Which one should I get?", "tech.laptop_buying"),
    ("How do I get more followers on Instagram for my small business?", "tech.social_growth"),
    ("What do Instagram insights actually tell me?", "tech.social_analytics"),
    ("What camera should I use for vlogging?", "tech.creator_gear"),
    ("Which film has made the most money at the box office?", "ent.movie_records"),
    ("What's the best-selling video game ever?", "ent.game_records"),
    ("What's the longest-running TV series?", "ent.tv_records"),
    ("It's my first time at the opera. What's the etiquette?", "ent.theater_etiquette"),
    ("How do fans get a meet and greet with a singer after a concert?", "ent.backstage"),
    ("How can I buy concert tickets before they sell out?", "ent.concert_tickets"),
]

# near misses: a trigger used in another sense or another kind of ask
NOT_ROUTES = [
    ("My neighbor plays loud music every night. What can I do?", "music.hearing"),
    ("Is cooking easier than baking?", "music.instrument_choice"),
    ("How can I make my coffee taste better?", "cooking.improve"),
    ("How can I make tap water taste better?", "cooking.improve"),
    ("I'm a smoker and I want to quit. Any tips?", "cooking.grill_types"),
    ("How long should I be smoking a brisket?", "health.smoking"),
    ("How do I grow hibiscus in my garden?", "food.herbal_tea"),
    ("Is physical therapy worth it after a knee injury?", "health.therapy"),
    ("What seasoning goes well with salmon in a pan?", "cooking.pan_care"),
    ("What are some simple ways to look after my mental health?", "family.childcare"),
    ("I need someone to look after my dog while I'm away.", "family.childcare"),
    ("When should I see a doctor about my allergies?", "health.allergy_season"),
    ("I want to get into college for music. What do I need?", "music.discover"),
    ("How do I get into running?", "music.discover"),
    ("My laptop gets really hot when I use it. What should I do?", "tech.laptop_buying"),
    ("What camera should I buy for family photos?", "tech.creator_gear"),
    ("How do I tune up my bike for spring?", "music.tuning"),
    ("I'm sending my son to summer camp. What should he pack?", "travel.camping_gear"),
    ("How do I pay off my credit card debt?", "travel.money"),
    ("How can I save money on groceries?", "travel.budget"),
    ("What's the best seat in a movie theater?", "travel.plane_seat"),
    ("How do I keep my phone plan cheap?", "travel.phone_abroad"),
    ("How do I collect rainwater for my vegetable garden?", "hobbies.collecting"),
    ("At what age should I start to collect my pension?", "hobbies.collecting"),
    ("Why do airlines hike their prices before the holidays?", "hobbies.hiking"),
    ("What goes into a healthy trail mix?", "hobbies.hiking"),
    ("What is the Festival of Lights?", "ent.concerts"),
    ("I love behind-the-scenes videos of my favorite TV show.", "ent.backstage"),
]


class PrimerTest(unittest.TestCase):
    def test_parent_slots_do_not_answer_with_one_question_specifics(self):
        for old, asks in OLD_SPECIFICS:
            for msg in asks:
                self.assertNotIn(old, propose(msg).text, msg)

    def test_specifics_have_their_own_topics(self):
        for msg, want in ROUTES:
            self.assertEqual(topic_id(msg), want, msg)

    def test_near_misses_stay_out(self):
        for msg, wrong in NOT_ROUTES:
            self.assertNotEqual(topic_id(msg), wrong, msg)

    def test_room_words_lend_no_home_follow_up(self):
        # a room word alone ("bedroom", "kitchen") picked the old home default, whose question
        # then closed sleep, cooking and parenting answers
        for msg in ("I'm having trouble sleeping. How can I make my bedroom better for sleep?",
                    "My toddler won't stay in her bedroom at night. What can I do?",
                    "I'm cooking in a small kitchen for a big family. Any tips?"):
            self.assertNotIn("Which room or project", Bot(seed=0).respond(msg).text, msg)

    def test_lists_of_picks_do_not_answer_other_asks(self):
        # a fact ask a list can't answer gets the honest reply, not a list of films or shows
        for msg in ("When did the first Star Wars movie come out?", "Why are superhero movies so popular?",
                    "How many seasons of Friends are there?"):
            self.assertNotIn("include", propose(msg).text, msg)
        # but asks for a pick still get the list
        self.assertEqual(topic_id("What is the most popular board game?"), "ent.board_games")
        self.assertEqual(topic_id("What's the scariest movie ever made?"), "ent.horror")
        self.assertEqual(topic_id("Can you recommend a good book?"), "hobbies.reading")

    def test_fact_asks_lead_with_the_fact(self):
        self.assertTrue(propose("How many keys are on a piano?").text.startswith("A standard piano has 88 keys"))
        self.assertIn("Madonna", propose("Who is the best-selling female singer of all time?").text[:40])
        self.assertTrue(propose("Who wrote the Moonlight Sonata?").text.startswith("Beethoven"))


if __name__ == "__main__":
    unittest.main()
