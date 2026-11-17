"""Home projects and rooms by aspect (pybot/modules/home_projects.py, tables in
pybot/knowledge/home_projects/; task #109). Invented messages: the ways people ask how long, how
much, what to buy, what to avoid and whether to hire someone for a job, and how to make a room
cozier, bigger, quieter or safer, plus near misses that must stay with other modules."""

import unittest

from pybot import Bot
from pybot.modules import home_projects as H

MOD = "home_projects"


def ask(msg):
    return Bot(seed=3).respond(msg)


class HomeProjectCellsTest(unittest.TestCase):
    def says(self, msg, note, *needles):
        c = ask(msg)
        self.assertEqual((c.module, c.note), (MOD, note), "%r -> %s %s: %s" % (msg, c.module, c.note, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)

    def not_ours(self, *msgs):
        for msg in msgs:
            c = ask(msg)
            self.assertNotEqual(c.module, MOD, "%r -> %s: %s" % (msg, c.note, c.text[:80]))

    def test_painting(self):
        self.says("How many hours does it take to repaint a small bedroom?", "paint_room.time", "in a day")
        self.says("Roughly how much would it cost to have someone paint our living room?", "paint_room.cost", "$400")
        self.says("What supplies should I buy before painting the walls in my hallway?", "paint_room.tools", "angled brush")
        self.says("We're painting the nursery next week. What mistakes should we avoid?", "paint_room.mistakes", "lap marks")
        self.says("Is painting a bedroom something I can do myself, or should I hire a painter?", "paint_room.diy",
                  "easiest DIY")
        self.says("I'm repainting my bedroom on a tight budget. Any tips?", "paint_room.budget", "mistint")
        self.says("What kind of paint works best on kitchen cupboards?", "paint_cabinets.which", "enamel")
        self.says("About how long does it take to paint kitchen cabinets?", "paint_cabinets.time", "cure")
        self.says("Do I have to sand an old dresser before painting it?", "paint_furniture.prep", "scuff-sand")
        self.says("What paint should I use on a wooden coffee table?", "paint_furniture.which", "Chalk paint")
        self.says("Can you paint over old wallpaper?", "paint_wallpaper.yesno", "primer")
        self.says("What's the best way to paint a ceiling?", "paint_ceiling.how", "extension pole")
        self.says("Any tips for painting a red brick fireplace white?", "paint_brick.how", "firebox")
        self.says("Which paint should I use for my front door?", "paint_door.which", "exterior")
        self.says("What's the best paint finish for a bathroom?", "paint_room.which", "semi-gloss")
        self.says("We're painting the guest bedroom. What finish should we use?", "paint_room.which", "eggshell")
        self.says("We're painting the nursery. Is the paint safe for a baby?", "paint_room.safety", "zero-VOC")
        self.says("I'm repainting our baby's room. What kind of paint is safe to use?", "paint_room.safety", "zero-VOC")
        self.says("I'm refinishing a wooden nightstand. What tools will I need?", "refinish_furniture.tools", "stripper")

    def test_walls_and_hanging(self):
        self.says("What do I need to put up floating shelves in my living room?", "hang_shelves.tools", "stud finder")
        self.says("What anchors should I use to hang shelves where there's no stud?", "hang_shelves.which", "toggle")
        self.says("How can I put up curtains in a rental without drilling holes?", "curtains.nodrill", "tension rod")
        self.says("How do I hang pictures without nails? I rent.", "hang_art.nodrill", "strips")
        self.says("What's the safest way to hang a big heavy mirror?", "hang_mirror.how", "stud")
        self.says("I want to put up a gallery wall above the couch. How should I lay it out?", "gallery_wall.how",
                  "kraft paper")
        self.says("How do you install roller blinds inside a window frame?", "blinds.how", "inside mount")
        self.says("How long does it take to strip wallpaper from a room?", "wallpaper_remove.time", "day")
        self.says("Is hanging peel and stick wallpaper a good DIY job for a beginner?", "wallpaper_hang.diy",
                  "beginner-friendly")
        self.says("What do I need to fix a few nail holes in the wall before moving out?", "drywall_patch.tools", "spackle")
        self.says("How long does it take to patch a hole in drywall?", "drywall_patch.time", "joint compound")
        self.says("Is putting up crown molding hard for a beginner to do?", "crown_molding.diy", "coped")
        self.says("How much does a board and batten accent wall cost to do yourself?", "board_batten.cost", "$100")

    def test_floors_kitchen_bath(self):
        self.says("What tools do I need to lay laminate flooring?", "vinyl_plank.tools", "tapping block")
        self.says("What should I avoid when installing luxury vinyl plank?", "vinyl_plank.mistakes", "expansion gap")
        self.says("How long does it take to refinish oak floors?", "refinish_floors.time", "polyurethane")
        self.says("We're replacing the flooring in our basement. What type should we get?", "flooring.which", "waterproof")
        self.says("Are peel and stick backsplash tiles worth it?", "peel_backsplash.worth", "renter")
        self.says("How much does it cost to have a tile backsplash put in?", "tile_backsplash.cost", "$1,000")
        self.says("What caulk should I use around the bathtub?", "recaulk.which", "silicone")
        self.says("The grout in our shower is crumbling. How do I regrout it?", "regrout.how", "grout saw")
        self.says("Can I swap out a ceiling light fixture myself, or do I need an electrician?", "light_fixture.diy",
                  "breaker")
        self.says("How do I replace an old kitchen faucet?", "replace_faucet.how", "supply lines")
        self.says("How long does a bathroom renovation usually take?", "bathroom_remodel.time", "weeks")
        self.says("We want to redo our kitchen on a budget. Any ideas?", "kitchen_remodel.budget", "keeping the layout")
        self.says("We're thinking of finishing the basement. How much does that usually cost?", "basement_finish.cost",
                  "square foot")
        self.says("How much does a raised garden bed cost to build?", "raised_bed.cost", "soil")
        self.says("What's the best wood for a raised vegetable bed?", "raised_bed.which", "Cedar")
        self.says("How often should a wood deck be resealed?", "deck_stain.often", "two to three years")
        self.says("Any tips for putting together an IKEA wardrobe?", "flatpack.how", "anti-tip")
        self.says("What are some easy DIY projects for beginners around the house?", "diy_projects.ideas", "raised garden")

    def test_more_jobs(self):
        self.says("We might take out the wall between our kitchen and dining room. What do we need to know?",
                  "remove_wall.plan", "load-bearing")
        self.says("Should we refinish our old kitchen cabinets or just replace them?", "kitchen_cabinets.choose",
                  "plywood")
        self.says("Would a kitchen island be a good idea in a narrow kitchen?", "kitchen_island.worth", "42 inches")
        self.says("We're thinking of turning the garage into a bedroom. How much does that cost?", "garage_convert.cost",
                  "$10,000")
        self.says("How do I build a paver patio?", "patio_build.how", "polymeric sand")
        self.says("Is swapping a light switch for a dimmer something I can do myself?", "switch_outlet.diy", "breaker")
        self.says("How long does it take to replace a toilet?", "replace_toilet.time", "two to three hours")
        self.says("How much does it cost to have a ceiling fan installed?", "ceiling_fan.cost", "electrician")
        self.says("Is it a good idea to paint the knotty pine paneling in our den?", "paint_paneling.worth", "primer")
        self.says("How can I soundproof the spare room so my son can play drums?", "soundproof_music.how", "Green Glue")
        self.says("We want to build a garden shed. What should we know first?", "shed.plan", "permit")
        self.says("We are remodeling our kitchen. What are some popular design ideas?", "kitchen_remodel.ideas", "two-tone")
        self.says("We're ripping out the carpet in our bedroom. What should we replace it with?", "flooring.which", "cork")
        self.says("How high should I hang a mirror over the bathroom sink?", "hang_mirror.height", "15 to 25 cm")
        self.says("How do I turn my attic into a bedroom?", "attic_convert.how", "headroom")

    def test_renovations(self):
        self.says("We're about to renovate our first house. Where do we even begin?", "home_renovation.how", "structural")
        self.says("Which home improvements pay off the most when you sell?", "home_renovation.value", "front door")
        self.says("Any tips for renovating a house on a tight budget?", "home_renovation.budget", "open-box")
        self.says("What mistakes do people make when they remodel a home?", "home_renovation.mistakes", "contingency")
        self.says("How long does it take to renovate a whole house?", "home_renovation.time", "months")
        self.says("Is it possible to renovate a home while living in it? Any tips?", "home_renovation.living", "phases")
        self.says("What are some quick home improvements I can do in a weekend?", "home_renovation.ideas", "cabinet hardware")
        self.says("We want to build an addition onto our house. How much does that cost?", "home_addition.cost",
                  "square foot")
        self.not_ours("Should I do my own home improvements or hire a pro?",
                      "What home improvements make a house more energy efficient?",
                      "Where is the nearest home improvement store?",
                      "Can I deduct home improvements on my taxes?",
                      "What are your favorite home renovation TV shows?",
                      "We're remodeling the house. Which rooms are worth doing first?")

    def test_rooms(self):
        self.says("How can I make our guest bedroom feel more welcoming?", "guest_room.cozy", "Wi-Fi")
        self.says("Any ideas to make a tiny bathroom feel bigger?", "bathroom.bigger", "floating vanity")
        self.says("I need more storage in my small kitchen. What can I do?", "kitchen.storage", "magnetic knife strip")
        self.says("Our upstairs neighbors are so loud. How can I make my bedroom quieter?", "bedroom.quiet", "door sweep")
        self.says("How can I soundproof my home office for video calls?", "home_office.quiet", "acoustic panels")
        self.says("How do I make my rental kitchen look nicer without upsetting my landlord?", "kitchen.renter",
                  "peel-and-stick")
        self.says("Our basement feels like a dungeon and so dark. How do we brighten it up?", "basement.brighter",
                  "joists")
        self.says("My two daughters will be sharing a room. How should I set it up?", "shared_room.shared", "bunk")
        self.says("How can I make my patio more private from the neighbors?", "outdoor.private", "privacy screen")
        self.says("How can I make my tiny balcony cozy?", "outdoor.cozy", "string lights")
        self.says("How do I make my house kid-friendly?", "whole_home.kids", "anchor")
        self.says("How can I make my living room pet-friendly?", "living_room.pets", "performance fabric")
        self.says("Any tips for making my studio apartment feel less cramped?", "apartment.bigger", "zones")
        self.says("I'm decorating a nursery for our first baby. What are some ideas?", "nursery.decorate", "palette")
        self.says("How can I turn my bathroom into a spa-like retreat?", "bathroom.calm", "eucalyptus")
        self.says("My walk-in closet is small. How do I make the most of the space?", "closet.bigger", "second rod")
        self.says("How can I make my entryway more inviting?", "entryway.cozy", "mirror")
        self.says("How can I make my small kitchen more functional?", "kitchen.functional", "zones")
        self.says("How can we get more privacy in our backyard?", "yard.private", "arborvitae")
        self.says("We need to make our bathroom wheelchair accessible. Where do we start?", "bathroom.accessible",
                  "grab bars")
        self.says("How do I make our laundry room more efficient?", "laundry_room.functional", "sorting hamper")
        self.says("Our long hallway looks so boring. How can we decorate it?", "entryway.cozy", "runner")
        self.says("Any ideas for styling a fireplace mantel?", "mantel.decorate", "groups of three")
        self.says("My teenager's bedroom still looks like a kid's room. How can we make it more grown-up?",
                  "kids_room.update", "accent wall")
        self.says("I'm looking for an easy weekend project to spruce up my home. Any ideas?", "diy_projects.ideas",
                  "cabinet hardware")

    def test_defers_to_knowledge_entries(self):
        # These asks already have an entry written for them; the module stays out.
        self.not_ours("How do I hang floating shelves?",
                      "How should I paint my kitchen cabinets?",
                      "How do I recaulk a bathtub?",
                      "How much does a kitchen remodel usually cost?",
                      "How do I organize my closet? It's a disaster.",
                      "Is wallpaper a good idea in a small bathroom?",
                      "How can I make my small kitchen feel bigger?",
                      "How can I make my small apartment feel more spacious?",
                      "We need new flooring for the house. What are our options?",
                      "How do I hang curtains at the right height?",
                      "How long does it take to install a ceiling fan myself? Is it safe to do?",
                      "We're painting the nursery. What kind of paint should we use for the crib?",
                      "I'm renting and want to decorate without losing my deposit. Any tips?",
                      "How do I build a raised garden bed?",
                      "How many gallons of paint do I need for a bedroom?",
                      "I'm setting up a home office. How can I make it more comfortable to work in?",
                      "How can I make my small living room look bigger?",
                      "I'm painting my bedroom. Which colors are the most calming?")

    def test_near_misses(self):
        self.not_ours("I'd like to learn to paint landscapes in watercolor. What do I need?",
                      "How do I paint a mural on my son's bedroom wall?",
                      "What's the best way to paint my car?",
                      "How long does it take to paint a portrait?",
                      "How long does vinyl plank flooring last?",
                      "How can I make my bedroom darker for better sleep?",
                      "My kids keep fighting over their shared room. What should I do?",
                      "What are the best plants for a shady balcony?",
                      "How do I make a deck of cards last longer?",
                      "Is a balcony cabin worth it on a cruise?",
                      "How do I fix a flat tire on my bike?",
                      "Can I use the airport lounge with an economy ticket?",
                      "How do I build a PC for gaming?",
                      "What's the shelf life of canned beans?",
                      "I'm painting my living room. What color curtains go with sage green walls?",
                      "How long should I wait between coats when painting my bedroom?",
                      "How do I hang Christmas lights on my porch?",
                      "How do I deal with office politics at work?",
                      "How do I climb a rock wall at the gym?",
                      "What is the Earth's mantle made of?",
                      "How do I switch careers at 40?",
                      "My dog sheds a lot. How do I keep up with it?")

    def test_rows_and_cells(self):
        projects, rooms = H._load()
        ids = [r["id"] for r in projects + rooms]
        self.assertEqual(len(ids), len(set(ids)))
        for r in projects + rooms:
            for key, cell in r.items():
                if key.startswith("_") or key in ("id", "names", "not", "words") or not cell:
                    continue
                for text in [t for _, t in cell if t] if isinstance(cell, list) else [cell]:
                    self.assertTrue(120 <= len(text) <= 450, "%s.%s is %d chars" % (r["id"], key, len(text)))


if __name__ == "__main__":
    unittest.main()
