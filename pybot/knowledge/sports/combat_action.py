"""Combat, winter and action sports: boxing, MMA, wrestling, martial arts, skiing, snowboarding,
surfing, skateboarding, climbing and bowling. Format in pybot/modules/sports.py."""

SPORTS = [
    {"id": "boxing",
     "names": ["boxing", "boxing match", "boxing matches", "heavyweight", "heavyweights", "prize fight", "title fight",
               "boxer", "boxers", "learn to box", "learning to box", "how to box"],
     "not": ["boxing day", "kickboxing", "kick boxing", "boxing up", "boxing things", "boxing stuff", "shadow boxing class",
             "boxer dog", "boxer dogs", "boxer puppy", "boxer puppies", "boxer shorts", "boxer briefs", "boxers or briefs",
             "boxer rebellion"],
     "overview": "Boxing is a combat sport in which two fighters punch each other with padded gloves inside a roped ring, "
                 "scoring with clean blows to the head and body. Pro bouts are scheduled for up to 12 three-minute "
                 "rounds and are won by knockout, stoppage or the judges' decision.",
     "controversy": "Boxing's famous controversies include Mike Tyson biting Evander Holyfield's ear in 1997, Muhammad Ali being "
                 "stripped of his title for refusing the Vietnam draft, and many disputed judges' decisions. Olympic boxing "
                 "has also faced judging scandals.",
     "olympic": "Yes, boxing has been an Olympic sport since 1904 (except 1912), and women's boxing joined in 2012; famous "
                 "Olympic champions include Muhammad Ali, Joe Frazier and Oleksandr Usyk.",
     "format": "Professional title fights are 12 three-minute rounds with a minute's rest between them, and other pro "
               "bouts are 4 to 10 rounds. Amateur and Olympic bouts are three three-minute rounds.",
     "scoring": "If there's no knockout, three judges score each round, usually 10 points to the winner and 9 to the loser "
                "(10-8 after a knockdown), and the fighter ahead on most scorecards wins. Judges reward clean, hard "
                "punches, defense, ring control and effective aggression.",
     "rules": "Fighters may punch only with closed gloves above the belt; low blows, holding, head-butting, hitting the "
              "back of the head and hitting a downed opponent are fouls. A fighter knocked down gets a 10-count to rise, "
              "and the referee can stop the fight if one can't defend himself.",
     "origin": "Boxing goes back to ancient Egypt and Greece, where it joined the Olympics in 688 BC. Modern boxing took "
               "shape in England under the Marquess of Queensberry Rules of 1867, which brought padded gloves and "
               "three-minute rounds.",
     "popular": "Boxing has a huge global following, especially in the US, the UK, Mexico, the Philippines, Ukraine, "
                "Japan and Cuba, and the biggest fights sell millions of pay-per-views.",
     "goat": "Muhammad Ali is most often named the greatest boxer, a three-time heavyweight champion and Olympic gold "
             "medalist who promised to float like a butterfly and sting like a bee. Many experts rate Sugar Ray Robinson "
             "the best pound for pound, and Floyd Mayweather retired unbeaten at 50-0.",
     "records": "Floyd Mayweather retired unbeaten at 50-0, one better than Rocky Marciano's 49-0. Manny Pacquiao is the "
                "only boxer to win world titles in eight weight divisions, and Mike Tyson became the youngest heavyweight "
                "champion at 20, in 1986.",
     "watch": "Big boxing matches are rarely on regular TV: they're usually pay-per-view or on streaming services such "
              "as DAZN, Netflix or ESPN+, so check the fight's official broadcaster a few days ahead. Undercard bouts "
              "and smaller cards are sometimes on free or cable channels.",
     "equipment": "To start you need hand wraps, gloves (14 to 16 oz for bag work and sparring), a mouthguard and "
                  "comfortable shoes; for sparring add headgear and a groin protector. Most gyms have bags and loaner "
                  "gloves for your first classes.",
     "beginner": "Join a boxing gym or class rather than learning alone, so a coach can teach stance, guard, footwork "
                 "and the jab and cross from day one. Expect lots of skipping, bag and pad work before any sparring.",
     "benefits": "Boxing training is a great full-body workout: it builds cardio fitness, power, coordination, core "
                 "strength and speed, and an hour on the bag burns roughly 500 to 800 calories. It's also a great stress "
                 "reliever, and fitness boxing gives all of that without getting hit.",
     "injuries": "Common boxing injuries are hand and wrist injuries like a boxer's fracture, cuts, nosebleeds and facial "
                 "bruises, and concussions, with repeated head blows linked to long-term brain damage. Hand wraps, "
                 "properly sized gloves, headgear and limited hard sparring reduce the risk.",
     "safety": "Boxing carries real risk of concussion and long-term brain injury from repeated head blows, so limit hard "
               "sparring, always wear headgear and a mouthguard when sparring, and get checked after any head knock. "
               "Fitness boxing and bag work give the benefits with almost none of the risk.",
     "skills": [
         ([r"weight (classes|divisions|categories)", r"what weight class", r"how many weight"],
          "Pro boxing has 17 weight classes, from minimumweight (105 lb) up through flyweight, bantamweight, "
          "featherweight, lightweight, welterweight, middleweight, super middleweight, light heavyweight and "
          "cruiserweight (200 lb) to heavyweight, with no upper limit. Boxers must make weight at a weigh-in the day "
          "before the fight."),
         ([r"jabs?"],
          "Throw the jab from your stance by snapping your lead hand straight out and turning your fist palm-down at the "
          "end, while your rear hand stays up by your chin. Bring it back just as fast, and step in with it to close "
          "distance."),
         ([r"punch(es|ing)? (harder|faster)", r"hit harder", r"power", r"stronger punch\w*", r"knockout power"],
          "Punching power comes from your legs and hips, not your arm: push off your back foot, rotate your hips and "
          "shoulders together, and turn your fist at impact while breathing out sharply. Stay relaxed until contact, and "
          "build it with heavy-bag rounds, medicine ball throws and core work."),
         ([r"footwork", r"stance"],
          "Stand with your feet a little wider than your shoulders, lead foot forward and toes angled in, weight on the "
          "balls of your feet. Move with small steps, never crossing your feet, and step with the foot nearest the "
          "direction you're going."),
         ([r"defen[cs]e", r"block\w*", r"slip\w*", r"dodge\w*"],
          "Keep your hands up by your cheeks and your chin tucked, and use small head movements to slip punches rather "
          "than leaning back. Practice slipping, rolling and parrying with a partner throwing slow punches, and always "
          "return your hands to your face after punching."),
     ]},

    {"id": "mma",
     "names": ["mma", "ufc", "mixed martial arts", "cage fighting", "octagon"],
     "overview": "Mixed martial arts (MMA) combines striking and grappling: fighters can punch, kick, knee, elbow, take "
                 "down and submit each other in a cage. Fights are won by knockout, submission or the judges' decision, "
                 "and the UFC is the biggest promotion.",
     "olympic": "No, MMA isn't an Olympic sport, though many of its parts are: wrestling, judo, boxing and taekwondo all have "
                 "Olympic events.",
     "safety": "MMA has real injury risk, mostly cuts, broken hands and noses, and concussions, but submissions and referee "
                 "stoppages end many fights before serious damage. Training is much safer with good coaches, controlled "
                 "sparring, headgear and a mouthguard.",
     "format": "UFC fights are three five-minute rounds, and title fights and main events are five rounds, with a "
               "minute's rest between rounds. Judges score each round 10-9, as in boxing.",
     "rules": "Fighters wear small open-finger gloves and can strike and grapple standing or on the ground, but "
              "head-butts, eye pokes, groin strikes, strikes to the back of the head and kicking or kneeing the head of a "
              "grounded opponent are illegal. Fights end by knockout, tap-out, stoppage or decision.",
     "origin": "MMA has roots in ancient Greek pankration and Brazilian vale tudo, and the modern sport began with the "
               "first UFC in 1993, won by Royce Gracie with Brazilian jiu-jitsu. The unified rules of 2001 shaped it into "
               "today's regulated sport.",
     "goat": "Jon Jones, Georges St-Pierre, Anderson Silva and Khabib Nurmagomedov, who retired unbeaten at 29-0, are the "
             "usual picks for greatest MMA fighter, with Amanda Nunes, a two-division champion, the greatest woman.",
     "popular": "MMA is one of the fastest-growing sports of the last 30 years, with big audiences in the US, Brazil, "
                "Ireland, Russia and across Asia, and UFC events stream and sell pay-per-views worldwide.",
     "beginner": "Start at a gym that teaches the main pieces separately: Brazilian jiu-jitsu or wrestling for grappling "
                 "and Muay Thai or boxing for striking. Beginner classes focus on technique and fitness, and sparring "
                 "comes only after a few months.",
    },

    {"id": "wrestling",
     "names": ["wrestling", "wrestler", "wrestlers", "wwe", "pro wrestling", "professional wrestling", "aew"],
     "overview": "Wrestling comes in two very different forms: amateur wrestling, an Olympic sport where you win by "
                 "pinning your opponent's shoulders or on points for takedowns and holds, and professional wrestling "
                 "like WWE, which is scripted athletic entertainment.",
     "real": "Pro wrestling like WWE is scripted: the winners and storylines are planned in advance, and wrestlers work "
             "together to make the moves look real. The athleticism and risk are real, though, and injuries are common. "
             "Amateur and Olympic wrestling is a real, fully competitive sport.",
     "origin": "Wrestling is one of the oldest sports, shown in cave drawings and Egyptian tomb art, and it was part of "
               "the ancient Olympics from 708 BC. Professional wrestling grew out of carnival shows in the late 1800s, "
               "and WWE dates back to the 1950s.",
     "scoring": "In freestyle and Greco-Roman wrestling, a takedown earns 2 points (4 or 5 for big throws), exposing your "
                "opponent's back earns 2, and a pin ends the match. A 10-point lead (8 in Greco-Roman) also wins.",
     "rules": "You win amateur wrestling by pinning both of your opponent's shoulders to the mat, by building a big lead, "
              "or on points for takedowns, escapes, reversals and turning them onto their back. Greco-Roman bans holds "
              "below the waist and using your legs to trip, freestyle allows both, and punching, choking and joint "
              "locks are illegal in every style.",
     "format": "Olympic freestyle and Greco-Roman matches are two 3-minute periods with a 30-second break, while US high "
               "school folkstyle uses three 2-minute periods and college a 3-minute first period and two 2-minute "
               "ones. A pin or a big points lead ends it early.",
     "beginner": "Join a school team or a local wrestling club, where you'll learn stance, motion, shots and basic holds "
                 "before live wrestling. Build conditioning and grip strength, and focus on technique over strength.",
     "goat": "Aleksandr Karelin, the Russian Greco-Roman wrestler who went 13 years unbeaten and won three Olympic golds, "
             "is often called the greatest amateur wrestler. In pro wrestling, Ric Flair, The Undertaker, Hulk Hogan and "
             "John Cena are among the biggest names.",
    },

    {"id": "sumo",
     "names": ["sumo", "sumo wrestling", "sumo wrestler", "sumo wrestlers", "rikishi"],
     "overview": "Sumo is Japan's national sport: two wrestlers, or rikishi, face off in a raised clay ring, and the first "
                 "to step out of the ring or touch the ground with anything but the soles of the feet loses. Bouts often "
                 "last just seconds, and the top rank is yokozuna.",
     "rules": "After a ritual of salt-throwing and stomping, the two wrestlers charge at each other at the tachiai, then "
              "push, slap, grip the belt and throw. Punching, hair-pulling and kicking are banned, and a wrestler loses "
              "by stepping out of the ring or touching the ground with any part of the body except the feet.",
     "origin": "Sumo began in Japan more than 1,500 years ago as a Shinto ritual to entertain the gods and pray for a good "
               "harvest, and it became a professional sport in the 1600s. Its Shinto rituals, like salt purification, "
               "are still part of every bout.",
     "format": "Professional sumo has six 15-day tournaments, or basho, a year, three of them in Tokyo, and each top "
               "wrestler fights once a day. The wrestler with the best record wins the Emperor's Cup.",
    },

    {"id": "martial_arts",
     "names": ["martial arts", "martial art", "karate", "judo", "taekwondo", "tae kwon do", "jiu jitsu", "jujitsu", "bjj",
               "kung fu", "muay thai", "aikido", "krav maga", "kickboxing", "kick boxing"],
     "overview": "Martial arts are fighting systems trained for sport, self-defense and fitness: striking arts like karate, "
                 "taekwondo, Muay Thai and kickboxing, and grappling arts like judo and Brazilian jiu-jitsu. Most use "
                 "colored belts to mark progress, and judo, taekwondo and karate have been Olympic sports.",
     "olympic": "Judo (since 1964) and taekwondo (since 2000) are Olympic sports, and karate appeared once, at Tokyo 2020.",
     "beginner": "Visit two or three schools and try a free class: look for patient instructors, students of your level "
                 "and a clean, friendly gym. Go two or three times a week, focus on basics and fitness, and expect your "
                 "first belt in about 3 to 6 months.",
     "benefits": "Martial arts build strength, flexibility, cardio fitness and coordination, and they teach discipline, "
                 "focus and confidence, which is why they're popular for kids. Many people also find training a great "
                 "stress reliever.",
     "equipment": "For the first few classes you only need comfortable workout clothes. After that you'll want a uniform "
                  "(a gi for karate, judo and jiu-jitsu, a dobok for taekwondo), and for striking styles like "
                  "kickboxing and Muay Thai, hand wraps, 12 to 16 oz gloves, shin guards and a mouthguard.",
     "age": "Many schools take kids from about 4 to 6 in short, playful classes, and children usually get more from "
            "structured training around 6 or 7. Adults can start at any age.",
     "safety": "Martial arts are generally safe with good coaching: most injuries are sprains and bruises, and the risk "
               "rises mainly with hard sparring. Choose a school that teaches falling and controlled sparring, and wear a "
               "mouthguard and pads when you spar.",
     "skills": [
         ([r"self ?defen[cs]e"],
          "For real-world self-defense, Brazilian jiu-jitsu, Muay Thai, boxing, wrestling and Krav Maga are the most "
          "practical, because students train against resisting partners. The best choice is the one with a good school "
          "near you that you'll keep attending."),
         ([r"belts?", r"black belt"],
          "Most karate and taekwondo schools go from white through yellow, orange, green, blue, purple or red and brown "
          "to black, and a black belt usually takes 3 to 5 years of steady training. Brazilian jiu-jitsu has fewer belts "
          "(white, blue, purple, brown, black) and a black belt takes about 10 years."),
         ([r"which (martial art|one|style)", r"best martial art", r"what martial art", r"what style"],
          "It depends on your goal: Brazilian jiu-jitsu and judo for grappling and ground defense, Muay Thai, boxing or "
          "kickboxing for striking and fitness, and karate or taekwondo for discipline, kicks and kids' programs. Try a "
          "free class at the schools near you and pick the one you'll stick with."),
     ]},

    {"id": "skiing",
     "names": ["skiing", "skier", "skiers", "ski racing", "alpine skiing", "cross country skiing", "downhill skiing",
               "ski", "skis"],
     "not": ["jet ski", "jet skis", "jet skiing", "water ski", "water skiing", "ski mask", "ski masks"],
     "overview": "Skiing means gliding over snow on two skis: alpine or downhill skiing at resorts with lifts, "
                 "cross-country skiing on flatter trails, and freestyle and ski jumping as competitive disciplines. It's "
                 "a centerpiece of the Winter Olympics.",
     "size": "Beginner skis should reach somewhere between your chin and nose when stood on end, shorter for lighter or "
                 "more cautious skiers, and poles should let your elbow bend at a right angle. Ski boots are sized in "
                 "mondopoint, your foot length in centimeters.",
     "places": "Famous ski resorts include Whistler Blackcomb in Canada, Vail, Aspen and Park City in the US, Zermatt and "
                 "St. Moritz in Switzerland, Chamonix and Val d'Isere in France, St. Anton in Austria and Niseko in Japan for "
                 "powder.",
     "beginner": "Take a lesson on your first day: instructors teach the snowplow, or pizza, for slowing and stopping and "
                 "how to turn, and most beginners are linking turns on easy green runs within two or three days. Rent "
                 "skis, boots and a helmet, and dress in layers with waterproof outerwear.",
     "equipment": "You need skis, boots, bindings and poles (easy to rent at first), a helmet and goggles, plus a "
                  "waterproof jacket and pants over a base layer and fleece, ski socks, and gloves or mittens. Boots that "
                  "fit well matter most, so they're the first thing worth buying.",
     "learn_time": "Most people can ski easy green runs after one to three days of lessons and get comfortable on blue "
                   "intermediate runs within a week or two of skiing. Skiing is usually easier than snowboarding on day "
                   "one.",
     "origin": "Skiing is thousands of years old: rock carvings in Norway show skiers from about 5,000 years ago, and "
               "skis were used to travel and hunt across Scandinavia and Russia. Modern alpine skiing grew in the Alps "
               "in the late 1800s and joined the Winter Olympics in 1936.",
     "goat": "Mikaela Shiffrin of the US has the most World Cup race wins ever, more than 100, passing Ingemar "
             "Stenmark's 86, and Lindsey Vonn, Marcel Hirscher and Stenmark are the other usual picks for greatest "
             "skier.",
     "popular": "Skiing is most popular in the Alps (Austria, Switzerland, France and Italy), Scandinavia, North America "
                "and Japan, with tens of millions of skiers worldwide, and Austria and Norway dominate competitive "
                "skiing.",
     "injuries": "The most common skiing injuries are knee sprains, especially ACL tears, plus wrist, shoulder and thumb "
                 "injuries from falls and head injuries. Bindings set for your weight and level, a helmet, leg strength "
                 "work and stopping before you're exhausted all help.",
     "cost": "Skiing is expensive: a day lift ticket at a big US resort often costs $100 to $250 or more, and rentals "
             "about $40 to $70 a day. Buying passes early (like Epic or Ikon), skiing midweek and choosing smaller local "
             "hills save a lot.",
     "skills": [
         ([r"(make|makes|making) (their own |its own |artificial |fake |man made |more )?snow", r"snow ?making",
           r"(use|uses|using) (artificial|fake|man made) snow", r"(artificial|fake|man made) snow", r"snow guns?",
           r"snow cannons?", r"(enough|not enough|little|lack of) snow"],
          "Yes, most ski resorts make their own snow: snow guns spray a fine mist of water into cold air, where it "
          "freezes into tiny ice grains, which works best below about -2 C (28 F) in dry air. Many resorts can cover "
          "their main runs this way, so check the resort's snow report and open-runs page before you go."),
         ([r"stop(ping)?", r"slow down", r"pizza"],
          "To stop, push the tails of your skis out into a wedge, the pizza, with the tips close together, and press on "
          "the inside edges; the wider the wedge, the faster you slow. Once you're linking turns, a hockey stop, "
          "turning both skis sideways across the hill, is quicker."),
         ([r"turn(s|ing)?", r"parallel"],
          "To turn, look where you want to go, shift your weight onto the downhill ski and gently roll your knees and "
          "ankles toward the turn. Start with wedge turns, then bring your skis parallel as you get faster, keeping your "
          "hands forward and your weight centered."),
     ]},

    {"id": "snowboarding",
     "names": ["snowboarding", "snowboard", "snowboards", "snowboarder", "snowboarders"],
     "overview": "Snowboarding means riding down a snowy slope standing sideways on a single board, with both feet "
                 "strapped in. It grew out of surfing and skateboarding in the 1960s and 70s and became an Olympic "
                 "sport in 1998, with halfpipe, slopestyle, big air and racing events.",
     "places": "Great snowboarding resorts include Whistler in Canada, Mammoth Mountain and Jackson Hole in the US, Niseko "
                 "in Japan, and Laax in Switzerland, with their big terrain parks.",
     "beginner": "Take a lesson on your first day, and expect to fall a lot: wear a helmet, wrist guards and padded "
                 "shorts. You'll learn to stop and side-slip on your heel edge, then your toe edge, and most people are "
                 "linking turns by day two or three.",
     "learn_time": "Snowboarding is often harder than skiing on the first day or two, with lots of falls, but once it "
                   "clicks, usually by day three, many people progress faster. Linking smooth turns on blue runs takes "
                   "about a week of riding.",
     "equipment": "You need a snowboard, soft boots and bindings (rent them at first), a helmet and goggles, plus wrist "
                  "guards, waterproof jacket and pants, base layers, gloves or mittens and warm socks.",
     "goat": "Shaun White, with three Olympic halfpipe golds (2006, 2010 and 2018), is the most famous snowboarder ever, "
             "and Chloe Kim, the halfpipe champion at the 2018 and 2022 Olympics, leads the women.",
     "origin": "Snowboarding began in the US in 1965, when Sherman Poppen bound two skis together to make the Snurfer for "
               "his daughter, and Jake Burton Carpenter and Tom Sims built the first modern boards in the 1970s. It "
               "joined the Winter Olympics in 1998.",
     "skills": [
         ([r"stop(ping)?", r"slow down"],
          "To stop, turn your board across the slope and press onto your heel edge by sitting back slightly, as if into "
          "a chair, with your knees bent; the more edge, the quicker you stop. Practice the falling leaf, side-slipping "
          "on your heel edge, before linking turns."),
     ]},

    {"id": "surfing",
     "names": ["surfing", "surfer", "surfers", "surfboard", "surfboards", "surf lesson", "surf lessons", "learn to surf",
               "go surfing", "surf"],
     "not": ["surfing the web", "surfing the internet", "surf the web", "surf the internet", "web surfing",
             "channel surfing", "couch surfing", "couchsurfing", "surf and turf", "internet", "browser"],
     "overview": "Surfing means riding breaking waves standing on a board. It began in Polynesia and Hawaii centuries "
                 "ago, spread worldwide in the 1900s thanks to Duke Kahanamoku, and became an Olympic sport at Tokyo "
                 "2020.",
     "places": "Famous surf spots include Oahu's North Shore and Pipeline in Hawaii, Bali and the Mentawai Islands in "
                 "Indonesia, the Gold Coast in Australia, Jeffreys Bay in South Africa, Hossegor in France, Nazare in Portugal "
                 "for giant waves, and Malibu and Huntington Beach in California.",
     "olympic": "Yes, surfing became an Olympic sport at Tokyo 2020, and the Paris 2024 contest was held at Teahupo'o in "
                 "Tahiti.",
     "beginner": "Take a lesson or two at a beach with gentle, sandy-bottom waves, and start on a big soft-top foam board "
                 "of 8 to 9 feet, which is stable and easy to catch waves on. Practice the pop-up on land first, and "
                 "surf in the white water before chasing green waves.",
     "learn_time": "Most people stand up on a wave during their first or second lesson, but catching and riding unbroken "
                   "waves on your own usually takes a few months of regular surfing.",
     "origin": "Surfing began in ancient Polynesia and was central to Hawaiian culture by the time Europeans arrived in "
               "1778. Duke Kahanamoku, the Hawaiian Olympic swimmer, spread it to Australia and California in the early "
               "1900s, and it joined the Olympics in 2020.",
     "goat": "Kelly Slater is widely considered the greatest surfer of all time, with a record 11 world titles between "
             "1992 and 2011, and Stephanie Gilmore, with eight world titles, holds the women's record.",
     "equipment": "As a beginner you need a soft-top board of 8 to 9 feet, a leash, surf wax and, in cooler water, a "
                  "wetsuit (a 3/2 mm suit suits most temperate water). Rent first, and buy once you know the size you "
                  "like.",
     "safety": "Surf at a lifeguarded beach that suits your level, check the surf report, and learn to spot rip currents, "
               "which you escape by paddling parallel to shore. Always wear a leash, cover your head when you fall, and "
               "never surf alone.",
    },

    {"id": "skateboarding",
     "names": ["skateboarding", "skateboard", "skateboards", "skateboarder", "skateboarders", "skate park", "skatepark",
               "skate parks", "skateparks"],
     "overview": "Skateboarding means riding and doing tricks on a small board with four wheels, in the street or at "
                 "skateparks. It grew out of California surf culture in the 1950s and 60s, and street and park events "
                 "joined the Olympics at Tokyo 2020.",
     "olympic": "Yes, skateboarding debuted at Tokyo 2020 with street and park events, and Japanese skaters have won many of "
                 "the golds.",
     "beginner": "Start on smooth, flat ground with a complete board around 8 inches wide, a helmet and wrist guards. "
                 "Learn your stance, pushing, riding and stopping with your back foot first, then turning by leaning, "
                 "before trying an ollie.",
     "goat": "Tony Hawk, who landed the first 900 at the 1999 X Games, is the most famous skateboarder ever, and Rodney "
             "Mullen, the inventor of the flat-ground ollie and many street tricks, is often called the most "
             "influential.",
     "origin": "Skateboarding started in California in the 1950s, when surfers attached roller-skate wheels to wooden "
               "boards to surf the streets, and urethane wheels in the 1970s made modern tricks possible. It debuted at "
               "the Olympics in 2021.",
     "equipment": "You need a complete skateboard (deck, trucks and wheels; a deck about 8 inches wide suits most "
                  "adults), flat-soled skate shoes, a helmet, and wrist guards and knee pads while learning.",
     "skills": [
         ([r"ollies?"],
          "For an ollie, put your back foot on the tail and your front foot just behind the front bolts, crouch, then "
          "snap the tail down hard while jumping and sliding your front foot up toward the nose to level the board. "
          "Practice standing still on grass or carpet first."),
         ([r"tricks?", r"what (should|can) i (learn|try) (first|next)"],
          "Start with pushing, kickturns and manuals (riding on your back wheels), then the ollie, the base of most "
          "street tricks. After that come the pop shove-it, frontside and backside 180s, the kickflip and heelflip, and "
          "50-50 grinds and boardslides on a low ledge or rail."),
     ]},

    {"id": "climbing",
     "names": ["rock climbing", "bouldering", "climbing gym", "climbing gyms", "climbing wall", "sport climbing",
               "indoor climbing", "free solo", "free soloing"],
     "overview": "Rock climbing means climbing natural rock or indoor walls, either bouldering on short walls over crash "
                 "pads or roped climbing with a harness and a belayer. It joined the Olympics at Tokyo 2020 and has "
                 "boomed thanks to climbing gyms.",
     "olympic": "Yes, sport climbing debuted at Tokyo 2020, and from Paris 2024 it has two events: speed, and a combined "
                 "boulder and lead event.",
     "beginner": "Start at an indoor climbing gym with an intro or belay class: bouldering needs only climbing shoes, "
                 "while roped climbing adds a harness and a belay lesson. Climb with straight arms, push with your legs, "
                 "and start on the easiest grades.",
     "equipment": "For bouldering you need snug climbing shoes and a chalk bag; for roped climbing add a harness, a "
                  "belay device with a locking carabiner and, outdoors, a helmet. Gyms rent all of it.",
     "benefits": "Climbing builds grip, back, arm and core strength, plus balance, flexibility and problem-solving, and "
                 "an hour burns roughly 500 to 700 calories. Bouldering gyms are also very social.",
     "safety": "Indoor climbing is quite safe with proper training: learn to belay and tie in correctly, do partner "
               "checks every time, and fall with bent knees onto the pad when bouldering. Outdoors, wear a helmet and "
               "climb with experienced partners.",
     "skills": [
         ([r"(climbing|bouldering|route|routes|problem|problems|difficulty) grades?", r"grades? (mean|work)",
           r"grading (system|scale)s?", r"what (do|does) (the )?grades? mean", r"v\d{1,2}", r"5 \d{1,2}[abcd]?"],
          "Bouldering problems are graded on the V scale in North America, from V0 (easy) up to V17, or the Font scale "
          "in Europe; roped routes use the Yosemite Decimal System in the US, from 5.5 up to 5.15d, or French grades from "
          "4 to 9c. Most beginners start around V0 to V2 or 5.6 to 5.9, and gyms often add their own color systems."),
     ],
    },

    {"id": "bowling",
     "names": ["bowling", "ten pin", "tenpin", "bowling alley", "bowling ball", "bowling league"],
     "not": ["cricket", "lawn bowling", "lawn bowls"],
     "overview": "In ten-pin bowling you roll a heavy ball down a 60-foot lane to knock down ten pins, with two tries per "
                 "frame and ten frames per game. A strike knocks all ten down with the first ball, a spare with two, and "
                 "a perfect game is 300.",
     "olympic": "No, bowling isn't an Olympic sport, though ten-pin bowling was a demonstration event at the 1988 Seoul "
                 "Olympics and is played at the Pan American and Asian Games.",
     "scoring": "A game has ten frames with two rolls each. A strike scores 10 plus your next two rolls, a spare 10 plus "
                "your next roll, and otherwise you score the pins knocked down; a strike in the tenth frame earns bonus "
                "rolls, and 12 strikes in a row make a perfect 300.",
     "equipment": "Pick a house ball about 10% of your body weight, up to 16 pounds, with finger holes that let your "
                  "thumb slide out easily, and rent bowling shoes, which slide on the approach.",
     "beginner": "Aim at the arrows about 15 feet down the lane rather than the pins, take a smooth four-step approach, "
                 "and swing your arm straight like a pendulum, releasing the ball low past your ankle. Consistency beats "
                 "power.",
     "skills": [
         ([r"hook\w*", r"curve the ball", r"spin the ball"],
          "To throw a hook, keep your wrist firm with your hand under the ball, then release your thumb first and lift "
          "with your fingers as you rotate your hand like a handshake, so the ball rolls off with side spin. A "
          "reactive-resin ball makes it much easier."),
         ([r"spares?"],
          "To pick up spares, use the 3-6-9 system: for pins on the right, move your feet left about 3, 6 or 9 boards "
          "while aiming at the same arrow, and the reverse for pins on the left. Many bowlers switch to a straight shot "
          "with a plastic ball for single-pin spares."),
         ([r"strikes?", r"(higher|better|bigger) (score|scores|average)", r"improve my (score|average)"],
          "For more strikes, aim for the pocket, between the 1 and 3 pins for right-handers (1 and 2 for lefties): "
          "pick a target arrow, usually the second from the right, start from the same spot every time and keep your "
          "swing straight. A slight hook into the pocket carries far more strikes than a straight ball."),
         ([r"handicaps?"],
          "A league handicap evens out bowlers of different levels: it's usually 80 to 90 percent of the gap between "
          "your average and a base score, often 200 to 230, added to every game. Averaging 150 in a league using 90% "
          "of 220, you'd get 63 pins a game."),
     ]},
]
