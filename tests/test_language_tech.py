"""Language technology, speaking habits and grammar aspects (task #134): language_tech.py,
speaking_habits.py and grammar_aspects.py in pybot/knowledge/school/.

Every message here is invented for the test. The index holds those files plus the ones whose entries
answered nearby asks before (pronunciation, speech recognition), so it loads in about a second."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.school import communication_everyday, everyday_people, grammar_aspects, language_tech
from pybot.knowledge.school import speaking_habits
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_NEW = (language_tech, speaking_habits, grammar_aspects)
_FILES = _NEW + (everyday_people, communication_everyday)


def _index():
    entries = [dict(e, source=m.__name__) for m in _FILES for e in m.ENTRIES]
    k = Knowledge()
    saved = registry.knowledge_entries
    registry.knowledge_entries = lambda: entries
    try:
        k.warm()
    finally:
        registry.knowledge_entries = saved
    return k


_K = _index()
MINE = {e["id"] for m in _NEW for e in m.ENTRIES}


def pick(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


LANDS = [
    ("I use Google Translate on every trip. How does it actually turn one language into another?",
     "school.language.machine_translation_how"),
    ("How do translation apps know what a sentence means?", "school.language.machine_translation_how"),
    ("Can I trust Google Translate for an email to a client in Germany?",
     "school.language.machine_translation_accuracy"),
    ("Why does DeepL make mistakes with idioms?", "school.language.machine_translation_accuracy"),
    ("We're flying to Portugal and I won't have data. Can I use Google Translate offline?",
     "school.language.translate_offline"),
    ("Why does autocorrect always change my name to something else?", "school.language.autocorrect_how"),
    ("How does auto-correct figure out the word you meant?", "school.language.autocorrect_how"),
    ("Autocorrect is driving me crazy. How do I turn it off on my iPhone?", "school.language.autocorrect_off"),
    ("How does my keyboard know which word I'm going to type next?", "school.language.predictive_text_how"),
    ("My son wants to know how predictive text works.", "school.language.predictive_text_how"),
    ("How does Grammarly catch my mistakes?", "school.language.spell_check_how"),
    ("Why doesn't spell check catch their and there?", "school.language.spell_check_how"),
    ("Alexa never understands my Scottish accent. Why is that?", "school.language.voice_assistant_accents"),
    ("Why does Siri get my words wrong all the time?", "school.language.voice_assistant_accents"),
    ("How does ChatGPT come up with its answers?", "school.language.chatbots_how"),
    ("How do large language models actually work?", "school.language.chatbots_how"),
    ("Do computers actually understand human language?", "school.language.computers_understand"),
    ("Why is language so hard for computers?", "school.language.computers_understand"),
    ("Where is natural language processing used in real life?", "school.language.nlp_everyday"),
    ("What are some everyday examples of NLP?", "school.language.nlp_everyday"),
    ("How do live captions on Zoom work?", "school.language.auto_captions"),
    ("How are automatic subtitles generated on YouTube?", "school.language.auto_captions"),
    ("How does Gmail's spam filter decide what's junk?", "school.language.spam_filters_how"),
    ("I say 'um' constantly during presentations. How do I stop?", "school.communication.filler_words"),
    ("How can I cut down on filler words when I speak?", "school.communication.filler_words"),
    ("My friends say I interrupt people a lot. How do I break the habit?",
     "school.communication.stop_interrupting"),
    ("I keep talking over people in meetings without noticing.", "school.communication.stop_interrupting"),
    ("Why does tone of voice matter so much in conversations?", "school.communication.tone_of_voice"),
    ("What does your tone of voice say about you?", "school.communication.tone_of_voice"),
    ("My voice is so quiet that nobody hears me in meetings. How can I project my voice?",
     "school.communication.speak_louder"),
    ("I'm really soft spoken. Any tips?", "school.communication.speak_louder"),
    ("I go off on tangents whenever I tell a story. How can I be more concise?",
     "school.communication.stop_rambling"),
    ("How do I stop rambling in job interviews?", "school.communication.stop_rambling"),
    ("I start stammering whenever I have to speak in class. What can I do?",
     "school.communication.stutter_nerves"),
    ("I struggle to put my thoughts into words. How can I get better?", "school.communication.explain_clearly"),
    ("How do I get my point across without confusing people?", "school.communication.explain_clearly"),
    ("What's an easy way to tell if a word is a verb?", "school.language.identify_verb"),
    ("How do you identify the nouns in a sentence?", "school.language.identify_noun"),
    ("Is there a trick to spotting adjectives?", "school.language.identify_adjective"),
    ("How can you tell whether a word is an adverb?", "school.language.identify_adverb"),
    ("How do you know if a word is a noun or a verb?", "school.language.noun_or_verb"),
    ("Can the same word be both a noun and a verb?", "school.language.multiple_parts_of_speech"),
    ("How many parts of speech does English have?", "school.language.how_many_parts_of_speech"),
    ("My daughter is learning about auxiliary verbs. What are they?", "school.language.helping_verbs"),
    ("What's a linking verb?", "school.language.linking_verbs"),
    ("Can you explain what a gerund is with an example?", "school.language.gerund"),
    ("What is a present participle?", "school.language.participle"),
    ("Is it wrong to split an infinitive?", "school.language.infinitive"),
    ("Why is grammar important if people understand me anyway?", "school.language.why_grammar_matters"),
]

NEAR_MISSES = [
    "What's the best translation app for a trip to Korea?",
    "How do I become a certified translator?",
    "Can you translate 'good morning' into Italian?",
    "My coworker keeps interrupting me. What should I say?",
    "How do I get my kids to stop interrupting when I'm on the phone?",
    "Is it okay to interrupt my boss in a meeting?",
    "My toddler has started stuttering. Is that normal?",
    "My laptop's video keeps stuttering on Netflix.",
    "Um, how do I stop my puppy from chewing so much?",
    "What are the different parts of speech?",
    "My son has a grammar test on verbs tomorrow.",
    "Is ChatGPT safe to use for my homework?",
    "How do I turn on subtitles in Netflix?",
    "Why do my emails keep going to spam?",
    "My boss rambles in every meeting. How do I deal with it?",
    "Alexa won't connect to my Wi-Fi.",
    "I need a caption for my Instagram photo.",
    "How do I express myself through art?",
    "How do I conjugate verbs in Spanish?",
    "What kind of wood filler should I use for nail holes?",
    "My speakers are too quiet. How can I make them louder?",
]


class TestLanguageTech(unittest.TestCase):
    def test_lands(self):
        for msg, want in LANDS:
            got = pick(msg)
            self.assertIsNotNone(got, msg)
            self.assertEqual(got.note, want, msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = pick(msg)
            self.assertFalse(got is not None and got.note in MINE, "%s -> %s" % (msg, got and got.note))

    def test_short_answers(self):
        for msg, _ in LANDS:
            self.assertLess(len(pick(msg).text), 480, msg)


if __name__ == "__main__":
    unittest.main()
