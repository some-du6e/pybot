"""Live weather asks: today's weather, rain, snow, storms, wind, temperature, UV, pollen,
air quality, sunrise and sunset, and what to wear when the user has not said the weather."""

NEEDS = [
    {"id": "weather.general",
     "any": [r"weather", r"forecast\w*", r"outside today", r"sunny", r"sunshine", r"(?:any|some|see|get|getting) sun",
             r"cloudy", r"overcast", r"(?:be|stay|is it|get|turn) (?:nice|clear|dry|fine|lovely|beautiful|gloomy|gray|grey)",
             r"nice (?:out|outside|day|weather)", r"(?:good|nice|bad) day (?:to|for)", r"like outside"],
     "answers": [
         "I can't see live weather, but your phone's weather app or your national weather service "
         "(weather.gov in the US, the Met Office in the UK) has the forecast for your exact location. "
         "The hourly view and the 'feels like' temperature are the most useful parts for planning your day.",
     ]},
    {"id": "weather.rain",
     "any": [r"rain", r"raining", r"rainy", r"rainfall", r"showers", r"umbrella", r"raincoat", r"rain jacket",
             r"chance of rain", r"rain forecast", r"wet", r"drizzle", r"(?:rain|showers) (?:stop|start|clear)"],
     "answers": [
         "I can't see the forecast where you are, but a weather app's hourly view gives the chance of rain "
         "hour by hour, and its radar map shows showers moving in. If it says 40% or more for when you're out, "
         "take an umbrella or a light rain jacket.",
     ]},
    {"id": "weather.snow",
     "any": [r"snow", r"snowing", r"snowfall", r"snowy", r"snow forecast", r"blizzard", r"snow day", r"sleet", r"flurries"],
     "answers": [
         "I can't see your local forecast, but a weather app or your national weather service shows the chance "
         "of snow and the expected totals day by day. Snow forecasts often shift, so check again the night before, "
         "and if it looks likely, leave extra time and keep a scraper and a blanket in the car.",
     ]},
    {"id": "weather.storm",
     "any": [r"storms?", r"stormy", r"hail", r"lightning", r"thunder", r"thunderstorms?", r"hurricanes?", r"tornado(?:es)?",
             r"severe weather", r"weather warnings?",
             r"weather alerts?", r"(?:storm|tornado|flood|hurricane) (?:warnings?|watch\w*|alerts?)"],
     "answers": [
         "I can't see live alerts, but your national weather service (weather.gov in the US) and a weather app "
         "with severe weather alerts turned on will warn you about storms near you. If one is on the way, charge "
         "your phone, bring in loose outdoor items and keep a flashlight handy.",
     ]},
    {"id": "weather.wind_boating",
     "any": [r"wind", r"windy", r"winds", r"gusts?", r"wind forecast", r"wind speed", r"marine forecast"],
     "also": [[r"sail\w*", r"boat\w*", r"kayak\w*", r"paddle\w*", r"canoe\w*", r"surf\w*", r"kite\w*",
               r"fishing", r"windsurf\w*"]],
     "answers": [
         "I can't see live conditions, but a marine forecast from your national weather service or an app like "
         "Windy shows wind speed, gusts and direction hour by hour. Check the gusts as well as the average, and "
         "look for any small craft advisory before you head out on the water.",
     ]},
    {"id": "weather.wind",
     "any": [r"wind", r"windy", r"winds", r"gusts?", r"wind forecast", r"wind speed"],
     "answers": [
         "I can't see live conditions, but a weather app or Windy.com shows wind speed, gusts and direction hour "
         "by hour for your area. Gusts can be much stronger than the average speed, so tie down anything loose "
         "outside if a windy day is forecast.",
     ]},
    {"id": "weather.temperature",
     "any": [r"temperature", r"how (?:hot|cold|warm|chilly)", r"degrees", r"current temperature",
             r"temperature outside", r"(?:the|today's|tonight's|tomorrow's) (?:high|low)s?(?: temperature| temp)?",
             r"highs? and lows?", r"(?:warm|hot|cold|chilly|cool|nice|sunny|dry) enough",
             r"will it be (?:warm|hot|cold|chilly|cool|nice|mild)", r"(?:warm|cool) up", r"(?:hotter|colder|warmer|cooler)",
             r"(?:be|get|feel) (?:hot|cold|warm|chilly|cool|mild|freezing|boiling|scorching)", r"freezing"],
     "answers": [
         "I can't read the temperature where you are, but your phone's weather app shows it right now and hour "
         "by hour. Check the 'feels like' figure too, since wind and humidity can make it feel several degrees "
         "colder or hotter than the thermometer says.",
     ]},
    {"id": "weather.wear",
     "any": [r"what (?:should|do) i wear", r"what to wear", r"(?:need|bring|take|wear) (?:an |a |my )?(?:jacket|coat)",
             r"(?:need|bring|take|wear|pack) (?:an |a |my |some )?(?:sweater|jumper|hoodie|fleece|gloves|hat|scarf|boots|layers?"
             r"|shorts|sandals)",
             r"dress for", r"what kind of clothes"],
     # The user already said what the weather is, or the outfit is for an occasion: not a live ask.
     "not": [r"hot", r"cold", r"warm", r"chilly", r"freezing", r"humid", r"sunny", r"rain\w*", r"snow\w*", r"windy",
             r"heat", r"degrees", r"interview", r"wedding", r"party", r"date", r"funeral", r"concert", r"office",
             r"work", r"school", r"dinner", r"meeting", r"theat(?:er|re)"],
     "answers": [
         "I can't see today's weather where you are, so check a weather app for the high, the low and the chance "
         "of rain. Layers are the safe bet: a T-shirt, a sweater or fleece you can take off, and a light waterproof "
         "jacket if rain is likely.",
     ]},
    {"id": "weather.surf",
     "any": [r"surf", r"surf report", r"waves", r"swell", r"tides?", r"tide times?", r"high tide", r"low tide"],
     "answers": [
         "I can't see live conditions, but Surfline or a marine forecast from your weather service shows wave height, "
         "swell, wind and tides hour by hour, and local surf shops post daily reports. Mornings are often cleanest, "
         "before the afternoon wind picks up.",
     ]},
    {"id": "weather.water",
     "any": [r"(?:water|sea|ocean|lake) temperature", r"how (?:cold|warm) is the (?:water|sea|ocean|lake)"],
     "answers": [
         "I can't see today's reading, but a marine forecast, Surfline or the beach's lifeguard posts show the water "
         "temperature for most beaches. Below about 65°F (18°C), most swimmers get cold quickly without a wetsuit.",
     ]},
    {"id": "weather.ski",
     "any": [r"snow report", r"ski report", r"snow conditions", r"slopes", r"lifts?", r"how much snow", r"snow"],
     "also": [[r"ski\w*", r"snowboard\w*", r"resorts?", r"slopes", r"mountains?", r"tahoe", r"aspen", r"whistler"]],
     "answers": [
         "Each resort's website or app posts snow depth, new snow, and open lifts and runs every morning, and OnTheSnow "
         "compares resorts side by side. Conditions change fast early and late in the season, so check the morning "
         "you go.",
     ]},
    {"id": "weather.fishing",
     "any": [r"fishing report", r"fish (?:biting|bite)", r"fishing conditions"],
     "answers": [
         "Your state's fish and wildlife agency and local bait and tackle shops post fishing reports on what's biting "
         "and where. Early morning and evening are usually the best times, and make sure your fishing license is "
         "current before you go.",
     ]},
    {"id": "weather.uv",
     "any": [r"uv index", r"uv", r"sunburn risk", r"sunscreen", r"sun cream", r"sunblock", r"spf"],
     "answers": [
         "I can't see today's reading, but most weather apps show the UV index by the hour, and it peaks around "
         "midday. At 3 or above, use sunscreen and sunglasses, and at 8 or above, stay in the shade from late "
         "morning to mid-afternoon.",
     ]},
    {"id": "weather.pollen",
     "any": [r"pollen", r"pollen count", r"pollen forecast", r"allergy forecast"],
     "answers": [
         "I can't see today's count, but most weather apps and Pollen.com (or your national pollen forecast) show it "
         "day by day. On high-pollen days, keep windows closed, shower and change after being outside, and take "
         "your allergy medicine before symptoms start.",
     ]},
    {"id": "weather.air",
     "any": [r"air quality", r"aqi", r"smog", r"wildfire smoke", r"smoke"],
     "answers": [
         "I can't see live readings, but AirNow.gov in the US, or the IQAir app anywhere, shows the air quality index "
         "for your area hour by hour. Above 100 is unhealthy for sensitive groups, so on those days move hard "
         "workouts indoors and keep windows closed.",
     ]},
    {"id": "weather.humidity",
     "any": [r"humidity", r"humid", r"dew points?", r"muggy"],
     "answers": [
         "I can't see the humidity where you are, but your weather app shows it along with the dew point, which "
         "tells you better how sticky it feels: under about 55°F (13°C) is comfortable, and above 65°F (18°C) "
         "feels muggy.",
     ]},
    {"id": "weather.heat",
     "any": [r"heat ?waves?", r"heat (?:advisor(?:y|ies)|warnings?|alerts?|watch(?:es)?|index|dome)", r"excessive heat",
             r"extreme heat"],
     "answers": [
         "Your national weather service issues heat advisories a day or two ahead, and a weather app's alerts flag "
         "them for your area. On the hottest days, plan errands for early morning or evening, drink water before "
         "you feel thirsty, and check on older neighbors.",
     ]},
    {"id": "weather.frost",
     "any": [r"frosts?", r"frosty", r"freeze", r"freezes", r"hard freeze", r"below freezing",
             r"(?:frost|freeze) (?:warnings?|advisor(?:y|ies)|watch(?:es)?)"],
     "answers": [
         "Frost is likely when the overnight low is about 36°F (2°C) or below on a clear, calm night, so check "
         "tonight's low in a weather app. If it's close, cover tender plants in the evening and bring pots inside, "
         "and below about 20°F (-7°C) let a faucet drip so pipes don't freeze.",
     ]},
    {"id": "weather.sky",
     "any": [r"clear skies?", r"cloud cover", r"cloudy", r"overcast", r"clear", r"(?:sky|skies) (?:be )?(?:clear|cloudy)",
             r"stargazing", r"star ?gaze", r"see the stars", r"meteor showers?",
             r"see the (?:moon|eclipse|comet|planets?|milky way)"],
     "also": [[r"stars?", r"stargazing", r"star ?gaze", r"telescopes?", r"meteors?", r"meteor showers?",
               r"moon", r"eclipse", r"comets?", r"planets?", r"milky way", r"astronomy", r"astrophotography"]],
     # Not a forecast: why the city hides the stars (school.pollution.milky_way_city).
     "not": [r"light pollution", r"skyglow", r"why can not", r"why do not", r"(?:from|in) (?:a|the|my|our|any) "
             r"(?:big )?(?:city|cities|suburbs?)"],
     "answers": [
         "I can't see your sky, but a weather app's hourly cloud cover, or an astronomy forecast like Clear Outside "
         "or Astrospheric, shows how clear tonight will be. A moonless night away from city lights is best, and "
         "give your eyes about 20 minutes to adjust to the dark.",
     ]},
    {"id": "weather.fog",
     "any": [r"fog", r"foggy", r"mist", r"misty", r"haze", r"hazy", r"visibility"],
     "answers": [
         "I can't see conditions where you are, but a weather app's hourly forecast shows fog and visibility. Fog "
         "usually forms on clear, calm nights and burns off by mid-morning; if you're driving in it, use low beams, "
         "slow down and leave extra space.",
     ]},
    {"id": "weather.aurora",
     "any": [r"(?:northern|southern) lights", r"aurora(?: borealis| australis)?", r"auroras"],
     "answers": [
         "NOAA's Space Weather Prediction Center has a short-term aurora forecast, and apps like My Aurora Forecast "
         "send alerts when activity is high. You need a clear, dark sky away from city lights; look north (south "
         "in the Southern Hemisphere), usually between about 10 pm and 2 am.",
     ]},
    {"id": "weather.sun",
     "any": [r"sunset", r"sunrise", r"sun (?:set|rise|go down|come up)", r"golden hour", r"daylight",
             r"get (?:dark|light)", r"dusk", r"sundown", r"nightfall"],
     "answers": [
         "Sunrise and sunset depend on your location and the date, so your phone's weather app or timeanddate.com "
         "shows today's exact times. For photos, the golden hour is roughly the first hour after sunrise and the "
         "last hour before sunset.",
     ]},
]
