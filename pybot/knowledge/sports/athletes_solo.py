"""Famous athletes in individual sports: tennis, golf, track and field, swimming, gymnastics,
boxing and MMA, motor racing, cycling and winter and action sports. Format in
pybot/modules/sports.py."""

ATHLETES = [
    # ---- Tennis ----
    {"id": "serena_williams", "sport": "tennis", "names": ["serena williams", "serena"],
     "bio": "Serena Williams is one of the greatest tennis players of all time. She won 23 Grand Slam singles titles, "
            "the most in the Open era, spent 319 weeks at No. 1, and won four Olympic golds, three in doubles with her "
            "sister Venus; her power serve changed women's tennis, and she retired in 2022."},
    {"id": "venus_williams", "sport": "tennis", "names": ["venus williams"],
     "bio": "Venus Williams won seven Grand Slam singles titles, five of them at Wimbledon, plus 14 Grand Slam doubles "
            "titles and four Olympic golds with her sister Serena. She also led the fight for equal prize money at "
            "Wimbledon, won in 2007."},
    {"id": "roger_federer", "sport": "tennis", "names": ["roger federer", "federer"],
     "bio": "Roger Federer is a Swiss player famous for his graceful, effortless style. He won 20 Grand Slam singles "
            "titles, including a men's record eight Wimbledons, and spent a record 237 straight weeks at No. 1, before "
            "retiring in 2022."},
    {"id": "rafael_nadal", "sport": "tennis", "names": ["rafael nadal", "rafa nadal", "nadal", "rafa"],
     "bio": "Rafael Nadal is a Spanish left-hander known as the King of Clay: he won the French Open a record 14 times "
            "among his 22 Grand Slam singles titles, plus Olympic singles gold in 2008. Famous for his heavy topspin and "
            "fighting spirit, he retired in November 2024."},
    {"id": "novak_djokovic", "sport": "tennis", "names": ["novak djokovic", "novak djoković", "djokovic", "djoković",
                                                          "nole"],
     "bio": "Novak Djokovic is a Serbian player with the strongest claim to the greatest of all time: a men's record 24 "
            "Grand Slam singles titles, including 10 Australian Opens, the most weeks at world No. 1, and Olympic gold "
            "in 2024. His return of serve and flexibility are legendary."},
    {"id": "andy_murray", "sport": "tennis", "names": ["andy murray"],
     "bio": "Andy Murray is a Scottish player who won three Grand Slam titles, including Wimbledon in 2013, the first "
            "British men's champion there in 77 years, and again in 2016. He's the only player to win two Olympic "
            "singles golds (2012 and 2016), and he retired in 2024."},
    {"id": "steffi_graf", "sport": "tennis", "names": ["steffi graf"],
     "bio": "Steffi Graf is a German player who won 22 Grand Slam singles titles and in 1988 achieved the only Golden "
            "Slam: all four majors plus Olympic gold in the same year. She spent a record 377 weeks at No. 1 and is "
            "married to Andre Agassi."},
    {"id": "martina_navratilova", "sport": "tennis", "names": ["martina navratilova", "navratilova"],
     "bio": "Martina Navratilova won 18 Grand Slam singles titles, a record nine at Wimbledon, plus 31 major women's "
            "doubles titles and 10 mixed. Her serve-and-volley game and fitness training transformed women's tennis."},
    {"id": "billie_jean_king", "sport": "tennis", "names": ["billie jean king"],
     "bio": "Billie Jean King won 12 Grand Slam singles titles and famously beat Bobby Riggs in the 1973 Battle of the "
            "Sexes. She founded the WTA and fought for equal prize money and women's rights in sport."},
    {"id": "pete_sampras", "sport": "tennis", "names": ["pete sampras", "sampras"],
     "bio": "Pete Sampras was an American player with one of the greatest serves ever, who won 14 Grand Slam singles "
            "titles, including seven Wimbledons, and finished six straight years ranked No. 1, from 1993 to 1998."},
    {"id": "andre_agassi", "sport": "tennis", "names": ["andre agassi", "agassi"],
     "bio": "Andre Agassi was an American baseline star with a famous return of serve. He won eight Grand Slam titles "
            "and Olympic gold in 1996, becoming the first man to win all four majors plus Olympic gold, the career "
            "Golden Slam."},
    {"id": "carlos_alcaraz", "sport": "tennis", "names": ["carlos alcaraz", "alcaraz"],
     "bio": "Carlos Alcaraz is a Spanish star who became the youngest men's world No. 1 at 19, after winning the 2022 US "
            "Open. He has since won Wimbledon and the French Open more than once and is one of the leaders of tennis's "
            "new generation, with Jannik Sinner his great rival."},
    {"id": "jannik_sinner", "sport": "tennis", "names": ["jannik sinner"],
     "bio": "Jannik Sinner is an Italian player who became the first Italian men's world No. 1 in 2024. He has won "
            "several Grand Slam titles, starting with the 2024 Australian Open, plus Wimbledon in 2025, and his rivalry "
            "with Carlos Alcaraz is the biggest in the game."},
    {"id": "coco_gauff", "sport": "tennis", "names": ["coco gauff", "gauff"],
     "bio": "Coco Gauff is an American player who burst onto the scene by reaching the fourth round of Wimbledon at 15 "
            "in 2019. She won her first Grand Slam at the 2023 US Open and added the 2025 French Open."},
    {"id": "naomi_osaka", "sport": "tennis", "names": ["naomi osaka"],
     "bio": "Naomi Osaka is a Japanese player who won four Grand Slam titles, two US Opens and two Australian Opens, and "
            "was the first Asian player ranked world No. 1 in singles. She also helped open up conversations about "
            "athletes' mental health."},

    {"id": "john_mcenroe", "sport": "tennis", "names": ["john mcenroe", "mcenroe"],
     "bio": "John McEnroe is an American player famous for his serve-and-volley artistry and temper, who won seven Grand "
            "Slam singles titles, including three Wimbledons and four US Opens, plus nine major men's doubles "
            "titles. His rivalry with Bjorn Borg is legendary."},
    {"id": "bjorn_borg", "sport": "tennis", "names": ["bjorn borg", "björn borg"],
     "bio": "Bjorn Borg is a Swedish player who won 11 Grand Slam titles, six French Opens and five straight Wimbledons "
            "from 1976 to 1980, then retired at 26. His calm style earned him the nickname Ice Borg."},
    {"id": "arthur_ashe", "sport": "tennis", "names": ["arthur ashe"],
     "bio": "Arthur Ashe was the first Black man to win the US Open (1968), the Australian Open (1970) and Wimbledon "
            "(1975), and a lifelong campaigner against apartheid and for AIDS awareness. The US Open's main stadium is "
            "named after him."},
    {"id": "chris_evert", "sport": "tennis", "names": ["chris evert"],
     "bio": "Chris Evert is an American player who won 18 Grand Slam singles titles, including a record seven French "
            "Opens, with one of the best winning percentages in tennis history. Her rivalry with Martina Navratilova "
            "defined the 1970s and 80s."},
    {"id": "rod_laver", "sport": "tennis", "names": ["rod laver"],
     "bio": "Rod Laver is an Australian left-hander and the only player to win the calendar-year Grand Slam twice, in 1962 "
            "and 1969. The Australian Open's main court is named after him."},
    # ---- Golf ----
    {"id": "tiger_woods", "sport": "golf", "names": ["tiger woods"],
     "bio": "Tiger Woods is one of the greatest golfers ever: he won 15 major championships, second only to Jack "
            "Nicklaus's 18, and 82 PGA Tour events, tied with Sam Snead for the record. He won the 1997 Masters by 12 "
            "shots at 21, and his 2019 Masters win after back surgeries was one of sport's great comebacks."},
    {"id": "jack_nicklaus", "sport": "golf", "names": ["jack nicklaus", "nicklaus", "golden bear"],
     "bio": "Jack Nicklaus, the Golden Bear, holds the record of 18 major championships, including six Masters, the last "
            "at age 46 in 1986. He also finished second in majors 19 times and is widely considered the greatest golfer "
            "ever."},
    {"id": "arnold_palmer", "sport": "golf", "names": ["arnold palmer"],
     "not": ["drink", "iced tea", "lemonade", "recipe"],
     "bio": "Arnold Palmer was the charismatic American golfer who made golf a TV sport in the 1960s. He won seven "
            "majors, including four Masters, and his fans were known as Arnie's Army; the iced tea and lemonade drink "
            "is named after him."},
    {"id": "rory_mcilroy", "sport": "golf", "names": ["rory mcilroy", "mcilroy"],
     "bio": "Rory McIlroy is a Northern Irish golfer with one of the most powerful swings in the game. He won four "
            "majors between 2011 and 2014, then completed the career Grand Slam by winning the 2025 Masters, and he's "
            "a Ryder Cup stalwart for Europe."},
    {"id": "scottie_scheffler", "sport": "golf", "names": ["scottie scheffler", "scheffler"],
     "bio": "Scottie Scheffler is an American golfer who has been world No. 1 since 2023. He has won the Masters twice "
            "(2022 and 2024), the 2025 PGA Championship and the 2025 Open, and Olympic gold at Paris 2024."},
    {"id": "annika_sorenstam", "sport": "golf", "names": ["annika sorenstam", "sorenstam"],
     "bio": "Annika Sorenstam is a Swedish golfer and one of the greatest women ever to play, with 72 LPGA wins and 10 "
            "majors. In 2001 she shot 59, the first sub-60 round in LPGA history, and in 2003 she played a PGA Tour "
            "event."},

    # ---- Track and field ----
    {"id": "usain_bolt", "sport": "track", "names": ["usain bolt"],
     "bio": "Usain Bolt is a Jamaican sprinter and the fastest man ever: his world records of 9.58 seconds in the 100 m "
            "and 19.19 in the 200 m, both from 2009, still stand. He won eight Olympic golds, including the 100 m and "
            "200 m at three straight Games (2008, 2012 and 2016)."},
    {"id": "carl_lewis", "sport": "track", "names": ["carl lewis"],
     "bio": "Carl Lewis is an American sprinter and long jumper who won nine Olympic golds from 1984 to 1996, including "
            "four at Los Angeles 1984 to match Jesse Owens. He won the long jump at four straight Olympics."},
    {"id": "jesse_owens", "sport": "track", "names": ["jesse owens"],
     "bio": "Jesse Owens was an American sprinter and long jumper who won four gold medals at the 1936 Berlin Olympics "
            "(100 m, 200 m, long jump and relay), a powerful rebuke to Hitler's ideas of racial superiority. In 1935 he "
            "set three world records and tied a fourth in 45 minutes."},
    {"id": "florence_griffith_joyner", "sport": "track", "names": ["florence griffith joyner", "florence griffith-joyner",
                                                                    "flo jo", "flojo"],
     "bio": "Florence Griffith-Joyner, Flo-Jo, was an American sprinter famous for her speed and style. Her world records "
            "of 10.49 seconds in the 100 m and 21.34 in the 200 m, set in 1988, still stand, and she won three golds at "
            "the Seoul Olympics that year."},
    {"id": "eliud_kipchoge", "sport": "marathon", "names": ["eliud kipchoge", "kipchoge"],
     "bio": "Eliud Kipchoge is a Kenyan marathoner often called the greatest ever. He won Olympic gold in 2016 and 2020, "
            "set two world records, and in 2019 became the first person to run a marathon in under two hours, 1:59:40, "
            "in a special event that didn't count as a record."},
    {"id": "mo_farah", "sport": "track", "names": ["mo farah", "mohamed farah"],
     "bio": "Mo Farah is a British distance runner who won the 5,000 m and 10,000 m double at both the 2012 and 2016 "
            "Olympics, four golds in all, plus six world titles, making him Britain's most successful track athlete."},
    {"id": "allyson_felix", "sport": "track", "names": ["allyson felix"],
     "bio": "Allyson Felix is the most decorated American track and field athlete, with 11 Olympic medals, seven of them "
            "gold, mostly in the 200 m, 400 m and relays, from 2004 to 2020. She also campaigned for maternity rights "
            "for athletes."},
    {"id": "mondo_duplantis", "sport": "track", "names": ["mondo duplantis", "armand duplantis", "duplantis"],
     "bio": "Armand 'Mondo' Duplantis is a Swedish-American pole vaulter who has broken the world record more than ten "
            "times, pushing it beyond 6.2 meters. He won Olympic gold in 2021 and 2024 and several world titles."},
    {"id": "roger_bannister", "sport": "track", "names": ["roger bannister"],
     "bio": "Roger Bannister was a British runner who became the first person to run a mile in under four minutes, 3:59.4, "
            "at Oxford on May 6, 1954. He later became a leading neurologist."},

    {"id": "wilma_rudolph", "sport": "track", "names": ["wilma rudolph"],
     "bio": "Wilma Rudolph overcame childhood polio to become the fastest woman in the world, winning three gold medals "
            "in the 100 m, 200 m and relay at the 1960 Rome Olympics, the first American woman to win three track golds "
            "at one Games."},
    {"id": "sebastian_coe", "sport": "track", "names": ["sebastian coe", "seb coe"],
     "bio": "Sebastian Coe is a British middle-distance runner who won 1,500 m gold at the 1980 and 1984 Olympics and set "
            "several world records, then led London's 2012 Olympics and World Athletics."},
    # ---- Swimming and gymnastics ----
    {"id": "michael_phelps", "sport": "swimming", "names": ["michael phelps", "phelps"],
     "bio": "Michael Phelps is the most decorated Olympian ever, an American swimmer with 28 Olympic medals, 23 of them "
            "gold, won between 2004 and 2016. At Beijing 2008 he won a record eight golds in one Games, beating Mark "
            "Spitz's seven."},
    {"id": "katie_ledecky", "sport": "swimming", "names": ["katie ledecky", "ledecky"],
     "bio": "Katie Ledecky is an American distance freestyle swimmer and one of the greatest ever, with nine Olympic golds "
            "and 14 medals from 2012 to 2024, the most golds by a female swimmer. She has dominated the 800 m and "
            "1,500 m freestyle for over a decade."},
    {"id": "mark_spitz", "sport": "swimming", "names": ["mark spitz"],
     "bio": "Mark Spitz is an American swimmer who won seven golds, all in world-record times, at the 1972 Munich "
            "Olympics, a record that stood until Michael Phelps won eight in 2008."},
    {"id": "simone_biles", "sport": "gymnastics", "names": ["simone biles", "biles"],
     "bio": "Simone Biles is the most decorated gymnast in history, with 30 World Championship medals and 11 Olympic "
            "medals, seven of them gold, including all-around golds in 2016 and her comeback gold in 2024. Several "
            "skills are named after her, and she spoke openly about mental health at Tokyo 2020."},
    {"id": "nadia_comaneci", "sport": "gymnastics", "names": ["nadia comaneci", "nadia comăneci", "comaneci"],
     "bio": "Nadia Comaneci is a Romanian gymnast who scored the first perfect 10 in Olympic history at the 1976 Montreal "
            "Games, aged 14, on her way to three golds there. The scoreboard could only show 1.00, because nobody "
            "expected a 10."},

    {"id": "greg_louganis", "sport": "diving", "names": ["greg louganis"],
     "bio": "Greg Louganis is an American diver often called the greatest ever, who won springboard and platform golds at "
            "both the 1984 and 1988 Olympics, including a comeback after hitting his head on the board in 1988."},
    # ---- Boxing and MMA ----
    {"id": "muhammad_ali", "sport": "boxing", "names": ["muhammad ali", "cassius clay"],
     "bio": "Muhammad Ali is often called the greatest boxer of all time. Born Cassius Clay, he won Olympic gold in 1960 "
            "and became a three-time heavyweight champion, famous for 'float like a butterfly, sting like a bee' and "
            "fights like the Rumble in the Jungle; he was also stripped of his title for refusing the Vietnam War draft."},
    {"id": "mike_tyson", "sport": "boxing", "names": ["mike tyson", "iron mike"],
     "bio": "Mike Tyson became the youngest heavyweight champion in history at 20, in 1986, and was famous for his "
            "ferocious knockout power, winning his first 37 fights. His career was also marked by controversy, "
            "including biting Evander Holyfield's ear in 1997."},
    {"id": "floyd_mayweather", "sport": "boxing", "names": ["floyd mayweather", "mayweather"],
     "bio": "Floyd Mayweather is an American boxer who retired unbeaten at 50-0, winning world titles in five weight "
            "classes with a nearly untouchable defense. His fights with Manny Pacquiao and Conor McGregor are among the "
            "biggest-selling pay-per-views ever."},
    {"id": "manny_pacquiao", "sport": "boxing", "names": ["manny pacquiao", "pacquiao"],
     "bio": "Manny Pacquiao is a Filipino boxer and the only fighter to win world titles in eight weight divisions. A "
            "national hero in the Philippines, he also served as a senator there."},
    {"id": "sugar_ray_robinson", "sport": "boxing", "names": ["sugar ray robinson"],
     "bio": "Sugar Ray Robinson is considered by many experts the greatest pound-for-pound boxer ever. He won the "
            "welterweight title and the middleweight title five times, with a record of about 174 wins in some 200 pro "
            "fights from 1940 to 1965."},
    {"id": "canelo_alvarez", "sport": "boxing", "names": ["canelo alvarez", "canelo", "saul alvarez"],
     "bio": "Canelo Alvarez is a Mexican boxer and one of the biggest stars of his era: he became undisputed super "
            "middleweight champion in 2021 and has won world titles in four weight classes."},
    {"id": "conor_mcgregor", "sport": "mma", "names": ["conor mcgregor", "mcgregor"],
     "bio": "Conor McGregor is an Irish MMA fighter and the UFC's biggest star, the first to hold UFC titles in two "
            "weight classes at the same time, in 2016. Famous for his trash talk, he also boxed Floyd Mayweather in "
            "2017."},
    {"id": "ronda_rousey", "sport": "mma", "names": ["ronda rousey"],
     "bio": "Ronda Rousey is an American judoka and MMA fighter who won Olympic bronze in judo in 2008, then became the "
            "UFC's first female champion and made women's MMA mainstream with a string of quick armbar wins."},
    {"id": "khabib_nurmagomedov", "sport": "mma", "names": ["khabib nurmagomedov", "khabib"],
     "bio": "Khabib Nurmagomedov is a Russian MMA fighter from Dagestan who retired as UFC lightweight champion with a "
            "perfect 29-0 record, famous for his relentless wrestling and his 2018 win over Conor McGregor."},

    {"id": "joe_louis", "sport": "boxing", "names": ["joe louis"],
     "bio": "Joe Louis, the Brown Bomber, was heavyweight champion from 1937 to 1949, a record 25 title defenses, and his "
            "first-round knockout of Germany's Max Schmeling in 1938 made him an American hero."},
    {"id": "rocky_marciano", "sport": "boxing", "names": ["rocky marciano"],
     "bio": "Rocky Marciano is the only heavyweight champion to retire undefeated, at 49-0 with 43 knockouts, holding the "
            "title from 1952 to 1956."},
    {"id": "sugar_ray_leonard", "sport": "boxing", "names": ["sugar ray leonard"],
     "bio": "Sugar Ray Leonard was a dazzling American boxer who won Olympic gold in 1976 and world titles in five weight "
            "divisions, with famous fights against Roberto Duran, Thomas Hearns and Marvin Hagler."},
    {"id": "george_foreman", "sport": "boxing", "names": ["george foreman"],
     "not": ["grill", "grills"],
     "bio": "George Foreman was a heavyweight champion who lost his title to Muhammad Ali in the 1974 Rumble in the "
            "Jungle, then came back to win it again at 45 in 1994, the oldest heavyweight champion ever. He later sold "
            "millions of George Foreman grills."},
    {"id": "evander_holyfield", "sport": "boxing", "names": ["evander holyfield", "holyfield"],
     "bio": "Evander Holyfield is the only boxer to win the heavyweight title four times, and he was also undisputed "
            "cruiserweight champion. He beat Mike Tyson twice, the second time after Tyson bit his ear."},
    # ---- Motor racing and cycling ----
    {"id": "lewis_hamilton", "sport": "formula1", "names": ["lewis hamilton"],
     "bio": "Lewis Hamilton is a British Formula 1 driver who shares the record of seven world championships with "
            "Michael Schumacher and holds the records for most race wins (105) and pole positions (104). He won six "
            "titles with Mercedes and joined Ferrari in 2025."},
    {"id": "michael_schumacher", "sport": "formula1", "names": ["michael schumacher", "schumacher"],
     "bio": "Michael Schumacher is a German driver who won seven Formula 1 world titles, five of them in a row with "
            "Ferrari from 2000 to 2004, and 91 races. He suffered a severe brain injury in a skiing accident in 2013."},
    {"id": "max_verstappen", "sport": "formula1", "names": ["max verstappen", "verstappen"],
     "bio": "Max Verstappen is a Dutch Formula 1 driver for Red Bull who won four straight world championships from 2021 "
            "to 2024, including a record 19 race wins in 2023. He became F1's youngest race winner at 18 in 2016."},
    {"id": "ayrton_senna", "sport": "formula1", "names": ["ayrton senna", "senna"],
     "bio": "Ayrton Senna was a Brazilian Formula 1 driver who won three world titles with McLaren (1988, 1990 and 1991) "
            "and was a genius in qualifying and in the wet. His rivalry with Alain Prost is legendary, and he died in a "
            "crash at Imola in 1994."},
    {"id": "dale_earnhardt", "sport": "nascar", "names": ["dale earnhardt"],
     "bio": "Dale Earnhardt, The Intimidator, won seven NASCAR Cup championships, tied for the record, and 76 races. He "
            "died in a last-lap crash at the 2001 Daytona 500, which led to major safety improvements."},
    {"id": "eddy_merckx", "sport": "cycling", "names": ["eddy merckx", "merckx"],
     "bio": "Eddy Merckx is a Belgian cyclist considered the greatest of all time, nicknamed The Cannibal for wanting to "
            "win everything. He won five Tours de France, five Giros d'Italia and about 525 races in his career."},
    {"id": "lance_armstrong", "sport": "cycling", "names": ["lance armstrong"],
     "bio": "Lance Armstrong is an American cyclist who won seven straight Tours de France from 1999 to 2005 after "
            "surviving cancer, but was stripped of all seven titles and banned for life in 2012 after a doping "
            "investigation, which he later admitted."},
    {"id": "tadej_pogacar", "sport": "cycling", "names": ["tadej pogacar", "tadej pogačar", "pogacar", "pogačar"],
     "bio": "Tadej Pogacar is a Slovenian cyclist and the dominant rider of his generation, with four Tour de France "
            "wins (2020, 2021, 2024 and 2025) and world titles. In 2024 he won the Giro, the Tour and the World "
            "Championship in one season."},

    # ---- Winter and action sports ----
    {"id": "mikaela_shiffrin", "sport": "skiing", "names": ["mikaela shiffrin", "shiffrin"],
     "bio": "Mikaela Shiffrin is an American alpine skier with the most World Cup race wins in history, more than 100, "
            "passing Ingemar Stenmark's 86 in 2023. She has won Olympic golds and many world titles, mostly in slalom "
            "and giant slalom."},
    {"id": "lindsey_vonn", "sport": "skiing", "names": ["lindsey vonn"],
     "bio": "Lindsey Vonn is an American downhill skier who won Olympic gold in the downhill in 2010 and 82 World Cup "
            "races, a women's record until Mikaela Shiffrin passed it. She came out of retirement to race again in "
            "2024."},
    {"id": "shaun_white", "sport": "snowboarding", "names": ["shaun white"],
     "bio": "Shaun White is an American snowboarder and skateboarder who won three Olympic halfpipe golds (2006, 2010 and "
            "2018) and a pile of X Games medals, making him the most famous snowboarder ever."},
    {"id": "tony_hawk", "sport": "skateboarding", "names": ["tony hawk"],
     "bio": "Tony Hawk is the most famous skateboarder ever, a vert pioneer who landed the first 900, two and a half "
            "spins in the air, at the 1999 X Games. His Pro Skater video games made skateboarding hugely popular."},
    {"id": "kelly_slater", "sport": "surfing", "names": ["kelly slater"],
     "bio": "Kelly Slater is an American surfer widely considered the greatest of all time, with a record 11 world "
            "titles, the first at 20 in 1992 and the last at 39 in 2011."},
    {"id": "jim_thorpe", "sport": "track", "names": ["jim thorpe"],
     "bio": "Jim Thorpe was a Native American athlete who won the pentathlon and decathlon at the 1912 Olympics, then "
            "played pro football, baseball and basketball. His medals were stripped over amateur rules and restored, "
            "and in 2022 he was again named the sole champion."},
]
