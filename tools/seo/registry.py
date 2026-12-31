"""The topic pages of sayloudapp.com (formats, uses, languages, voices, alternatives, roundups): python data, no copy.

Each page here has one string file per language, tools/seo/content/<lang>/<id>.json, and is built only in the languages
that have that file (English first). This file holds what does not change between languages: the URL, the app, the
parent hub, the related pages and the competitors a page compares. Copy lives only in the JSON files.
Kinds: topic (how a job is done with the app), hub (lists its children), vs (one competitor), roundup (several apps)."""

PUBLISHED = "2026-12-31"   # every page of this first wave; set "modified" on a page when its copy changes
AS_OF = "2026-12-31"       # the day the competitor facts in competitors.json were checked

APP_ROOT = {"stt": "/speech-to-text/", "tts": "/text-to-speech/", "prompter": "/teleprompter/"}

PAGES = []      # the pages that are built now (wave <= WAVE)
PLANNED = []    # every page, including later waves (kept as data for the next waves)

# Pages go live in waves (owner, 2026-12-31: avoid publishing a large batch of similar pages at once). Wave 1 is the
# strongest ~30 English pages; raise WAVE when the next batch has its copy written and checked.
WAVE = 1
WAVE1 = {
    "stt-audio-to-text", "stt-m4a-to-text", "stt-mp3-to-text", "stt-wav-to-text", "stt-video-to-text", "stt-voice-memo-to-text",
    "stt-srt-subtitle-generator", "stt-webvtt-captions", "stt-transcript-with-timestamps",
    "stt-interview-transcription", "stt-meeting-transcription", "stt-offline-transcription", "stt-speaker-identification",
    "stt-languages", "stt-alternatives", "stt-alt-otter", "stt-alt-loronote", "stt-alt-whisper-notes",
    "tts-pdf-to-speech", "tts-epub-read-aloud", "tts-scan-text-to-speech", "tts-voiceover-with-subtitles", "tts-voices",
    "tts-alternatives", "tts-alt-speechify",
    "cue-for-youtube", "cue-voice-follow", "cue-alternatives", "cue-alt-promptsmart",
    "blog", "blog-best-speech-to-text-apps-iphone", "blog-best-text-to-speech-apps-iphone", "blog-best-teleprompter-apps-iphone",
}


def page(id, app, path, kind="topic", parent=None, related=(), competitors=(), guides=(), **extra):
    p = dict(id=id, app=app, path=path, kind=kind, parent=parent, related=list(related), competitors=list(competitors),
             guides=list(guides), wave=1 if id in WAVE1 else 2, **extra)
    PLANNED.append(p)
    if p["wave"] <= WAVE:
        PAGES.append(p)


S, T, C = "/speech-to-text/", "/text-to-speech/", "/teleprompter/"

# ---------------------------------------------------------------- Speech to Text: formats
page("stt-audio-to-text", "stt", S + "audio-to-text/", related=["stt-m4a-to-text", "stt-mp3-to-text", "stt-wav-to-text", "stt-video-to-text"], guides=["audio-to-text-iphone"])
page("stt-m4a-to-text", "stt", S + "m4a-to-text/", related=["stt-voice-memo-to-text", "stt-mp3-to-text", "stt-audio-to-text", "stt-transcript-with-timestamps"])
page("stt-mp3-to-text", "stt", S + "mp3-to-text/", related=["stt-m4a-to-text", "stt-podcast-transcription", "stt-audio-to-text", "stt-wav-to-text"])
page("stt-wav-to-text", "stt", S + "wav-to-text/", related=["stt-mp3-to-text", "stt-m4a-to-text", "stt-interview-transcription", "stt-audio-to-text"])
page("stt-video-to-text", "stt", S + "video-to-text/", related=["stt-srt-subtitle-generator", "stt-webvtt-captions", "stt-audio-to-text", "stt-transcript-with-timestamps"], guides=["srt-subtitles-from-video-iphone"])
page("stt-voice-memo-to-text", "stt", S + "voice-memo-to-text/", related=["stt-m4a-to-text", "stt-dictation", "stt-for-students", "stt-audio-to-text"], guides=["transcribe-voice-memo-iphone"])
page("stt-srt-subtitle-generator", "stt", S + "srt-subtitle-generator/", related=["stt-webvtt-captions", "stt-video-to-text", "stt-transcript-with-timestamps", "tts-voiceover-with-subtitles"], guides=["srt-subtitles-from-video-iphone"])
page("stt-webvtt-captions", "stt", S + "webvtt-captions/", related=["stt-srt-subtitle-generator", "stt-video-to-text", "stt-transcript-with-timestamps", "stt-podcast-transcription"])
page("stt-transcript-with-timestamps", "stt", S + "transcript-with-timestamps/", related=["stt-srt-subtitle-generator", "stt-interview-transcription", "stt-speaker-identification", "stt-podcast-transcription"])

