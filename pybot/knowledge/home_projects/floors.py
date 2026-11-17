"""Floor jobs for pybot/modules/home_projects.py: vinyl plank and laminate, tile, refinishing hardwood,
and new flooring of any kind. The narrow rows come first. Prices are rough US figures."""

DONE = " (\\w+ ){0,2}(installed|put in|put up|fitted|replaced|redone|laid|done)"  # "have a ceiling fan installed", "get the floors done"

LAY = (r"(install|installing|installed|lay|laying|put down|putting down|put in|putting in|replace|replacing|redo|redoing"
       r"|fit|fitting|change|changing|get|getting|add|adding|new|switch to|switching to|go with)")
NOT_FLOOR = [r"floor (lamps?|plans?|mats?|cushions?|pillows?|rugs?|length|space|exercises?|routine)",
             r"(gym|dance|stock|factory|sales|show|ocean|forest|pelvic|trading) floors?",
             r"(first|second|third|ground|top|upper|lower|bottom|main) floor", r"on the floor", r"countertops?",
             r"counters?", r"worktops?", r"cabinets?"]

PICKS = ("Pick by room: waterproof luxury vinyl plank or porcelain tile for kitchens, bathrooms and basements, hardwood "
         "or engineered wood for living areas, and carpet for bedrooms if you want warmth underfoot. Laminate is the "
         "budget wood look for dry rooms, and vinyl plank is the most forgiving with kids and pets.")
CARPET_SWAP = ("Popular swaps for bedroom carpet are engineered hardwood or laminate, which look like wood and work with a "
               "big area rug for warmth, luxury vinyl plank, which is quiet, soft-ish and waterproof, and cork, which is "
               "warm and springy underfoot. Hardwood under old carpet is worth checking for first, since refinishing it "
               "costs less than a new floor.")

