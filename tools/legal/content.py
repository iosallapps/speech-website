"""Legal text for sayloudapp.com: one Privacy Policy and one Terms of Use per app, plus the shared chooser pages.

Every fact here was checked against the app code (Apps/<app>/Resources/PrivacyInfo.xcprivacy, Config/<app>.xcconfig
permission prompts, Shared/Core/Services). Change a fact only after checking the code again.
All text goes through _() so it is translated per language; the tables are built inside functions for that reason."""
from i18n_core import _

EMAIL = "iosallapps@icloud.com"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


def updated():
    return _("December 31, 2026", ctx="date")


def toc(items):
    lis = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return f'<nav class="legal-toc glass" aria-label="{_("Contents")}"><ol>{lis}</ol></nav>'


def section(i, n, title, body):
    return f'<section id="{i}" class="legal-section"><h2>{n}. {title}</h2>{body}</section>'


def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def table(rows):
    cols = [_("Service", ctx="table"), _("Data", ctx="table"), _("Purpose", ctx="table"), _("Legal basis", ctx="table"),
            _("Retention", ctx="table")]
    head = ('<div class="table-wrap"><table class="legal-table"><thead><tr>'
            + "".join(f'<th scope="col">{c}</th>' for c in cols) + '</tr></thead><tbody>')
    body = ""
    for name, url, org, data, purpose, basis, keep in rows:
        body += (f'<tr><th scope="row"><a href="{url}" rel="noopener">{name}</a><br><small>{org}</small></th>'
                 f'<td data-label="{cols[1]}">{data}</td><td data-label="{cols[2]}">{purpose}</td>'
                 f'<td data-label="{cols[3]}">{basis}</td><td data-label="{cols[4]}">{keep}</td></tr>')
    return head + body + "</tbody></table></div>"


GOOGLE = "Google Ireland Ltd / Google LLC"


def contract():
    return _("Performance of a contract, art. 6(1)(b) GDPR: needed for the feature you use")


def shared_rows():
    return [
        ("Google AdMob", "https://policies.google.com/technologies/ads", GOOGLE,
         _("Advertising identifier (IDFA only if you allow tracking), IP address, device and app information, ad impressions and taps."),
         _("Showing ads in the free version. Personalised ads only with your consent; otherwise limited, non-personalised ads."),
         _("Personalised ads: consent, art. 6(1)(a) GDPR and art. 5(3) ePrivacy. Limited ads: legitimate interest in funding the free app, art. 6(1)(f) GDPR."),
         _("Set by Google (see its policy). Outside the EEA.")),
        ("Google User Messaging Platform", "https://policies.google.com/privacy", GOOGLE,
         _("Your consent choices (IAB TCF string), stored on the device; device information needed to show the form."),
         _("Asking for and recording your consent in the EEA, UK and Switzerland."),
         _("Legal obligation, art. 6(1)(c) GDPR"),
         _("On your device until you change it or delete the app. Outside the EEA.")),
        ("Google Analytics for Firebase", "https://firebase.google.com/support/privacy", GOOGLE,
         _("A random app instance ID, events such as screens opened, features used and purchases started, app version, device model, OS, language, country derived from the IP address."),
         _("Understanding which features are used so we can improve the app. No name, email or content you create is sent."),
         _("EEA, UK and Switzerland: consent given in the consent form, art. 6(1)(a) GDPR. Elsewhere: legitimate interest in improving the app, art. 6(1)(f) GDPR."),
         _("At most 14 months for event data. Outside the EEA.")),
        ("Firebase Crashlytics", "https://firebase.google.com/support/privacy", GOOGLE,
         _("Crash reports: stack trace, device model, OS and app version, a random installation ID."),
         _("Finding and fixing crashes."), _("Legitimate interest, art. 6(1)(f) GDPR"), _("90 days. Outside the EEA.")),
        ("Firebase Remote Config", "https://firebase.google.com/support/privacy", GOOGLE,
         _("A random Firebase installation ID, app version, OS version, language, country and time zone settings, and the IP address of the request."),
         _("Loading app settings we can change without an update, such as the layout of the plan screen. No content you create is sent."),
         _("Legitimate interest, art. 6(1)(f) GDPR"), _("Set by Google (see its policy). Outside the EEA.")),
        ("RevenueCat", "https://www.revenuecat.com/privacy", _("RevenueCat, Inc. (USA)"),
         _("A random customer ID, purchase receipts and subscription status from the store, app version and country."),
         _("Checking which purchases you own, including on restore."), contract(),
         _("While you use the app, then deleted on request. Outside the EEA.")),
        ("Apple App Store", "https://www.apple.com/legal/privacy/", "Apple Distribution International Ltd",
         _("Your Apple Account, payment details and purchase history. We never see your payment details."),
         _("Selling and renewing purchases, refunds."), contract(), _("Set by Apple.")),
    ]