# ---------------------------------------------------------------- Speech to Text: uses
page("stt-lecture-transcription", "stt", S + "lecture-transcription/", related=["stt-for-students", "stt-offline-transcription", "stt-voice-memo-to-text", "stt-audio-to-text"], guides=["record-lecture-to-text"])
page("stt-interview-transcription", "stt", S + "interview-transcription/", related=["stt-speaker-identification", "stt-for-journalists", "stt-transcript-with-timestamps", "stt-wav-to-text"], guides=["transcribe-interview-iphone"])
page("stt-meeting-transcription", "stt", S + "meeting-transcription/", related=["stt-speaker-identification", "stt-interview-transcription", "stt-offline-transcription", "stt-alt-otter"], guides=["transcribe-meeting-iphone"])
page("stt-podcast-transcription", "stt", S + "podcast-transcription/", related=["stt-mp3-to-text", "stt-speaker-identification", "stt-webvtt-captions", "stt-transcript-with-timestamps"])
page("stt-dictation", "stt", S + "dictation/", related=["stt-voice-memo-to-text", "stt-offline-transcription", "stt-for-journalists", "stt-languages"], guides=["dictation-apple-watch"])
page("stt-for-students", "stt", S + "for-students/", related=["stt-lecture-transcription", "stt-voice-memo-to-text", "stt-offline-transcription", "tts-dyslexia-text-to-speech"])
page("stt-for-journalists", "stt", S + "for-journalists/", related=["stt-interview-transcription", "stt-speaker-identification", "stt-offline-transcription", "stt-transcript-with-timestamps"])
page("stt-offline-transcription", "stt", S + "offline-transcription/", related=["stt-languages", "stt-meeting-transcription", "stt-alt-loronote", "stt-alt-whisper-notes", "stt-for-journalists"])
page("stt-speaker-identification", "stt", S + "speaker-identification/", related=["stt-interview-transcription", "stt-meeting-transcription", "stt-podcast-transcription", "stt-transcript-with-timestamps"])

# ---------------------------------------------------------------- Speech to Text: languages
page("stt-languages", "stt", S + "languages/", kind="hub", related=["stt-offline-transcription", "stt-audio-to-text", "stt-srt-subtitle-generator", "stt-dictation"])
# (id suffix, BCP-47 shown on the page, Whisper code) for every language page; the hub lists all 100 Whisper languages
LANGUAGE_PAGES = [
    ("english", "en"), ("spanish", "es"), ("french", "fr"), ("german", "de"), ("italian", "it"), ("portuguese", "pt"),
    ("dutch", "nl"), ("polish", "pl"), ("romanian", "ro"), ("russian", "ru"), ("ukrainian", "uk"), ("turkish", "tr"),
    ("arabic", "ar"), ("hebrew", "he"), ("persian", "fa"), ("hindi", "hi"), ("urdu", "ur"), ("bengali", "bn"),
    ("tamil", "ta"), ("japanese", "ja"), ("korean", "ko"), ("chinese", "zh"), ("cantonese", "yue"), ("vietnamese", "vi"),
    ("thai", "th"), ("indonesian", "id"), ("malay", "ms"), ("filipino", "tl"), ("swedish", "sv"), ("norwegian", "no"),
    ("danish", "da"), ("finnish", "fi"), ("czech", "cs"), ("greek", "el"), ("hungarian", "hu"), ("swahili", "sw"),
]
for slug, code in LANGUAGE_PAGES:
    page(f"stt-lang-{slug}", "stt", S + f"languages/{slug}/", parent="stt-languages", lang_code=code,
         related=["stt-languages", "stt-audio-to-text", "stt-offline-transcription", "stt-srt-subtitle-generator"])

