"""Home knowledge (pybot/knowledge/home/): the household asks the fallback used to miss or misroute, caught
in the different ways people ask them, and near misses from other areas that must stay off them.
Messages are invented; tests/probes_home.py holds the full probe list (task #141)."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class HomeKnowledgeTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            mine = c.module == "knowledge" and (c.note or "").startswith(prefix)
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

    # ---- plumbing ----
    def test_toilets(self):
        self.lands("home.plumbing.running_toilet", [
            "My toilet keeps running after I flush. How do I fix it?", "why does my toilet keep refilling by itself",
            "The toilet runs all night, what's wrong with it?"])
        self.lands("home.plumbing.clogged_toilet", [
            "How do I unclog a toilet without a plunger?", "My toilet is clogged again, help",
            "The toilet won't flush properly. What can I do?"])
        self.lands("home.plumbing.overflowing_toilet", ["Help, my toilet is overflowing!"])

    def test_drains_and_faucets(self):
        self.lands("home.plumbing.slow_drain", [
            "My kitchen sink is clogged. What should I do?", "How do I unclog a shower drain full of hair?"])
        self.lands("home.plumbing.slow_drain_slowly", [
            "My bathroom sink drains slowly. Any tips?",
            "The kitchen sink is draining really slowly. What can I do before calling a plumber?",
            "Water goes down my tub drain so slow lately"])
        self.lands("home.plumbing.dripping_faucet", [
            "My bathroom faucet won't stop dripping. Is that something I can fix myself?",
            "how to fix a leaky tap in the kitchen"])
        self.lands("home.plumbing.low_pressure", [
            "There's low water pressure in my shower. What could be causing it?",
            "Why is the water pressure in my kitchen faucet so weak?"])
        self.lands("home.plumbing.leak_under_sink", ["I just noticed a small leak under my kitchen sink. What should I do?"])
        self.lands("home.plumbing.drain_smell", ["My kitchen sink drain smells bad. What should I do?"])
        self.lands("home.plumbing.garbage_disposal", ["My garbage disposal is humming but not spinning. What do I do?"])

    def test_hot_water_and_pipes(self):
        self.lands("home.plumbing.water_heater", ["My water heater isn't getting hot enough. Any ideas?"])
        self.lands("home.plumbing.no_hot_water", ["We keep running out of hot water in the morning. Why?"])
        self.lands("home.plumbing.shut_off_valve", ["Where is the main water shut-off valve usually located in a house?"])
        self.lands("home.plumbing.prevent_frozen_pipes", ["How do I keep my pipes from freezing in winter?"])
        self.lands("home.plumbing.thaw_frozen_pipes", ["I think my pipes are frozen. How do I thaw them?"])

    # ---- repairs ----
    def test_repairs(self):
        self.lands("home.repair.drywall_hole", [
            "What's the best way to patch a small hole in drywall?", "How do I fill nail holes before I move out?"])
        self.lands("home.repair.squeaky_door", ["How do I fix a squeaky door hinge?", "my bedroom door creaks every time"])
        self.lands("home.repair.sticking_drawer", ["How do I fix a drawer that keeps sticking?"])
        self.lands("home.repair.cabinet_door", ["A cabinet door in my kitchen is sagging. How can I fix it?"])
        self.lands("home.repair.dead_outlet", [
            "One of the outlets in my bedroom stopped working. What should I check?",
            "the power socket in my kitchen is dead"])
        self.lands("home.repair.circuit_breaker", [
            "How do I reset a tripped circuit breaker?", "The breaker keeps tripping when I run the microwave"])
        self.lands("home.repair.gutters", ["How do I clean my gutters safely?"])

    # ---- heating and cooling ----
    def test_heating_and_cooling(self):
        self.lands("home.climate.keep_cool", [
            "Any ideas for keeping the house cool without AC?", "my apartment is so hot in summer, how do I cool it down"])
        self.lands("home.climate.uneven_rooms", ["My upstairs bedrooms are always hotter than the rest of the house."])
        self.lands("home.climate.hvac_filter", ["How often should I change my furnace filter?"])
        self.lands("home.climate.ac_not_cooling", [
            "My air conditioner is running but not blowing cold air. What should I check?"])
        self.lands("home.climate.drafts", ["There's a cold draft coming from my windows. How can I stop it?"])
        self.lands("home.climate.ceiling_fan_direction", [
            "Should I use a ceiling fan in the winter?", "which way should my ceiling fan spin in summer"])
        self.lands("home.climate.dry_air", ["Our house feels really dry in the winter. What can we do about it?"])
        self.lands("home.climate.space_heater_safety", ["Is it safe to leave a space heater on overnight?"])
        self.lands("home.climate.radiator", ["How do I bleed a radiator?", "My radiator is cold at the top"])
        self.lands("home.climate.thermostat_setting", ["What temperature should I set my thermostat to in winter?"])

    # ---- cleaning ----
    def test_cleaning(self):
        self.lands("home.clean.spring_cleaning", ["Any tips for spring cleaning?"])
        self.lands("home.clean.grout", ["How do I get my bathroom grout white again?"])
        self.lands("home.clean.hard_water", [
            "How do I remove soap scum from my bathtub?", "What's the best way to clean a glass shower door?"])
        self.lands("home.clean.stainless_steel", ["My stainless steel fridge is covered in fingerprints. How do I clean it?"])
        self.lands("home.clean.windows", ["What's the easiest way to clean windows without streaks?"])
        self.lands("home.clean.carpet_deep", ["I want to deep clean my carpets. Should I rent a machine or hire someone?"])
        self.lands("home.clean.carpet_stain", ["I spilled red wine on the carpet! How do I get it out?"])
        self.lands("home.clean.wood_floors", ["How do I clean hardwood floors without damaging them?"])
        self.lands("home.clean.microwave", ["How do I clean a microwave quickly?"])
        self.lands("home.clean.ceiling_fan", ["What's the best way to dust ceiling fans?"])
        self.lands("home.clean.bathroom", ["I hate cleaning the bathroom. How can I make it faster?"])
        self.lands("home.clean.busy_house", ["How can I keep my house clean with two dogs and a toddler?"])
        self.lands("home.clean.pet_hair", ["How do I get dog hair off my couch?"])

    # ---- odors and mold ----
    def test_odors_and_mold(self):
        self.lands("home.odor.musty", ["My basement smells musty. How do I get rid of the smell?",
                                       "How do I stop my closet from smelling damp?"])
        self.lands("home.mold.remove", ["There's black mold on my bathroom ceiling. How do I clean it?"])
        self.lands("home.mold.condensation", ["There's condensation on my windows every morning. Is that a problem?"])
        self.lands("home.odor.smell_nice", ["How can I make my house smell nice naturally?"])
        self.lands("home.odor.smoke", ["How do I get rid of the smell of cigarette smoke in an apartment?"])
        self.lands("home.odor.pet", ["My couch smells like dog. How can I freshen it up?"])
        self.lands("home.odor.washer", ["Why does my washing machine smell like mildew?"])
        self.lands("home.odor.fridge", ["Something in my fridge stinks even after I threw out the leftovers"])
        self.lands("home.odor.trash_can", ["My trash can stinks even after I empty it. Any tips?"])

    # ---- organizing ----
    def test_organizing(self):
        self.lands("home.organize.closet", ["My closet is a total mess. How should I organize it?"])
        self.lands("home.organize.kitchen", ["How can I organize my kitchen cabinets better?"])
        self.lands("home.organize.garage", ["I have too much stuff in my garage. Where do I start?"])
        self.lands("home.organize.toys", ["What's a good way to organize kids' toys?"])
        self.lands("home.organize.pantry", ["How do I organize a small pantry?"])
        self.lands("home.organize.sentimental", ["I want to declutter but I get attached to things. Any advice?"])
        self.lands("home.organize.small_room_storage", ["How can I make more storage space in a small bedroom?"])
        self.lands("home.organize.paperwork", ["How do I keep paperwork and mail from piling up?"])
        self.lands("home.organize.junk_drawer", ["Any tips for organizing a junk drawer?"])
        self.lands("home.organize.finished", ["I finally finished organizing my garage this weekend."])

    # ---- renting and moving ----
    def test_renting_and_moving(self):
        self.lands("home.renting.viewing", ["What should I look for when touring an apartment?"])
        self.lands("home.renting.deposit", ["How do I get my security deposit back when I move out?"])
        self.lands("home.renting.landlord_repairs", ["My landlord won't fix the heating. What can I do?"])
        self.lands("home.renting.insurance", ["Should I get renters insurance?"])
        self.lands("home.renting.decorate", ["How can I decorate a rental without losing my deposit?"])
        self.lands("home.renting.lease_questions", ["What questions should I ask a landlord before signing a lease?"])
        self.lands("home.moving.pack_fragile", ["What's the best way to pack fragile items for a move?"])
        self.lands("home.moving.movers", ["How far in advance should I book movers?"])
        self.lands("home.moving.plan", ["I'm moving next month. How do I make it less stressful?"])
        self.lands("home.moving.first_days", ["What should I do on the first day in a new house?"])
        self.lands("home.moving.empty_place", ["We just moved into a new apartment and it's so empty."])
        self.lands("home.buying.first_home_news", ["I just bought my first house!"])

    # ---- decor and paint ----
    def test_decor(self):
        self.lands("home.decor.curtains", ["How do I choose curtains for my living room?"])
        self.lands("home.decor.curtain_height", ["How high should I hang my curtains?"])
        self.lands("home.decor.cozy", ["My living room feels cold and boring. How can I make it cozier?"])
        self.lands("home.decor.calm_bedroom", ["How can I make my bedroom more relaxing?"])
        self.lands("home.decor.look_bigger", ["What color should I paint a small room to make it look bigger?"])
        self.lands("home.decor.rug_size", ["What size rug should I get for my living room?"])
        self.lands("home.paint.primer", ["Do I need to prime before painting over a dark color?"])
        self.lands("home.paint.coats", ["How many coats of paint do I need?"])
        self.lands("home.decor.gray_sofa", ["What colors go well with a gray sofa?"])
        self.lands("home.decor.hang_art", ["How do I hang a picture so it's level?"])

    # ---- safety ----
    def test_safety(self):
        self.lands("home.safety.smoke_alarm", ["How often should I replace smoke detector batteries?"])
        self.lands("home.safety.co_alarm", ["Where should I put carbon monoxide detectors?"])
        self.lands("home.safety.emergency_kit", ["What should I keep in a home emergency kit?"])
        self.lands("home.safety.childproof", ["How can I baby-proof my house?"])
        self.lands("home.safety.fire_extinguisher", ["What's the right way to use a fire extinguisher?"])
        self.lands("home.safety.older_parents", ["How can I make my home safer for my elderly parents?"])
        self.lands("home.safety.mixing_cleaners", ["Is it safe to mix bleach and vinegar for cleaning?"])
        self.lands("home.safety.away", ["How do I keep my house safe while I'm on vacation?"])
        self.lands("home.safety.gas_smell", ["What should I do if I smell gas in my house?",
                                             "My kitchen smells like rotten eggs, is that a gas leak?"])
        self.lands("home.safety.grease_fire", ["What do I do if a pan catches fire on the stove?"])

    # ---- hosting, yard, bills ----
    def test_hosting(self):
        self.lands("home.host.guest_bathroom", ["What should I put in a guest bathroom?"])
        self.lands("home.host.quick_tidy", ["How can I quickly tidy up before guests arrive?"])
        self.lands("home.host.no_spare_room", ["We're having overnight guests but don't have a spare room. Any ideas?"])
        self.lands("home.host.welcoming", ["How do I make my home feel welcoming for guests?"])
        self.lands("home.host.housewarming", ["I'm throwing a housewarming party. Any tips?"])
        self.lands("home.host.housewarming_gift", ["What should I bring to a housewarming party?"])

    def test_yard(self):
        self.lands("home.yard.mowing", ["How often should I mow my lawn?"])
        self.lands("home.yard.brown_patches", ["My grass has brown patches. What's causing it?"])
        self.lands("home.yard.grass_seed", ["When is the best time to plant grass seed?"])
        self.lands("home.yard.weeds", ["How do I get rid of weeds without chemicals?"])
        self.lands("home.yard.watering", ["How often should I water my lawn in summer?"])
        self.lands("home.yard.winter_prep", ["What should I do in my yard to get ready for winter?"])
        self.lands("home.house.winter_prep", ["What should I do to get my house ready for fall?"])
        self.lands("home.yard.leaves", ["What's the fastest way to rake leaves?"])

    def test_bills(self):
        self.lands("home.bills.electricity", ["How can I lower my electricity bill?"])
        self.lands("home.bills.water", ["My water bill is really high this month. What could cause that?"])
        self.lands("home.bills.heating", ["How can I save money on my heating bill?"])
        self.lands("home.bills.household_costs", ["What are some ways to cut down on household expenses?"])
        self.lands("home.bills.standby_power", ["Does unplugging appliances really save electricity?"])
        self.lands("home.bills.maintenance_budget", ["How much should I budget for home maintenance each year?"])
        self.lands("home.bills.dishwasher_vs_hand", ["Is it cheaper to run the dishwasher or wash dishes by hand?"])
        self.lands("home.bills.typical_utilities", ["What's a normal monthly utility bill for an apartment?"])

    # ---- other senses of the same words ----
    def test_near_misses(self):
        self.avoids("home.", [
            "I'm running late for work, any tips for getting ready faster?", "My nose is running and I can't stop sneezing.",
            "How do I stop my phone battery from draining so fast?", "How do I get rid of mold on my bread?",
            "What is condensation in the water cycle?", "How do I pack a suitcase efficiently?",
            "My kitchen knives are dull. How do I sharpen them?", "Who is the prime minister of Canada?",
            "My car's air conditioner is blowing warm air. What's wrong?", "How do I keep my dog cool in summer?",
            "What temperature should I cook chicken to?", "How do I clean my laptop screen?",
            "How do I move on after a breakup?", "How do I organize my email inbox?",
            "What's the best way to store fresh herbs in the kitchen?", "How do I lower my phone bill?",
            "How do I patch a hole in my jeans?", "What is a draft in the NFL?",
            "Can you help me write a first draft of my essay?", "My lips are so dry in the winter. What helps?",
            "How many coats should I bring on a ski trip?", "What's the ideal temperature for a fish tank?",
            "How do I weed out bad job candidates?", "Is Taylor Swift touring this year?",
            "I need to run to the toilet all the time at night. Is that normal?"])

    def test_touring_a_home_is_not_live(self):
        c = ask("What should I look for when touring an apartment?")
        self.assertNotEqual(c.module, "live", c.text[:80])
        self.assertEqual(ask("Which bands are touring near me this summer?").module, "live")


if __name__ == "__main__":
    unittest.main()
