"""Device aspect facets (cameras, wearables, smart home): owners' practical asks reach the narrow facet
ahead of the broad definition or buying answers, and near misses (food, movies, phones, buying asks)
stay out."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("My dog photos always come out blurry when he's running. How do I get them sharp?", "camera.freeze_motion"),
    ("Every picture of my son's soccer match is blurred. What settings should I use?", "camera.freeze_motion"),
    ("Is in-body stabilization worth paying extra for on a mirrorless camera?", "camera.stabilization"),
    ("Does optical image stabilization on a lens help with handheld video?", "camera.stabilization"),
    ("What's a good free program for editing RAW files from my Nikon?", "camera.raw_editing"),
    ("How much does it cost to shoot film these days with a 35mm camera?", "camera.film_cost"),
    ("I just finished a roll in my grandma's film camera. Where can I get it developed?", "camera.film_developing"),
    ("I'm switching from a DSLR to a mirrorless body. Can I keep using my old lenses?", "camera.lens_adapter"),
    ("My Fitbit battery drains in two days now. How can I make it last longer?", "wearables.battery_saving"),
    ("Any tips to save battery on my Apple Watch? It dies before dinner.", "wearables.battery_saving"),
    ("How accurate is the sleep tracking on an Oura ring?", "wearables.sleep_accuracy"),
    ("I'm nearsighted. Can I wear a Meta Quest headset with my glasses on?", "wearables.glasses_prescription"),
    ("Can people tell when someone is recording with Ray-Ban Meta glasses?", "wearables.glasses_recording"),
    ("Can I put my heated jacket in the washing machine with the battery taken out?",
     "wearables.wash_smart_clothing"),
    ("What are some clever uses for a smart plug around the house?", "smart_home.plug_ideas"),
    ("How do I delete everything Alexa has recorded?", "smart_home.delete_recordings_alexa"),
    ("Can I erase my Google Assistant voice history?", "smart_home.delete_recordings_google"),
    ("Is there a way to clear my Siri history?", "smart_home.delete_recordings_siri"),
    ("Can I delete the recordings my smart speaker keeps?", "smart_home.delete_recordings"),
    ("Is film photography cheaper or more expensive than digital?", "camera.film_cost"),
    ("What's the difference between a gaming laptop and a normal laptop?", "computers.gaming_vs_regular"),
    ("Does my Garmin watch need my phone to get texts on a run?", "wearables.without_phone"),
    ("Is the Apple Watch waterproof enough for the shower?", "wearables.water"),
    ("How accurately does my Fitbit count steps?", "wearables.watch_accuracy"),
    ("Can I play my Steam Deck on Xreal glasses?", "wearables.display_glasses_movies"),
    ("Does a smart plug draw power on standby?", "smart_home.bulb_standby_power"),
    ("Will a dimmer switch work with Philips Hue bulbs?", "smart_home.bulb_dimmer"),
    ("Will my Echo Dot still work with no internet?", "smart_home.works_offline"),
    ("My Instagram ads match things I only said out loud. Is my phone listening to me?",
     "smart_home.listening_for_ads"),
    ("My Philips Hue bulbs keep going offline. How do I fix that?", "smart_home.devices_disconnect"),
    ("Our smart plug drops off the Wi-Fi every night.", "smart_home.devices_disconnect"),
]

MISSES = [
    "My vision gets blurry when I read at night. Should I worry?",
    "Is raw chicken safe to eat if it smells fine?",
    "Can I eat raw cookie dough?",
    "How much did the new Dune film cost to make?",
    "How do I develop a film script?",
    "Which lens should I buy first for my mirrorless camera?",
    "How long does an Apple Watch battery last?",
    "My phone battery dies by noon. Any tips?",
    "Can I trust my baby to sleep while I watch TV?",
    "How do I know if smart glasses are worth it?",
    "Can I wash my smart casual shirt in hot water?",
    "Is it safe to plug a space heater into a smart plug?",
    "Are smart locks reliable?",
    "Is it smart to wash my jacket in cold water?",
    "How do I delete my Instagram account?",
    "Why do I keep listening to the same ads on Spotify?",
    "Can I livestream with my Ray-Ban Meta glasses?",
    "How many calories does swimming burn?",
]


def note(msg):
    return Bot(1).respond(msg).note or ""


ASPECTS = ("camera.freeze_motion", "camera.stabilization", "camera.raw_editing", "camera.film_cost",
           "camera.film_developing", "camera.lens_adapter", "wearables.battery_saving", "wearables.sleep_accuracy",
           "wearables.glasses_prescription", "wearables.glasses_recording", "wearables.wash_smart_clothing",
           "smart_home.plug_ideas", "smart_home.delete_recordings", "smart_home.delete_recordings_alexa",
           "smart_home.delete_recordings_google", "smart_home.delete_recordings_siri", "smart_home.devices_disconnect",
           "computers.gaming_vs_regular", "wearables.without_phone", "wearables.water",
           "wearables.display_glasses_movies", "smart_home.bulb_standby_power", "smart_home.bulb_dimmer",
           "smart_home.works_offline", "smart_home.listening_for_ads")


class DeviceAspectTests(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(note(msg), ASPECTS)


if __name__ == "__main__":
    unittest.main()
