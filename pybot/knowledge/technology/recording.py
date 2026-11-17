"""Recording your voice, a lecture or an interview: "a voice recorder app for my phone", "an app to
record lectures". These used to get the music production software list (task #185: the music rows
took any "recording" ask). Screen recording is technology.howto.screen_recording's, a video call
technology.software.record_call's, and recording music stays with the music rows."""

# Recording music, a podcast or a call has its own answer.
_ELSEWHERE = ["song", "songs", "music", "singing", "vocals", "band", "guitar", "piano", "album", "beats", "instrument*",
              "podcast*", "zoom", "meeting", "meetings", "video call*", "facetime", "teams call*"]

ENTRIES = [
    {"id": "technology.recording.voice",
     "any": ["voice recorder*", "voice recording*", "record my voice", "recording my voice", "record audio",
             "recording audio", "audio recorder*", "audio recording*", "record lectures", "record a lecture",
             "record my lectures", "recording lectures", "record class", "record my classes", "record an interview",
             "record interviews", "recording interviews", "voice memo*", "dictation app*", "voice note*"],
     "not": _ELSEWHERE,
     "answers": ["Your phone's built-in recorder is enough for most things: Voice Memos on iPhone, and Recorder on "
                 "Google Pixel or Voice Recorder on Samsung. For lectures and interviews, Otter.ai transcribes as "
                 "you record, and free Audacity edits and cleans up audio on a computer. Set the phone close to "
                 "the speaker on something soft for clearer sound."]},
]