def hugging_face():
    return ("Hugging Face", "https://huggingface.co/privacy", _("Hugging Face, Inc. (USA)"),
            _("Your IP address and the standard information of a download request. No audio, text or identifier from the app."),
            _("Downloading two on-device models, each once: the Whisper speech model, the first time a file needs it, and the "
              "speaker identification model (about 21.6 MB), the first time you identify speakers. Transcription and speaker "
              "identification then run on the device."),
            contract(), _("Set by Hugging Face (see its policy). Outside the EEA."))


def tracking_permission():
    return _("<strong>Tracking (App Tracking Transparency).</strong> Asked once, after the consent form. If you choose Ask "
             "App Not to Track, the IDFA is not shared and ads are not personalised with it.")


# ---------------------------------------------------------------- per-app facts
def app_privacy(key):
    if key == "tts":
        return dict(
            glance_extra=_("Reading aloud runs on your device. The app does not send the text it reads to us or to any speech service."),
            local="<p>" + _("Documents you import (PDF, EPUB, RTF, text), web pages you import, scanned pages, pasted text, folders, custom "
                            "pronunciations and settings are stored only in the app's storage on your device. We have no server "
                            "that receives them and we cannot see them. Reading aloud runs on the device: the natural voices, in English, Spanish, French and Brazilian Portuguese, use the "
                            "Kokoro-82M speech model, which ships inside the app, and other languages use Apple's built-in voices. Text "
                            "recognition when you scan a page runs on the device. The widget and the Live Activity show what you were listening "
                            "to, read from storage shared between the app and the widget on your device. You can delete any document in the "
                            "Library, and deleting the app removes everything.") + "</p>",
            extra_rows=[],
            notes=[_("The app does not send the text it reads to any of these services."),
                   _("When you import a web page by its link, the app downloads that page straight from the website, like a browser "
                     "would, so the site sees your IP address. We never receive the link or the page.")],
            permissions=[_("<strong>Camera.</strong> To scan printed pages. Text is recognised on the device, images are not uploaded."),
                         _("<strong>Files you pick.</strong> Only the file you choose to import is read, on the device."),
                         _("<strong>Notifications (optional).</strong> Asked during onboarding. Local alerts posted by the app itself: a "
                           "reminder 2 days before a free trial ends, or a note when a link you saved for import has been fetched. No push "
                           "server is involved."),
                         tracking_permission()],
            transfers=_("Google and RevenueCat"),
        )
    if key == "stt":
        return dict(
            glance_extra=_("Speech recognition runs on your device. Your audio and videos are not sent to us or to any speech service."),
            local=("<p>" + _("Transcripts, their timings, the audio of your recordings, speaker names, folders, your custom dictionary "
                             "and settings are stored only in the app's storage on your device. We have no server that "
                             "receives them and we cannot see them.") + "</p>" + ul([
                _("<strong>Recordings.</strong> The audio of a recording is kept on the device beside its transcript, so you "
                  "can play it back and export it. A setting deletes the audio once the transcription is done."),
                _("<strong>Transcription.</strong> Live transcription uses Apple's on-device speech recognition. Audio and video "
                  "files are read on the device and transcribed with Apple's on-device recognition or with an on-device Whisper "
                  "speech model (see section 4 for how it is downloaded)."),
                _("<strong>Speaker identification.</strong> Runs on the device with a speaker model downloaded once (see section "
                  "4). Your audio is not sent anywhere to tell speakers apart."),
                _("<strong>Custom dictionary.</strong> The names and terms you add stay on the device and are only given to the "
                  "on-device recognisers."),
                _("<strong>Files shared into the app.</strong> An audio file or a video you share into Sayloud from another app "
                  "with the share sheet is copied into the app's storage on your device and transcribed there."),
                _("<strong>Apple Watch.</strong> The Watch app records on your Watch and sends the recording to your iPhone with "
                  "Apple's WatchConnectivity, directly between your own devices. Nothing goes to our servers."),
                _("<strong>Widgets and Control Center.</strong> They read what they show from storage shared between the app and "
                  "its widgets on your device."),
                _("<strong>Apple Intelligence.</strong> Title, Summary, Key points and Clean up in the transcript editor use "
                  "Apple Intelligence on the device, where it is available.")])
                   + "<p>" + _("You can delete any transcript in the app, and deleting the app removes everything.") + "</p>"),
            extra_rows=[hugging_face()],
            notes=[_("The app does not send your audio, your videos or your transcripts to any of these services.")],
            permissions=[_("<strong>Microphone.</strong> For live transcription. The audio is turned into text on the device and is not "
                           "sent anywhere."),
                         _("<strong>Microphone on Apple Watch.</strong> To record on the Watch. The recording goes to your iPhone, which "
                           "turns it into text on the device."),
                         _("<strong>Speech recognition.</strong> Apple's recogniser, run on the device. If a language is only recognised "
                           "on Apple's servers, the app reports it unavailable instead of sending audio."),
                         _("<strong>Files and videos you pick or share into the app.</strong> Only the file you choose is read, on the "
                           "device."),
                         _("<strong>Notifications (optional).</strong> Asked during onboarding, so the app can remind you 2 days before a "
                           "free trial ends and tell you when a file finishes transcribing in the background. These are local alerts "
                           "posted by the app itself; no push server is involved."),
                         tracking_permission()],
            transfers=_("Google, RevenueCat and Hugging Face"),
        )
    return dict(
        glance_extra=_("Voice follow runs on your device. Your voice and your videos are not sent to us or to any speech service."),
        local="<p>" + _("Scripts and settings are stored only in the app's storage on your device. We have no server that receives them "
                        "and we cannot see them. Voice follow uses Apple's on-device speech recognition. Videos you record are saved to "
                        "your Photos library, which you manage in Photos. You can delete any script in the app, and deleting the app "
                        "removes everything it stored.") + "</p>",
        extra_rows=[],
        notes=[_("The app does not send your voice, your scripts or your videos to any of these services.")],
        permissions=[_("<strong>Microphone.</strong> For voice follow and for the sound of the videos you record."),
                     _("<strong>Speech recognition.</strong> Apple's recogniser, run on the device, to keep the script at your place."),
                     _("<strong>Camera.</strong> To film you with the front camera when you turn on recording."),
                     _("<strong>Photo library (add only).</strong> To save the videos you record. The app never reads your photos."),
                     _("<strong>Notifications (optional).</strong> Asked during onboarding when a free trial is available, so the "
                       "app can remind you 2 days before the trial ends. A local alert posted by the app itself; no push server is "
                       "involved."),
                     tracking_permission()],
        transfers=_("Google and RevenueCat"),
    )