# ---------------------------------------------------------------- Speech to Text: alternatives
page("stt-alternatives", "stt", S + "alternatives/", kind="hub", related=["blog-best-speech-to-text-apps-iphone", "stt-offline-transcription", "stt-speaker-identification"])
for slug, comp, rel in [
    ("otter", "otter", ["stt-meeting-transcription", "stt-alt-notta", "stt-offline-transcription"]),
    ("notta", "notta", ["stt-alt-otter", "stt-languages", "stt-srt-subtitle-generator"]),
    ("just-press-record", "just-press-record", ["stt-voice-memo-to-text", "stt-dictation", "stt-alt-whisper-notes"]),
    ("loronote", "loronote", ["stt-alt-whisper-notes", "stt-alt-aiko", "stt-offline-transcription"]),
    ("aiko", "aiko", ["stt-alt-whisper-notes", "stt-alt-loronote", "stt-srt-subtitle-generator"]),
    ("whisper-notes", "whisper-notes", ["stt-alt-loronote", "stt-alt-aiko", "stt-speaker-identification"]),
]:
    page(f"stt-alt-{slug}", "stt", S + f"alternatives/{slug}/", kind="vs", parent="stt-alternatives", competitors=[comp],
         related=rel + ["blog-best-speech-to-text-apps-iphone"])

# ---------------------------------------------------------------- Text to Speech
page("tts-pdf-to-speech", "tts", T + "pdf-to-speech/", related=["tts-pdf-to-audio-file", "tts-scan-text-to-speech", "tts-epub-read-aloud", "tts-dyslexia-text-to-speech"], guides=["read-pdf-aloud-iphone"])
page("tts-pdf-to-audio-file", "tts", T + "pdf-to-audio-file/", related=["tts-pdf-to-speech", "tts-voiceover-with-subtitles", "tts-offline-text-to-speech", "tts-epub-read-aloud"])
page("tts-epub-read-aloud", "tts", T + "epub-read-aloud/", related=["tts-pdf-to-speech", "tts-voices", "tts-scan-text-to-speech", "tts-web-article-to-audio"])
page("tts-web-article-to-audio", "tts", T + "web-article-to-audio/", related=["tts-epub-read-aloud", "tts-pdf-to-speech", "tts-offline-text-to-speech", "tts-dyslexia-text-to-speech"])
page("tts-scan-text-to-speech", "tts", T + "scan-text-to-speech/", related=["tts-pdf-to-speech", "tts-dyslexia-text-to-speech", "tts-epub-read-aloud", "tts-voices"])
page("tts-voiceover-with-subtitles", "tts", T + "voiceover-with-subtitles/", related=["tts-pdf-to-audio-file", "stt-srt-subtitle-generator", "cue-for-youtube", "tts-voices"])
page("tts-dyslexia-text-to-speech", "tts", T + "dyslexia-text-to-speech/", related=["tts-scan-text-to-speech", "tts-pdf-to-speech", "tts-web-article-to-audio", "stt-for-students"])
page("tts-offline-text-to-speech", "tts", T + "offline-text-to-speech/", related=["tts-voices", "tts-pdf-to-speech", "tts-epub-read-aloud", "stt-offline-transcription"])
page("tts-voices", "tts", T + "voices/", kind="hub", related=["tts-pdf-to-speech", "tts-voiceover-with-subtitles", "tts-epub-read-aloud", "tts-offline-text-to-speech"])
for slug, code in [("american-english", "en-US"), ("british-english", "en-GB"), ("spanish", "es-ES"), ("french", "fr-FR"),
                   ("brazilian-portuguese", "pt-BR")]:
    page(f"tts-voice-{slug}", "tts", T + f"voices/{slug}/", parent="tts-voices", lang_code=code,
         related=["tts-voices", "tts-offline-text-to-speech", "tts-pdf-to-speech", "tts-voiceover-with-subtitles"])
