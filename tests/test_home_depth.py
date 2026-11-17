"""Home in depth (task #39): security, hazards, HVAC upkeep, odd noises, furniture care, cleaning
routines, decluttering and organizing spaces (pybot/knowledge/home/). Each test asks in words the
entry was not written from, plus near misses from other areas that must not land here."""

import unittest

from pybot import Bot

MINE = ("home.security.", "home.hazard.", "home.hvac.", "home.noise.", "home.furniture.", "home.routine.",
        "home.declutter.", "home.space.")


def ask(msg):
    return Bot(seed=3).respond(msg)


class HomeDepthHits(unittest.TestCase):
    def hit(self, entry, *msgs):
        for m in msgs:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def test_security(self):
        self.hit("home.security.monitored_or_diy",
                 "Is professional monitoring worth paying for, or can I just self-monitor my alarm system?",
                 "We want an alarm system. Is a DIY one good enough or should we pay for monitoring?")
        self.hit("home.security.camera_features",
                 "I'm shopping for a security camera for my front porch. What should I look for?")
        self.hit("home.security.smart_lock_safety",
                 "Are smart locks as safe as regular deadbolts?",
                 "What happens if my smart lock's battery dies?")
        self.hit("home.security.renter",
                 "My landlord won't let me drill. How can I add security to my apartment?")
        self.hit("home.security.package_theft",
                 "Someone keeps stealing packages off my porch. How do I stop it?")
        self.hit("home.security.sliding_door",
                 "How can I stop someone forcing open our patio door?")
        self.hit("home.security.home_safe",
                 "What's a good fireproof safe for passports and birth certificates?")
        self.hit("home.security.after_break_in",
                 "Our house was broken into last night. What should we do now?")
        self.hit("home.security.front_door",
                 "How do I reinforce my front door so it can't be kicked in?")

    def test_hazards(self):
        self.hit("home.hazard.bath_small_child",
                 "How do I keep my baby safe in the bathtub?")
        self.hit("home.hazard.water_heater_temperature",
                 "Is 140 degrees too hot for a water heater setting?")
        self.hit("home.hazard.pool",
                 "We have toddlers and a backyard pool. What fence do we need?")
        self.hit("home.hazard.leak_sensor",
                 "Should I put water leak sensors under my sinks?")
        self.hit("home.hazard.hidden_leak",
                 "How can I tell if there's a leak hidden inside my walls?")
        self.hit("home.hazard.extension_cords",
                 "Is it okay to plug a power strip into another power strip?")
        self.hit("home.hazard.co_poisoning",
                 "How would I know if I'm getting carbon monoxide poisoning at home?")
        self.hit("home.hazard.furniture_tip_over",
                 "Do I really need to anchor my bookcase to the wall?")
        self.hit("home.hazard.radon",
                 "Should I test my basement for radon?")
        self.hit("home.hazard.lead_paint",
                 "How do I test for lead paint in an old house?")
        self.hit("home.hazard.power_outage",
                 "How long will food in the freezer last during a power outage?")
        self.hit("home.hazard.ladder",
                 "Any tips for using an extension ladder safely to clean gutters?")

    def test_hvac(self):
        self.hit("home.hvac.service_schedule",
                 "Do I need to get my AC serviced every year?")
        self.hit("home.hvac.duct_cleaning",
                 "Do my air ducts need cleaning?")
        self.hit("home.hvac.filter_rating",
                 "Is a MERV 13 filter too much for my furnace?")
        self.hit("home.hvac.close_vents",
                 "Will closing vents in the guest room save money?")
        self.hit("home.hvac.ac_frozen",
                 "There's ice on the coils of my air conditioner. What do I do?")
        self.hit("home.hvac.lifespan",
                 "My furnace is 18 years old. Should I replace it?")
        self.hit("home.hvac.heat_pump_care",
                 "How do I take care of a heat pump in the winter?")
        self.hit("home.hvac.heating_smell",
                 "Why does it smell like burning dust when I turn on the heat?")

    def test_noises(self):
        self.hit("home.noise.dryer", "My tumble dryer makes a loud thumping noise.")
        self.hit("home.noise.dishwasher", "There's a grinding sound coming from the dishwasher.")
        self.hit("home.noise.water_heater", "Why is my hot water heater making a rumbling noise?")
        self.hit("home.noise.pipes", "What causes water hammer in pipes?")
        self.hit("home.noise.ceiling_fan", "My ceiling fan keeps clicking when it spins.")
        self.hit("home.noise.house_creaks", "Why does my house creak so much at night?")

    def test_furniture(self):
        self.hit("home.furniture.water_ring", "A hot mug left a white mark on my wooden desk. Can I fix it?")
        self.hit("home.furniture.scratches", "How can I hide scratches on an oak dresser?")
        self.hit("home.furniture.leather", "How often should I condition a leather recliner?")
        self.hit("home.furniture.sticky_residue", "How do I get sticker residue off a wooden table?")
        self.hit("home.furniture.outdoor_care", "How should I store patio furniture over the winter?")
        self.hit("home.furniture.refinish", "I want to sand and restain an old coffee table. Where do I start?")

    def test_routines(self):
        self.hit("home.routine.how_often",
                 "How often should I replace my pillows?",
                 "How frequently should a duvet be washed?",
                 "How often should I wash my shower curtain?",
                 "How often should I clean my chimney?")
        self.hit("home.routine.vinegar", "Can I clean my granite counters with vinegar?")
        self.hit("home.routine.homemade_cleaner", "What's a good recipe for a homemade cleaner?")
        self.hit("home.routine.order", "What order should I clean my house in?")
        self.hit("home.routine.motivation", "I hate cleaning. How do I make it less of a chore?")

    def test_how_often_picks_the_thing(self):
        self.assertIn("7 to 10 years", ask("How often should I replace my mattress?").text)
        self.assertIn("3 to 6 months", ask("How often should I wash my pillows?").text)
        self.assertIn("every day", ask("How often do I need to clean a humidifier?").text)
        self.assertIn("chimney sweep", ask("How often does a wood stove chimney need sweeping?").text)

    def test_decluttering_and_spaces(self):
        self.hit("home.declutter.let_go", "Where can I donate the stuff I decluttered?")
        self.hit("home.declutter.organizer_cost", "Are professional organizers expensive?")
        self.hit("home.declutter.downsizing_parents", "My mom is moving to assisted living. How do I help her downsize?")
        self.hit("home.declutter.death_cleaning", "What is death cleaning?")
        self.hit("home.declutter.minimalism", "I want to try minimalism. Where do I begin?")
        self.hit("home.space.cables", "How do I hide the mess of cords behind my TV?")
        self.hit("home.space.paperless", "How can I go paperless with my bills?")
        self.hit("home.space.bedroom", "My bedroom is so cluttered. How do I get it organized?")
        self.hit("home.space.photo_library", "My phone has 20,000 photos. How do I sort them?")


    def test_upkeep(self):
        self.hit("home.upkeep.seasonal",
                 "What home maintenance should I do before winter?",
                 "Is there a spring checklist for taking care of a house?")
        self.assertIn("furnace", ask("What maintenance does a house need in the autumn?").text)
        self.hit("home.upkeep.older_house", "Our house is 90 years old. What should we inspect first in an old house?")
        self.hit("home.upkeep.overlooked", "What house maintenance do people often forget?")
        self.hit("home.routine.how_often", "How often does a roof need to be inspected?")

    def test_safety_more(self):
        self.hit("home.hazard.falls", "How can I make the stairs at home safer so nobody falls?")
        self.hit("home.hazard.common_accidents", "What are the most common injuries at home?")
        self.hit("home.hazard.drowning_facts", "How fast can a toddler drown in a bucket?")
        self.hit("home.hazard.co_alarm_sounding", "Our carbon monoxide detector went off. What do we do?")
        self.hit("home.security.components", "What equipment comes in a home alarm system?")
        self.hit("home.declutter.methods", "What are the main decluttering methods?")

    def test_glossary_terms(self):
        for msg, term in [("What is a furnace?", "furnace"), ("What's a strike plate?", "strike plate"),
                          ("What is a glass break sensor?", "glass break sensor"),
                          ("What is creosote?", "creosote"), ("What does a heat exchanger do?", "heat exchanger"),
                          ("What is the four box method?", "four box method"),
                          ("What is a mudroom used for?", "mudroom"), ("What is a powder room?", "powder room"),
                          ("Can you tell me about crawl spaces?", "crawl space"),
                          ("What does en suite mean in a listing?", "en suite")]:
            c = ask(msg)
            self.assertEqual(c.module, "glossary", "%r -> %s %s" % (msg, c.module, c.note))
            self.assertTrue(c.note.endswith(term), "%r -> %s" % (msg, c.note))