def privacy_toc():
    return [("intro", _("Who we are")), ("glance", _("At a glance")), ("local", _("Data that stays on your device")),
            ("services", _("Services that receive data")), ("permissions", _("Permissions")), ("consent", _("Consent, ads and tracking")),
            ("purchases", _("Purchases", ctx="legal")), ("retention", _("How long data is kept")), ("transfers", _("Transfers outside the EEA")),
            ("rights", _("Your rights (EEA, UK, Switzerland)")), ("us", _("United States")), ("children", _("Children")),
            ("security", _("Security")), ("website", _("This website")), ("changes", _("Changes"))]


def website():
    return "<p>" + _("sayloudapp.com is hosted on GitHub Pages (GitHub, Inc., USA), which records the IP address of visitors in "
                     "server logs for security. The site sets no cookies, uses no analytics, ads or third-party scripts or fonts, and "
                     "stores nothing in your browser.") + "</p>"


def privacy(app):
    name, f = app["name"], app_privacy(app["key"])
    T = dict(privacy_toc())
    s = [
        section("intro", 1, T["intro"],
                "<p>" + _("Visto Apps is the brand of Darius Cirjan, the developer and data controller. This policy explains what the "
                          "{name} app for iPhone and iPad and the website https://sayloudapp.com do with personal data. It covers only "
                          "{name}.", name=name) + "</p>"
                "<p>" + _("Contact for any privacy question or request: {email}. Website: {site}. We answer within one month (art. 12 "
                          "GDPR). We are not required to appoint a Data Protection Officer.", email=MAIL,
                          site='<a href="https://vistoapps.com" rel="noopener">vistoapps.com</a>') + "</p>"
                "<p>" + _("Last updated: {date}.", date=updated()) + "</p>"),
        section("glance", 2, T["glance"], ul([
            _("No account. The app does not ask for your name, email or phone number."),
            _("What you create in the app and your settings stay on your device."),
            f["glance_extra"],
            _("The free version shows ads from Google AdMob. Personalised ads only with your consent; in the EEA, UK and "
              "Switzerland no ad loads before you answer the consent form."),
            _("Usage statistics (Google Analytics for Firebase) start only after the consent form has been answered in the EEA, "
              "UK and Switzerland. Crash reports help us fix bugs."),
            _("We do not sell personal data for money. We have no servers of our own that receive your data.")])),
        section("local", 3, T["local"], f["local"]),
        section("services", 4, T["services"],
                "<p>" + _("Each service receives data only when the part of the app that uses it runs. The providers act as independent "
                          "controllers or as our processors, under their own terms.") + "</p>" + table(shared_rows() + f["extra_rows"]) + ul(
                    f["notes"] + [
                        _("Privacy Policy, Terms and Support links inside the app open sayloudapp.com in an in-app browser."),
                        _("RevenueCat also receives the Firebase app instance ID, but only once usage statistics are allowed, so "
                          "that purchases can be counted in the statistics."),
                        _("Crash reports are sent once the consent step has run, on the basis of our legitimate interest in a "
                          "working app; they contain none of your content."),
                        _("Usage statistics are events such as screens opened, buttons tapped and purchase steps. They carry none "
                          "of your content.")])),
        section("permissions", 5, T["permissions"],
                "<p>" + _("The app asks for these permissions only when you use the feature, and works without them. Change them "
                          "anytime in your device settings.") + "</p>" + ul(f["permissions"])),
        section("consent", 6, T["consent"],
                "<p>" + _("In the EEA, the UK and Switzerland the app first shows Google's consent form (a certified consent management "
                          "platform under the IAB Transparency and Consent Framework). Until you answer it, no ad is requested and no "
                          "usage statistics are sent. If you refuse personalised ads, you still get limited, non-personalised ads.") + "</p>"
                "<p>" + _("The App Tracking Transparency prompt comes after the consent form. Ads load only once it is answered.") + "</p>"
                "<p>" + _("Change your choice anytime: in the app, Settings, Legal, Privacy choices (shown where Google's consent "
                          "form applies). On iOS, also Settings, Privacy &amp; Security, Tracking.") + "</p><p>"
                + _("Buying the app's plan removes ads.") + "</p>"),
        section("purchases", 7, T["purchases"],
                "<p>" + _("Purchases are made through the App Store. The store processes the payment; we receive only a pseudonymous "
                          "receipt, checked through RevenueCat, that tells the app which purchase you own. We never see your card or "
                          "account details.") + "</p>"),
        section("retention", 8, T["retention"],
                "<p>" + _("Data on your device stays until you delete it in the app or delete the app. Data held by the services above "
                          "is kept for the period listed in the table. We do not keep copies of our own. Emails you send us are kept as "
                          "long as needed to answer, and at most 2 years.") + "</p>"),
        section("transfers", 9, T["transfers"],
                "<p>" + _("Some providers ({providers}) process data in the United States or other countries. Transfers rely on "
                          "the EU-U.S. Data Privacy Framework for certified companies or on the European Commission's Standard "
                          "Contractual Clauses (art. 45 and 46 GDPR).", providers=f["transfers"]) + "</p>"),
        section("rights", 10, T["rights"],
                "<p>" + _("You have the right to access, correct and delete your data, to restrict or object to processing (including "
                          "to object at any time to processing based on legitimate interest), to data portability, and to withdraw "
                          "consent at any time without affecting earlier processing.") + "</p>"
                "<p>" + _("Because the app has no account, we usually cannot tell which data at Google or RevenueCat is yours. Write "
                          "to {email}, say that you use {name} and include, if you can, your purchase receipt or the Apple order number, "
                          "and we will forward the request to the provider. You can always delete all data on the device by deleting the "
                          "app.", email=MAIL, name=name) + "</p>"
                "<p>" + _("You can complain to the supervisory authority where you live or work, or to ours: Autoritatea "
                          "Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP), {ro}. The list of EU "
                          "authorities: {edpb}.", ro='<a href="https://www.dataprotection.ro" rel="noopener">dataprotection.ro</a>',
                          edpb='<a href="https://www.edpb.europa.eu/about-edpb/about-edpb/members_en" rel="noopener">edpb.europa.eu</a>')
                + "</p>"),
        section("us", 11, T["us"], ul([
            _("We do not sell personal information for money."),
            _("When you allow personalised ads, Google AdMob uses your advertising identifier for ads based on activity in other "
              "apps. Some US state laws (for example California) call this \"sharing\" or \"targeted advertising\". You can opt "
              "out at any time: refuse tracking on iOS (Settings, Privacy &amp; Security, Tracking), or email us and we will treat "
              "it as an opt-out request."),
            _("Residents of California and other US states with privacy laws can ask to know, correct or delete their personal "
              "information, and will not be treated differently for doing so. Categories collected in the last 12 months are the "
              "ones in the table above (identifiers, internet activity, approximate location from IP, purchase records). "
              "Requests: {email}.", email=MAIL)])),
        section("children", 12, T["children"],
                "<p>" + _("{name} is not directed at children. We do not knowingly collect personal data from children under 13, or "
                          "under the age of digital consent in their country (13 to 16 in the EU). If you believe a child gave us data, "
                          "write to {email} and we will delete what we can reach. Ads in the app are not designed for children.",
                          name=name, email=MAIL) + "</p>"),
        section("security", 13, T["security"],
                "<p>" + _("All network connections use HTTPS. Data on the device is protected by the operating system's app sandbox and "
                          "encryption. No system is perfectly secure, so we keep what leaves your device to the minimum listed here.") + "</p>"),
        section("website", 14, T["website"], website()),
        section("changes", 15, T["changes"],
                "<p>" + _("If the app starts handling data differently, we update this page and the date at the top before the new "
                          "version ships. Important changes are also mentioned in the store update notes.") + "</p>"),
    ]
    return toc(privacy_toc()) + "".join(s)


