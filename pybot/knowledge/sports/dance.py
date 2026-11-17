"""Dance as an activity: dancing in general, ballet, salsa, hip-hop, ballroom and tap. Format in
pybot/modules/sports.py; how to add a row in docs/activities.md.

Going to see a ballet or a dance show is entertainment, so those phrases veto the rows here;
"what are some popular dance styles" lists stay with the examples module."""

_DANCE_START = ("Try a drop-in beginner class at a local studio or community center, since many offer a free first "
                "lesson, and pick a style whose music you love, like salsa, hip-hop or ballroom. Go once or twice a "
                "week, practice the basic steps at home with online videos, and expect to feel awkward at first: "
                "everyone does.")

_WATCHING = ["to the ballet", "see the ballet", "seeing the ballet", "watch the ballet", "watching the ballet",
             "at the ballet", "ballet tickets", "ballet performance", "ballet show", "ballet flats", "ballet flat",
             "ballet pumps", "dance show", "dance recital tickets", "dance music", "dance party", "dance parties",
             "school dance", "dancing with the stars", "dance songs", "dance song", "first dance song",
             "nutcracker", "swan lake", "going to a ballet", "go to a ballet", "see a ballet", "watch a ballet",
             "attend a ballet", "attending a ballet"]

SPORTS = [
    {"id": "dance",
     "names": ["dancing", "dance class", "dance classes", "dance lesson", "dance lessons", "dance studio",
               "dance studios", "learn to dance", "learning to dance", "dancer", "dancers", "dance teacher",
               "dance instructor", "dance as a hobby", "take up dance", "start dancing", "dance workout",
               "dance workouts", "dance fitness"],
     "not": _WATCHING + ["dancing queen", "pole dancing", "going dancing", "go dancing", "go out dancing",
                         "night out", "nightclub", "club tonight"],
     "benefits": "Yes, dancing is great exercise: an hour can burn 300 to 500 calories, and it builds heart fitness, "
                 "leg strength, balance and coordination. Learning routines also keeps your memory sharp, and studies "
                 "link regular social dancing to a lower risk of dementia in older adults.",
     "beginner": _DANCE_START,
     "first_time": _DANCE_START,
     "age": "It's never too late to start dancing: plenty of adults begin in their 30s, 40s and beyond, and most "
            "studios run adult beginner classes. Social styles like salsa, swing and ballroom are especially easy to "
            "start later, and kids can join creative movement classes from about age 3.",
     "late_start": "It's never too late to start dancing: plenty of adults begin in their 30s, 40s and beyond, and most "
            "studios run adult beginner classes. Social styles like salsa, swing and ballroom are especially easy to "
            "start later, and kids can join creative movement classes from about age 3.",
     "wear": "Wear comfortable clothes you can move in, like leggings or joggers and a fitted top, and match your "
             "shoes to the style: ballet slippers for ballet, tap shoes for tap, suede-soled shoes for salsa and "
             "ballroom, and clean sneakers for hip-hop. Sticky rubber soles make turns hard on your knees.",
     "learn_time": "Most people pick up the basic steps of a social dance like salsa or swing in four to six weekly "
                   "classes and feel comfortable dancing socially within a few months. Technical styles like ballet "
                   "or tap take years to master, but they're fun from the first class.",
     "skills": [
         ([r"(which|what) (dance )?(style|styles|dance|dances|kind of dance|type of dance|kind of dancing|type of dancing)"
           r" (should|would|is best|is easiest|to start|to learn|do you recommend|is good)",
           r"(easiest|best) (dance|dances|style|styles)( style)? (to learn|for beginners|for adults|to start|for me)"],
          "Salsa and swing are the easiest social dances to pick up, hip-hop suits you if you like energetic "
          "choreography, ballroom is lovely for couples, and ballet or contemporary build technique and grace. Try "
          "a drop-in class in two or three styles and stick with the one whose music you love."),
     ]},

    {"id": "ballet",
     "names": ["ballet", "ballet class", "ballet classes", "ballet lessons", "ballet lesson", "ballet dancer",
               "ballet dancers", "ballerina", "ballerinas", "adult ballet", "ballet school", "pointe shoes"],
     "not": _WATCHING,
     "overview": "Ballet is a classical dance form that began in the Italian Renaissance courts and was codified in "
                 "France under Louis XIV, which is why its terms, like plié and pirouette, are French. It's known for "
                 "turnout, pointe work and famous works like Swan Lake and The Nutcracker.",
     "origin": "Ballet began in the Italian Renaissance courts of the 1400s and 1500s and took shape in France, where "
               "Louis XIV, a keen dancer, founded the Royal Academy of Dance in 1661, which is why its terms are "
               "French. Russia later made it famous with Tchaikovsky's Swan Lake and The Nutcracker.",
     "age": "It's never too late for ballet as a hobby: many studios run adult beginner classes, and adults who "
            "start in their 30s, 40s or later improve steadily with one or two classes a week. A professional "
            "career needs training from childhood, and kids usually start pre-ballet around age 3 to 5.",
     "late_start": "It's never too late for ballet as a hobby: many studios run adult beginner classes, and adults who "
            "start in their 30s, 40s or later improve steadily with one or two classes a week. A professional "
            "career needs training from childhood, and kids usually start pre-ballet around age 3 to 5.",
     "beginner": "Look for a beginner class at a local studio, adult or children's, go once or twice a week, and "
                 "learn the basics at the barre first: the five positions, pliés, tendus and relevés. Arrive early to "
                 "warm up, and expect a few awkward months; showing up matters more than flexibility at the start.",
     "wear": "Beginners wear a leotard and tights, or fitted leggings and a top, with soft leather or canvas ballet "
             "slippers, and tie long hair in a bun; check the studio's dress code, since many have one for kids. "
             "Pointe shoes come only after several years of training and a teacher's go-ahead.",
     "benefits": "Ballet builds strength in your legs, feet and core, along with flexibility, posture, balance and "
                 "coordination, and a class is a solid full-body workout. Plenty of athletes, including football "
                 "players, take ballet to improve their footwork and body control.",
     "famous": "Famous ballet dancers include Rudolf Nureyev, Mikhail Baryshnikov, Anna Pavlova, Margot Fonteyn and "
               "Misty Copeland, the first Black female principal dancer at American Ballet Theatre. Top companies "
               "are the Bolshoi, the Mariinsky, the Paris Opera Ballet, the Royal Ballet and New York City Ballet.",
     "learn_time": "Learning the positions and basic barre work takes a few months of weekly classes, but ballet "
                   "technique takes years: professional dancers train for about ten years before joining a company, "
                   "and pointe work usually starts after three to five years of training.",
     },

    {"id": "salsa",
     "names": ["salsa dancing", "salsa dance", "salsa dancer", "salsa dancers", "salsa class", "salsa classes",
               "salsa lessons", "salsa lesson", "dance salsa", "dancing salsa", "salsa night", "salsa club",
               "salsa clubs"],
     "overview": "Salsa is a lively partner dance that grew out of Cuban son and mambo among Latin communities in New "
                 "York in the 1960s and 70s. It's danced to an eight count, three steps for every four beats, and the "
                 "main styles are LA style (On1), New York style (On2) and Cuban casino.",
     "origin": "Salsa grew out of Cuban son, mambo and cha-cha-chá, mixed with Puerto Rican and other Latin rhythms, "
               "in New York's Latin communities in the 1960s and 70s. The Fania Records label and stars like Celia "
               "Cruz, Héctor Lavoe and Tito Puente made the music, and the dance, famous.",
     "beginner": "Start with a beginner series or the drop-in class before a social night, where you'll learn the "
                 "basic step, the right turn and the cross-body lead that most salsa is built on. You don't need a "
                 "partner, since classes rotate partners, and weekly practice gets most people dancing socially in "
                 "a few months.",
     "wear": "Wear comfortable clothes you can turn in and shoes with smooth soles, ideally suede-soled dance shoes, "
             "since sneakers grip the floor and strain your knees on turns. Many women dance in low heels with an "
             "ankle strap; skip loose sleeves and bags that catch during turns.",
     "learn_time": "Most people learn the basic step and a few turns in four to six weekly classes and can enjoy "
                   "social dancing in about three to six months. Practicing the basic to music at home and going to "
                   "social nights speeds things up a lot.",
     "benefits": "Salsa is a great workout: an hour of dancing can burn 400 calories or more, and it builds "
                 "coordination, balance and leg strength. It's also very social, a fun way to meet people, and the "
                 "music makes you forget you're exercising.",
     },

    {"id": "hip_hop_dance",
     "names": ["hip hop dance", "hip hop dancing", "hip hop dancer", "hip hop dancers", "hip hop class",
               "hip hop classes", "hip hop dance class", "hip hop dance classes", "breakdancing", "break dancing",
               "breakdance", "breakdancer", "breakdancers", "b boy", "b girl", "bboy", "bgirl", "popping and locking"],
     "overview": "Hip-hop dance grew out of 1970s street and party culture in New York and California, and it covers "
                 "breaking (breakdancing), popping, locking, krumping and the choreography you see in music videos. "
                 "Breaking made its Olympic debut at Paris 2024.",
     "beginner": "Start with a beginner or open-level class at a studio, or follow beginner tutorials online, and "
                 "learn the basic grooves like the bounce, the rock and the two-step before full routines. Hip-hop is "
                 "about rhythm and attitude more than flexibility, so go regularly and film yourself to see progress.",
     "wear": "Wear loose, comfortable clothes like joggers or sweatpants and a T-shirt or hoodie, and clean, flat "
             "sneakers with smooth soles that let you turn; high-tops are popular. Skip jeans and anything tight, "
             "and bring water.",
     "benefits": "Hip-hop is a high-energy cardio workout that can burn 400 to 500 calories an hour, and it builds "
                 "coordination, rhythm, leg strength and stamina. It's creative and confidence-building too, which "
                 "makes it a favorite with kids and teens.",
     "age": "Many studios run hip-hop classes from about age 5 or 6, and it's popular with kids and teens because "
            "it's energetic and set to music they know. Adults can start at any age, and adult beginner classes are "
            "common.",
     "olympic": "Breaking, the athletic style of hip-hop dance, made its Olympic debut at Paris 2024, where Ami Yuasa "
                "of Japan and Phil Wizard of Canada won the first gold medals, but it isn't on the program for Los "
                "Angeles 2028.",
     },

    {"id": "ballroom",
     "names": ["ballroom dancing", "ballroom dance", "ballroom dancer", "ballroom dancers", "ballroom dances",
               "ballroom", "dancesport", "waltz", "foxtrot", "quickstep", "cha cha"],
     "not": ["ballroom blitz", "ballroom rental", "hotel ballroom", "wedding venue"],
     "overview": "Ballroom dancing is partner dancing in two families: the smooth or Standard dances (waltz, foxtrot, "
                 "tango, quickstep and Viennese waltz) and the Latin dances (cha-cha, samba, rumba, paso doble and "
                 "jive). Competitive ballroom is called DanceSport.",
     "beginner": "Most couples start with a beginner group class or a few private lessons, learning a smooth dance "
                 "like the foxtrot or waltz and a Latin one like the rumba or cha-cha, since those basics carry over. "
                 "Go weekly, practice the basic steps together at home, and try the studio's social dance nights.",
     "wear": "For lessons, wear comfortable clothes you can move in and shoes with smooth or suede soles: men often "
             "wear leather-soled dress shoes and women low heels with an ankle strap. Avoid rubber sneakers, which "
             "stick to the floor on turns.",
     "benefits": "Ballroom dancing is a moderate workout that improves balance, posture, coordination and stamina, "
                 "and an hour of social dancing can burn 250 to 400 calories. Learning routines with a partner is "
                 "good for memory and connection, and it's easy on the joints.",
     "origin": "Ballroom dancing grew from European court and social dances: the waltz took off in Vienna in the late "
               "1700s, the tango came from Buenos Aires, and the Latin dances from Cuba, Brazil and Spain. The modern "
               "styles were standardized in England in the 1920s.",
     "skills": [
         ([r"(which|what) (dance|dances|one|style) (should|to|first|do you recommend|is easiest)",
           r"(learn|start with) first", r"easiest (ballroom )?dance"],
          "Start with the foxtrot or waltz for the smooth dances and the rumba or cha-cha for the Latin ones, since "
          "their basic steps are simple and fit lots of music. East Coast swing is another easy, fun first dance "
          "that works at parties and weddings."),
     ]},

    {"id": "tap_dance",
     "names": ["tap dance", "tap dancing", "tap dancer", "tap dancers", "tap shoes", "tap class", "tap classes"],
     "overview": "Tap is a rhythmic dance in which shoes fitted with metal plates on the toe and heel become a "
                 "percussion instrument. It grew in the US in the 1800s from African American, Irish and English step "
                 "dancing, and Bill 'Bojangles' Robinson, Fred Astaire and Gregory Hines made it famous.",
     "equipment": "You need tap shoes, leather shoes with metal taps on the toe and heel: beginners can start with an "
                  "affordable oxford or Mary Jane style from brands like Capezio or Bloch. Wear clothes you can move "
                  "in, and practice on a wooden floor or a tap board rather than concrete or tile.",
     "beginner": "Start with a beginner class, where you'll learn the basic sounds, like toe taps, heel drops, "
                 "shuffles, flaps and ball changes, and how they combine into time steps. Practice a few minutes a "
                 "day on a wooden board and count out loud: tap is all about rhythm.",
     "benefits": "Tap is a fun cardio workout that builds rhythm, coordination, balance and strong calves and ankles, "
                 "and remembering the steps keeps your mind busy too, which is why it's popular with older adults as "
                 "well as kids.",
     },
]
