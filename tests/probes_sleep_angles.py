"""Invented sleep messages in the style of the twin sets (task #641): a personal context sentence,
then a specific ask on another angle of a common sleep topic. Never dev prompts. Run them with
python3 -c "from tests.probes_sleep_angles import PROBES" and a Bot, and read the module and reply."""

PROBES = [
    # bedtimes and schedules
    "My grandpa swears an hour of sleep before midnight is worth two after. Is there any truth to that?",
    "I'm a total night owl and sleep from 2am to 10am. Is that schedule actually unhealthy if I get 8 hours?",
    "I go to bed at different times every night but always get about 8 hours. Does the timing even matter?",
    "My sleep schedule got wrecked over the holidays. How long does it usually take to reset it?",
    "I stayed up late on Friday and Saturday and now Sunday night I can't fall asleep. Why does that happen?",
    # dreams
    "I dreamed I was falling last night and woke up with a huge jolt. Why does that happen?",
    "My friend says if you hit the ground in a falling dream you die in real life. That's a myth, right?",
    "I keep dreaming about my ex even though I'm happily married now. Does that mean something?",
    "I hardly ever remember my dreams anymore. Is it weird that I don't dream at all?",
    "What did ancient Egyptians believe about dreams? I read they had dream books.",
    "My Chinese mother-in-law says dreaming of fish means good luck is coming. Where does that come from?",
    "I've started a dream journal this week. What details should I actually write down each morning?",
    # sleep aids and melatonin
    "I've been taking Benadryl most nights to fall asleep. Is it bad to rely on it long term?",
    "My friend swears by valerian root tea. Does it actually work for sleep?",
    "A coworker uses CBD oil before bed. Is there any evidence it helps you sleep?",
    "I've noticed melatonin gives me really weird, vivid dreams. Is that a normal side effect?",
    "Does my body make its own melatonin? I'm wondering why I'd need a supplement.",
    "I accidentally took 10 mg of melatonin instead of 1 mg. Should I be worried?",
    # naps
    "I napped for 45 minutes and woke up feeling worse than before. Why does that happen?",
    "I've started napping every single afternoon. Is a daily nap bad for my night sleep?",
    "Everyone at my office talks about coffee naps. Do they actually work?",
    "I'm on my feet all day as a nurse. Is a 10-minute nap even long enough to help?",
    "My boss caught me napping at my desk during lunch. Is it unprofessional to nap at work?",
    # athletes
    "I'm training for a marathon. How many hours of sleep do I need during heavy training weeks?",
    "I play basketball and always sleep badly the night before a big game. How can I calm down?",
    "Does sleep actually help my muscles recover after lifting weights?",
    # stress and racing minds
    "I have a big presentation tomorrow and I already know I won't sleep. How can I calm my nerves tonight?",
    "Whenever I'm stressed I grind my teeth at night. Could a night guard help?",
    "Does writing a to-do list before bed actually help you fall asleep?",
    "I've heard about the 4-7-8 breathing trick. Does it really help you fall asleep?",
    "Is the military method for falling asleep in two minutes legit?",
    "Does counting sheep actually work or is that just an old saying?",
    # bedroom
    "My husband likes the bedroom warm and I like it freezing. What's the best temperature for sleep?",
    "Is it better to sleep with the window open for fresh air?",
    "Do blackout curtains really make a difference for sleep quality?",
    "I'm thinking about putting a few plants in my bedroom. Can houseplants help me sleep better?",
    "Is it bad to keep a TV in the bedroom?",
    "My room is really dry in winter. Would a humidifier help me sleep?",
    "We're repainting the bedroom. Is blue really the most calming color for sleep?",
    "What color night light is least likely to keep me awake?",
    "Would a lavender diffuser by the bed actually help me sleep?",
    # habits and routine
    "Is taking a hot shower right before bed good or bad for sleep?",
    "I always have a big bowl of ice cream before bed. Could late-night sugar be keeping me up?",
    "I drink a cup of coffee at 3pm every day. How long does caffeine stay in your system?",
    "How long should my wind-down routine be before bed?",
    "I like to read on my Kindle in bed. Is an e-reader as bad as a phone for sleep?",
    "Does wearing socks to bed actually help you fall asleep faster?",
    # mornings and alarms
    "Is it better to wake up to music or a beeping alarm?",
    "I want to start waking up at 5am like all those productivity gurus. How do I make the switch?",
    "Should I drink water or coffee first thing after waking up?",
    "Is it bad to check my phone the second I wake up?",
    "Is it better to work out first thing in the morning or later in the day?",
    "I sleep through my alarm all the time. Are vibrating alarms better for heavy sleepers?",
    # hours and needs
    "My coworker claims she only needs 5 hours of sleep. Are some people really short sleepers?",
    "Do women need more sleep than men? My wife says she does.",
    "I've been sleeping 10 hours a night and still wake up tired. Could that be a sign of something?",
    "Can you really catch up on lost sleep over the weekend?",
    "Is sleeping 9 to 10 hours a night too much for an adult?",
    # causes and conditions
    "I just started a new antidepressant and now I can't sleep. Could my medication be the cause?",
    "I'm going through menopause and wake up drenched in sweat. How can I sleep better?",
    "I wake up some nights unable to move for a few seconds. What is that?",
    "My wife says I stop breathing in my sleep. How do I know if I have sleep apnea?",
    "My brother falls asleep at random times during the day. Could that be narcolepsy?",
    "My roommate sleepwalks. Is it true you should never wake a sleepwalker?",
    "I get heartburn as soon as I lie down. What's the best way to sleep with acid reflux?",
    # age
    "I'm 70 and I nap for two hours every afternoon. Is that too much at my age?",
    "Do older people really need less sleep than younger adults?",
    "My mom is going through menopause and can't sleep. Is that common?",
    # seasons
    "Daylight saving time always throws me off for a week. How can I adjust faster?",
    "It's so bright in the summer that I can't fall asleep. How do I sleep when it's still light out?",
    "Do those SAD light therapy lamps actually help with winter sleepiness?",
    # restless legs
    "My legs twitch all night and keep me awake. Could low iron be the cause?",
    "I'm pregnant and my legs feel jumpy every evening. Is restless legs common in pregnancy?",
    "My mom and I both have restless legs. Is it genetic?",
    "Does magnesium help with restless legs at night?",
    # shift work and travel
    "I'm a nurse on nights and I crave junk food at 3am. What should I eat on a night shift?",
    "Is working night shifts long term bad for your health?",
    "I'm flying from New York to Paris next week. How do I avoid jet lag?",
    # partners
    "My husband and I go to bed at totally different times. Is it weird to sleep in separate rooms?",
    "My partner steals the blankets every night. Should we just get separate blankets?",
    "My partner and I fight about the TV being on at night. Is falling asleep to the TV really that bad?",
]