# ---------------------------------------------------------------- terms
def app_terms(key):
    if key == "tts":
        return dict(
            does=_("{name} reads PDFs, EPUBs, text and RTF files, web pages, scanned pages and pasted text aloud with the current word "
                   "highlighted, using natural voices in English, Spanish, French and Brazilian Portuguese and the built-in voices on the device. It also has a library with "
                   "folders, custom pronunciations, a sleep timer and widgets."),
            plan=_("{name} is free to download, with ads, the built-in voices, four natural voices and two audio downloads with subtitles. "
                   "Its plan removes ads and adds every natural voice, unlimited audio downloads with subtitles and unlimited scan pages, as an auto-renewing subscription "
                   "(weekly, monthly, and yearly in some offers) or as a one-time lifetime purchase (also sold at a discount in some "
                   "offers). The plan applies only to this app. The limits that apply to you are shown in the app."),
            accuracy=_("Text recognition from scans and pronunciations are made automatically and can contain mistakes."),
            voices=True,
        )
    if key == "stt":
        return dict(
            does=_("{name} turns live speech and audio or video files into text on the device, identifies speakers, and has export as "
                   "plain text, SRT or WebVTT, audio export, a transcript editor and an Apple Watch app."),
            plan=_("{name} is free to download, with ads, a monthly transcription allowance and shorter files. "
                   "Its plan removes ads and adds unlimited transcription, longer files and speaker "
                   "identification, as an auto-renewing subscription (weekly, monthly, and yearly in some offers) or as a one-time "
                   "lifetime purchase (also sold at a discount in some offers). The plan applies only to this app. The limits that "
                   "apply to you are shown in the app. Speaker identification is available only with the plan."),
            accuracy=_("Transcriptions, speaker labels and summaries are made automatically and can contain mistakes."),
            voices=False,
        )
    return dict(
        does=_("{name} runs a teleprompter whose script can follow your voice or scroll at a set pace, and records video with the "
               "front camera while you read."),
        plan=_("{name} is free to download, with ads and a monthly number of prompter sessions. Its plan removes ads and the session "
               "limit, and adds the extras the app lists for the plan, as an auto-renewing subscription (weekly, monthly, and yearly "
               "in some offers) or as a one-time lifetime purchase (also sold at a discount in some offers). The plan applies only to "
               "this app. The limits that apply to you are shown in the app."),
        accuracy=_("Voice follow is automatic and can lose your place; check your recording before you rely on it."),
        voices=False,
    )


