"""Usual opening days and hours by kind of place. Format in pybot/usual/__init__.py."""

PLACES = [
    # --- places that close on public holidays -------------------------------------------------
    {"id": "post_office",
     "names": [r"post offices?", r"usps", r"postal (?:service|office|offices)", r"post office branch(?:es)?"],
     "subject": "Post offices", "closes": "federal",
     "us": {
         "hours": "Most US post offices are open Monday to Friday from about 8:30 or 9 am to 5 pm, some until 6 pm, "
                  "and on Saturday mornings until around noon or 1 pm.",
         "saturday": "Yes, most US post offices are open on Saturdays, usually from about 9 am until noon or 1 pm, "
                     "though bigger branches may stay open into the afternoon.",
         "sunday": "Most post offices are closed on Sundays, though a few big-city branches open for a few hours, "
                   "and self-service kiosks and blue collection boxes still take mail.",
         "weekend": "Most US post offices open on Saturday mornings, usually until noon or 1 pm, and close on "
                    "Sundays, apart from a few big-city branches.",
         "weekday": "Yes, post offices are open Monday to Friday, usually from about 8:30 or 9 am to 5 pm.",
         "late": "Most post offices close at 5 pm on weekdays and around noon or 1 pm on Saturdays, though some "
                 "bigger branches stay open until 6 or 7 pm.",
         "lunch": "Some small post offices close for lunch, usually for an hour around noon or 1 pm, while bigger "
                  "branches stay open all day.",
         "holiday": "Post offices close on the 11 federal holidays, including New Year's Day, Memorial Day, the "
                    "Fourth of July, Labor Day, Thanksgiving and Christmas, but stay open on Christmas Eve and Black "
                    "Friday.",
         "closed_tail": ", and there's no regular mail delivery that day",
         "check": "The Post Office Locator on usps.com shows your branch's exact hours."},
     "uk": {
         "hours": "Most UK Post Office branches open Monday to Friday from about 9 am to 5:30 pm and on Saturday "
                  "mornings, and many inside shops keep the shop's longer hours, including Sundays.",
         "sunday": "Most standalone UK Post Office branches are closed on Sundays, but many inside supermarkets and "
                   "convenience stores open, often for the shop's Sunday hours.",
         "holiday": "Most UK Post Office branches close on bank holidays, though some inside shops stay open, and "
                    "there's no Royal Mail delivery on Christmas Day or Boxing Day.",
         "check": "The branch finder on the Post Office website shows each branch's hours."}},
    {"id": "mail",
     "names": [r"(?:the )?mail", r"mail (?:carriers?|delivery|deliveries)", r"mail(?:man|men)", r"postman",
               r"usps (?:deliver\w*|delivery)", r"letters?", r"packages?", r"parcels?"],
     "deliveries": True, "subject": "Mail deliveries", "closes": "federal",
     "us": {
         "hours": "Mail carriers usually deliver between about 9 am and 5 pm, but on busy routes or in the holiday "
                  "season mail can arrive as late as 7 or 8 pm.",
         "saturday": "Yes, USPS delivers mail Monday to Saturday, so letters and packages arrive on Saturdays as "
                     "usual.",
         "sunday": "USPS doesn't deliver regular mail on Sundays, but in many areas it delivers Amazon and Priority "
                   "Mail Express packages, and FedEx delivers some packages on Sundays too.",
         "weekend": "USPS delivers mail on Saturdays but not on Sundays, apart from Amazon and Priority Mail Express "
                    "packages in many areas.",
         "weekday": "Yes, USPS delivers mail every day from Monday to Saturday, except federal holidays.",
         "holiday": "There's no regular mail delivery on the 11 federal holidays, such as Memorial Day, the Fourth "
                    "of July, Labor Day, Thanksgiving and Christmas, but mail runs as usual on Christmas Eve and "
                    "Black Friday.",
         "closed_tail": ", and post offices close",
         "check": "USPS Informed Delivery emails you a preview of the mail coming each day."}},
    {"id": "bank",
     "names": [r"banks?(?! holidays?| account)", r"bank branch(?:es)?", r"credit unions?"],
     "not": [r"food banks?", r"blood banks?", r"river ?banks?", r"piggy banks?", r"memory banks?", r"power banks?"],
     "subject": "Most banks", "closes": "federal",
     "us": {
         "hours": "Most US bank branches are open Monday to Friday from about 9 am to 5 pm, often until 6 pm on "
                  "Fridays, and many also open on Saturday mornings.",
         "saturday": "Many banks open on Saturdays, usually from about 9 am to noon or 1 pm, though not every "
                     "branch does, and most are closed on Sundays.",
         "sunday": "Most bank branches are closed on Sundays, apart from a few inside supermarkets, but ATMs, the "
                   "bank's app and online banking work every day.",
         "weekend": "Many bank branches open on Saturday mornings, usually until noon or 1 pm, and nearly all close "
                    "on Sundays, though ATMs and online banking work all weekend.",
         "weekday": "Yes, banks are open Monday to Friday, usually from about 9 am to 5 pm, often later on Fridays.",
         "late": "Most bank branches close at 5 pm on weekdays, some at 4 pm, with longer hours on Fridays at many "
                 "banks, and drive-through windows sometimes stay open later.",
         "holiday": "Most banks close on the 11 federal holidays, when the Federal Reserve is closed, including New "
                    "Year's Day, Memorial Day, the Fourth of July, Labor Day, Columbus Day, Veterans Day, "
                    "Thanksgiving and Christmas.",
         "closed_tail": ", since the Federal Reserve is closed, though ATMs and online banking still work",
         "check": "Your bank's app or website lists each branch's hours and holiday closures."},
     "uk": {
         "hours": "Most UK bank branches open Monday to Friday from about 9 or 9:30 am to 4:30 or 5 pm, a few on "
                  "Saturday mornings, and they close on Sundays and bank holidays.",
         "holiday": "UK banks close on bank holidays, such as Christmas Day, Boxing Day, New Year's Day, Good "
                    "Friday, Easter Monday and the May and August bank holidays, though apps and cash machines "
                    "keep working.",
         "check": "Your bank's website lists each branch's hours."}},
    {"id": "dmv",
     "names": [r"dmvs?", r"department of motor vehicles", r"motor vehicles? (?:office|offices|department)",
               r"bmv", r"mvd", r"rmv"],
     "subject": "DMV offices", "closes": "federal",
     "us": {
         "hours": "Most DMV offices are open Monday to Friday, roughly 8 am to 5 pm, and closed on weekends and "
                  "state holidays, though some states open a few offices on Saturday mornings.",
         "saturday": "Most DMV offices are closed on Saturdays, but some states open selected offices on Saturday "
                     "mornings, and many tasks, like renewals, can be done online.",
         "sunday": "DMV offices are closed on Sundays, but many tasks, like license renewals and registration, can "
                   "be done online any day.",
         "weekend": "Most DMV offices are closed on weekends, though some states open selected offices on Saturday "
                    "mornings, and many renewals can be done online.",
         "holiday": "DMV offices close on state and federal holidays, such as Memorial Day, the Fourth of July, "
                    "Labor Day, Thanksgiving and Christmas.",
         "check": "Your state DMV's website lists office hours, and many tasks can be done online or by "
                  "appointment."}},
    {"id": "government",
     "names": [r"government (?:offices?|buildings?)", r"city halls?", r"town halls?", r"courthouses?",
               r"social security (?:office|offices|administration)", r"passport (?:office|offices|agency)",
               r"county (?:clerk|offices?)", r"federal (?:offices?|buildings?)", r"(?:the )?irs"],
     "subject": "Government offices", "closes": "federal",
     "us": {
         "hours": "Most government offices, like city hall, courthouses and Social Security offices, are open "
                  "Monday to Friday, roughly 8 or 9 am to 4 or 5 pm, and close on weekends and public holidays.",
         "weekend": "Most government offices, like city hall, courthouses and Social Security offices, are closed "
                    "on weekends, though many services can be done online.",
         "holiday": "Government offices close on public holidays, including the 11 federal holidays, such as "
                    "Memorial Day, Labor Day, Veterans Day, Thanksgiving and Christmas.",
         "check": "The office's website lists its hours, and many services can be done online."}},
    {"id": "library",
     "names": [r"librar(?:y|ies)"],
     "not": [r"photo librar(?:y|ies)", r"music librar(?:y|ies)", r"python librar(?:y|ies)", r"code librar(?:y|ies)"],
     "subject": "Public libraries", "closes": "federal",
     "us": {
         "hours": "Most public libraries open around 9 or 10 am and close between 5 and 8 pm on weekdays, with "
                  "shorter hours on Saturdays and often on Sundays.",
         "saturday": "Yes, most public libraries are open on Saturdays, usually from about 10 am to 5 pm.",
         "sunday": "Many public libraries are closed on Sundays or open only in the afternoon, often 1 to 5 pm, and "
                   "university libraries usually keep longer hours.",
         "weekend": "Most public libraries are open on Saturdays, usually about 10 am to 5 pm, and many are closed "
                    "on Sundays or open only in the afternoon.",
         "late": "Many public libraries stay open until 8 or 9 pm a few weekdays a week, but close at 5 or 6 pm on "
                 "Fridays and weekends.",
         "holiday": "Public libraries usually close on federal holidays and often close early on Christmas Eve and "
                    "New Year's Eve, while e-books and audiobooks through apps like Libby work any day.",
         "check": "Your library's website shows each branch's hours, and Libby lends e-books any time."}},
    {"id": "stock_market",
     "names": [r"stock markets?", r"stock exchanges?", r"nyse", r"new york stock exchange", r"nasdaq", r"wall street"],
     "subject": "The US stock market", "be": "is", "closes": "market",
     "us": {
         "hours": "The NYSE and Nasdaq trade Monday to Friday from 9:30 am to 4 pm Eastern Time, with pre-market and "
                  "after-hours trading on weekdays outside those hours.",
         "weekend": "No, the US stock market is closed on weekends: the NYSE and Nasdaq trade Monday to Friday, "
                    "9:30 am to 4 pm Eastern, and orders placed on a Saturday or Sunday fill when the market opens "
                    "on Monday.",
         "holiday": "The US stock market closes on 10 holidays: New Year's Day, Martin Luther King Jr. Day, "
                    "Presidents' Day, Good Friday, Memorial Day, Juneteenth, the Fourth of July, Labor Day, "
                    "Thanksgiving and Christmas, and it closes at 1 pm the day after Thanksgiving.",
         "good_friday": "No, the US stock market closes on Good Friday, one of its 10 trading holidays, even "
                        "though banks and post offices stay open.",
         "columbus": "Yes, the US stock market is open on Columbus Day, with normal hours, though the bond market "
                     "and banks close.",
         "veterans": "Yes, the US stock market is open on Veterans Day, with normal hours, though the bond market "
                     "and banks close.",
         "black_friday": "The US stock market is open on the day after Thanksgiving, but it closes early, at 1 pm "
                         "Eastern.",
         "christmas_eve": "The US stock market is open on Christmas Eve when it falls on a weekday, but it usually "
                          "closes early, at 1 pm Eastern.",
         "new_years_eve": "Yes, the US stock market is open on New Year's Eve with normal hours, 9:30 am to 4 pm "
                          "Eastern, when it falls on a weekday.",
         "check": "The NYSE website lists the full holiday calendar for the year."},
     "uk": {
         "hours": "The London Stock Exchange trades Monday to Friday from 8 am to 4:30 pm UK time, and closes on "
                  "weekends and bank holidays.",
         "check": "The London Stock Exchange website lists its holiday calendar."}},
    # --- shops and services that open most days ----------------------------------------------
    {"id": "grocery",
     "names": [r"grocery (?:stores?|shops?)", r"groceries", r"supermarkets?", r"food (?:stores?|shops?)"],
     "subject": "Grocery stores",
     "us": {
         "hours": "Most US supermarkets are open every day from about 6 or 7 am to 10 or 11 pm, and a few are open "
                  "24 hours.",
         "saturday": "Yes, grocery stores are open on Saturdays with their normal hours, usually about 7 am to 10 "
                     "or 11 pm.",
         "sunday": "Yes, most US grocery stores are open on Sundays, usually with the same hours as the rest of the "
                   "week, roughly 7 am to 10 pm.",
         "weekend": "Yes, nearly all US grocery stores open on weekends, usually with their normal hours of about "
                    "7 am to 10 pm.",
         "late": "Most supermarkets close between 9 and 11 pm, and a few are open 24 hours, though fewer than "
                 "before 2020.",
         "christmas": "Many grocery stores close on Christmas Day, including Walmart, Target, Costco, Trader Joe's, "
                      "Aldi and Publix, though some supermarkets open with short hours.",
         "christmas_eve": "Yes, grocery stores are open on Christmas Eve, but most close early, often between 4 and "
                          "7 pm.",
         "thanksgiving": "Many supermarkets open on Thanksgiving morning with short hours for last-minute "
                         "shopping, while Walmart, Target, Costco, Trader Joe's, Aldi and Publix close all day.",
         "new_year": "Yes, most grocery stores are open on New Year's Day, sometimes with shorter hours, though "
                     "Costco and Trader Joe's close.",
         "easter": "Most grocery stores are open on Easter Sunday, often with shorter hours, though some chains, "
                   "like Costco, Target and Publix, close for the day.",
         "holiday": "Most supermarkets stay open on public holidays, often with shorter hours, but many close on "
                    "Thanksgiving and Christmas Day.",
         "federal": "Yes, grocery stores are open on {name}, usually with normal or slightly shorter hours.",
         "check": "The store's website or app shows each location's hours, including holiday hours."},
     "uk": {
         "hours": "Most UK supermarkets open from about 7 am to 10 pm Monday to Saturday, and large ones in "
                  "England and Wales can open for only six hours on Sundays.",
         "sunday": "In England and Wales, big supermarkets can open for only six hours on Sundays, usually 10 am "
                   "to 4 pm or 11 am to 5 pm, while smaller ones, like Tesco Express, can open all day; Scotland "
                   "has no limit.",
         "christmas": "In Great Britain, large shops and supermarkets must close on Christmas Day by law, and most "
                      "open again on Boxing Day, some with shorter hours.",
         "easter": "Large shops and supermarkets in England and Wales must close on Easter Sunday, but smaller "
                   "convenience stores can open.",
         "holiday": "UK supermarkets open on most bank holidays, often with Sunday-style hours, but large ones "
                    "close on Christmas Day by law and in England and Wales on Easter Sunday too.",
         "check": "The supermarket's store finder shows each branch's hours, including bank holidays."}},
    {"id": "stores",
     "names": [r"stores", r"shops", r"retail(?:ers| stores?| shops?)?", r"department stores?", r"most places",
               r"businesses", r"(?:the|a|this|that|your|my|any|most) (?:store|shop)", r"shopping"],
     "subject": "Stores",
     "us": {
         "hours": "Most US stores open around 9 or 10 am and close between 8 and 10 pm Monday to Saturday, with "
                  "shorter Sunday hours, roughly 10 or 11 am to 6 pm.",
         "saturday": "Yes, stores are open on Saturdays with full hours, usually about 9 or 10 am to 9 pm, and "
                     "it's one of their busiest days.",
         "sunday": "Yes, most US stores are open on Sundays, usually with shorter hours, roughly 10 or 11 am to "
                   "6 pm, though a few chains, like Hobby Lobby, close every Sunday.",
         "weekend": "Yes, most US stores are open all weekend, with full hours on Saturdays and shorter hours on "
                    "Sundays, roughly 10 or 11 am to 6 pm.",
         "monday": "Yes, stores are open on Mondays with normal hours, though some small independent shops close "
                   "on Mondays.",
         "late": "Most stores close between 8 and 10 pm, and big chains like Walmart and Target usually stay open "
                 "until 10 or 11 pm.",
         "christmas": "Most US stores are closed on Christmas Day, including Walmart, Target, Costco and most "
                      "malls, but some pharmacies, convenience stores and gas stations stay open.",
         "christmas_eve": "Yes, stores are open on Christmas Eve, but most close early, often between 4 and 8 pm.",
         "thanksgiving": "Most big retailers, including Walmart, Target, Costco, Best Buy and most malls, close on "
                         "Thanksgiving Day and open early on Black Friday, while some supermarkets and pharmacies "
                         "open with short hours.",
         "black_friday": "Yes, stores open on Black Friday, many early, around 5 or 6 am, and most sales start "
                         "online the day before.",
         "new_year": "Yes, most stores open on New Year's Day, often with shorter hours, while banks, post offices "
                     "and a few chains, like Costco and Trader Joe's, close.",
         "new_years_eve": "Yes, stores are open on New Year's Eve, though some close early in the evening.",
         "easter": "Most US stores and supermarkets open on Easter Sunday, often with shorter hours, but Target, "
                   "Costco, most malls and some other chains close for the day.",
         "federal": "Yes, stores are open on {name}, usually with normal hours, and many run sales, though banks "
                    "and post offices close.",
         "holiday": "Most US stores stay open on public holidays, often running sales, but nearly all close on "
                    "Thanksgiving and Christmas Day, and some on Easter Sunday.",
         "check": "The store's website or Google Maps listing shows each location's hours, including holidays."},
     "uk": {
         "hours": "Most UK shops open from about 9 am to 5:30 or 6 pm Monday to Saturday, later in big shopping "
                  "centers, and large shops in England and Wales can open for only six hours on Sundays.",
         "sunday": "Yes, but large shops in England and Wales can open for only six hours on Sundays, usually 10 "
                   "am to 4 pm or 11 am to 5 pm, while small shops can open all day; Scotland has no limit.",
         "christmas": "In Great Britain, large shops must close on Christmas Day by law, and most open again on "
                      "Boxing Day, which is a big sales day.",
         "easter": "Large shops in England and Wales must close on Easter Sunday, but smaller shops, like "
                   "convenience stores, can open.",
         "holiday": "Most UK shops open on bank holidays, often with Sunday-style hours, but large ones close on "
                    "Christmas Day by law and in England and Wales on Easter Sunday too.",
         "check": "The shop's website or Google Maps listing shows its hours."},
     "de": {"hours": "In Germany, shops, including supermarkets, are closed on Sundays and public holidays by law, "
                     "and usually open Monday to Saturday from about 8 or 9 am to 8 pm; bakeries for a few hours, "
                     "petrol stations and shops in train stations and airports are the exceptions.",
            "check": "Plan your shopping for Saturday, and check a shop's hours on Google Maps."},
     "at": {"hours": "In Austria, shops close on Sundays and public holidays, and usually open Monday to Friday "
                     "until about 6 or 7 pm and Saturdays until 5 or 6 pm; shops in train stations and airports "
                     "are the exception.",
            "check": "Shop on Saturday, and check a shop's hours on Google Maps."},
     "ch": {"hours": "In Switzerland, most shops close on Sundays and open Monday to Saturday from about 8 or 9 am "
                     "to 6 or 7 pm, with one late evening a week in cities, while shops in big train stations "
                     "and airports open every day.",
            "check": "Big train stations are the place for Sunday shopping."},
     "fr": {"hours": "In France, most shops open Monday to Saturday from about 9 or 10 am to 7 pm, many close on "
                     "Sundays and some on Monday mornings, and in smaller towns many close for lunch from about "
                     "noon to 2 pm; supermarkets often open on Sunday mornings.",
            "check": "Paris has tourist zones where shops open on Sundays, and Google Maps shows each shop's "
                     "hours."},
     "it": {"hours": "In Italy, shops usually open from about 9 or 10 am to 7:30 or 8 pm, and outside big cities "
                     "many close for a long lunch break, about 1 to 4 pm; many also close on Sundays and Monday "
                     "mornings, while city-center shops and supermarkets increasingly stay open.",
            "check": "Google Maps shows each shop's hours, and August holidays close many small shops."},
     "es": {"hours": "In Spain, small shops usually open from about 10 am to 2 pm and again from 5 to 8:30 pm, "
                     "closing for the afternoon break, while department stores and chains stay open all day; many "
                     "shops close on Sundays, except in tourist areas and Madrid.",
            "check": "Google Maps shows each shop's hours, and supermarkets and El Corte Inglés stay open "
                     "through lunch."},
     "nl": {"hours": "In the Netherlands, most shops open about 9 or 10 am to 6 pm Monday to Saturday, with a late "
                     "shopping night until 9 pm once a week, and in big cities like Amsterdam many also open on "
                     "Sunday afternoons.",
            "check": "Supermarkets often open until 9 or 10 pm, and Google Maps shows each shop's hours."},
     "jp": {"hours": "In Japan, most shops and department stores open every day from about 10 am to 8 pm, and "
                     "convenience stores like 7-Eleven, Lawson and FamilyMart are open 24 hours.",
            "check": "Department stores close only a few days a year, and Google Maps shows each shop's hours."}},
    {"id": "mall",
     "names": [r"malls?", r"shopping (?:malls?|cent(?:er|re)s?)", r"outlet (?:malls?|cent(?:er|re)s?|stores)"],
     "subject": "Malls",
     "us": {
         "hours": "Most US malls open around 10 am and close at 9 pm Monday to Saturday, with shorter Sunday hours, "
                  "usually about 11 am to 6 pm; restaurants and cinemas inside often stay open later.",
         "sunday": "Yes, most US malls are open on Sundays, usually from about 11 am or noon to 6 pm.",
         "late": "Most malls close around 9 pm Monday to Saturday and 6 pm on Sundays, though restaurants and movie "
                 "theaters inside often stay open later.",
         "christmas": "Nearly all US malls are closed on Christmas Day, and they close early, around 6 pm, on "
                      "Christmas Eve.",
         "thanksgiving": "Most US malls close on Thanksgiving Day and open early on Black Friday.",
         "easter": "Most US malls close on Easter Sunday, though stores with outside entrances sometimes open.",
         "federal": "Yes, malls are open on {name}, usually with normal hours, and many stores run sales.",
         "holiday": "Most US malls open on public holidays, often for sales, but close on Easter Sunday, "
                    "Thanksgiving and Christmas Day.",
         "check": "The mall's website lists its hours, and some stores keep their own."}},
    {"id": "pharmacy",
     "names": [r"pharmac(?:y|ies)", r"drug ?stores?", r"chemists?", r"cvs", r"walgreens", r"rite aid"],
     "subject": "Pharmacies",
     "us": {
         "hours": "Most CVS and Walgreens stores are open about 8 am to 9 or 10 pm, but the pharmacy counter keeps "
                  "shorter hours, often 9 am to 9 pm on weekdays and less on weekends, and some locations are 24 "
                  "hours.",
         "sunday": "Yes, most chain pharmacies like CVS and Walgreens are open on Sundays, though the pharmacy "
                   "counter often keeps shorter hours, around 10 am to 6 pm.",
         "weekend": "Yes, most chain pharmacies like CVS and Walgreens open on weekends, though the pharmacy "
                    "counter keeps shorter hours, especially on Sundays.",
         "late": "Many CVS and Walgreens stores stay open until 9 or 10 pm, and some are 24 hours, though the "
                 "pharmacy counter usually closes earlier.",
         "lunch": "Many CVS and Walgreens pharmacy counters close for a half-hour lunch break, usually 1:30 to 2 "
                  "pm, while the store stays open.",
         "christmas": "Many CVS and Walgreens stores open on Christmas Day with shorter hours, often with the "
                      "pharmacy open for part of the day.",
         "thanksgiving": "Most CVS and Walgreens stores open on Thanksgiving, often with shorter pharmacy hours.",
         "federal": "Yes, chain pharmacies like CVS and Walgreens are open on {name}, sometimes with shorter "
                    "pharmacy hours.",
         "holiday": "Chain pharmacies like CVS and Walgreens stay open on most holidays, including Thanksgiving and "
                    "Christmas, often with shorter pharmacy hours.",
         "check": "The pharmacy's app or store locator shows the store and pharmacy hours separately."},
     "uk": {
         "hours": "Most UK pharmacies open about 9 am to 5:30 or 6 pm Monday to Saturday, and some in supermarkets "
                  "open later and on Sundays.",
         "holiday": "Many UK pharmacies close on bank holidays, but some stay open on a rota, and NHS 111 can tell "
                    "you which are open near you.",
         "check": "The NHS website's pharmacy finder shows opening hours."}},
    {"id": "restaurant",
     "names": [r"restaurants?", r"diners?", r"eateries", r"places to eat", r"bistros?"],
     "subject": "Restaurants", "us_only": True,
     "us": {
         "hours": "Most restaurants serve lunch from about 11 am to 2 or 3 pm and dinner from about 5 to 9 or 10 "
                  "pm, and some close between the two, while fast-food places often open from early morning "
                  "until late.",
         "monday": "Many independent restaurants close on Mondays, or on Sundays and Mondays, since weekends are "
                   "their busiest days and staff need a break, while chains and fast-food places usually open "
                   "every day.",
         "sunday": "Most restaurants open on Sundays, many with brunch, though some independent places close on "
                   "Sundays or Mondays, and Chick-fil-A closes every Sunday.",
         "weekend": "Yes, nearly all restaurants open on weekends, their busiest days, so it's worth booking for "
                    "Friday and Saturday dinners, though some independent places close on Sundays or Mondays.",
         "late": "Most sit-down restaurants stop seating around 9 or 10 pm, a bit later on Fridays and Saturdays, "
                 "while diners, fast-food drive-throughs and big-city spots serve much later.",
         "christmas": "Most restaurants close on Christmas Day, but some, especially hotel restaurants, Chinese "
                      "restaurants and chains like Denny's and Waffle House, stay open.",
         "thanksgiving": "Many restaurants open on Thanksgiving, often with a set holiday menu that books up early, "
                         "though some close for the day.",
         "holiday": "Most restaurants stay open on holidays, many with special menus, though plenty close on "
                    "Christmas Day.",
         "check": "The restaurant's website or Google Maps listing shows its hours, and it's worth booking for "
                  "weekends and holidays."}},
    {"id": "bar",
     "names": [r"bars", r"pubs?", r"nightclubs?", r"taverns?", r"(?:the|a) bar"],
     "subject": "Bars",
     "us": {
         "hours": "Most US bars close between midnight and 2 am, set by state and local law: 2 am is the most "
                  "common last call, New York allows 4 am, and Las Vegas bars can stay open all night.",
         "sunday": "Most bars open on Sundays, often from noon, though some states and counties still limit "
                   "alcohol sales on Sunday mornings.",
         "check": "The bar's Google Maps or Yelp listing shows its hours."},
     "uk": {
         "hours": "Most UK pubs open around 11 am or noon and close at about 11 pm on weekdays and 11 pm to "
                  "midnight at weekends, though many have licenses to stay open later, especially in cities.",
         "check": "The pub's website or Google Maps listing shows its hours."}},
    {"id": "gym",
     "names": [r"gyms?", r"fitness (?:cent(?:er|re)s?|clubs?)", r"health clubs?", r"ymca", r"(?:the|a) y",
               r"planet fitness", r"la fitness", r"24 hour fitness", r"anytime fitness"],
     "subject": "Gyms",
     "us": {
         "hours": "Most gyms open early, around 5 or 6 am, and close at 10 or 11 pm on weekdays, with shorter "
                  "weekend hours, and chains like Anytime Fitness let members in 24 hours a day.",
         "weekend": "Yes, most gyms open on weekends, usually with shorter hours, roughly 7 or 8 am to 6 or 8 pm.",
         "holiday": "Most gyms stay open on holidays with shorter hours, though many close on Thanksgiving and "
                    "Christmas Day.",
         "check": "Your gym's app or website lists its hours, including holiday hours."}},
    {"id": "salon",
     "names": [r"(?:hair )?salons?", r"barbers?", r"barber ?shops?", r"hairdressers?", r"nail salons?"],
     "subject": "Salons",
     "us": {
         "hours": "Most salons and barbershops open around 9 or 10 am and close at 6 to 8 pm, with late evenings "
                  "on a couple of weekdays, and many close on Sundays or Mondays.",
         "monday": "Many hair salons and barbershops close on Mondays, and some on Sundays too, since Saturdays "
                   "are their busiest day.",
         "sunday": "Many salons and barbershops close on Sundays, or on Sundays and Mondays, though salons in malls "
                   "and chains like Great Clips often open.",
         "check": "The salon's booking page or Google listing shows its hours and open slots."}},
    {"id": "doctor",
     "names": [r"doctor'?s? offices?", r"doctors", r"(?:the|a|my) doctor", r"medical offices?", r"clinics?",
               r"dentists?", r"dental offices?", r"pediatricians?"],
     "subject": "Doctor's offices", "closes": "federal",
     "us": {
         "hours": "Most doctor's and dental offices are open Monday to Friday, about 8 am to 5 pm, some with early, "
                  "evening or Saturday morning hours, while urgent care clinics open evenings and weekends.",
         "weekend": "Most doctor's offices are closed on weekends, apart from some Saturday morning clinics, but "
                    "urgent care centers and walk-in clinics open on weekends, and the ER is always open.",
         "check": "Your doctor's website or patient portal lists its hours and an after-hours line."}},
    {"id": "urgent_care",
     "names": [r"urgent care(?: cent(?:er|re)s?| clinics?)?", r"walk in clinics?", r"minuteclinic", r"minute clinic"],
     "subject": "Urgent care clinics",
     "us": {
         "hours": "Most urgent care clinics are open every day, typically from about 8 am to 8 pm, including "
                  "weekends and most holidays, and some stay open later; for an emergency, the ER is open 24 "
                  "hours.",
         "check": "The clinic's website or Google Maps listing shows its hours, and many post wait times or let "
                  "you save a spot online."}},
    {"id": "museum", "global": True,
     "names": [r"museums?", r"art galler(?:y|ies)", r"galler(?:y|ies)"],
     "subject": "Museums",
     "us": {
         "hours": "Most museums open around 10 am and close at 5 or 6 pm, often with one late opening a week, and "
                  "many close one day a week, most often Monday.",
         "monday": "Many museums close on Mondays, but not all: the Smithsonian museums, the British Museum and "
                   "the Prado open every day, and the Louvre closes on Tuesdays instead.",
         "tuesday": "Most museums are open on Tuesdays, but some close that day instead of Monday, including the "
                    "Louvre in Paris.",
         "wednesday": "Most museums are open on Wednesdays, with the Metropolitan Museum of Art in New York a "
                      "well-known exception.",
         "sunday": "Yes, most museums are open on Sundays, often their busiest day; the Vatican Museums are a "
                   "notable exception, closing on Sundays except the last one of the month.",
         "saturday": "Yes, nearly all museums open on Saturdays, one of their busiest days, so going early or on a "
                     "weekday morning avoids the crowds.",
         "weekend": "Yes, nearly all museums open on weekends, their busiest days, so going early or on a weekday "
                    "morning avoids the crowds.",
         "late": "Most museums close at 5 or 6 pm, but many have one late night a week, often Thursday or Friday, "
                 "open until 8 or 9 pm.",
         "holiday": "Most museums close on Christmas Day and New Year's Day, and some on Thanksgiving, but many "
                    "stay open on other public holidays, which are busy days.",
         "check": "The museum's website lists its hours, late openings and any free days."}},
]

