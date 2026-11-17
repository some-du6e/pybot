"""Wall jobs for pybot/modules/home_projects.py: shelves, mirrors, gallery walls, art, curtains, blinds,
wallpaper, drywall patches and trim. Rows without a "how" leave the steps to the knowledge entries
that already give them (home.improve.hang_shelves, home.decor.hang_art, home.improve.wallpaper_remove)."""

HANG = (r"(hang|hangs|hanging|hung|put up|putting up|install|installing|installed|mount|mounting|mounted|attach"
        r"|attaching|secure|securing)")

PROJECTS = [
    {"id": "hang_mirror",
     "names": [HANG + r" ~(mirror|mirrors)"],
     "words": "mirror mirrors heavy wall walls plaster drywall holes hole drill drilling nails screws sink vanity dresser sofa couch bed headboard fireplace mantel console sideboard table",
     "how": "Never trust one nail with a heavy mirror: screw into a stud, or use two heavy-duty anchors such as "
            "snap-toggle bolts rated for at least twice its weight, which is usually printed on the back. A French "
            "cleat or two D-rings on two hooks keeps it level. Hang it with its center about 145 to 150 cm (57 to 60 "
            "inches) up, or 15 to 25 cm (6 to 10 inches) above a sink or dresser.",
     "height": "Hang a mirror so its center sits about 145 to 150 cm (57 to 60 inches) from the floor, or so the top "
               "third reflects faces at standing eye level. Over a sink, vanity or dresser, leave 15 to 25 cm (6 to 10 "
               "inches) between the furniture and the bottom of the frame, and center it on the piece below.",
     "nodrill": "Lean a big floor mirror against the wall with a small adhesive strip or furniture strap behind the "
                "top, or stand one on a dresser or mantel. Light, frameless mirrors under about 2 kg (5 lb) can go up "
                "with heavy-duty Command strips on smooth painted walls. Anything heavier needs screws, which leave "
                "small holes that are easy to fill when you move out."},

    {"id": "gallery_wall",
     "names": [r"gallery walls?", r"(picture|photo|frame) walls?", r"(group|cluster|collection|arrangement) of (frames"
               r"|pictures|photos|prints|art)", HANG + r" ~(several|multiple|lots of|a bunch of|a group of|a few|many) "
               r"(frames|pictures|photos|prints|posters)"],
     "words": "frames frame pictures photos art prints layout wall walls sink vanity dresser sofa couch bed headboard fireplace mantel console sideboard table",
     "how": "Lay the frames out on the floor first, or trace each one on kraft paper and tape the templates to the "
            "wall so you can shuffle the layout. Start with the largest piece at eye level, with its center about 145 "
            "cm (57 inches) up, keep 5 to 8 cm (2 to 3 inches) between frames and build outward. Matching frames or "
            "one shared color make a mix of art look planned.",
     "height": "Treat the whole group as one big picture: its center should sit about 145 cm (57 inches) from the floor, "
               "and over a sofa or console its lowest frames should be 20 to 25 cm (8 to 10 inches) above the furniture. "
               "Keep 5 to 8 cm (2 to 3 inches) between frames and make the group about two thirds the width of the "
               "furniture below.",
     "ideas": "Popular layouts are a tight grid of matching frames, a salon-style mix of sizes around one big "
              "centerpiece, a row lined up along the top or center of the frames above a sofa, and a staircase wall "
              "that rises with the steps. Mix art, family photos and a small mirror or textile, and keep one color "
              "thread so it looks planned."},

    {"id": "hang_art",
     "names": [HANG + r" ~(art|artwork|artworks|pictures?|photos?|photographs?|frames?|framed (\w+ )?prints?|prints?"
               r"|posters?|paintings?|canvas|canvases|wall art|wall decor|tapestry|tapestries)"],
     "not": [r"christmas", r"lights"],
     "words": "art artwork picture pictures photo photos frame frames poster posters print prints painting paintings "
              "wall walls holes hole drill drilling nails screws sink vanity dresser sofa couch bed headboard fireplace mantel console sideboard table",
     "how": "",  # home.decor.hang_art
     "height": "Hang art so its center sits about 145 to 150 cm (57 to 60 inches) from the floor, the average eye level "
               "galleries use. Over a sofa, bed or console, leave 20 to 25 cm (8 to 10 inches) between the furniture "
               "and the bottom of the frame, and pick a piece, or group, about two thirds as wide as the furniture.",
     "tools": "A hammer and picture hooks or nails cover most frames; use a drill and wall anchors, or a stud, for "
              "anything over about 9 kg (20 lb). Add a level, a tape measure, a pencil and painter's tape to mark the "
              "spot. D-rings and picture wire on the back make hanging easier.",
     "nodrill": "Command picture-hanging strips hold framed art up to about 7 kg (16 lb) a set on smooth, painted "
                "walls: wipe the spot with rubbing alcohol, press each strip for 30 seconds and wait an hour before "
                "hanging. Other no-hole options are leaning big pieces on a dresser, console or mantel, and adhesive "
                "hooks for light frames and posters."},

    {"id": "curtains",
     "names": [HANG + r" ~(curtains?|curtain rods?|drapes|drapery|draperies|curtain tracks?|curtain poles?)",
               r"curtain (rod|rods|pole|poles|track|tracks|brackets?)"],
     "not": [r"shower curtains?", r"stage", r"theat(er|re)"],
     "words": "curtain curtains rod rods drapes window windows bracket brackets panels holes hole drill drilling "
              "screws wall walls",
     "height": "",  # home.decor.curtain_height
     "how": "Mount the rod 10 to 15 cm (4 to 6 inches) above the window frame, or halfway to the ceiling, and 10 to "
            "25 cm (4 to 10 inches) past each side so open panels don't block the glass. Screw the brackets into "
            "studs or wall anchors, add a center bracket on rods longer than about 150 cm (60 inches), and choose "
            "panels that add up to 1.5 to 2 times the window width and just touch the floor.",
     "plan": "Decide what the curtains need to do first: blackout or thermal-lined panels for a bedroom, sheers or "
             "linen for soft daylight in a living room. Then measure: the rod goes 10 to 15 cm (4 to 6 inches) above "
             "the frame and 10 to 25 cm past each side, the panels should total 1.5 to 2 times the window width, and "
             "floor-length looks most finished. Match the rod's strength to the fabric's weight.",
     "nodrill": "Use a tension rod inside the window frame for light curtains, or no-drill brackets such as Kwik-Hang "
                "that tap onto the top of the window trim and hold a regular rod. Adhesive hooks can carry a light rod "
                "or café curtains, and magnetic rods work on steel doors. For heavy blackout curtains, screwed brackets "
                "are still the safest.",
     "tools": "You'll need a drill with bits, a stud finder or wall anchors, a tape measure, a level, a pencil, the rod "
              "with its brackets and screws, and a step ladder. A helper holding the rod while you check it's level "
              "makes it quicker.",
     "time": "About 20 to 40 minutes per window: measuring and marking, drilling and fixing two brackets (three on a "
             "wide window), then sliding the panels on and hanging the rod."},

    {"id": "blinds",
     "names": [r"(hang|hanging|hung|put up|putting up|install|installing|mount|mounting|fit|fitting|measure|measuring) "
               r"~(blinds|shades|roller blinds?|roman shades?|cellular shades?|honeycomb shades?|shutters|venetian blinds?)"],
     "not": [r"sun ?shades?", r"sunglasses", r"car", r"lamp ?shades?"],
     "words": "blinds blind shades shade window windows bracket brackets frame inside outside",
     "how": "Choose an inside mount, inside the window frame, which needs enough depth (usually 4 to 5 cm, about 1.5 "
            "to 2 inches), or an outside mount on the wall that overlaps the frame by 5 to 8 cm (2 to 3 inches) each "
            "side. Measure the width at the top, middle and bottom and use the narrowest for an inside mount. Mark "
            "and pre-drill the holes, screw the brackets in level and snap in the headrail.",
     "tools": "A drill with small bits, a screwdriver, a steel tape measure, a pencil, a level and a step ladder, plus "
              "the brackets and screws that come with the blinds. Add wall anchors if you mount outside the frame "
              "into drywall rather than wood.",
     "time": "Usually 15 to 30 minutes per window once you've done the first one, which takes longer while you work "
             "out the brackets and the spacing.",
     "diy": "Blinds are an easy DIY job: if you can measure carefully and use a drill, you can hang them. Big-box "
            "stores cut stock blinds to your width, and made-to-measure ones come with brackets and instructions. "
            "Pro installation is mostly worth it for motorized shades, very tall windows or a whole house of "
            "shutters."},

    {"id": "wallpaper_remove",
     "names": [r"(remove|removing|removed|strip|stripping|take off|taking off|take down|taking down|get rid of|getting rid"
               r" of|peel off|peeling off|scrape off|scraping off) ~(wallpaper|wall paper)",
               r"(wallpaper|wall paper) (\w+ ){0,2}(removal|off|down)"],
     "not": [r"(phone|computer|desktop|laptop|screen|iphone|android)"],
     "words": "wallpaper paper wall walls glue paste",
     "how": "",  # home.improve.wallpaper_remove
     "tools": "A scoring tool, a spray bottle or garden sprayer with hot water and a little fabric softener or a "
              "remover like DIF, a wide scraper, drop cloths and towels along the baseboards, and a sponge to wash off "
              "the old paste. For stubborn or painted-over paper, rent or buy a wallpaper steamer.",
     "time": "Most rooms take a day. Strippable paper can come off in a couple of hours, while old, layered or "
             "painted-over paper can take a weekend. Leave time afterwards to wash off the glue and let the walls dry "
             "before you prime and paint."},

    {"id": "wallpaper_hang",
     "names": [r"(hang|hanging|hung|put up|putting up|install|installing|apply|applying|put on|putting on) ~(wallpaper"
               r"|wall paper)", r"wallpaper(ing)? (an |a |my |the |our |one )?(\w+ )?(wall|room|bedroom|bathroom|nursery"
               r"|hallway|ceiling|closet)", r"wallpapering"],
     "not": [r"(phone|computer|desktop|laptop|screen|iphone|android)", r"(remov|strip|scrap)\w*", r"take (it |the )?"
             r"(wallpaper )?(off|down)", r"get(ting)? rid"],
     "words": "wallpaper paper wall walls accent strips",
     "worth": "",  # home.improve.wallpaper_idea
     "how": "Start with a clean, smooth wall coated in wallpaper primer. Draw a plumb line with a level about one "
            "roll-width from a corner and hang the first strip against it, with 5 cm (2 inches) spare at the top and "
            "bottom. Paste the paper or the wall as the label says, or peel the backing on peel-and-stick, smooth "
            "bubbles out from the center, match the pattern on each strip and trim with a sharp blade.",
     "tools": "A level or plumb line, a tape measure, a pencil, a plastic smoother, a sharp snap-off knife with spare "
              "blades, a wide putty knife as a cutting edge, a seam roller, a sponge and bucket, and paste with a "
              "roller unless the paper is pre-pasted or peel-and-stick. Buy 10 to 15% extra to allow for the pattern "
              "match.",
     "time": "One accent wall takes about two to four hours, and an average room about a day, longer with lots of "
             "windows, outlets or a big pattern repeat. Small bubbles in pasted paper often shrink as it dries "
             "overnight.",
     "diy": "Peel-and-stick and paste-the-wall papers are beginner-friendly, especially on a single accent wall. Hire "
            "a paperhanger for costly or delicate papers like grasscloth, rooms with lots of cuts, stairwells or "
            "ceilings."},

    {"id": "drywall_patch",
     "names": [r"(patch|patching|fix|fixing|repair|repairing|fill|filling|cover|covering|cover up|mend) ~(holes?|cracks?"
               r"|dents?|dings?|gouges?) ((in|on) ~)?(wall|walls|drywall|plaster|ceiling|plasterboard)",
               r"(patch|patching|fix|fixing|repair|repairing) ~(drywall|plaster|plasterboard|sheetrock)",
               r"(nail|screw|anchor|picture|small|big|large|fist sized) holes? (in|on) ~(wall|walls|drywall|plaster)",
               r"drywall (repair|patch\w*)"],
     "not": [r"golf", r"donuts?", r"ozone", r"black holes?", r"plot holes?", r"socks?", r"jeans", r"shirt", r"sweater",
             r"tires?", r"tyres?", r"boat", r"pool", r"roof"],
     "words": "hole holes wall walls drywall plaster crack cracks dent dents patch spackle moving move leaving deposit",
     "how": "For nail and screw holes, press in lightweight spackle with a putty knife, let it dry, sand it flush and "
            "touch up the paint. For holes up to about 10 cm (4 inches), cover them with a self-adhesive mesh patch "
            "and spread two or three thin coats of joint compound, feathering each past the edges. Bigger holes need "
            "a piece of new drywall screwed to a backing strip. Prime patches before painting so they don't show.",
     "tools": "For small holes: lightweight spackle, a 5 cm (2 inch) putty knife and fine sandpaper. For bigger ones: "
              "a mesh patch or a piece of drywall, a utility knife or drywall saw, joint compound, a 15 to 25 cm (6 to "
              "10 inch) taping knife, a sanding sponge, primer and matching paint.",
     "time": "Nail holes take minutes: fill, let the spackle dry for about an hour, sand and touch up. A fist-sized "
             "hole with a patch needs two or three thin coats of joint compound that each dry for a few hours or "
             "overnight, so plan on a day or two before you can sand, prime and paint.",
     "cost": "Doing it yourself costs under $20 to $30 for spackle, a patch kit and a putty knife. A handyman "
             "typically charges $100 to $300 for a few holes, mostly for the visits, since each coat has to dry "
             "before the next.",
     "diy": "Small and medium holes are an easy DIY repair: spackle for nail holes, a mesh patch and joint compound "
            "for anything up to about 10 cm (4 inches). Call a pro for holes bigger than about 30 cm (a foot), for "
            "water-damaged or sagging drywall, or when you need a seamless finish on a large, well-lit wall.",
     "mistakes": "Putting on one thick coat instead of several thin ones, which shrinks and cracks, not feathering "
                 "the compound wide past the edges, sanding through to the paper, and painting without priming, so "
                 "the patch shows as a dull spot. Clean off any loose paper and dust before you start."},

    {"id": "crown_molding",
     "names": [r"(crown|cornice) mo(u)?ldings?", r"(crown|cornice) mo(u)?ld\w*"],
     "words": "molding moldings moulding trim wall walls ceiling corners",
     "how": "Measure each wall and cut the pieces on a miter saw with the crown upside down and backwards: the "
            "ceiling edge on the saw table and the wall edge against the fence. Cope the inside corners with a coping "
            "saw for tight joints, nail into the studs and top plate with a brad nailer, glue the corners, then "
            "fill the nail holes, caulk the gaps along the wall and ceiling, and paint.",
     "diy": "Crown is one of the trickier trim jobs: inside corners need coped or compound miter cuts, and walls and "
            "ceilings are rarely straight. Baseboards, chair rail and board and batten are easier first projects. "
            "If you try it, practice on scraps, or use foam or MDF crown with corner blocks, which skip the hardest "
            "cuts.",
     "tools": "A miter saw (a compound miter saw makes crown easier), a coping saw, a brad nailer with 5 cm (2 inch) "
              "brads, a stud finder, a tape measure and angle finder, wood glue or construction adhesive, wood "
              "filler, caulk, sandpaper and paint."},

    {"id": "board_batten",
     "names": [r"board and batten", r"wainscot\w*", r"beadboard", r"(panel|paneled|panelled|paneling|panelling) ~(accent )?"
               r"wall", r"(install|installing|add|adding|put up|putting up|put in|putting in) ~(chair rails?|picture rails?"
               r"|wall panels?|wall paneling|wall panelling)"],
     "words": "board boards batten battens wall walls panel panels accent",
     "how": "Choose the height, about a third of the wall or two thirds for a tall look, prime and paint the wall, then "
            "fix a flat baseboard and a top rail level across it. Space the vertical battens evenly, usually 40 to 60 "
            "cm (16 to 24 inches) apart, with a spacer block, and fix them with construction adhesive and a brad "
            "nailer. Fill the nail holes, caulk every seam and paint it all one color.",
     "tools": "Primed MDF or pine boards, a miter saw (or the store's cutting service), a brad nailer, construction "
              "adhesive, a level, a tape measure, a stud finder, a spacer block, wood filler, caulk and a caulk gun, "
              "sandpaper, and paint in satin or semi-gloss.",
     "time": "An accent wall usually takes a weekend: a day to plan, cut and fix the boards, and a day to fill the nail "
             "holes, caulk the seams and paint.",
     "cost": "A DIY accent wall usually costs $100 to $300 in MDF boards, adhesive, filler, caulk and paint for an "
             "average 3 to 4 m (10 to 12 foot) wall. A carpenter typically charges roughly $500 to $1,500 for the "
             "same wall."},

    {"id": "trim_install",
     "names": [r"(install|installing|add|adding|put up|putting up|put in|putting in|replace|replacing|nail|nailing|fit"
               r"|fitting) ~(baseboards?|skirting boards?|skirting|door trim|window trim|door casing|window casing)"],
     "words": "baseboard baseboards skirting trim molding moldings wall walls corners",
     "how": "Measure each wall, cut the boards on a miter saw with 45-degree miters on outside corners and coped "
            "joints on inside corners for the tightest fit, and nail them into the studs with a brad or finish "
            "nailer. Fill the nail holes, caulk the top edge against the wall, and paint. A coat of paint on the "
            "boards before you fit them saves a lot of cutting in.",
     "tools": "A miter saw, a coping saw for inside corners, a brad or finish nailer (or a hammer, finishing nails and "
              "a nail set), a stud finder, a tape measure, a pencil, wood filler, caulk and a caulk gun, sandpaper "
              "and paint."},

    {"id": "hang_shelves",
     "names": [HANG + r" ~(shelf|shelves|floating shelf|floating shelves|shelving|wall shelf|wall shelves)",
               r"floating shel(f|ves)", r"wall shelving"],
     "not": [r"shelf life", r"elf on the shelf", r"off the shelf"],
     "words": "shelf shelves shelving bracket brackets wall walls drywall stud studs anchor anchors heavy books",
     "how": "",  # home.improve.hang_shelves
     "tools": "A stud finder, a drill with bits, a level (a 60 cm, 24 inch, one is ideal), a tape measure and pencil, "
              "screws long enough to go 3 to 4 cm (1.5 inches) into the studs, and wall anchors rated for the load "
              "where there's no stud: snap-toggle or toggle bolts for heavy shelves, since plastic plugs only hold "
              "light ones.",
     "which": "Screw into studs whenever you can. Between studs in drywall, use snap-toggle or toggle bolts for "
              "anything heavy, threaded self-drilling anchors for medium loads, and plastic plugs only for light "
              "decor. In plaster use toggles, and in brick or concrete use masonry plugs and screws with a masonry "
              "bit. Check each anchor's weight rating on the pack.",
     "time": "One or two shelves take about 30 minutes to an hour once you have the tools: finding the studs, marking "
             "a level line, drilling and fixing the brackets. Floating shelves with a hidden rail take a little "
             "longer, since the rail has to be dead level.",
     "mistakes": "Trusting plastic anchors with heavy loads, missing the studs, not checking the level along the whole "
                 "length, and spacing brackets too far apart; keep them within about 60 to 80 cm (24 to 32 inches), "
                 "closer for books. Scan for pipes and wires before drilling, and don't overload floating shelves, "
                 "which usually hold far less than bracketed ones.",
     "diy": "Hanging shelves is an easy beginner job if you have a drill, a level and a stud finder. Call a handyman "
            "for very heavy loads like a full wall of books, for tile, brick or crumbling plaster walls you've never "
            "drilled, or for long built-in runs."},
]
