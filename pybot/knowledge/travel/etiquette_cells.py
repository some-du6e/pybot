"""Etiquette cells (task #296): "Any customs I should know so I don't offend anyone in Peru?", "What's
considered rude in Switzerland?" for the places whose table had no etiquette cell, so those asks got
the place's culture cell (things to do, not how to behave) or the unknown-place template. Merged by
modules/travel_destinations.py (CELL_FILES); one key per place and aspect across all cell files, each
under 300 characters. Lead with the two or three customs visitors most often get wrong."""

CELLS = {
    "peru": {"etiquette": "In Peru, greet with a handshake, or one kiss on the right cheek among friends, and say "
                          "'buenos días' when you walk into a shop. Ask before photographing people in "
                          "traditional dress (many expect a small tip), put toilet paper in the bin, not the "
                          "toilet, and tip about 10% in restaurants."},
    "egypt": {"etiquette": "In Egypt, dress modestly, especially women (cover shoulders and knees, and bring a scarf "
                           "for mosques), use your right hand to eat and pass things, and expect to tip small "
                           "amounts (baksheesh) for most services. Haggle politely in markets, skip public "
                           "affection, and ask before photographing people."},
    "switzerland": {"etiquette": "In Switzerland, be on time, greet shop staff with 'Grüezi', 'Bonjour' or "
                                 "'Buongiorno' depending on the region, and keep the noise down, especially on "
                                 "Sundays and after 10 p.m. Recycle carefully, wait for the green light to cross, "
                                 "and tipping is optional: service is included, so just round up."},
    "portugal": {"etiquette": "In Portugal, greet with a handshake, or two kisses among friends, say 'bom dia' in "
                              "shops, and don't open in Spanish; a few words of Portuguese go a long way. The "
                              "bread, olives and cheese set on your table aren't free, so send them back if you "
                              "don't want them, and tip 5 to 10%."},
    "prague": {"etiquette": "In Czechia, say 'dobrý den' when you enter a shop, take your shoes off in homes, and "
                            "keep your voice down on trams and in restaurants. When toasting, look each person in "
                            "the eye and say 'na zdraví'. Tip about 10% by telling the server the total you want "
                            "to pay."},
    "croatia": {"etiquette": "In Croatia, greet with a handshake and 'dobar dan', cover your shoulders in "
                             "churches, and don't walk around old towns like Split, Hvar or Dubrovnik in swimwear "
                             "or shirtless, which can get you fined. Tip about 10% for good service, and leave "
                             "the 1990s war out of small talk."},
    "canada": {"etiquette": "Canadians value politeness: say please, thank you and sorry, hold doors, and wait "
                            "your turn in line. Tip 15 to 20% in restaurants and bars, and don't treat Canada as "
                            "part of the US. In Quebec, start with 'bonjour' before switching to English."},
    "new_zealand": {"etiquette": "New Zealand is relaxed and friendly: tipping isn't expected, people value "
                                "modesty, and 'kia ora' is a common greeting. Respect Māori customs: don't sit on "
                                "tables, follow your hosts' lead on a marae, and ask before photographing a moko "
                                "(facial tattoo). Take your shoes off in homes."},
    "south_africa": {"etiquette": "In South Africa, greet people before getting down to business, shake hands "
                                  "warmly, and tip 10 to 15% in restaurants plus a few rand to car guards and "
                                  "petrol attendants, who fill your tank for you. Keep valuables out of sight, "
                                  "and expect a relaxed pace socially."},
    "costa_rica": {"etiquette": "In Costa Rica, greet with a handshake, or a cheek kiss among friends, embrace "
                                "the relaxed 'pura vida' pace, and never feed or touch wildlife. A 10% service "
                                "charge is already on restaurant bills, so extra tips are optional, and keep "
                                "your voice calm; Ticos avoid confrontation."},
    "scotland": {"etiquette": "In Scotland, never call a Scot English, buy your round in the pub if someone buys "
                              "you one, and queue patiently. Tipping 10 to 15% in restaurants is normal, and on "
                              "single-track roads, pull into a passing place to let others by and wave thanks."},
    "maldives": {"etiquette": "On local islands, dress modestly (cover shoulders and knees), wear swimwear only "
                              "on the marked bikini beach, and don't bring alcohol or pork, which are banned "
                              "outside resorts. During Ramadan, don't eat or drink in public there. Resorts are "
                              "relaxed, and tips for staff are welcome."},
}
