"""How-to guides for sayloudapp.com/guides/. Every step was checked against the app code (labels quoted in <strong> are
the on-screen labels; translations must use the app's own localized label). Change a step only after checking the code."""
import json
from pathlib import Path
import i18n_core as i18n
from i18n_core import _

NAMES = json.loads((Path(__file__).resolve().parent / "i18n" / "names.json").read_text())
# Speech to Text guides for the first search wave (.work/C-plan-site.md): built only in these languages, with a ct= token
# on the App Store button. Widen the tuple once the guides are translated into more languages.
STT_WAVE1 = ("en", "ko", "ja")
STT_WAVE1_PUBLISHED = "2026-12-25"


def guides():
    n = NAMES[i18n.cur]
    tts, stt, cue = n["tts"], n["stt"], n["prompter"]
    out = [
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
                (_("A PDF in another language"), [_("The natural voices read English with American and British accents, Spanish, French and Brazilian Portuguese. Text in other languages is read with the built-in voices on your device. You can add more in the iOS Settings app under Accessibility, Spoken Content, Voices.")]),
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
    if i18n.cur in STT_WAVE1:
        with i18n.only(STT_WAVE1):
            out += [dict(g, app="stt", langs=STT_WAVE1, ct=True, published=STT_WAVE1_PUBLISHED) for g in stt_wave1(stt)]
    return out


def stt_wave1(stt):
    tools = [_("iPhone or iPad with iOS 18 or later"), stt]
    needs = [_("{name}, free on the App Store.", name=stt), _("An iPhone or iPad with iOS 18 or later.")]
    model = _("A connection the first time, if the app needs to download its speech model. It downloads once.")
    ai = _("On iPhone models that support Apple Intelligence, with iOS 26 or later, the editor offers <strong>Summary</strong>, <strong>Key points</strong> and <strong>Action items</strong>. Each is added at the top of the transcript. They appear when Apple Intelligence supports the transcript's language.")
    return [
        dict(
            slug="audio-to-text-iphone",
            title=_("How to convert audio to text on iPhone"),
            h1=_("How to convert audio to text on iPhone"),
            desc=_("Turn an M4A, MP3 or WAV file, or a video, into text on your iPhone with Sayloud STT. The file is transcribed on the device and never uploaded."),
            card=_("Pick an audio or video file and get text you can edit, written on your device."),
            intro=_("You have a recording in the Files app, an M4A, an MP3 or a video, and you need the words as text. {name} transcribes it on your iPhone or iPad, and the file never leaves the device.", name=stt),
            tools=tools,
            needs=needs + [model],
            steps=[
                (_("Choose the file"), _("On the Transcribe tab, tap <strong>Transcribe a file</strong>, then <strong>Transcribe an audio or video file</strong>, and pick the recording in the Files app.")),
                (_("Or pick a video from Photos"), _("For a video in your photo library, tap <strong>Transcribe a video from Photos</strong> instead. Sayloud takes the sound from the video.")),
                (_("Let it transcribe"), _("The <strong>Transcribe file</strong> screen reads the file on your device and shows a progress bar. Keep Sayloud open while it works. If you leave the app, it pauses and goes on when you come back.")),
                (_("Edit, copy or export"), _("When it is done, the transcript opens in the editor. Fix any word, tap <strong>More</strong> and choose <strong>Copy text</strong>, or <strong>Export</strong> to save it as a <strong>PDF</strong> or as <strong>Text in paragraphs</strong>.")),
            ],
            sections=[
                (_("Which files work"), [_("M4A, MP3, WAV, AAC and FLAC audio, and MP4 and MOV videos with sound. Any file the Files app marks as audio or video can be picked.")]),
                (_("A recording in another language"), [_("Sayloud transcribes in your device's language unless you choose another one. Open <strong>Transcribe settings</strong>, tap <strong>Language</strong> and pick the language of the recording, or choose <strong>Detect the language</strong> to let the app work it out from the file.")]),
                (_("How long can a file be?"), [_("The free version includes 10 minutes of transcription a month, for files up to 10 minutes long, and a file has to fit in the minutes you have left. With a Sayloud plan there is no monthly limit, and a file can be up to 3 hours long.")]),
                (_("Is my file uploaded?"), [_("No. The file is read and transcribed on your iPhone. It is not sent to us or to any speech service.")]),
            ]),
        dict(
            slug="transcribe-meeting-iphone",
            title=_("How to transcribe a meeting on iPhone"),
            h1=_("How to transcribe a meeting on iPhone"),
            desc=_("Record a meeting on your iPhone with Sayloud STT: the text appears as people speak, each part is labelled with its speaker, and a summary can follow."),
            card=_("Record a meeting, see who said what and add a summary, all on your device."),
            intro=_("Writing up an hour of meeting from memory is slow, and notes miss who said what. {name} writes the meeting down while you record, then labels each part with its speaker, and none of it leaves your iPhone.", name=stt),
            tools=tools,
            needs=needs + [_("A Sayloud plan for Meeting mode, which tells the speakers apart.")],
            steps=[
                (_("Open Meeting mode"), _("On the Transcribe tab, tap <strong>Meeting mode</strong>. The first time, the app asks to use the microphone and speech recognition: tap <strong>Continue</strong>.")),
                (_("Put your iPhone on the table"), _("Place it where it hears everyone. The text appears as people speak. If the screen locks, it keeps listening.")),
                (_("Tap Stop at the end"), _("Tap <strong>Stop</strong>. The transcript is saved and opens in the editor. Sayloud then listens to the recording again, on your iPhone, and labels each part with its speaker. You can leave the screen while it works.")),
                (_("Name the speakers"), _("Tap <strong>More</strong>, then <strong>Speakers</strong>, and type a name for each voice. The names label the parts of the transcript.")),
                (_("Add a summary"), ai),
            ],
            sections=[
                (_("When voices get mixed up"), [_("On the <strong>Speakers</strong> screen, set <strong>Voices in the recording</strong> to the number of people, from 2 to 6, then tap <strong>Identify again</strong>. It helps when voices sound alike.")]),
                (_("Long meetings"), [_("A live session stops by itself after 2 hours. For a longer meeting, start a new recording when it stops.")]),
                (_("What is free"), [_("The free version includes 10 minutes of transcription a month with <strong>Start transcription</strong>, without speaker labels. Meeting mode and speaker identification come with a Sayloud plan, which also removes the monthly limit.")]),
                (_("Is the meeting uploaded?"), [_("No. Speech recognition and speaker identification run on your iPhone. The first time, the app downloads its voice model once. The recording is not sent to us or to any speech service.")]),
            ]),
        dict(
            slug="record-lecture-to-text",
            title=_("How to record a lecture and turn it into text on iPhone"),
            h1=_("How to record a lecture and turn it into text on iPhone"),
            desc=_("Record a lecture on your iPhone with Sayloud STT and read the text as it is spoken, offline, then find any lecture again by a word in it."),
            card=_("Record a class, read the text as it is spoken and find it again when you revise."),
            intro=_("In a lecture you want to listen, not copy every word. {name} writes the lecture down while you record it, works without a connection once its speech model is on your iPhone, and keeps every lecture as text you can search.", name=stt),
            tools=tools,
            needs=needs + [model],
            steps=[
                (_("Start before the lecture begins"), _("On the Transcribe tab, tap <strong>Start transcription</strong>. The first time, the app asks to use the microphone and speech recognition: tap <strong>Continue</strong>.")),
                (_("Let it listen"), _("Put your iPhone close to the speaker. The text appears as the lecturer talks. If the screen locks, it keeps listening. To keep the text in view, turn on <strong>Keep the screen awake</strong> in <strong>Transcribe settings</strong>.")),
                (_("Tap Stop at the end"), _("Tap <strong>Stop</strong>. The lecture is saved with its audio and opens in the editor, so you can play back a part you want to hear again.")),
                (_("Give it a name"), _("Type the course and the date into the title. To keep a course together, tap <strong>More</strong>, then <strong>Move to folder</strong>.")),
                (_("Find it when you revise"), _("Every lecture stays on the <strong>Files</strong> tab. Once you have six or more transcripts, <strong>Search transcripts</strong> finds a word in the titles and in the text.")),
            ],
            sections=[
                (_("Offline in the lecture hall"), [_("Live transcription runs on your iPhone. Once the speech model for your language is on the device, it works without a connection.")]),
                (_("A summary for revision"), [ai]),
                (_("How long can a lecture be?"), [_("A live session stops by itself after 2 hours. The free version includes 10 minutes of transcription a month. A Sayloud plan removes the monthly limit.")]),
                (_("Is my lecture uploaded?"), [_("No. The recording and the text stay on your iPhone. Nothing is sent to us or to any speech service.")]),
            ]),
        dict(
            slug="transcribe-interview-iphone",
            title=_("How to transcribe an interview on iPhone"),
            h1=_("How to transcribe an interview on iPhone"),
            desc=_("Transcribe an interview on your iPhone with Sayloud STT, from a recording or live, name each speaker and export the text as paragraphs, a PDF or subtitles."),
            card=_("From a recording or live: name each speaker and export the transcript."),
            intro=_("Typing up an interview by hand takes hours for every hour of talk. {name} transcribes it on your iPhone, tells you and your guest apart, and exports the text with your names in it.", name=stt),
            tools=tools,
            needs=needs + [_("A Sayloud plan to identify and name the speakers.")],
            steps=[
                (_("Bring in the interview"), _("If you recorded it already, tap <strong>Transcribe a file</strong> on the Transcribe tab, then <strong>Transcribe an audio or video file</strong>. To record it now, tap <strong>Start transcription</strong>, or <strong>Meeting mode</strong> with a Sayloud plan, and put your iPhone between you and your guest.")),
                (_("Let it transcribe"), _("A file is read on your device with a progress bar: keep Sayloud open. Live, the text appears as you talk: tap <strong>Stop</strong> at the end. Either way, the transcript opens in the editor.")),
                (_("Identify the speakers"), _("Tap <strong>More</strong>, then <strong>Speakers</strong>. Set <strong>Voices in the recording</strong> to 2, or leave it on <strong>Automatic</strong>, and tap <strong>Identify speakers</strong>. After Meeting mode, this runs by itself.")),
                (_("Name them"), _("Type a name for each voice, such as your guest's name. Each part of the transcript is labelled with it.")),
                (_("Export the transcript"), _("Tap <strong>More</strong>, then <strong>Export</strong>. <strong>Text in paragraphs</strong> starts each paragraph with the speaker's name. <strong>PDF</strong>, <strong>Subtitles (SRT)</strong> and <strong>Subtitles (WebVTT)</strong> are there too.")),
            ],
            sections=[
                (_("Speakers for every transcript"), [_("In <strong>Transcribe settings</strong>, turn on <strong>Identify speakers</strong>, and each new recording or file is labelled with who said it when it is done.")]),
                (_("Names and terms"), [_("Tap into the text to correct a name or a word. For words the app should always get right, add them to the <strong>Custom dictionary</strong> in <strong>Transcribe settings</strong>.")]),
                (_("What is free"), [_("Transcribing and exporting work in the free version, with 10 minutes a month and files up to 10 minutes long. Identifying and naming speakers, and files up to 3 hours long, come with a Sayloud plan.")]),
                (_("Is the interview uploaded?"), [_("No. The interview is transcribed and its speakers identified on your iPhone. Nothing is sent to us or to any speech service.")]),
            ]),
        dict(
            slug="dictation-apple-watch",
            title=_("How to dictate on Apple Watch and get the text on iPhone"),
            h1=_("How to dictate on Apple Watch and get the text on iPhone"),
            desc=_("Record a note on your Apple Watch with Sayloud STT. The recording goes to your iPhone, which turns it into text on the device."),
            card=_("Tap to record on your wrist and read the text on your iPhone."),
            intro=_("Ideas come when your phone is in a bag or a pocket. With {name} on your Apple Watch, one tap starts a recording, and your iPhone turns it into text.", name=stt),
            tools=[_("Apple Watch with watchOS 11 or later"), _("iPhone with iOS 18 or later"), stt],
            needs=[_("{name}, free on the App Store.", name=stt),
                   _("An Apple Watch with watchOS 11 or later, paired with your iPhone."),
                   _("An iPhone with iOS 18 or later.")],
            steps=[
                (_("Open Sayloud on your Watch"), _("Open the Sayloud app on your Apple Watch. It shows <strong>Tap to record. Your iPhone turns it into text.</strong> You can also add the <strong>Record with Sayloud</strong> complication to your watch face: it opens the app and starts recording.")),
                (_("Tap to record"), _("Tap the microphone button and speak. The first time, allow the microphone. Tap the button again to stop.")),
                (_("Let it reach your iPhone"), _("The Watch shows <strong>Sent. The transcript appears on your iPhone.</strong> If your iPhone is not nearby, the recording waits and goes over when it can.")),
                (_("Read the text"), _("With Sayloud open on your iPhone, the recording opens and is transcribed. In the background it is often transcribed by itself, and with notifications on you get <strong>Your transcript is ready</strong>. If the app needs you first, you get <strong>Your Watch recording is here</strong>: open Sayloud to transcribe it.")),
            ],
            sections=[
                (_("How long can a recording be?"), [_("The Watch follows your iPhone's plan. In the free version, a recording stops by itself when it reaches the free minutes left this month, at most 10 minutes. With a Sayloud plan it can last up to 3 hours.")]),
                (_("When the free minutes run out"), [_("The Watch shows <strong>No free minutes left this month. Open Sayloud on your iPhone.</strong> The minutes come back at the start of the next month.")]),
                (_("Is my voice uploaded?"), [_("No. The recording goes from your Watch to your own iPhone, which transcribes it on the device. It is not sent to us or to any speech service.")]),
            ]),
    ]
