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
        self.hit("home.security.camera_placement",
                 "Where should I mount outdoor security cameras on a two-story house?",
                 "How high should I put the cameras around my house?")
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
                 "My water bill doubled. How can I find a hidden leak?")
        self.hit("home.hazard.flooded_basement",
                 "There's standing water in my basement after the storm. What now?")
        self.hit("home.hazard.dry_basement",
                 "How do I keep water from getting in my basement when it rains?")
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
        self.hit("home.hazard.dryer_fire", "Why does lint in the dryer vent cause fires?")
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
        self.hit("home.noise.washer", "Why does my washer shake and walk across the floor?")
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
                 "How often should I change my bed sheets?",
                 "How frequently do I need to mop?",
                 "How often should I wash my shower curtain?",
                 "How often should I clean my chimney?")
        self.hit("home.routine.weekly", "What should be on my weekly cleaning checklist?")
        self.hit("home.routine.daily", "What chores should I do every day to keep the house tidy?")
        self.hit("home.routine.vinegar", "Can I clean my granite counters with vinegar?")
        self.hit("home.routine.homemade_cleaner", "What's a good recipe for a homemade cleaner?")
        self.hit("home.routine.shower_head", "My showerhead is clogged with limescale. How do I clean it?")
        self.hit("home.routine.order", "What order should I clean my house in?")
        self.hit("home.routine.motivation", "I hate cleaning. How do I make it less of a chore?")

    def test_how_often_picks_the_thing(self):
        self.assertIn("three or four uses", ask("How often should I wash my towels?").text)
        self.assertIn("7 to 10 years", ask("How often should I replace my mattress?").text)
        self.assertIn("once a year", ask("How often should I clean my dryer vent?").text)
        self.assertIn("pillowcases", ask("How often should I wash pillowcases?").text)

    def test_decluttering_and_spaces(self):
        self.hit("home.declutter.let_go", "Where can I donate the stuff I decluttered?")
        self.hit("home.declutter.organizer_cost", "Are professional organizers expensive?")
        self.hit("home.declutter.downsizing_parents", "My mom is moving to assisted living. How do I help her downsize?")
        self.hit("home.declutter.death_cleaning", "What is death cleaning?")
        self.hit("home.declutter.minimalism", "I want to try minimalism. Where do I begin?")
        self.hit("home.space.cables", "How do I hide the mess of cords behind my TV?")
        self.hit("home.space.fridge", "Which shelf should I keep raw meat on when I organize my fridge?")
        self.hit("home.space.paperless", "How can I go paperless with my bills?")
        self.hit("home.space.shoes", "Where can I store shoes in a small apartment?")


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

    def test_home_safety_checklist_is_not_a_safe(self):
        c = ask("I'm doing some home maintenance and want to know what to check for in terms of home safety.")
        self.assertNotEqual(c.note, "home.security.home_safe")


if __name__ == "__main__":
    unittest.main()
