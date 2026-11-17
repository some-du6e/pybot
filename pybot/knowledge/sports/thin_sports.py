"""Cells for sports whose tables were thin (see docs/sports.md): the common asks (kinds, history,
rules, Olympic status, records, big events) for sports that had only a few aspects, so an ask
about one of them gets an answer instead of the ask-for-details reply. Extension entries: they
fill gaps only, and skill rows (technique first, then lists) are added after the sport's own."""

SPORTS = [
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