class HomeDepthNearMisses(unittest.TestCase):
    def miss(self, *msgs):
        for m in msgs:
            c = ask(m)
            self.assertFalse(c.note.startswith(MINE), "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_pets_and_bodies(self):
        self.miss("My cat keeps scratching the sofa, what can I do?",
                  "How do I clean my dog's teeth?",
                  "How often should I bathe my dog?",
                  "My stomach makes weird noises at night.",
                  "My dog is scared of the vacuum noise.")

    def test_school_work_and_tech(self):
        self.miss("I'm struggling to organize my schoolwork. Any tips?",
                  "How do I stay organized with homework and classes?",
                  "Any tips for minimalist packing for a week-long trip?",
                  "How do I organize my study notes?",
                  "How can I make my phone more secure?",
                  "What are some good security tips for traveling abroad?",
                  "I'm looking for a dash cam for my car. Which one should I get?",
                  "How do I take better pictures with my phone camera?",
                  "What's the best way to climb the career ladder?")

    def test_cars_and_shopping(self):
        self.miss("My car's AC is leaking water.",
                  "What should I do if my car is broken into?",
                  "Is it safe to order packages from overseas?",
                  "What are some good books on decluttering?",
                  "What are the best scented candles?",
                  "How often should I wash my makeup sponge?")

    def test_seasons_and_falls(self):
        self.miss("I can't fall asleep at night. Any tips?",
                  "Where should we go for spring break?",
                  "How do I keep my box spring from squeaking?",
                  "I'm drowning in work. How do I cope?",
                  "What are good learning tools for kids?",
                  "Which medications are dangerous to mix?")

    def test_home_safety_checklist_is_not_a_safe(self):
        c = ask("I'm doing some home maintenance and want to know what to check for in terms of home safety.")
        self.assertNotEqual(c.note, "home.security.home_safe")


if __name__ == "__main__":
    unittest.main()