# Places with a known weekly pattern of their own. "region" is where the place is, so the
# message's country doesn't matter.
NAMED = [
    {"id": "louvre", "subject": "the Louvre", "closed_on": ["new_year", "christmas"], "names": [r"(?:the )?louvre"],
     "text": "The Louvre is open every day except Tuesday, from 9 am to 6 pm, with late openings until 9 pm on "
             "Wednesdays and Fridays, and it also closes on January 1, May 1 and December 25.",
     "check": "Booking a timed ticket on the Louvre's website saves a long wait."},
    {"id": "orsay", "subject": "the Mus\u00e9e d'Orsay", "closed_on": ["christmas"], "names": [r"(?:mus e |musee |the )?d'?orsay", r"orsay museum"],
     "text": "The Musée d'Orsay is closed on Mondays and open Tuesday to Sunday from 9:30 am to 6 pm, with a "
             "late opening until 9:45 pm on Thursdays.",
     "check": "Booking a timed ticket online skips the ticket line."},
    {"id": "versailles", "subject": "the Palace of Versailles", "closed_on": ["new_year", "christmas"], "names": [r"(?:the )?(?:palace of )?versailles"],
     "text": "The Palace of Versailles is closed on Mondays and opens Tuesday to Sunday at 9 am, closing at 6:30 pm "
             "from April to October and 5:30 pm in winter.",
     "check": "Book a timed ticket online, and arrive early or after 3 pm to avoid the biggest crowds."},
    {"id": "met", "subject": "the Met", "closed_on": ["thanksgiving", "christmas", "new_year"], "names": [r"(?:the )?met museum", r"(?:the )?metropolitan museum(?: of art)?", r"the met"],
     "not": [r"met opera", r"metropolitan opera", r"met gala", r"(?:i|we|they|he|she|you) met"],
     "text": "The Metropolitan Museum of Art in New York is closed on Wednesdays and open the rest of the week "
             "from 10 am to 5 pm, staying open until 9 pm on Fridays and Saturdays.",
     "check": "Tickets are pay-what-you-wish for New York State residents and students from New York, New Jersey "
              "and Connecticut."},
    {"id": "moma", "subject": "MoMA", "closed_on": ["thanksgiving", "christmas"], "names": [r"moma", r"museum of modern art"],
     "text": "MoMA in New York is open every day of the week, from about 10:30 am to 5:30 pm, and closes only on "
             "Thanksgiving and Christmas Day.",
     "check": "Book a timed ticket on MoMA's website, and go early on a weekday to avoid crowds."},
    {"id": "smithsonian", "subject": "the Smithsonian museums", "be": "are", "closed_on": ["christmas"], "names": [r"(?:the )?smithsonian(?: museums?| institution)?", r"air and space museum",
                                    r"national museum of (?:natural history|american history|african american history)"],
     "text": "The Smithsonian museums in Washington, D.C. are open every day except December 25, usually from 10 "
             "am to 5:30 pm, and entry is free.",
     "check": "A few popular ones sometimes need a free timed pass, so check the Smithsonian website."},
    {"id": "amnh", "subject": "the American Museum of Natural History", "closed_on": ["thanksgiving", "christmas"], "names": [r"american museum of natural history", r"amnh", r"natural history museum in new york"],
     "text": "The American Museum of Natural History in New York is open every day from 10 am to 5:30 pm, except "
             "Thanksgiving and Christmas Day.",
     "check": "Booking a timed ticket online is the quickest way in."},
    {"id": "british_museum", "subject": "the British Museum", "closed_on": ["christmas_eve", "christmas", "boxing_day"], "names": [r"(?:the )?british museum"],
     "text": "The British Museum in London is open every day from 10 am to 5 pm, until 8:30 pm on Fridays, and "
             "closes only from December 24 to 26; entry is free.",
     "check": "Booking a free timed ticket online is recommended at busy times."},
    {"id": "national_gallery", "subject": "the National Gallery", "closed_on": ["christmas_eve", "christmas", "boxing_day", "new_year"], "names": [r"(?:the )?national gallery(?! of art)"],
     "text": "The National Gallery in London is open every day from 10 am to 6 pm, until 9 pm on Fridays, and "
             "entry is free.",
     "check": "Weekday mornings are the quietest time to visit."},
    {"id": "tate", "subject": "the Tate galleries", "be": "are", "closed_on": ["christmas_eve", "christmas", "boxing_day"], "names": [r"(?:the )?tate(?: modern| britain)?"],
     "text": "Tate Modern and Tate Britain in London are open every day from 10 am to 6 pm, and entry is free "
             "except for special exhibitions.",
     "check": "The Tate website lists late openings and exhibition tickets."},
    {"id": "nhm_london", "subject": "the Natural History Museum", "closed_on": ["christmas_eve", "christmas", "boxing_day"], "names": [r"natural history museum(?! in new york)"],
     "text": "The Natural History Museum in London is open every day from 10 am to 5:50 pm, except December 24 "
             "to 26, and entry is free.",
     "check": "Book a free timed ticket online for weekends and school holidays."},
    {"id": "prado", "subject": "the Prado", "closed_on": ["new_year", "christmas"], "names": [r"(?:the )?prado(?: museum)?"],
     "text": "The Prado in Madrid is open every day, from 10 am to 8 pm Monday to Saturday and 10 am to 7 pm on "
             "Sundays and holidays, and entry is free for the last two hours.",
     "check": "The free hours draw a line, so arrive a little early."},
    {"id": "uffizi", "names": [r"(?:the )?uffizi(?: gallery)?"],
     "text": "The Uffizi Gallery in Florence is closed on Mondays and open Tuesday to Sunday from 8:15 am to 6:30 "
             "pm.",
     "check": "Booking a timed ticket in advance avoids a long line, especially in summer."},
    {"id": "vatican", "names": [r"(?:the )?vatican(?: museums?| city)?", r"(?:the )?sistine chapel"],
     "text": "The Vatican Museums and the Sistine Chapel are open Monday to Saturday and closed on Sundays, except "
             "the last Sunday of each month, when entry is free and the lines are long.",
     "check": "Booking a timed ticket on the Vatican Museums' website is the best way to skip the line."},
    {"id": "colosseum", "subject": "the Colosseum", "closed_on": ["christmas", "new_year"], "names": [r"(?:the )?colosseum"],
     "text": "The Colosseum in Rome is open every day except December 25 and January 1, from 8:30 or 9 am until "
             "about an hour before sunset, so closing time changes through the year.",
     "check": "Book a timed ticket online, since walk-up tickets often sell out."},
    {"id": "rijksmuseum", "subject": "the Rijksmuseum", "closed_on": [], "names": [r"(?:the )?rijksmuseum", r"van gogh museum"],
     "text": "The Rijksmuseum and the Van Gogh Museum in Amsterdam are both open every day of the year, from "
             "about 9 am to 5 or 6 pm.",
     "check": "Both sell timed tickets online, and the Van Gogh Museum often sells out days ahead."},
    {"id": "hermitage", "names": [r"(?:the )?hermitage(?: museum)?"],
     "text": "The State Hermitage Museum in St Petersburg is closed on Mondays and open Tuesday to Sunday, with "
             "late openings on Wednesdays and Fridays.",
     "check": "The museum's website lists current hours and tickets."},
    {"id": "getty", "subject": "the Getty Center", "closed_on": ["new_year", "thanksgiving", "christmas"], "names": [r"(?:the )?getty(?: center| museum)?"],
     "text": "The Getty Center in Los Angeles is closed on Mondays and open Tuesday to Sunday, and entry is free, "
             "though parking is paid.",
     "check": "The Getty's website lists its hours and free timed reservations."},
    {"id": "eiffel", "subject": "the Eiffel Tower", "closed_on": [], "names": [r"(?:the )?eiffel tower"],
     "text": "The Eiffel Tower is open every day of the year, from about 9:30 am to 11:45 pm, with longer hours in "
             "summer.",
     "check": "Book tickets on the official website weeks ahead in summer, or take the stairs to skip the line."},
    {"id": "disney", "subject": "Disney World and Disneyland", "be": "are", "closed_on": [], "names": [r"disney ?(?:world|land)", r"disney parks?", r"magic kingdom", r"epcot"],
     "text": "Disney World and Disneyland are open every day of the year, including Christmas, usually from about "
             "8 or 9 am to 9 or 10 pm, with hours changing by season.",
     "check": "The Disney app shows each park's hours, and holidays are the most crowded days."},
    {"id": "chick_fil_a", "subject": "Chick-fil-A", "closed_on": ["easter", "thanksgiving", "christmas"], "names": [r"chick fil a", r"chickfila", r"chick fil"],
     "text": "Chick-fil-A is closed every Sunday, a policy since founder Truett Cathy opened his first restaurant "
             "in 1946 so employees can rest, and it also closes on Thanksgiving and Christmas Day.",
     "check": "The rest of the week, most locations open around 6:30 am and close at 10 pm."},
    {"id": "hobby_lobby", "names": [r"hobby lobby"],
     "text": "Hobby Lobby is closed on Sundays so employees can rest, and most stores open Monday to Saturday from "
             "9 am to 8 pm.",
     "check": "Hobby Lobby's store finder shows each location's hours."},
    {"id": "costco", "subject": "Costco", "closed_on": ["new_year", "easter", "memorial", "july4", "labor", "thanksgiving", "christmas"], "names": [r"costco"],
     "text": "Costco is open seven days a week, with shorter hours on Saturdays and Sundays, and closes on seven "
             "holidays: New Year's Day, Easter Sunday, Memorial Day, the Fourth of July, Labor Day, Thanksgiving "
             "and Christmas Day.",
     "check": "Costco's warehouse locator shows each store's hours, including gas station hours."},
    {"id": "walmart", "subject": "Walmart", "closed_on": ["thanksgiving", "christmas"], "names": [r"walmart", r"wal mart"],
     "text": "Most Walmart stores are open every day from 6 am to 11 pm, and they close on Thanksgiving and "
             "Christmas Day and early, at 6 pm, on Christmas Eve.",
     "check": "The Walmart app shows each store's hours, including the pharmacy's."},
    {"id": "target", "subject": "Target", "closed_on": ["easter", "thanksgiving", "christmas"], "names": [r"target(?! audience| market| heart| rate| zone| weight)"],
     "text": "Most Target stores are open every day from about 8 am to 10 pm, and they close on Easter Sunday, "
             "Thanksgiving and Christmas Day.",
     "check": "The Target app shows each store's hours."},
    {"id": "trader_joes", "subject": "Trader Joe's", "closed_on": ["thanksgiving", "christmas", "new_year"], "names": [r"trader joe'?s?"],
     "text": "Most Trader Joe's stores are open every day from 8 am to 9 pm, and they close on Thanksgiving, "
             "Christmas Day and New Year's Day.",
     "check": "The Trader Joe's website lists each store's hours."},
]