def terms_toc():
    return [("provider", _("Who provides the app")), ("service", _("What the app does")), ("license", _("License")),
            ("purchases", _("Purchases and subscriptions")), ("ads", _("Ads")), ("accuracy", _("Important: results and your responsibility")),
            ("third", _("Third-party services")), ("ip", _("Intellectual property")), ("warranty", _("Warranty and liability")),
            ("end", _("Ending the agreement")), ("apple", _("App Store (Apple) terms")), ("law", _("Law and disputes")),
            ("changes", _("Changes and language"))]


def terms(app):
    name, f = app["name"], app_terms(app["key"])
    T = dict(terms_toc())
    voices = ("<p>" + _("The voices are synthetic and are not the voices of real people. You must not use the app, or audio made "
                        "with it, to impersonate a real person, to suggest that a real person said something they did not say, or to "
                        "mislead or defraud anyone.") + "</p>") if f["voices"] else ""
    s = [
        section("provider", 1, T["provider"],
                "<p>" + _("Visto Apps is the brand of Darius Cirjan, the developer and provider of {name}. These Terms are an agreement "
                          "between you and Darius Cirjan (\"we\") and cover only {name}. By installing or using the app you accept "
                          "them. If you do not agree, do not use the app.", name=name) + "</p><p>"
                + _("Contact: {email}. Last updated: {date}.", email=MAIL, date=updated()) + "</p>"),
        section("service", 2, T["service"], "<p>" + f["does"].replace("{name}", name) + "</p>"),
        section("license", 3, T["license"], ul([
            _("You get a personal, non-exclusive, non-transferable, revocable license to use the app on devices you own or "
              "control, for personal or professional use."),
            _("You may not copy, resell, modify, reverse engineer or decompile the app, except where the law allows it, or use "
              "it for anything unlawful."),
            _("If you downloaded the app from the App Store, the {eula} also applies and the Apple section below forms part of "
              "these Terms.", eula='<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">'
              + _("Apple Standard Licensed Application End User License Agreement") + "</a>")])),
        section("purchases", 4, T["purchases"], ul([
            f["plan"].replace("{name}", name),
            _("Prices are shown in the app and in the store before you buy, in your currency, with VAT where applicable. "
              "Payment is taken by the App Store when you confirm."),
            _("Subscriptions renew automatically at the same price for the same period unless you cancel at least 24 hours "
              "before the period ends. Your account is charged within 24 hours before renewal. If a free trial is offered, its "
              "length is shown before you subscribe."),
            _("Manage or cancel: on iPhone, Settings, your name, Subscriptions."),
            _("A lifetime purchase is a one-time payment that gives the app's paid features for as long as the app is offered, "
              "without renewal."),
            _("Restore purchases on a new device with Restore purchases in the app, using the same store account."),
            _("Refunds and cancellations are handled by the store under its own rules: Apple at {rap} under the {ams}. We cannot "
              "issue refunds ourselves.",
              rap='<a href="https://reportaproblem.apple.com" rel="noopener">reportaproblem.apple.com</a>',
              ams='<a href="https://www.apple.com/legal/internet-services/itunes/" rel="noopener">' + _("Apple Media Services Terms")
              + "</a>"),
            _("EU and UK consumers: the 14-day right of withdrawal for digital content ends once you start using it after asking "
              "for immediate access, as allowed by Directive 2011/83/EU art. 16(m). The store's own cancellation policy still "
              "applies, and nothing here limits your statutory rights.")])),
        section("ads", 5, T["ads"], "<p>" + _("The free version shows ads served by Google AdMob, as described in the Privacy Policy. "
                                              "We are not responsible for the content of third-party ads or for the sites they open.") + "</p>"),
        section("accuracy", 6, T["accuracy"],
                "<p>" + f["accuracy"] + " " + _("Check them before you rely on them.") + "</p><p>"
                + _("You keep all rights to what you import or create in the app, and you confirm that you have the rights needed to "
                    "import, read aloud, transcribe or record it, including any copyright in books, articles and other documents.")
                + "</p>" + voices + "<p>"
                + _("You must be at least 13 years old to use the app. {name} is an independent app made by Darius Cirjan. It is not "
                    "affiliated with, sponsored by or endorsed by any other company, brand or product that uses the same or a similar "
                    "name, including makers of audio equipment, speakers or radio receivers.", name=name) + "</p>"),
        section("third", 7, T["third"], "<p>" + _("Parts of the app rely on services run by others (listed in the Privacy Policy). They "
                                                  "can change or stop, and their own terms apply. If a service becomes unavailable, the "
                                                  "related feature may stop working; we will try to replace it.") + "</p>"),
        section("ip", 8, T["ip"], "<p>" + _("The app, its name, logo, design and code belong to Darius Cirjan. These Terms give you no "
                                            "rights to them other than the license to use the app. Content you import or create stays "
                                            "yours.") + "</p>"),
        section("warranty", 9, T["warranty"], ul([
            _("The app is provided as is and as available. We do our best to keep it accurate and working, but we do not promise "
              "that it is free of errors or always available."),
            _("If you are a consumer in the EU or the UK, you keep all statutory rights, including the legal guarantee that "
              "digital content conforms to the contract (Directive (EU) 2019/770, in Romania OUG 141/2021). Nothing here limits "
              "those rights."),
            _("We are not liable for indirect or consequential loss, such as lost profit, lost data or decisions made from the "
              "app's results. Our total liability for any claim is limited to the amount you paid for the app in the 12 months "
              "before the claim."),
            _("None of these limits apply to liability that the law does not allow to be limited, including for intent, gross "
              "negligence, or death or personal injury.")])),
        section("end", 10, T["end"], "<p>" + _("You can stop at any time by deleting the app; cancel any subscription in your store "
                                               "account as well. We may end your license if you break these Terms. Sections on "
                                               "liability, intellectual property and law survive the end.") + "</p>"),
        section("apple", 11, T["apple"], ul([
            _("These Terms are between you and Darius Cirjan only, not with Apple. Apple is not responsible for the app or its "
              "content."),
            _("Apple has no obligation to provide maintenance or support for the app. Support: {email}.", email=MAIL),
            _("If the app fails to meet any applicable warranty, you may notify Apple and Apple will refund the purchase price, "
              "if any. To the maximum extent permitted by law, Apple has no other warranty obligation for the app."),
            _("Apple is not responsible for any claims relating to the app, including product liability, failure to meet legal "
              "or regulatory requirements, and consumer protection or privacy claims."),
            _("If a third party claims the app infringes their intellectual property, Apple is not responsible for the "
              "investigation, defense, settlement or discharge of that claim."),
            _("You confirm that you are not in a country subject to a U.S. Government embargo or designated as supporting "
              "terrorism, and that you are not on any U.S. Government list of prohibited or restricted parties."),
            _("You must follow the terms of any third-party service you use with the app."),
            _("Apple and its subsidiaries are third-party beneficiaries of these Terms and may enforce them against you.")])),
        section("law", 12, T["law"], "<p>" + _("These Terms are governed by Romanian law. If you are a consumer, you also keep the "
                                               "protection of the mandatory laws of the country where you live, and you can bring a "
                                               "claim in the courts of that country. Otherwise the courts of Romania have "
                                               "jurisdiction.") + "</p><p>"
                + _("Please write to {email} first; most problems are solved quickly. Consumers can also contact their national "
                    "consumer authority (in Romania, ANPC: {anpc}) or an alternative dispute resolution body.", email=MAIL,
                    anpc='<a href="https://anpc.ro" rel="noopener">anpc.ro</a>') + "</p>"),
        section("changes", 13, T["changes"], "<p>" + _("We may update these Terms when the app changes. The date at the top shows the "
                                                       "latest version; important changes are announced in the store update notes. "
                                                       "Changes do not apply to a subscription period you already paid for.") + "</p>"),
    ]
    return toc(terms_toc()) + "".join(s)


