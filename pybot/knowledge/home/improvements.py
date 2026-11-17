"""Home improvement asks in the pool's shape ("I'm planning to paint my bedroom. <ask>?", task #49): how much
paint, which paint for which room, exterior painting weather, laying laminate and tile yourself, hanging
shelves, what kitchen and bathroom remodels cost and where to start, a bathroom refresh without a remodel,
wallpaper (a good idea, removing it) and front door materials."""

_WET_ROOMS = ["bathroom", "bathrooms", "kitchen", "kitchens"]
_REMODEL = ["remodel*", "renovat*", "redo", "redoing", "makeover", "gut", "overhaul"]


def _room_answer(kitchen, bathroom):
    """An answer that picks the kitchen or the bathroom text by what the message names."""
    def answer(turn, ctx):
        words = set(turn.text.split(" "))
        return kitchen if ("kitchen" in words or "kitchens" in words) else bathroom
    return answer


_COST = _room_answer(
    "In the US, a minor kitchen refresh with paint, hardware, new counters and appliances often costs $15,000 "
    "to $30,000, a full mid-range remodel about $30,000 to $80,000, and a high-end one $100,000 or more. "
    "Cabinets usually take the biggest share, around a third of the budget, and keeping the plumbing and layout "
    "where they are saves the most. Keep 10 to 20 percent extra for surprises.",
    "In the US, a basic bathroom remodel usually runs about $6,000 to $15,000, a mid-range one with new tile, "
    "vanity and fixtures $15,000 to $30,000, and a high-end one $30,000 or more. Labor is often half the cost, "
    "and moving plumbing adds a lot, so keeping the layout saves the most. Set aside 10 to 20 percent extra for "
    "surprises like rot or old wiring.")

_START = _room_answer(
    "Start with a budget and a list of what doesn't work in your kitchen now, then decide whether you'll keep "
    "the layout, which saves a lot, or move plumbing and walls. Plan the path between sink, stove and fridge, "
    "choose cabinets early since they drive the cost and the lead time, and get three quotes from licensed "
    "contractors. Keep 10 to 20 percent extra for surprises.",
    "Start with a budget and a list of what bothers you about the bathroom now, then decide whether the toilet, "
    "shower and sink stay where they are, which saves a lot. Choose the big pieces first (shower or tub, vanity "
    "and tile), check whether the work needs a permit, plan a good exhaust fan, and get three quotes from "
    "licensed contractors. Keep 10 to 20 percent extra for surprises.")