PROJECTS = [
    {"id": "vinyl_plank",
     "names": [LAY + r" ~(vinyl plank|vinyl planks|luxury vinyl|lvp|lvt|vinyl flooring|vinyl floors?|laminate|laminate "
               r"flooring|laminate floors?|floating floors?|click lock floor\w*|click floor\w*)",
               r"(vinyl plank|luxury vinyl|lvp|laminate) (floor\w*|planks?)",
               r"(vinyl plank|luxury vinyl|lvp|laminate)( floor\w*)?" + DONE],
     "not": NOT_FLOOR,
     "words": "floor floors flooring plank planks vinyl laminate lvp subfloor room boards",
     "how": "Let the planks sit in the room for 48 hours, then make sure the subfloor is clean, dry and flat, and lay "
            "underlayment if the planks don't have it attached. Start along the longest straight wall with 6 to 10 mm "
            "(1/4 to 3/8 inch) spacers for the expansion gap, click each row together, and stagger the end joints by "
            "at least 15 to 20 cm (6 to 8 inches). Cover the gap with baseboard or quarter round.",
     "tools": "A utility knife and straightedge (vinyl plank scores and snaps), a tapping block, a pull bar, a rubber "
              "mallet, spacers, a tape measure, a speed square, a jamb saw or oscillating tool to undercut door frames, "
              "knee pads, and underlayment if it isn't attached. Laminate needs a saw, like a miter saw or jigsaw, "
              "instead of a knife.",
     "time": "A DIYer can usually lay a 12 by 12 foot bedroom, about 150 square feet, in a day once the old floor is "
             "up, and an open living area in a weekend. Add time for pulling up old flooring, leveling low spots, "
             "undercutting door frames and refitting baseboards.",
     "cost": "Vinyl plank and laminate cost about $2 to $5 a square foot for the material, so doing a 150 square foot "
             "room yourself runs roughly $300 to $900 with underlayment and trim. Professional installation usually "
             "adds $2 to $5 a square foot, more if the old floor has to come out or the subfloor needs leveling.",
     "mistakes": "Skipping the acclimation, laying over an uneven or dirty subfloor, forgetting the expansion gap at "
                 "the walls, lining up end joints instead of staggering them, and nailing baseboards into the floor "
                 "instead of the wall. Open several boxes and mix the planks so repeated patterns don't sit side by "
                 "side.",
     "diy": "Vinyl plank and laminate are the most DIY-friendly floors: the boards click together and float over the "
            "subfloor with no glue or nails, and a handy beginner can do a bedroom in a day or a weekend. Hire a pro "
            "if the subfloor is uneven or damaged, for big open areas with lots of doorways, or for stairs, which are "
            "slow and fiddly."},

    {"id": "tile_floor",
     "names": [r"(tile|tiling|retile|re tile) ~(floor|floors|bathroom|kitchen|shower|walls?|entryway|laundry room|mudroom)",
               LAY + r" ~(tiles?|tile floor\w*|tile flooring|ceramic tiles?|porcelain tiles?|floor tiles?)",
               r"(tile|tiled|tiling) floor\w*"],
     "not": NOT_FLOOR + [r"backsplash\w*", r"peel and stick", r"(roof|carpet|ceiling) tiles?", r"mahjong", r"scrabble",
                         r"rummikub", r"game", r"clean\w*", r"grout"],
     "words": "tile tiles tiling floor floors bathroom kitchen grout thinset mortar backer board subfloor",
     "how": "Make sure the floor is solid and flat, and screw cement backer board or an uncoupling membrane over a "
            "wood subfloor. Snap center lines and dry-lay the tiles so cut pieces end up at the edges, then spread "
            "thin-set with a notched trowel a small section at a time and set the tiles with spacers, checking they "
            "sit level. After 24 hours, grout, wipe the haze with a damp sponge, and seal cement grout once it cures.",
     "tools": "A notched trowel, thin-set mortar, tile spacers or a leveling system, a long level, a tape measure and "
              "chalk line, a wet saw or manual tile cutter, tile nippers, knee pads, a grout float, sponges and "
              "buckets, grout and sealer. Over a wood subfloor, add cement backer board and screws or an uncoupling "
              "membrane such as Schluter Ditra.",
     "time": "A small bathroom floor usually takes a DIYer two to four days: a day for prep and backer board, a day "
             "to set the tile, then 24 hours before grouting, and sealing once the grout has cured. A pro often "
             "finishes in one or two days.",
     "cost": "Ceramic or porcelain tile runs about $2 to $10 a square foot, plus $1 to $3 for thin-set, grout and "
             "backer board, so a 50 square foot bathroom floor costs a few hundred dollars to do yourself. "
             "Professional installation usually comes to $10 to $25 a square foot including labor, more for stone "
             "or intricate patterns.",
     "mistakes": "Tiling over a floor that flexes or isn't flat, so tiles crack or rock, skipping the backer board or "
                 "membrane, spreading too little thin-set and leaving hollow spots, and not planning the layout, so "
                 "thin slivers end up at a doorway. Don't walk on the tile or grout it before the thin-set has set, "
                 "usually 24 hours.",
     "diy": "A small bathroom or laundry floor is a good first tiling job if you're patient and the floor is solid. "
            "Large tiles over about 60 cm (24 inches), natural stone, heated floors and big open areas are harder to "
            "keep flat and are worth a pro. Rent a wet saw for porcelain, and plan the layout before you mix any "
            "thin-set."},

    {"id": "refinish_floors",
     "names": [r"(refinish|refinishing|refinished|sand|sanding|resand|resanding|recoat|recoating|restore|restoring|redo"
               r"|redoing|restain|restaining|re stain|screen|screening|buff|buffing) ~(hardwood|wood|wooden|oak|parquet"
               r"|pine) (floor|floors|flooring)", r"(hardwood|wood|wooden|oak|parquet) (floor|floors|flooring) (\w+ ){0,3}"
               r"(refinish\w*|sand\w*|restor\w*|recoat\w*)", r"floor refinishing", r"refinish\w* (the |my |our )?floors?"],
     "not": [r"scratch\w*", r"clean\w*", r"mop\w*", r"dents?"],
     "words": "floor floors hardwood wood oak finish stain polyurethane",
     "how": "Empty the room, sink any raised nail heads and rent a drum or orbital floor sander. Sand in three passes "
            "along the grain, about 36 or 40 grit, then 60, then 80 to 100, edge the borders with an edger, and "
            "vacuum and tack up all the dust. Stain if you want a new color, then apply three coats of polyurethane, "
            "buffing lightly between coats. If the finish is only dull, a screen and recoat skips the sanding.",
     "diy": "It's doable, but it's one of the harder DIY jobs: a rented drum sander can gouge the floor in seconds if "
            "you pause, so practice somewhere hidden or use a more forgiving orbital sander. Hire a pro, typically "
            "$3 to $8 a square foot, for thin engineered wood, deep damage, or when you want a flawless finish.",
     "time": "Plan on three to five days for a room: a day to sand and edge, a day for stain, and a day or two for "
             "three coats of finish. Water-based polyurethane allows two or three coats a day and light foot traffic "
             "after 24 hours; oil-based needs about a day per coat. Wait about a week before putting rugs back.",
     "cost": "Doing it yourself costs roughly $1 to $2 a square foot: a drum sander and edger rent for about $60 to "
             "$100 a day each, plus sandpaper, stain and polyurethane. Professional refinishing usually runs $3 to $8 "
             "a square foot, about $1,000 to $2,500 for a 300 square foot room, and a screen and recoat costs about "
             "a third of that."},

    {"id": "flooring",
     "names": [LAY + r" ~(flooring|floors|floor)", r"(flooring|floor) (installation|replacement|project)",
               r"(replace|replacing|rip|ripping|pull|pulling|tear|tearing|get rid of|getting rid of) (out |up )?~(carpet"
               r"|carpets|carpeting)", r"(new )?(floors|flooring)" + DONE],
     "not": NOT_FLOOR + [r"(tile|tiles|vinyl|laminate|hardwood|carpet|wood) (\w+ )?(floor|floors|flooring)"],
     "words": "floor floors flooring room house carpet carpets carpeting",
     "which": [(r"carpet\w*", CARPET_SWAP), ("", PICKS)],
     "ideas": [(r"carpet\w*", CARPET_SWAP), ("", "")],  # flooring options in general: the examples list row
     "diy": "It depends on the type: click-together vinyl plank and laminate are the most DIY-friendly floors, tile is "
            "a moderate project that rewards patience, and nail-down hardwood, glue-down floors and carpet are best "
            "left to installers. Hire a pro too if the subfloor is uneven, damaged or squeaky, since that has to be "
            "fixed first.",
     "cost": "Roughly, installed: carpet $3 to $7 a square foot, laminate and vinyl plank $4 to $9, ceramic or "
             "porcelain tile $8 to $20, and hardwood $8 to $15 or more. Taking up the old floor and leveling the "
             "subfloor add $1 to $3 a square foot, and laying vinyl or laminate yourself saves about half.",
     "time": "Installers usually finish a single room in a day and a whole floor of a house in two to five days; tile "
             "takes longer because the mortar and grout need to cure. Doing it yourself, plan a weekend per room for "
             "vinyl plank or laminate, plus a day if the old flooring has to come out."},
]
