"""Sports with no table elsewhere: fencing, archery, darts, rowing and karting, plus the cells the
triathlon entry in individual_sports.py lacks. Format in pybot/modules/sports.py. Each sport has
the aspects people ask about most: what it is, rules and scoring, how long it takes, gear,
getting started, late starters and the greats."""

SPORTS = [
    {"id": "fencing",
     "names": ["fencing", "fencer", "fencers", "epee", "fencing club", "fencing lessons", "fencing class"],
     "weak": ["foil", "sabre", "saber"],
     "not": ["backyard", "yard", "garden", "privacy", "fence post", "fence posts", "vinyl", "chain link", "wooden",
             "wood fencing", "picket", "electric fencing", "livestock", "cattle", "panels", "install", "installing",
             "installation", "contractor", "property line", "neighbor", "neighbors", "neighbour", "hoa", "per foot",
             "linear feet", "deer", "stolen", "aluminum foil", "tin foil", "lightsaber"],
     "overview": "Fencing is an Olympic combat sport where two fencers score touches on each other with a sword on a "
                 "14-meter strip called a piste. There are three weapons, foil, épée and sabre, each with its own target "
                 "area and rules, and hits are recorded electronically.",
     "rules": "You score a touch by hitting your opponent's target area, recorded by an electric scoring box. In foil "
              "(torso only) and sabre (everything above the waist, with cuts and thrusts), right of way decides who "
              "scores when both fencers hit, while in épée the whole body is the target and simultaneous hits both "
              "count. Stepping off the end of the piste costs a touch.",
     "scoring": "Each hit on the valid target scores one touch, recorded by the electric box. Pool bouts go to 5 touches "
                "and knockout bouts to 15, and when both fencers hit at once, foil and sabre use right of way (the "
                "attacker scores) while épée gives both a touch.",
     "format": "Bouts in the opening pools go to 5 touches or 3 minutes, and knockout bouts go to 15 touches over up "
               "to three 3-minute periods; sabre breaks at 8 touches instead, since its bouts are fast. A sabre bout "
               "can be over in two minutes, while an épée bout can run the full nine.",
     "skills": [
         ([r"weapons?", r"(foil|epee|sabre|saber) (and|or|vs|versus) (foil|epee|sabre|saber)", r"(which|what) (sword|blade)"],
          "Fencing has three weapons. The foil is light, scores only with the tip on the torso and uses right of way; "
          "the épée is heavier, scores with the tip anywhere on the body and has no right of way; and the sabre "
          "scores with the edge or tip anywhere above the waist, head and arms included, with right of way."),
         ([r"footwork", r"lunge\w*", r"advance", r"retreat"],
          "Footwork is the base of fencing: stay low in the en garde stance with your feet at right angles, about "
          "shoulder width apart, and move with small, quick advances and retreats. For a lunge, extend your arm "
          "first, then kick your front foot forward while pushing off the back leg."),
     ],
     "equipment": "You need a mask, a padded jacket, an underarm protector (plastron), a glove, knee-length breeches, "
                  "long socks and flat indoor shoes, plus the weapon and a body cord for electric scoring; foil and sabre "
                  "fencers also wear a conductive lamé. Clubs lend gear to beginners, and a starter kit costs about $200.",
     "beginner": "Join a club's beginner course, usually six to ten classes with all the gear provided; most clubs start "
                 "you on foil to learn footwork, distance and right of way. Expect plenty of footwork drills, the "
                 "advance, retreat and lunge, before you fence full bouts.",
     "safety": "Fencing is one of the safest combat sports: masks, padded jackets and blades that bend on impact make "
               "serious injuries very rare. Bruises, pulled muscles and sprained ankles from lunging are the usual "
               "complaints.",
     "olympic": "Yes, fencing has been at every modern Olympics since Athens 1896, one of only five sports with that "
                "record, with individual and team events in foil, épée and sabre for men and women.",
     "goat": "Italy's Edoardo Mangiarotti won 13 Olympic fencing medals, six of them gold, the most of any fencer, and "
             "Hungary's Aladár Gerevich won team sabre gold at six straight Games. Valentina Vezzali in foil and Áron "
             "Szilágyi, with three straight sabre titles, are the modern greats.",
     "benefits": "Fencing builds leg strength, speed, balance and coordination, and its split-second decisions train "
                 "focus, which is why it's called physical chess. Bouts are short bursts of explosive footwork, so it's "
                 "great interval training.",
     "age": "Most clubs take kids from about 7 or 8, some from 5 or 6 with plastic swords, and adults can start at any "
            "age; veterans' competitions begin at 40.",
     "late_start": "Fencing is one of the best sports to start as an adult: clubs run adult beginner courses, and "
                   "veterans' categories begin at 40. Footwork and tactics matter more than raw speed, so many people "
                   "fence competitively into their 60s and 70s.",
     "origin": "Modern fencing grew out of European swordsmanship schools of the 1500s to 1800s, where the foil began as "
               "a practice weapon for dueling. Electric scoring came to épée at the Olympics in 1936, foil in 1956 and "
               "sabre in 1988.",
     "popular": "Fencing is a niche sport, but it has deep traditions in Italy, France, Hungary and Russia and has grown "
                "fast in the US, South Korea, Japan, China and Egypt, where it's big in clubs and universities.",
     },

    {"id": "archery",
     "names": ["archery", "archer", "archers", "bow and arrow", "bow and arrows", "recurve", "recurve bow", "compound bow",
               "longbow", "archery range", "archery club"],
     "not": ["bow tie", "bow ties", "hair bow", "cupid"],
     "overview": "Archery is shooting arrows from a bow at a target. Olympic archers use recurve bows from 70 meters at a "
                 "122 cm target with ten scoring rings, while compound bows, with pulleys and a release aid, are shot "
                 "from 50 meters.",
     "scoring": "The target has ten rings, scoring 10 for the inner gold down to 1 for the outer white, and an arrow "
                "touching a line gets the higher score. Olympic recurve matches use sets: three arrows each, 2 set points "
                "for winning a set and 1 for a tie, and the first archer to 6 set points wins.",
     "rules": "Archers shoot ends of three or six arrows within a time limit from a marked line, and nobody goes forward "
              "to score or collect arrows until everyone has finished. At the Olympics, a 72-arrow ranking round seeds "
              "the knockout matches, which are decided on set points, first to 6.",
     "equipment": "Beginners usually start with a light recurve bow, about 15 to 25 pounds of draw weight for adults, "
                  "arrows matched to it, an arm guard, a finger tab and a quiver. Clubs and ranges lend bows, so take a "
                  "lesson before buying; a starter recurve set costs about $150 to $300.",
     "beginner": "Book a beginner session at an archery club or range, where an instructor fits you with a light bow and "
                 "teaches the basics: stand side-on, nock the arrow, draw to the same anchor point under your chin every "
                 "time and release smoothly. Consistency matters far more than strength.",
     "skills": [
         ([r"aim\w*", r"accura\w*", r"group(ing)?s?", r"hit the (target|center|bullseye|gold)"],
          "Accuracy in archery comes from repeating the same shot: the same stance, the same anchor point under your "
          "chin, a relaxed bow hand and a smooth release while you keep aiming through the shot. Shoot close targets "
          "until your arrows group tightly, then move back."),
     ],
     "olympic": "Yes, archery has been in every Olympics since 1972, after appearing from 1900 to 1920, with individual, "
                "team and mixed team recurve events shot from 70 meters.",
     "goat": "South Korea dominates Olympic archery and has won every women's team gold since the event began in 1988. "
             "Kim Woo-jin, with five Olympic golds, and Kim Soo-nyung, with four, are among the greatest, and Brady "
             "Ellison is the best-known American recurve archer.",
     "benefits": "Archery builds upper-body and core strength, posture and steady breathing, and the focus it takes is "
                 "calming, almost like meditation. You also walk a fair way collecting arrows.",
     "safety": "Archery is very safe when range rules are followed: only shoot when the range is clear, only draw with "
               "the arrow pointed at the target, and never dry-fire a bow (release it without an arrow), which can "
               "break it.",
     "age": "Kids can start archery at about 8 with a light bow and close targets, and adults can start at any age; "
            "many archers compete into their 70s.",
     "late_start": "Archery is one of the easiest sports to start at any age: it rewards calm, repeatable technique over "
                   "strength, bows come in light draw weights, and many archers compete well into their 60s and 70s.",
     "origin": "Archery dates back at least 20,000 years as a way to hunt and fight, and it became a sport in England "
               "in the 1500s. It was in the Olympics from 1900 to 1920 and returned for good in 1972.",
     "popular": "Archery is especially big in South Korea, and also strong in the US, Turkey, Mexico, Italy, France, "
                "India, Japan and Chinese Taipei. Its popularity jumped after films like The Hunger Games and Brave.",
     },

    {"id": "darts",
     "names": ["darts", "dartboard", "dartboards", "dart board", "darts match", "darts player", "darts players", "pdc"],
     "weak": ["dart", "oche"],
     "not": ["nerf", "dart frog", "dart frogs", "poison dart", "tranquilizer"],
     "overview": "Darts is throwing small arrows at a round board numbered 1 to 20, with doubles and trebles rings and a "
                 "bullseye. The standard game is 501: you count down from 501 and must finish exactly on zero with a "
                 "double, and the best score with three darts is 180.",
     "rules": "In the standard game, 501, each player starts on 501, throws three darts a turn and subtracts the score, "
              "and must finish exactly on zero with a double (the outer ring) or the bullseye. The inner ring trebles a "
              "number, the bull scores 50 and the outer bull 25, and going below zero (a bust) cancels the turn.",
     "scoring": "Each dart scores the number it lands in, double in the outer ring and treble in the inner ring; the "
                "bullseye is 50 and the outer bull 25. The most you can score with three darts is 180, three treble 20s, "
                "and in 501 you must finish on a double.",
     "format": "A leg is one game of 501, and matches are the best of a set number of legs, or of sets of legs at the "
               "World Championship. A pub or league match takes 20 minutes to an hour, while a PDC world final, best of "
               "13 sets, runs two to three hours.",
     "dimensions": "A regulation dartboard is 18 inches (45.7 cm) across, hung with the bullseye 5 feet 8 inches (1.73 m) "
                   "off the floor, and the throw line, the oche, is 7 feet 9.25 inches (2.37 m) from the board.",
     "equipment": "You need a bristle (sisal) dartboard, a set of steel-tip darts, usually 20 to 26 grams, and a throw "
                  "line 7 feet 9.25 inches from the board, plus a backboard or surround to protect the wall. Soft-tip "
                  "darts are for electronic boards.",
     "skills": [
         ([r"throw\w*", r"aim\w*", r"grip\w*", r"stance", r"accura\w*", r"hit (the )?(treble|triple|double|bull)\w*"],
          "Stand side-on with your dominant foot forward at the oche, hold the dart lightly with three or four fingers, "
          "and throw with your forearm only, keeping your elbow still and following through toward the target. Aim "
          "at treble 20 and practice doubles; a repeatable throw beats a hard one."),
     ],
     "beginner": "Get a bristle board hung at the right height, a set of 22 to 24 gram darts, and practice a relaxed, "
                 "repeatable throw from the elbow. Play around-the-clock (hitting 1 to 20 in order) and simple 301 or 501 "
                 "games to learn the board, and join a pub league for regular matches.",
     "goat": "Phil Taylor is the greatest darts player ever, with 16 world titles, and Michael van Gerwen, a three-time "
             "PDC world champion, dominated the 2010s. Luke Littler became the youngest world champion in 2025, at 17.",
     "popular": "Darts is hugely popular in the UK and the Netherlands, where the PDC World Championship at London's "
                "Alexandra Palace sells out and draws millions of TV viewers each winter, and it's growing fast in "
                "Germany. It's also a classic pub and league game.",
     "olympic": "No, darts isn't an Olympic sport; its biggest events are the PDC World Championship and the Premier "
                "League.",
     "origin": "Darts grew out of English pub games in the late 1800s, and the modern board's numbering, which puts high "
               "and low numbers side by side to punish wild throws, dates from that time.",
     },

    {"id": "rowing",
     "names": ["rowing", "rower", "rowers", "rowing club", "rowing team", "crew team", "sculling", "sculler", "regatta",
               "regattas", "coxswain", "indoor rowing", "rowing machine", "rowing machines", "erg", "ergometer",
               "head of the charles", "boat race"],
     "weak": ["crew", "row"],
     "not": ["arguing", "argument", "arguments", "rowing with my", "film crew", "cabin crew", "crew neck", "row house",
             "front row", "back row", "in a row", "row of", "rows of"],
     "overview": "Rowing is racing boats with oars: in sculling each rower holds two oars, in sweep rowing one, and "
                 "boats seat one, two, four or eight rowers, with a coxswain steering the eight. Olympic races are "
                 "2,000 meters and take about five and a half to eight minutes.",
     "benefits": "Rowing works most of your major muscles, legs, core, back and arms, in one smooth low-impact motion, "
                 "so it builds strength and endurance at once and is easy on the joints. An hour of hard rowing, on the "
                 "water or a rowing machine, burns roughly 500 to 900 calories.",
     "beginner": "Most rowing clubs run learn-to-row courses over a few weeks, starting in stable boats or on a rowing "
                 "machine. The stroke goes legs, then body, then arms on the drive, and arms, body, legs on the way "
                 "back, with most of the power from your legs. You'll need to be able to swim.",
     "skills": [
         ([r"technique", r"stroke", r"form", r"drive phase", r"recovery phase"],
          "Push with your legs first, then swing your body back and finally pull the handle to your lower ribs; on "
          "the way back reverse it, arms, body, then legs, taking about twice as long as the drive. Keep your back "
          "straight, and don't yank with your arms, since about 60% of the power comes from your legs."),
     ],
     "format": "Olympic and world championship races are 2,000 meters in six lanes and take about five and a half to "
               "eight minutes, depending on the boat. Autumn head races like the Head of the Charles are longer time "
               "trials of about 5 km, with boats starting one after another.",
     "events": "The Olympics and World Rowing Championships are the top events, and the Henley Royal Regatta, the "
               "Oxford-Cambridge Boat Race (first rowed in 1829) and the Head of the Charles in Boston are the most "
               "famous races.",
     "goat": "Britain's Steve Redgrave won gold at five straight Olympics, from 1984 to 2000, and Romania's Elisabeta "
             "Lipa won eight Olympic medals, five of them gold, the most of any rower.",
     "equipment": "On the water, clubs provide the boats and oars; you need snug athletic clothes (nothing baggy that can "
                  "catch in the sliding seat), socks and a water bottle. Indoors, the Concept2 rowing machine is the "
                  "standard in gyms and indoor races.",
     "olympic": "Yes, rowing has been at every Olympics since 1900 (the 1896 races were called off for bad weather), "
                "with 14 events in sculling and sweep boats, all raced over 2,000 meters.",
     "late_start": "Rowing is a popular sport to take up as an adult: most clubs run adult learn-to-row courses, and "
                   "masters racing goes on into people's 70s and 80s. The low-impact stroke is kind to joints, and a "
                   "rowing machine lets you build fitness first.",
     "popular": "Rowing is strongest in Britain, Germany, the Netherlands, Australia, New Zealand, Romania and the US, "
                "where it's a big college sport, and the Oxford-Cambridge Boat Race draws huge crowds along the Thames.",
     },

    {"id": "karting",
     "names": ["karting", "go karting", "go kart", "go karts", "go kart racing", "kart racing", "gokart", "gokarts",
               "go cart", "go carts", "kart track", "karting track"],
     "weak": ["kart", "karts"],
     "overview": "Karting is racing small open-wheel karts on short, twisty circuits, and it's where almost every Formula "
                 "1 driver started, from Ayrton Senna to Lewis Hamilton and Max Verstappen. You can try it at rental "
                 "tracks, then move up to club racing with your own kart.",
     "beginner": "Start with arrive-and-drive sessions at a rental kart track, many of which run leagues, then join a "
                 "local karting club, where entry classes with used 4-stroke or Rotax karts keep costs down. You'll "
                 "need a full-face helmet, gloves, a suit and a rib protector, and kids can begin at about 5 to 8.",
     "skills": [
         ([r"faster", r"lap times?", r"racing line", r"corner\w*", r"brak\w*", r"overtak\w*", r"pass\w*"],
          "To go faster, use the racing line: brake in a straight line before the corner, turn in late, clip the "
          "apex and let the kart run wide on the exit while you get back on the throttle. Look ahead to where you're "
          "going, keep your steering smooth, and don't slide the kart, which scrubs speed."),
     ],
     "age": "Kids can start karting at about 5 to 8 in cadet classes with slower karts, which is when most professional "
            "drivers began, and rental tracks usually set a minimum age or height for their junior karts.",
     "safety": "Karting is fairly safe with proper gear: a full-face helmet, gloves, a suit and a rib protector, and long "
               "hair tied back and tucked in, since anything caught in the axle is a real danger. Rental karts are "
               "speed-limited.",
     "speed": "Rental karts usually top out at about 30 to 45 mph, while racing karts reach 60 mph or more, and it feels "
              "much faster because you sit about an inch off the ground.",
     "cost": "Rental sessions usually cost about $20 to $40 for 10 to 15 minutes. Club racing with your own used kart "
             "typically means a few thousand dollars upfront, plus tires, fuel and entry fees each race weekend.",
     "late_start": "Plenty of adults start karting in their 30s, 40s and beyond, through rental-track leagues and club "
                   "classes for older drivers. It's one of the cheapest ways into real wheel-to-wheel racing.",
     },

    # Triathlon is defined in individual_sports.py; this adds the cells it lacks.
    {"id": "triathlon",
     "not": ["movie", "movies", "marvel", "avengers", "tony stark", "robert downey", "comic", "comics"],
     "training": "Train each sport two or three times a week, add one longer session per sport on the weekend, and do a "
                 "brick (a ride straight into a run) every week or two. Build volume by about 10% a week, and practice "
                 "open-water swimming if your race isn't in a pool.",
     "olympic": "Yes, triathlon has been in the Olympics since Sydney 2000, over a 1.5 km swim, 40 km bike and 10 km run, "
                "and a mixed relay was added at Tokyo 2020.",
     "goat": "Mark Allen and Dave Scott, six-time Ironman world champions each, and Paula Newby-Fraser, with eight "
             "Ironman titles in Hawaii, are the legends. Britain's Alistair Brownlee is the only man to win two Olympic "
             "triathlons, in 2012 and 2016.",
     "late_start": "Triathlon is full of people who started in their 30s, 40s and 50s: age-group racing runs in five-year "
                   "bands well past 70, and a sprint race is a realistic first goal within a few months.",
     "benefits": "Training for three sports builds all-round fitness while spreading the load, so you get fewer overuse "
                 "injuries than with running alone, and swimming and cycling are easy on the joints.",
     },
]
