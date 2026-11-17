"""Cells for sports whose tables were thin (see docs/sports.md): the common asks (kinds, history,
rules, Olympic status, records, big events) for sports that had only a few aspects, so an ask
about one of them gets an answer instead of the ask-for-details reply. Extension entries: they
fill gaps only, and skill rows (technique first, then lists) are added after the sport's own."""

SPORTS = [
    # ---- Sports whose "events" are their disciplines or apparatus: "the main events in gymnastics" ----
    {"id": "gymnastics", "events_are_kinds": True},
    {"id": "figure_skating", "events_are_kinds": True},
    {"id": "swimming", "events_are_kinds": True},
    {"id": "track", "events_are_kinds": True},
    {"id": "skiing", "events_are_kinds": True},
    {"id": "snowboarding", "events_are_kinds": True},
    {"id": "fencing", "events_are_kinds": True},
    {"id": "horse_riding", "events_are_kinds": True},
    {"id": "climbing", "events_are_kinds": True},
    {"id": "archery", "events_are_kinds": True},
    {"id": "wrestling", "events_are_kinds": True},
    # ---- The biggest competitions, for sports whose tables had none ----
    {"id": "gymnastics",
     "events": "The biggest gymnastics competitions are the Olympics and the World Championships, held most years, followed "
               "by the European Championships, the World Cup series and national championships like the US Championships. In "
               "the US, college gymnastics also draws big crowds."},
    {"id": "volleyball",
     "events": "The biggest volleyball events are the Olympics, indoor and beach, and the World Championships every four "
               "years, plus the yearly Volleyball Nations League. The strongest club leagues are in Italy, Poland, Brazil "
               "and Turkey, and the US has big college championships."},
    {"id": "boxing",
     "events": "The biggest boxing events are world title fights for the WBA, WBC, IBF and WBO belts, usually on "
               "pay-per-view, and undisputed fights that unify all four. The Olympics are the top amateur stage, and famous "
               "venues include Madison Square Garden and the MGM Grand in Las Vegas."},
    {"id": "mma",
     "events": "The UFC runs the biggest MMA events, with numbered pay-per-view cards and regular Fight Nights headlined by "
               "title fights, and the PFL and ONE Championship are the next biggest promotions."},
    {"id": "wrestling",
     "events": "The biggest amateur wrestling events are the Olympics and the World Championships in freestyle and "
               "Greco-Roman, and in the US the NCAA championships and high school state tournaments. In pro wrestling, "
               "WrestleMania is WWE's biggest show."},
    {"id": "martial_arts",
     "events": "Top martial arts competitions include judo and taekwondo at the Olympics and their world championships, the "
               "karate world championships, and the IBJJF World Championships in Brazilian jiu-jitsu."},
    {"id": "skateboarding",
     "events": "The biggest skateboarding contests are the Olympics, with street and park events since 2021, the X Games, "
               "Street League Skateboarding and the World Skateboarding Championships."},
    {"id": "skiing",
     "events": "The biggest ski races are the Winter Olympics, the World Championships every two years and the season-long "
               "World Cup, with classics like the Hahnenkamm downhill in Kitzbuhel. Freestyle skiers also compete at the X "
               "Games."},
    {"id": "snowboarding",
     "events": "The biggest snowboarding contests are the Winter Olympics, the Winter X Games in Aspen and the FIS World Cup "
               "and World Championships, in halfpipe, slopestyle, big air and snowboard cross, plus backcountry events like "
               "the Natural Selection Tour."},
    {"id": "running",
     "events": "The biggest races are the World Marathon Majors, like Boston, London, Berlin, Chicago, New York and Tokyo, "
               "plus the Olympics and the World Athletics Championships for elite runners. Huge community races and free "
               "weekly parkrun 5Ks draw millions too."},
    {"id": "softball",
     "events": "The biggest softball events are the Women's College World Series in Oklahoma City, hugely popular in the US, "
               "the World Cup, and the Olympics, where softball returned in 2021 and comes back in 2028."},
    {"id": "table_tennis",
     "events": "The biggest table tennis events are the Olympics, the World Championships and the WTT series, topped by its "
               "Grand Smashes, plus the World Cup. China wins most of them."},
    {"id": "badminton",
     "events": "The biggest badminton events are the Olympics, the World Championships, the All England Open, the oldest "
               "tournament, and the World Tour Finals, plus the Thomas Cup and Uber Cup for men's and women's teams."},
    {"id": "surfing",
     "events": "The top surfing competition is the World Surf League's Championship Tour, with stops at famous breaks like "
               "Pipeline in Hawaii, Teahupo'o in Tahiti and Bells Beach in Australia, plus the Olympics since 2021 and "
               "big-wave contests at spots like Nazare."},
    {"id": "lacrosse",
     "events": "The biggest lacrosse events are the NCAA championships over Memorial Day weekend, the Premier Lacrosse "
               "League, the World Championships and the indoor National Lacrosse League. Lacrosse returns to the Olympics in "
               "2028."},
    {"id": "bowling",
     "events": "The biggest bowling events are the PBA Tour's majors, including the US Open, the USBC Masters, the PBA World "
               "Championship and the Tournament of Champions, plus the women's PWBA tour."},
    {"id": "archery",
     "events": "The biggest archery events are the Olympics, the World Archery Championships and the Archery World Cup, all "
               "with recurve bows, and compound archers have their own world events. South Korea dominates Olympic archery."},
    {"id": "fencing",
     "events": "The top fencing events are the Olympics and the World Championships in foil, epee and sabre, plus the World "
               "Cup and Grand Prix circuit, and in the US the NCAA championships."},
    {"id": "climbing",
     "events": "The biggest climbing competitions are the Olympics, where climbing debuted in 2021, and the World Cup and "
               "World Championships in bouldering, lead and speed."},
    {"id": "triathlon",
     "events": "The biggest triathlons are the Olympics, the World Triathlon Championship Series, and the Ironman World "
               "Championship in Kona, Hawaii, along with the Ironman 70.3 World Championship."},
    {"id": "pickleball",
     "events": "The biggest pickleball events are the USA Pickleball National Championships, the US Open Pickleball "
               "Championships in Naples, Florida, and the pro tours, the PPA Tour and Major League Pickleball."},
    {"id": "darts",
     "events": "The biggest darts event is the PDC World Championship at London's Alexandra Palace every December and "
               "January, followed by the Premier League, the World Matchplay and the Grand Slam of Darts."},
    {"id": "curling",
     "events": "The biggest curling events are the Winter Olympics and the World Championships every spring, and in Canada "
               "the Brier for men and the Scotties Tournament of Hearts for women."},
    {"id": "field_hockey",
     "events": "The biggest field hockey events are the Olympics, the World Cup every four years and the FIH Pro League, "
               "with the Netherlands, Belgium, Germany, Australia and India among the top teams."},
    {"id": "horse_riding",
     "events": "The top equestrian competitions are the Olympics, with dressage, show jumping and eventing, the FEI World "
               "Championships, and famous events like the Badminton and Burghley horse trials."},
    {"id": "gymnastics",
     # A named discipline has its own events: the artistic apparatus list would miss the point.
     "facts": [
         ([r"rhythmic"],
          "Rhythmic gymnastics blends ballet, dance and flexibility with handling an apparatus to music: the hoop, "
          "ball, clubs and ribbon at senior level, plus the rope for juniors. Gymnasts compete individually or in "
          "groups of five, and it's an Olympic sport for women."),
         ([r"trampoline", r"trampolining", r"tumbling", r"double mini"],
          "Trampoline gymnastics has been Olympic since 2000 for individual men and women, who perform ten-skill "
          "routines of flips and twists, and the world championships add synchronized trampoline, double "
          "mini-trampoline and tumbling."),
         ([r"acrobatic", r"acro"],
          "Acrobatic gymnastics is done in pairs and small groups, with partners balancing, throwing and catching "
          "each other: the events are women's, men's and mixed pairs, women's groups of three and men's groups of "
          "four, each with balance, dynamic and combined routines."),
         ([r"aerobic gymnastics", r"aerobics gymnastics"],
          "Aerobic gymnastics features high-energy routines to music with jumps, push-ups, kicks and splits, in "
          "individual, mixed pairs, trio and group events, plus aerobic dance and step."),
     ]},
    {"id": "gymnastics",
     "format": "A women's floor or beam routine can last up to 90 seconds and a men's floor routine up to 70, while bars "
               "and the other apparatus routines take about 30 seconds to a minute and a vault is a single jump. A "
               "meet runs a few hours, with gymnasts rotating through the events."},
    {"id": "figure_skating",
     "aka": ["figure skate", "figure skates", "figure skated"],
     "format": "A singles short program lasts about 2 minutes 40 seconds and a free skate about 4 minutes, for both "
               "men and women; pairs and ice dance programs are similar. A whole competition runs over two or three "
               "days, with the short program or rhythm dance first and the free skate after.",
     "types":"Figure skating has four Olympic disciplines: men's and women's singles, pairs, with lifts, throw "
              "jumps and the death spiral, and ice dance, which focuses on rhythm, footwork and close partnering. "
              "The Olympics also hold a team event, and synchronized skating, with teams of 16, has its own world "
              "championships.",
     "origin": "People skated on bone blades in Scandinavia thousands of years ago, and figure skating grew out of "
               "18th-century Britain, where skaters traced patterns, or figures, on the ice; those compulsory figures "
               "stayed in competition until 1990. In the 1860s the American Jackson Haines added music and dance, and "
               "the first world championships were held in 1896.",
     "olympic": "Yes, figure skating is the oldest Winter Olympic sport: it was held at the 1908 London Summer Games "
                "and has been in every Winter Olympics since the first in 1924. Ice dance was added in 1976 and the "
                "team event in 2014.",
     "rules": "Singles skaters perform a short program of about 2 minutes 40 seconds with required jumps, spins and "
              "footwork, then a free skate of about 4 minutes, and the two scores are added. Each fall costs at least "
              "a point, pairs add lifts and throws, and ice dance has no big jumps.",
     "records": "Sonja Henie, Irina Rodnina and Gillis Grafstrom share the record of three Olympic gold medals, and "
                "Henie, Rodnina and Ulrich Salchow each won ten world titles. Canada's Tessa Virtue and Scott Moir, "
                "with five Olympic medals, are the most decorated figure skaters, and Ilia Malinin landed the first "
                "quad axel in 2022.",
     "events": "The biggest competitions are the Winter Olympics every four years and the World Championships every "
               "March, followed by the European and Four Continents Championships and the autumn Grand Prix series "
               "(including Skate America, Skate Canada and the NHK Trophy), which ends in the Grand Prix Final in "
               "December.",
     "skills": [
         ([r"(land|landing|learn|learning|do|doing|practice|practicing) (a |an |my |the |your |her |his )?(first )?"
           r"(single |double |triple |quad )?(jump|jumps|axel|lutz|salchow|toe loop|flip)"],
          "Learn jumps off the ice first: practice the rotation on the floor, then on the ice start with a waltz jump "
          "and single salchow and toe loop. Keep your weight over your skating foot, pull your arms in tight to spin, "
          "and land on one foot on a backward outside edge with your free leg extended. A coach makes it much safer."),
         ([r"dizzy", r"dizziness", r"(not|never|without) (get|getting|feel|feeling) (sick|dizzy)"],
          "Skaters still feel some dizziness, but years of spinning train the brain to dampen the signals from the "
          "inner ear, and they keep their head steady through the spin and fix their eyes on one spot as they come "
          "out of it, the way dancers spot a turn."),
         ([r"spin(s|ning)? (so )?fast", r"spin faster", r"how (do|does|can) (they|skaters|figure skaters|a skater|she|he) spin"],
          "Skaters spin faster by pulling their arms and free leg in close to the body, which keeps the same "
          "momentum in a smaller circle, the way an office chair speeds up when you tuck in your legs. Top skaters "
          "reach several revolutions a second, then open their arms to slow down."),
         ([r"jumps?", r"axels?", r"lutz", r"salchows?", r"toe loops?"],
          "There are six main jumps: the toe loop, salchow, loop, flip, lutz and axel, roughly in order of "
          "difficulty. The axel is the only one taken off forward, so it has an extra half turn: a triple axel is "
          "three and a half rotations. Top men land quads, four rotations, and Ilia Malinin landed the first quad "
          "axel in 2022."),
     ]},
]
