"""Famous female athletes, asked as a group: "Who are some famous female athletes?", "I'm looking for
information about women in sports. Who are the greatest?". One named athlete is a bio in
athletes_solo.py or athletes_team.py."""

ENTRIES = [
    {"id": "sports.female_athletes",
     "any": ["female athlete*", "women athlete*", "woman athlete*", "sportswomen", "sportswoman", "female sports star*",
             "women in sport*", "female olympian*", "women's sports", "womens sports", "female sports", "women sports"],
     "not": ["clothes", "clothing", "shoes", "bra", "bras", "leggings"],
     "weight": 0.05,   # over the examples module's list answer (0.52) for "Can you name some famous sportswomen?"
     "answers": ["Some of the greatest female athletes are Serena Williams (23 Grand Slam singles titles), Simone Biles "
                 "(the most decorated gymnast ever), Katie Ledecky (distance swimming), Billie Jean King and Martina "
                 "Navratilova (tennis), Mia Hamm and Marta (soccer), Jackie Joyner-Kersee and Allyson Felix (track and "
                 "field), Nadia Comaneci, who scored the first perfect 10 in Olympic gymnastics, and Babe Didrikson "
                 "Zaharias, a star in golf and track."]},
]

# "Who is the best female tennis player ever?": the sports module asks for `goat_women` when the ask
# says female, women's, WNBA and the like, instead of a greatest-ever cell that leads with men.
SPORTS = [
    {"id": "tennis",
     "goat_women": "Serena Williams is most often called the greatest female tennis player, with 23 Grand Slam singles "
                   "titles in the Open Era, while Margaret Court holds the overall record of 24. Steffi Graf, the only "
                   "player to win the Golden Slam of all four majors and Olympic gold in one year, and Martina "
                   "Navratilova, with a record nine Wimbledon singles titles, are the other usual picks."},
    {"id": "soccer",
     "goat_women": "Marta of Brazil, a six-time FIFA World Player of the Year and the top scorer in Women's World Cup "
                   "history with 17 goals, is most often called the greatest female soccer player. Mia Hamm, Abby "
                   "Wambach and Birgit Prinz are other legends, and Alexia Putellas and Aitana Bonmati have won recent "
                   "Ballon d'Or awards."},
    {"id": "basketball",
     "goat_women": "Diana Taurasi, the WNBA's all-time leading scorer with three WNBA titles and six Olympic golds, is "
                   "often called the greatest female basketball player, along with Lisa Leslie, Cynthia Cooper, "
                   "Candace Parker, Maya Moore and Sheryl Swoopes. Caitlin Clark became the NCAA's all-time leading "
                   "scorer in 2024."},
    {"id": "golf",
     "goat_women": "Annika Sorenstam, with 72 LPGA wins and 10 majors, and Mickey Wright, with 82 wins and 13 majors, are "
                   "usually named the greatest female golfers, along with Kathy Whitworth, who holds the record of 88 "
                   "LPGA Tour wins, and Babe Didrikson Zaharias."},
    {"id": "track",
     "goat_women": "Florence Griffith Joyner, whose 100 m and 200 m world records from 1988 still stand, heptathlon great "
                   "Jackie Joyner-Kersee and Allyson Felix, with 11 Olympic medals, are usually named the greatest "
                   "female track athletes, with Shelly-Ann Fraser-Pryce among the top sprinters."},
    {"id": "hockey",
     "goat_women": "Hayley Wickenheiser of Canada, with four Olympic golds, is often called the greatest female hockey "
                   "player, with Marie-Philip Poulin, who has scored the winning goal in several Olympic finals, Cammi "
                   "Granato and Angela Ruggiero among the other legends."},
    {"id": "swimming",
     "goat_women": "Katie Ledecky is usually called the greatest female swimmer, with nine Olympic golds and "
                   "long-standing distance freestyle world records, ahead of greats like Jenny Thompson, Dara Torres, "
                   "Kristin Otto and Krisztina Egerszegi."},
    {"id": "gymnastics",
     "goat_women": "Simone Biles is widely considered the greatest female gymnast ever, with 30 World Championship "
                   "medals and 11 Olympic medals, seven of them gold. Nadia Comaneci, who scored the first perfect 10 "
                   "at the 1976 Olympics, and Larisa Latynina, with 18 Olympic medals, are the other usual picks."},
    {"id": "skiing",
     "goat_women": "Mikaela Shiffrin has the most World Cup race wins of any skier, man or woman, more than 100, and "
                   "Lindsey Vonn, with more than 80 World Cup wins and Olympic downhill gold, is the other usual pick "
                   "for the greatest female skier."},
    {"id": "boxing",
     "goat_women": "Claressa Shields, a two-time Olympic champion who has been undisputed champion in more than one "
                   "weight class, and Katie Taylor of Ireland, an Olympic champion and undisputed lightweight champion, "
                   "are usually named the greatest female boxers, with Laila Ali and Lucia Rijker among earlier stars."},
    {"id": "cricket",
     "goat_women": "Mithali Raj of India, the top run scorer in women's international cricket, and Ellyse Perry of "
                   "Australia, one of the great all-rounders, are often named the greatest female cricketers, with "
                   "Charlotte Edwards, Belinda Clark and Meg Lanning among the other legends."},
    {"id": "volleyball",
     "goat_women": "Misty May-Treanor and Kerri Walsh Jennings, who won three straight Olympic beach volleyball golds "
                   "together from 2004 to 2012, are the usual picks, along with indoor stars like Zhu Ting of China and "
                   "Regla Torres of Cuba."},
    {"id": "softball",
     "goat_women": "Lisa Fernandez, a three-time Olympic champion, and Jennie Finch, both stars of the US national team, "
                   "are the best-known softball greats, along with Cat Osterman and Dot Richardson."},
]