# ---------------------------------------------------------------- chooser pages (/privacy.html, /terms.html)
def chooser_shared(kind):
    if kind == "privacy":
        return ("<h2>" + _("What all three have in common") + "</h2><p>"
                + _("Visto Apps is the brand of Darius Cirjan, the developer and data controller of all three apps. None of them has "
                    "an account. Each one keeps what you create on your device, runs its speech work on the device, and uses the same "
                    "services for ads (Google AdMob, with Google's consent form), usage statistics and crash reports (Google Firebase) "
                    "and purchases (Apple and RevenueCat). Each app's policy lists exactly what that app collects and which permissions "
                    "it asks for.") + "</p><p>" + _("Questions or requests: {email}.", email=MAIL) + "</p>"
                "<h2>" + _("This website") + "</h2>" + website())
    return ("<h2>" + _("What all three have in common") + "</h2><p>"
            + _("Visto Apps is the brand of Darius Cirjan, the developer and provider of all three apps. Each app is free to download "
                "and sells its own plan, as a subscription or a one-time lifetime purchase, through the App Store. A plan applies only "
                "to the app you bought it in. The terms are governed by Romanian law, and consumers keep the protection of the laws "
                "where they live.") + "</p><p>" + _("Questions: {email}.", email=MAIL) + "</p>")