page("tts-alternatives", "tts", T + "alternatives/", kind="hub", related=["blog-best-text-to-speech-apps-iphone", "tts-voices", "tts-pdf-to-speech", "tts-offline-text-to-speech"])
for slug, rel in [
    ("speechify", ["tts-pdf-to-speech", "tts-voices", "tts-scan-text-to-speech", "tts-alt-naturalreader"]),
    ("naturalreader", ["tts-alt-speechify", "tts-pdf-to-audio-file", "tts-scan-text-to-speech"]),
    ("elevenreader", ["tts-alt-speechify", "tts-voices", "tts-epub-read-aloud"]),
    ("voice-dream", ["tts-alt-naturalreader", "tts-dyslexia-text-to-speech", "tts-epub-read-aloud"]),
]:
    page(f"tts-alt-{slug}", "tts", T + f"alternatives/{slug}/", kind="vs", parent="tts-alternatives", competitors=[slug],
         related=rel + ["blog-best-text-to-speech-apps-iphone"])

# ---------------------------------------------------------------- Teleprompter
page("cue-for-youtube", "prompter", C + "for-youtube/", related=["cue-for-tiktok-reels", "cue-voice-follow", "cue-script-tips", "tts-voiceover-with-subtitles"], guides=["iphone-teleprompter"])
page("cue-for-tiktok-reels", "prompter", C + "for-tiktok-and-reels/", related=["cue-for-youtube", "cue-voice-follow", "cue-script-tips", "stt-srt-subtitle-generator"])
page("cue-for-presentations", "prompter", C + "for-presentations/", related=["cue-for-speeches", "cue-ipad-teleprompter", "cue-voice-follow", "cue-script-tips"])
page("cue-for-speeches", "prompter", C + "for-speeches/", related=["cue-for-presentations", "cue-mirror-teleprompter-glass", "cue-ipad-teleprompter", "cue-voice-follow"])
page("cue-for-video-interviews", "prompter", C + "for-video-interviews/", related=["cue-for-youtube", "cue-script-tips", "cue-voice-follow", "cue-for-presentations"])
page("cue-script-tips", "prompter", C + "teleprompter-script-tips/", related=["cue-for-youtube", "cue-voice-follow", "cue-for-speeches", "stt-dictation"])
page("cue-voice-follow", "prompter", C + "voice-follow/", related=["cue-for-youtube", "cue-alt-promptsmart", "blog-best-teleprompter-apps-iphone", "cue-script-tips"])
page("cue-mirror-teleprompter-glass", "prompter", C + "mirror-teleprompter-glass/", related=["cue-ipad-teleprompter", "cue-for-speeches", "cue-voice-follow", "cue-for-youtube"])
page("cue-ipad-teleprompter", "prompter", C + "ipad-teleprompter/", related=["cue-mirror-teleprompter-glass", "cue-for-presentations", "cue-for-speeches", "cue-voice-follow"])
page("cue-alternatives", "prompter", C + "alternatives/", kind="hub", related=["blog-best-teleprompter-apps-iphone", "cue-voice-follow", "cue-for-youtube"])
for slug, rel in [("bigvu", ["cue-alt-promptsmart", "cue-for-tiktok-reels", "cue-for-youtube"]),
                  ("promptsmart", ["cue-voice-follow", "cue-for-youtube", "cue-alt-bigvu", "cue-mirror-teleprompter-glass"])]:
    page(f"cue-alt-{slug}", "prompter", C + f"alternatives/{slug}/", kind="vs", parent="cue-alternatives", competitors=[slug],
         related=rel + ["blog-best-teleprompter-apps-iphone"])

