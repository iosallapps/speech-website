"""How-to guides for sayloudapp.com/guides/. Every step was checked against the app code (labels quoted in <strong> are
the on-screen labels; translations must use the app's own localized label). Change a step only after checking the code."""
import json
from pathlib import Path
import i18n_core as i18n
from i18n_core import _

NAMES = json.loads((Path(__file__).resolve().parent / "i18n" / "names.json").read_text())


def guides():
    n = NAMES[i18n.cur]
    tts, stt, cue = n["tts"], n["stt"], n["prompter"]
    return [
        dict(
            slug="transcribe-voice-memo-iphone", app="stt",
            title=_("How to transcribe a voice memo on iPhone"),
            h1=_("How to transcribe a voice memo on iPhone"),
            desc=_("Turn a Voice Memos recording into text on your iPhone: share it to Sayloud STT, open the app, and the transcript is written on your device."),
            card=_("Share a recording from Voice Memos and get editable text, written on your device."),
            intro=_("Voice Memos keeps your recordings, but not the words in them. With {name} you can turn a memo into text you can search, edit and share, and the audio never leaves your iPhone.", name=stt),
            tools=[_("iPhone or iPad with iOS 18 or later"), stt],
            needs=[_("{name}, free on the App Store.", name=stt),
                   _("An iPhone or iPad with iOS 18 or later."),
                   _("A connection the first time, if the app needs to download its speech model. It downloads once.")],
            steps=[
                (_("Open the memo"), _("In the Voice Memos app, tap the recording you want as text, tap the More button (three dots) and choose <strong>Share</strong>.")),
                (_("Send it to Sayloud STT"), _("In the share sheet, tap <strong>Sayloud STT</strong>. If it is not in the row of apps, swipe to the end and tap <strong>More</strong>. Sayloud copies the file and shows <strong>Ready in Sayloud</strong>. Tap <strong>Done</strong>.")),
                (_("Open Sayloud STT"), _("Open the app. The memo opens on the <strong>Transcribe file</strong> screen and starts by itself. The first time, the app may ask for permission to use speech recognition, or to download its speech model once.")),
                (_("Wait for the text"), _("A progress bar shows how far it has got. Keep Sayloud open while it transcribes. If you leave the app, it pauses and goes on when you come back.")),
                (_("Edit, copy or share"), _("When it is done, the transcript opens in the editor. Fix a word, copy the text or share it. It also stays in your list of recent transcripts.")),
            ],
            sections=[
                (_("Already inside the app?"), [_("On the Transcribe tab, tap <strong>Transcribe an audio or video file</strong> and pick the recording in the Files app. Any audio file works, and so does a video with sound.")]),
                (_("A memo in another language"), [_("Sayloud transcribes in your device's language unless you choose another one. Open the transcription settings, tap <strong>Language</strong> and pick the language of the memo, or turn on <strong>Detect the language</strong> to let the app work it out from the file.")]),
                (_("How long can a memo be?"), [_("The free version includes 10 minutes of transcription a month, and a file has to fit in the minutes you have left. With a Sayloud plan there is no monthly limit, and a file can be up to 3 hours long.")]),
                (_("Is my recording uploaded?"), [_("No. The memo is read and transcribed on your iPhone. It is not sent to us or to any speech service.")]),
            ]),
        dict(
            slug="read-pdf-aloud-iphone", app="tts",
            title=_("How to have a PDF read aloud on iPhone"),
            h1=_("How to have a PDF read aloud on iPhone"),
            desc=_("Listen to any PDF on your iPhone: import it into Sayloud TTS, pick a voice and a speed, and follow the highlighted words, even offline."),
            card=_("Import a PDF, choose a voice and a speed, and listen, even offline."),
            intro=_("Some documents are easier to hear than to read. {name} reads a PDF aloud on your iPhone or iPad and highlights each word as it goes, with voices that run on the device.", name=tts),
            tools=[_("iPhone or iPad with iOS 18 or later"), tts],
            needs=[_("{name}, free on the App Store.", name=tts),
                   _("An iPhone or iPad with iOS 18 or later."),
                   _("A PDF with real text in it, up to 50 MB.")],
            steps=[
                (_("Import the PDF"), _("On the Listen tab, tap <strong>Add something to listen to</strong>, then <strong>Import file</strong>, and choose the PDF in the Files app.")),
                (_("Or send it from another app"), _("In Files, Mail or any app that shows the PDF, tap Share and choose <strong>Sayloud TTS</strong>. The document is added to your library straight away.")),
                (_("Press play"), _("Sayloud reads the document aloud and highlights each word, so you can follow along or look away.")),
                (_("Choose a voice and a speed"), _("Two natural English voices are free, along with every built-in voice on your device. Set the speed anywhere from half speed up to 4x.")),
                (_("Keep listening"), _("Lock the screen and playback goes on, with controls on the Lock Screen. To fall asleep to it, set the sleep timer for 5, 15, 30 or 60 minutes, or for the end of the chapter.")),
            ],
            sections=[
                (_("A PDF in another language"), [_("The natural voices read English, with American and British accents. Text in other languages is read with the built-in voices on your device. You can add more in the iOS Settings app under Accessibility, Spoken Content, Voices.")]),
                (_("When a PDF has no text"), [_("Some PDFs are only pictures of pages, and the app tells you the file may contain only images. Scan the printed pages with the camera instead, or paste the text. The free version reads the first 3 pages of each scan.")]),
                (_("Which files work"), [_("PDF, EPUB, TXT and RTF files up to 50 MB. DRM-protected books cannot be read. You can also paste text, import a web page by its link or photograph a printed page.")]),
                (_("Does it work offline?"), [_("Yes. The voices run on your device, so a PDF you have imported can be read without a connection.")]),
            ]),
        dict(
            slug="iphone-teleprompter", app="prompter",
            title=_("How to use your iPhone as a teleprompter"),
            h1=_("How to use your iPhone as a teleprompter"),
            desc=_("Turn your iPhone into a teleprompter with Sayloud Cue: the script follows your voice beside the lens, and the front camera records your take."),
            card=_("Put your script beside the lens, let it follow your voice and record your take."),
            intro=_("Reading to camera is easier when the words sit right under the lens. {name} turns your iPhone or iPad into a teleprompter whose script can follow your voice while the front camera films you.", name=cue),
            tools=[_("iPhone or iPad with iOS 18 or later"), cue],
            needs=[_("{name}, free on the App Store.", name=cue),
                   _("An iPhone or iPad with iOS 18 or later."),
                   _("Your script, typed or copied.")],
            steps=[
                (_("Add your script"), _("On the Scripts tab, tap <strong>Write a script</strong> to type it, or <strong>Paste a script</strong> to use text you copied. A script can hold up to 30,000 words.")),
                (_("Choose how it moves"), _("Pick <strong>Voice follow</strong> and the text moves when you speak and waits when you pause, using speech recognition on your device. Or pick <strong>Pace</strong> and set a speed between 80 and 220 words per minute.")),
                (_("Make it easy to read"), _("In Settings, set the text size and line spacing, put the reading line at the top, the upper third or the centre, and add a countdown of 3 or 5 seconds. For a prompter glass, turn on mirroring.")),
                (_("Turn on recording, if you want it"), _("Choose <strong>Record video</strong> and the front camera films you while the text moves. The video is saved to Photos.")),
                (_("Tap Start and speak"), _("Prop up your iPhone, look at the lens and start reading. The screen stays awake while you read.")),
            ],
            sections=[
                (_("Tips for a natural take"), [_("Put the reading line at the top, close to the front camera, so your eyes stay near the lens. Speak at your normal pace: with voice follow, the script keeps up with you and waits when you stop to breathe.")]),
                (_("With a keyboard"), [_("On a connected keyboard, the space bar pauses and resumes, the left and right arrows step a line back or forward, and the up and down arrows change the pace.")]),
                (_("What is free"), [_("The free version includes two prompter sessions a month, with voice follow and recording in Full HD. A session counts once the script has run for 15 seconds. A Sayloud plan removes the ads and the session limit, and records in 4K on supported devices.")]),
            ]),
        dict(
            slug="srt-subtitles-from-video-iphone", app="stt",
            title=_("How to make SRT subtitles from a video on iPhone"),
            h1=_("How to make SRT subtitles from a video on iPhone"),
            desc=_("Make SRT or WebVTT subtitles from a video on your iPhone with Sayloud STT: transcribe it on the device, check the lines and export the file."),
            card=_("Transcribe a video on your device and export timed SRT or WebVTT subtitles."),
            intro=_("Subtitles make a video easier to follow with the sound off. {name} turns the speech in a video into timed text on your iPhone or iPad and exports it as an SRT or WebVTT file for your editing app.", name=stt),
            tools=[_("iPhone or iPad with iOS 18 or later"), stt],
            needs=[_("{name}, free on the App Store.", name=stt),
                   _("An iPhone or iPad with iOS 18 or later."),
                   _("A video with speech, in Photos or in the Files app.")],
            steps=[
                (_("Pick the video"), _("On the Transcribe tab, tap <strong>Transcribe a video from Photos</strong>, or <strong>Transcribe an audio or video file</strong> to choose an MP4 or MOV in the Files app.")),
                (_("Let it transcribe"), _("Sayloud takes the sound from the video and writes it out on your device, with a progress bar. Keep the app open until it is done.")),
                (_("Check the lines"), _("The transcript opens in the editor. Correct any word in the segments view, where each line keeps its timing, so the subtitles stay in sync.")),
                (_("Export the subtitles"), _("Tap <strong>More</strong>, then <strong>Export</strong>, and choose <strong>Subtitles (SRT)</strong>. Choose <strong>Subtitles (WebVTT)</strong> for video on the web.")),
                (_("Use the file"), _("Save the file to Files, or send it to your video editor and add it as a subtitle track.")),
            ],
            sections=[
                (_("Several videos at once"), [_("In your list of transcripts, tap <strong>Select</strong>, choose the transcripts, then <strong>Export</strong> and <strong>SRT files</strong>, or <strong>SRT files in a ZIP</strong> to get one archive.")]),
                (_("Speaker names in subtitles"), [_("With a Sayloud plan you can identify speakers and name them. When a transcript has two or more named speakers, each subtitle starts with the speaker's name.")]),
                (_("What is free"), [_("Exporting SRT and WebVTT is free. The free version includes 10 minutes of transcription a month, for files up to 10 minutes long. A Sayloud plan removes the monthly limit and takes files up to 3 hours long.")]),
            ]),
    ]