ENTRIES = [
    {"id": "home.improve.paint_quantity",
     "any": ["how much paint", "how many gallons", "how many cans of paint", "how many tins of paint",
             "how many litres of paint", "how many liters of paint", "amount of paint", "paint will i need",
             "paint do i need", "paint should i buy", "enough paint", "gallons of paint", "litres of paint",
             "liters of paint", "cans of paint"],
     "not": ["art", "canvas", "painting class", "acrylic paint*", "watercolor*", "oil paint*", "model*", "miniature*",
             "car", "nail*", "face paint*", "body paint*", "mural", "kids craft*"],
     "answers": ["One gallon (3.8 L) of paint covers about 350 to 400 square feet (32 to 37 square meters), and most "
                 "walls need two coats. Add up each wall's width times its height, subtract about 20 square feet "
                 "per door and 15 per window, double it for two coats, then divide by 350. A typical 12 by 12-foot "
                 "bedroom with 8-foot ceilings needs about 2 gallons for the walls, plus a quart for the trim."]},
    {"id": "home.improve.paint_wet_rooms",
     "any": ["paint"],
     "also": [_WET_ROOMS + ["laundry room", "mudroom"],
              ["what type", "what kind", "which type", "which kind", "type of paint", "kind of paint", "finish",
               "sheen", "best paint", "what paint", "which paint", "should i use", "gloss", "semi gloss", "satin",
               "eggshell", "matte", "flat"]],
     "not": ["cabinet*", "tile*", "tub", "bathtub", "countertop*", "art", "canvas", "spray paint", "chalk paint",
             "color", "colour", "colors", "colours", "how much", "how many", "appliance*", "fridge"],
     "answers": ["Kitchens and bathrooms need a washable, moisture-resistant paint: satin or semi-gloss acrylic "
                 "latex, ideally one labeled for kitchens and baths with a mildew-resistant additive, which wipes "
                 "clean of grease and stands up to steam. Flat or matte paint marks and stains easily there. Use "
                 "semi-gloss on trim and doors, and keep the fan running for a few days while it cures."]},
    {"id": "home.improve.paint_dry_rooms",
     "any": ["paint"],
     "also": [["bedroom", "bedrooms", "living room", "dining room", "family room", "hallway", "walls", "ceiling",
               "ceilings", "nursery", "office"],
              ["finish", "sheen", "what type", "what kind", "which type", "which kind", "type of paint",
               "kind of paint", "best paint", "flat or", "matte or", "eggshell or", "satin or", "which paint",
               "what paint"]],
     "not": _WET_ROOMS + ["cabinet*", "trim", "art", "canvas", "spray paint", "chalk paint", "color", "colour",
                          "colors", "colours", "how much", "how many", "furniture", "dresser"],
     "answers": ["For bedrooms and living rooms, eggshell is the best all-round finish: soft and low-sheen but more "
                 "washable than flat. Matte or flat hides wall flaws best and suits ceilings and quiet rooms, satin "
                 "is tougher for hallways and kids' rooms, and semi-gloss is for trim, doors and bathrooms. A good "
                 "acrylic latex paint covers well in two coats."]},
    {"id": "home.improve.exterior_paint",
     "any": ["paint the exterior", "paint my house exterior", "paint the house", "painting the house",
             "exterior paint*", "paint the outside", "painting the outside", "paint my house", "painting my house",
             "exterior of my house", "exterior of the house", "outside of my house", "outside of the house",
             "house exterior", "paint the siding", "painting the siding", "paint siding", "paint the trim outside"],
     "also": [["when", "best time", "time of year", "season", "weather", "temperature", "how long", "rain", "month",
               "summer", "spring", "fall", "autumn", "cold", "hot"]],
     "not": ["inside", "interior", "rooms", "bedroom", "living room", "kitchen", "color*", "colour*", "cost*",
             "how much"],
     "answers": ["Paint the outside in late spring, early summer or early autumn, on dry, mild days between about "
                 "10 and 30 C (50 and 90 F) with no rain forecast for 24 to 48 hours. Start once the morning dew "
                 "has dried, follow the shade around the house so you're never painting a wall in hot direct sun, "
                 "and stop early enough for it to dry before the evening dew. Wash and scrape first, and prime bare "
                 "wood."]},
    {"id": "home.improve.laminate_diy",
     "any": ["laminate", "vinyl plank*", "luxury vinyl", "lvp", "click lock", "floating floor*"],
     "also": [["install*", "lay", "laying", "put down", "putting down", "myself", "diy", "do it yourself", "hard",
               "difficult", "easy", "how do i", "how to", "beginner*", "tools"]],
     "not": ["clean*", "mop*", "scratch*", "repair*", "vs", "versus", "or hardwood", "hardwood or", "or carpet",
             "or tile", "countertop*", "cost*", "how much", "lamination", "paper", "id card*"],
     "answers": ["Laminate and vinyl plank are among the easiest floors to lay yourself: most boards click together "
                 "and float over an underlay with no nails or glue, and a beginner can usually do a bedroom in a "
                 "weekend. Let the boards sit in the room for 48 hours, start along the longest straight wall, "
                 "leave an 8 to 10 mm (3/8-inch) expansion gap at every wall, and stagger the end joints by at "
                 "least 30 cm (12 inches). A saw, a tapping block, a pull bar and spacers are all you need."]},
    {"id": "home.improve.tile_diy",
     "any": ["tile", "tiles", "tiling", "retile", "re tile"],
     "also": [["myself", "diy", "do it yourself", "can i", "how do i", "how to", "hard", "difficult", "beginner*",
               "install*", "lay", "laying", "put down"],
              ["floor", "floors", "bathroom", "backsplash", "shower", "kitchen", "wall", "walls"]],
     "not": ["mahjong", "scrabble", "game*", "roof", "ceiling tile*", "clean*", "types of", "kinds of", "crack*",
             "broken", "loose", "regrout*", "grout is", "mold"],
     "answers": ["Yes, a small bathroom floor or a backsplash is a good first tiling job if you're patient. The keys "
                 "are a flat, solid base (cement backer board over a wood subfloor), a dry layout that starts from "
                 "the middle so cut tiles end up at the edges, the right trowel notch for your tile size, and "
                 "spacers for even joints. Use a manual cutter for straight cuts or rent a wet saw, and let the "
                 "thinset cure for 24 hours before grouting. Showers and big stone tiles are worth a pro."]},
    {"id": "home.improve.hang_shelves",
     "any": ["shelf", "shelves", "floating shelf", "floating shelves", "shelving", "wall shelf", "wall shelves"],
     "also": [["hang", "hanging", "mount", "mounting", "put up", "putting up", "install*", "attach*", "secure",
               "on the wall", "to the wall", "drywall", "studs", "brackets", "plaster"]],
     "not": ["shelf life", "food", "organiz*", "style*", "styling", "decorat*", "elf on the shelf", "bookcase*",
             "tip over", "anchor furniture", "types of", "kinds of", "closet rod"],
     "answers": ["Mark a level line, find the studs with a stud finder, and screw the brackets or mounting rail into "
                 "at least two studs. Where there's no stud, use wall anchors rated for the weight: plastic anchors "
                 "only for light decor, and toggle or snap-toggle bolts for books and dishes. Floating shelves need "
                 "their hidden bar screwed into studs to hold much at all."]},
    {"id": "home.improve.remodel_cost",
     "any": _REMODEL + ["update*", "upgrade*"],
     "also": [["cost", "costs", "how much", "price", "prices", "budget", "expensive", "cheap", "afford"],
              _WET_ROOMS],
     "not": ["save money", "on a budget", "budget friendly", "budget-friendly", "cheap ways", "cheaply", "without a",
             "add value", "value", "worth it", "roi", "return"],
     "answers": [_COST]},
    {"id": "home.improve.remodel_start",
     "any": _REMODEL,
     "also": [_WET_ROOMS,
              ["where should i start", "where do i start", "where to start", "how do i start", "first step*",
               "begin", "plan", "planning", "get started", "start", "starting", "steps", "advice", "tips"]],
     "not": ["cost", "costs", "how much", "price", "small kitchen", "dated", "add value", "worth it",
             "without a", "on a budget", "cheap*", "rooms should", "which room*", "what rooms"],
     "answers": [_START]},
    {"id": "home.improve.bathroom_refresh",
     "any": ["update my bathroom", "updating my bathroom", "update the bathroom", "refresh my bathroom",
             "refresh the bathroom", "bathroom makeover", "bathroom refresh", "bathroom update*",
             "spruce up my bathroom", "spruce up the bathroom", "freshen up my bathroom", "freshen up the bathroom",
             "bathroom on a budget", "cheap bathroom", "budget bathroom", "without a full remodel",
             "without remodeling", "without a remodel", "without renovating", "without a renovation",
             "on a budget", "small budget", "tight budget", "cheap", "cheaply", "affordable", "inexpensive"],
     "also": [["bathroom", "bathrooms"]],
     "answers": ["You can make a bathroom feel new without a remodel: paint the walls, swap the mirror and light "
                 "fixture, add a modern faucet, shower head and cabinet hardware, and regrout or recaulk around the "
                 "tub. A new shower curtain, matching towels, a bath mat and a plant finish it off, and "
                 "peel-and-stick floor tile or a reglazed tub are bigger but still cheap fixes."]},
    {"id": "home.improve.wallpaper_idea",
     "any": ["wallpaper*", "wall paper*"],
     "also": [["good idea", "bad idea", "should i", "worth it", "is it", "pros", "cons", "dated", "outdated",
               "trendy", "in style", "out of style", "thinking about", "thinking of", "considering", "tips"],
              ["bedroom", "living room", "bathroom", "room", "accent wall", "hallway", "nursery", "dining room",
               "kitchen", "home", "house", "walls", "wall"]],
     "not": ["phone", "iphone", "android", "lock screen", "home screen", "desktop", "computer", "laptop", "screen",
             "background", "app*", "remove", "removing", "strip*", "peel off", "take off", "types of", "kinds of"],
     "answers": ["Wallpaper is a great idea for an accent wall, like the one behind a bed or a sofa, where it adds "
                 "pattern and texture without overwhelming the room. Peel-and-stick paper is easy to put up and "
                 "take down, so it suits renters and first-timers, while non-woven paste-the-wall paper lasts "
                 "longer and looks more polished. Order 10 to 15 percent extra for pattern matching, and in a steamy "
                 "bathroom choose vinyl."]},
    {"id": "home.improve.wallpaper_remove",
     "any": ["remove wallpaper", "removing wallpaper", "take off wallpaper", "take down wallpaper",
             "strip wallpaper", "stripping wallpaper", "get wallpaper off", "wallpaper off", "old wallpaper",
             "peel off wallpaper", "remove the wallpaper", "remove old wallpaper", "removing the wallpaper",
             "strip the wallpaper", "wallpaper removal"],
     "not": ["phone", "screen", "desktop", "computer", "laptop", "iphone", "android"],
     "answers": ["Peel off whatever comes away dry first, since many modern papers strip in one piece. For the rest, "
                 "score the paper lightly, soak it with hot water and a splash of fabric softener or a wallpaper "
                 "remover (or use a rented steamer), wait 10 to 15 minutes, then scrape gently with a wide putty "
                 "knife so you don't gouge the drywall. Wash off the leftover glue before you paint."]},
    {"id": "home.improve.front_door",
     "any": ["front door*", "entry door*", "exterior door*", "entrance door*"],
     "also": [["material*", "made of", "wood or", "steel or", "fiberglass", "fibreglass", "types", "kinds",
               "options", "best", "which", "choose", "choosing", "replace*", "new"]],
     "not": ["color*", "colour*", "paint*", "lock*", "deadbolt*", "camera*", "doorbell*", "wreath*", "decor*", "mat",
             "mats", "knock*", "draft*", "stick*", "squeak*", "secur*", "answer the door", "package*", "porch",
             "front door of", "storm door*"],
     "answers": ["Front doors come in three main materials: fiberglass, the best all-rounder, which is "
                 "energy-efficient, low-maintenance and can look like wood; steel, the cheapest and strongest, with "
                 "an insulated core, though it dents and can rust if scratched; and solid wood, which is beautiful "
                 "and heavy but needs refinishing every few years and can warp. Look for an ENERGY STAR label and "
                 "good weatherstripping."]},
]