# ---------------------------------------------------------------- roundups
page("blog", None, "/blog/", kind="hub", related=["stt-alternatives", "tts-alternatives", "cue-alternatives"])
page("blog-best-speech-to-text-apps-iphone", "stt", "/blog/best-speech-to-text-apps-iphone/", kind="roundup", parent="blog", ct="best-stt",
     competitors=["otter", "notta", "just-press-record", "loronote", "aiko", "whisper-notes"],
     related=["stt-alternatives", "stt-offline-transcription", "stt-speaker-identification", "blog-best-text-to-speech-apps-iphone"])
page("blog-best-text-to-speech-apps-iphone", "tts", "/blog/best-text-to-speech-apps-iphone/", kind="roundup", parent="blog", ct="best-tts",
     competitors=["speechify", "naturalreader", "elevenreader", "voice-dream"],
     related=["tts-alternatives", "tts-offline-text-to-speech", "tts-pdf-to-speech", "blog-best-teleprompter-apps-iphone"])
page("blog-best-teleprompter-apps-iphone", "prompter", "/blog/best-teleprompter-apps-iphone/", kind="roundup", parent="blog", ct="best-cue",
     competitors=["bigvu", "promptsmart"],
     related=["cue-alternatives", "cue-voice-follow", "cue-for-youtube", "blog-best-speech-to-text-apps-iphone"])

# Topic pages a how-to guide links to (guide slug -> page ids), on top of the pages that list the guide in `guides`;
# then the app's comparison pages (COMPARE). Pages not built in a language are dropped there.
GUIDE_TOPICS = {
    "transcribe-voice-memo-iphone": ["stt-voice-memo-to-text", "stt-m4a-to-text", "stt-audio-to-text"],
    "read-pdf-aloud-iphone": ["tts-pdf-to-speech", "tts-voices", "tts-epub-read-aloud", "tts-scan-text-to-speech"],
    "iphone-teleprompter": ["cue-for-youtube", "cue-voice-follow"],
    "srt-subtitles-from-video-iphone": ["stt-srt-subtitle-generator", "stt-webvtt-captions", "stt-video-to-text", "stt-transcript-with-timestamps"],
    "audio-to-text-iphone": ["stt-audio-to-text", "stt-m4a-to-text", "stt-mp3-to-text", "stt-wav-to-text"],
    "transcribe-meeting-iphone": ["stt-meeting-transcription", "stt-speaker-identification", "stt-offline-transcription"],
    "record-lecture-to-text": ["stt-offline-transcription", "stt-transcript-with-timestamps", "stt-languages"],
    "transcribe-interview-iphone": ["stt-interview-transcription", "stt-speaker-identification", "stt-transcript-with-timestamps"],
    "dictation-apple-watch": ["stt-voice-memo-to-text", "stt-offline-transcription", "stt-languages"],
}
COMPARE = {"stt": ["stt-alternatives", "blog-best-speech-to-text-apps-iphone"],
           "tts": ["tts-alternatives", "blog-best-text-to-speech-apps-iphone"],
           "prompter": ["cue-alternatives", "blog-best-teleprompter-apps-iphone"]}

BY_ID = {p["id"]: p for p in PLANNED}   # later-wave pages too: links to them are dropped until they are built
ACTIVE = {p["id"] for p in PAGES}
PATHS = {p["path"] for p in PAGES}
assert len(BY_ID) == len(PLANNED), "duplicate page id"
assert len({p["path"] for p in PLANNED}) == len(PLANNED), "duplicate path"
assert WAVE1 <= set(BY_ID), f"unknown wave 1 ids: {WAVE1 - set(BY_ID)}"
CT_MAX = 40   # App Store campaign tokens (ct=) longer than this are not counted; "web-<ct>-pt-BR" must fit
for _p in PLANNED:
    assert len(f"web-{_p.get('ct', _p['id'])}-pt-BR") <= CT_MAX, f"{_p['id']}: campaign token too long, set ct="
for _p in PLANNED:
    for _r in _p["related"] + ([_p["parent"]] if _p["parent"] else []):
        assert _r in BY_ID, f"{_p['id']}: unknown page {_r}"
