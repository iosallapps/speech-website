#!/usr/bin/env python3
"""Builds every HTML page of sayloudapp.com: python3 tools/build_pages.py

Edit copy here (APPS, PAGES, FAMILY_FAQ, SUPPORT_*) or the legal text in tools/legal/content.py, then run this script and commit
the regenerated pages. Header, footer and head tags are shared, so change them once here. Bump V to bust caches."""
import json, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEGAL = ROOT / "tools" / "legal"
sys.path.insert(0, str(LEGAL))
import content as legal
SITE = "https://sayloudapp.com"
V = "20261130a"
EMAIL = "iosallapps@gmail.com"
UPDATED = "November 30, 2026"

APPS = {
    "tts": dict(slug="text-to-speech", name="Sayloud: Text to Speech", short="Text to Speech", id="6832241608",
                icon="tts", tint="tint-tts", kicker="Read aloud",
                hero="Hear anything you would rather not read.",
                bullets=["PDFs, EPUBs, web pages and photographed pages",
                         "Natural voices that work offline, speed up to 4x, sleep timer",
                         "Lock Screen controls and a library with folders"]),
    "stt": dict(slug="speech-to-text", name="Sayloud: Speech to Text", short="Speech to Text", id="6840684756",
                icon="stt", tint="tint-stt", kicker="Transcribe",
                hero="Say it. Get the text.",
                bullets=["Live dictation, transcribed on your device",
                         "Audio and video files to text, with SRT and WebVTT export",
                         "Edit, copy and share, and tidy up with Apple Intelligence where available"]),
    "prompter": dict(slug="teleprompter", name="Sayloud: Teleprompter", short="Teleprompter", id="6840685000",
                     icon="prompter", tint="tint-prompter", kicker="Read to camera",
                     hero="Look at the lens. Your script follows your voice.",
                     bullets=["Voice follow scrolling, on your device",
                              "Record with the front camera, saved to Photos",
                              "Countdown, mirroring, reading line and a scripts library"]),
}
ORDER = ["tts", "stt", "prompter"]

CUR = ' aria-current="page"'
FP = ' fetchpriority="high"'
def store_url(a): return f"https://apps.apple.com/app/id{APPS[a]['id']}"
def esc(s): return html.escape(s, quote=True)

LOGO = ('<svg class="logo-mark" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<rect x="2.5" y="9" width="3.6" height="6" rx="1.8"/><rect x="7.7" y="5.5" width="3.6" height="13" rx="1.8"/>'
        '<rect x="12.9" y="2.5" width="3.6" height="19" rx="1.8"/><rect x="18.1" y="7" width="3.6" height="10" rx="1.8"/></svg>')
APPLE = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.37 1.43c0 1.14-.5 2.27-1.18 3.08-.74.9-1.99 '
         '1.57-2.99 1.57-.12 0-.23-.02-.3-.03-.01-.06-.04-.22-.04-.39 0-1.15.57-2.27 1.21-2.98.8-.94 2.14-1.64 3.25-1.68.03.13.05.28.05.43zm4.56 '
         '15.71c-.03.07-.46 1.58-1.52 3.12-.94 1.34-1.94 2.71-3.43 2.71-1.52 0-1.9-.88-3.63-.88-1.7 0-2.3.91-3.67.91-1.38 0-2.33-1.26-3.43-2.8-1.29-1.82-2.32-4.63-2.32-7.28 '
         '0-4.28 2.8-6.55 5.55-6.55 1.45 0 2.68.95 3.6.95.87 0 2.22-1.01 3.9-1.01.61 0 2.89.06 4.37 2.19-.13.09-2.38 1.37-2.38 4.19 0 3.26 2.85 4.42 2.96 4.45z"/></svg>')

def store_btn(a, label=None):
    aria = f' aria-label="Download {esc(APPS[a]["name"])} on the App Store"'
    return (f'<a class="btn-store" href="{store_url(a)}" rel="noopener"{aria}>{APPLE}'
            f'<span><small>Download on the</small>App Store</span></a>')

# stroke icons for feature cards
I = {
 "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
 "wave": '<path d="M4 10v4M8 6v12M12 3v18M16 7v10M20 10v4"/>',
 "speed": '<path d="M12 14l4-4"/><path d="M3.5 18a9 9 0 1 1 17 0"/>',
 "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 "folder": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 "type": '<path d="M5 6V4h14v2M12 4v16M9 20h6"/>',
 "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
 "film": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 5v14M17 5v14M3 12h18"/>',
 "export": '<path d="M12 15V3M7 8l5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/>',
 "edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
 "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
 "camera": '<path d="M15 10l5-3v10l-5-3z"/><rect x="3" y="6" width="12" height="12" rx="2"/>',
 "timer": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9 2h6"/>',
 "mirror": '<path d="M12 3v18M8 7l-4 5 4 5M16 7l4 5-4 5"/>',
 "line": '<path d="M3 12h18"/><path d="M6 7h10M6 17h8" opacity=".5"/>',
 "keys": '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
 "scan": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M7 12h10"/>',
 "send": '<path d="M4 12h14M13 6l6 6-6 6"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.5a6.5 6.5 0 0 1 3.5 5.5"/>',
 "watch": '<rect x="6" y="6" width="12" height="12" rx="3"/><path d="M9 6l1-3h4l1 3M9 18l1 3h4l1-3M12 10v2.5l1.5 1"/>',
 "grid": '<rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><circle cx="17.25" cy="17.25" r="3.75"/>',
 "share": '<path d="M12 3v12M7.5 7.5L12 3l4.5 4.5"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/>',
 "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5M22 9v6"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
}
def glyph_svg(k):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{I[k]}</svg>')

def glyph(k):
    return (f'<span class="glyph" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg></span>')

def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def faq_html(faqs):
    out = '<div class="faq-list">'
    for q, a in faqs:
        out += f'<details class="faq-item glass"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
    return out + "</div>"

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

ORG = {"@type": "Organization", "@id": "https://vistoapps.com/#org", "name": "Visto Apps", "url": "https://vistoapps.com", "email": EMAIL}

def head(title, desc, path, og_title=None, og_image="/og-image.png", og_alt="The three Sayloud app icons: sound bars, a microphone and a teleprompter, in clear glass.", ld=(), preload=None, app_id=None):
    url = SITE + path
    og_title = og_title or title
    lds = "".join(f'<script type="application/ld+json">\n{json.dumps(x, indent=1, ensure_ascii=False)}\n</script>\n' for x in ld)
    pre = f'<link rel="preload" href="{preload}" as="image" fetchpriority="high">\n' if preload else ""
    itunes = f'<meta name="apple-itunes-app" content="app-id={app_id}">\n' if app_id else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Visto Apps">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#eceef1" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#08090b" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-title" content="Sayloud">
{itunes}<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sayloud">
<meta property="og:title" content="{esc(og_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(og_alt)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(og_title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}{og_image}">
{pre}<link rel="stylesheet" href="/styles.css?v={V}">
{lds}</head>
'''

def header(current=None):
    items = [("/text-to-speech/", "Text to Speech", "tts"), ("/speech-to-text/", "Speech to Text", "stt"),
             ("/teleprompter/", "Teleprompter", "prompter"), ("/support.html", "Support", "support")]
    lis = "".join(f'<li><a href="{h}"{CUR if k == current else ""}>{t}</a></li>' for h, t, k in items)
    return f'''<body>
<a href="#main" class="skip-link">Skip to main content</a>
<header class="site">
  <div class="container">
    <a href="/" class="logo" aria-label="Sayloud home">{LOGO}Sayloud</a>
    <button class="mobile-menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav">
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <nav aria-label="Main">
      <ul class="nav-links glass" id="site-nav">{lis}</ul>
    </nav>
  </div>
</header>
'''

def footer(a=None):
    priv, terms = (f"/{APPS[a]['slug']}/privacy/", f"/{APPS[a]['slug']}/terms/") if a else ("/privacy.html", "/terms.html")
    help_link = f"/{APPS[a]['slug']}/#help" if a else "/support.html"
    legal_title = f"Legal: {APPS[a]['short']}" if a else "Legal"
    return f'''<footer class="site">
  <div class="container">
    <div class="footer-content">
      <div class="footer-section">
        <h3>Sayloud</h3>
        <p>Three apps for iPhone and iPad: text to speech, speech to text and a teleprompter.</p>
      </div>
      <div class="footer-section">
        <h4>Apps</h4>
        <ul>
          <li><a href="/text-to-speech/">Sayloud: Text to Speech</a></li>
          <li><a href="/speech-to-text/">Sayloud: Speech to Text</a></li>
          <li><a href="/teleprompter/">Sayloud: Teleprompter</a></li>
          <li><a href="/business/">Sayloud for Business</a></li>
          <li><a href="/education/">Sayloud for Education</a></li>
        </ul>
      </div>
      <div class="footer-section">
        <h4>{legal_title}</h4>
        <ul>
          <li><a href="{priv}">Privacy Policy</a></li>
          <li><a href="{terms}">Terms of Use</a></li>
        </ul>
      </div>
      <div class="footer-section">
        <h4>Support</h4>
        <ul>
          <li><a href="{help_link}">Help</a></li>
          <li><a href="/support.html">Help Center</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="https://vistoapps.com/apps.html" rel="noopener">More apps by Visto Apps</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Visto Apps, the brand of Darius Cirjan. All rights reserved.</p>
      <p>Made by <a href="https://vistoapps.com" rel="noopener">Visto Apps</a></p>
    </div>
  </div>
</footer>
<script src="/script.js?v={V}" defer></script>
</body>
</html>
'''

def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)

def app_ld(a, desc, features):
    d = APPS[a]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "MobileApplication", "@id": f"{SITE}/{d['slug']}/#app", "name": d["name"], "description": desc,
         "operatingSystem": "iOS 18.0 or later", "applicationCategory": "UtilitiesApplication",
         "url": f"{SITE}/{d['slug']}/", "downloadUrl": store_url(a), "installUrl": store_url(a),
         "image": f"{SITE}/img/{d['icon']}-384.webp", "featureList": features, "inLanguage": "en",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "author": {"@id": "https://vistoapps.com/#org"}, "publisher": {"@id": "https://vistoapps.com/#org"}},
        ORG,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Sayloud", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": d["short"], "item": f"{SITE}/{d['slug']}/"}]}]}

# ------------------------------------------------------------------ family page
FAMILY_FAQ = [
    ("Are these three separate apps?", "Yes. Sayloud: Text to Speech, Sayloud: Speech to Text and Sayloud: Teleprompter are three apps on the App Store. Install the one you need, or all three. Each is free to download."),
    ("Do I need an account?", "No. None of the apps has an account or a sign up. Your documents, transcripts and scripts stay on your device."),
    ("Is Sayloud free?", "Each app is free to download, with ads and a few monthly limits. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and the limits in that app. A purchase in one app does not carry over to the other two."),
    ("Does my voice or my text leave my phone?", "Speech recognition, voice follow and the natural reading voices all run on your device. Ads, usage statistics, crash reports and purchases go through Google and RevenueCat, as the privacy policy explains."),
    ("Do the apps work on iPad?", "Yes. All three run on iPhone and iPad with iOS 18 or later."),
]

def build_index():
    desc = "Sayloud is three focused apps for iPhone and iPad: Text to Speech reads anything aloud, Speech to Text turns your voice and recordings into text, Teleprompter follows your voice while you film."
    cards = ""
    for a in ORDER:
        d = APPS[a]
        cards += f'''
        <li class="app-card glass {d['tint']}">
          <img class="app-icon" src="/img/{d['icon']}-160.webp" alt="" width="72" height="72" loading="lazy">
          <p class="kicker">{d['kicker']}</p>
          <h3>{d['name']}</h3>
          <p class="hero-line">{d['hero']}</p>
          {checks(d['bullets'])}
          <div class="cta-row">
            {store_btn(a)}
            <a class="btn-ghost" href="/{d['slug']}/" aria-label="More about {esc(d['name'])}">More</a>
          </div>
          <p class="card-legal"><a href="/{d['slug']}/privacy/">Privacy Policy<span class="visually-hidden"> for {esc(d['name'])}</span></a><a href="/{d['slug']}/terms/">Terms of Use<span class="visually-hidden"> for {esc(d['name'])}</span></a><a href="/{d['slug']}/#help">Help<span class="visually-hidden"> with {esc(d['name'])}</span></a></p>
        </li>'''
    icons = "".join(f'<a href="/{APPS[a]["slug"]}/" aria-label="{esc(APPS[a]["name"])}"><img src="/img/{APPS[a]["icon"]}-384.webp" alt="" width="120" height="120"{FP if a == "tts" else ""}></a>' for a in ORDER)
    ld_main = {"@context": "https://schema.org", "@graph": [
        ORG,
        {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "Sayloud", "inLanguage": "en", "publisher": {"@id": "https://vistoapps.com/#org"}},
        {"@type": "ItemList", "name": "Sayloud apps", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/{APPS[a]['slug']}/", "name": APPS[a]["name"]} for i, a in enumerate(ORDER)]}]}
    body = f'''
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="container">
      <p class="eyebrow">Three apps for iPhone and iPad</p>
      <h1 id="hero-title">Listen. Speak. <span class="soft">Read to camera.</span></h1>
      <p class="lede">Sayloud is a family of three focused apps. One reads to you, one writes down what you say, and one keeps your script with your voice while you film. No account, and the speech work happens on your device.</p>
      <div class="cta-row"><a class="btn-ghost" href="#apps">Choose your app</a></div>
      <div class="hero-icons">{icons}</div>
    </div>
  </section>

  <section class="block" id="apps" aria-labelledby="apps-title">
    <div class="container">
      <div class="block-head center">
        <h2 id="apps-title">One job each, done well.</h2>
        <p class="intro">Pick the app for what you do today. Each one is free to download.</p>
      </div>
      <ul class="apps">{cards}
      </ul>
    </div>
  </section>

  <section class="block" aria-labelledby="orgs-title">
    <div class="container">
      <div class="block-head">
        <h2 id="orgs-title">For teams and schools.</h2>
        <p class="intro">Buy seats for your organization through Apple Business Manager or Apple School Manager, and set the apps up with your device management.</p>
      </div>
      <ul class="siblings">
        <li><a class="sibling glass" href="/business/"><span class="org-mark" aria-hidden="true">{glyph_svg("briefcase")}</span><span><strong>Sayloud for Business</strong><span>Meetings, interviews, video and accessibility, on the device.</span></span></a></li>
        <li><a class="sibling glass" href="/education/"><span class="org-mark" aria-hidden="true">{glyph_svg("cap")}</span><span><strong>Sayloud for Education</strong><span>Listening, lecture notes and presentations, on the device.</span></span></a></li>
      </ul>
    </div>
  </section>

  <section class="block" aria-labelledby="private-title">
    <div class="container">
      <div class="block-head">
        <h2 id="private-title">Your words stay on your device.</h2>
        <p class="intro">No account, no sign up, and no server of ours that receives your documents, your voice or your videos.</p>
      </div>
      <div class="ledger">
        <section class="glass" aria-labelledby="stays-title">
          <h3 id="stays-title">Runs on your iPhone or iPad</h3>
          <ul>
            <li>Reading aloud, with the natural voices and the built-in voices</li>
            <li>Live and file transcription</li>
            <li>Voice follow in the Teleprompter</li>
            <li>Your documents, transcripts, scripts and settings</li>
          </ul>
        </section>
        <section class="glass" aria-labelledby="leaves-title">
          <h3 id="leaves-title">What leaves it</h3>
          <ul>
            <li><strong>Ads</strong> from Google AdMob in the free versions, with your consent where the law asks for it.</li>
            <li><strong>Usage statistics and crash reports</strong> through Google Firebase.</li>
            <li><strong>Purchases</strong> through Apple and RevenueCat.</li>
            <li><strong>Downloads you ask for:</strong> a web page you import, and the speech model Speech to Text fetches once for files.</li>
          </ul>
        </section>
      </div>
      <p class="more"><a href="/privacy.html">Read the full privacy policy</a></p>
    </div>
  </section>

  <section class="block" aria-labelledby="faq-title">
    <div class="container faq-wrap">
      <h2 id="faq-title">Questions</h2>
      {faq_html(FAMILY_FAQ)}
    </div>
  </section>

  <section class="cta-band" aria-labelledby="closing-title">
    <div class="container">
      <div class="inner glass">
        <h2 id="closing-title">Start with the one you need today.</h2>
        <div class="cta-row">
          <a class="btn-ghost" href="/text-to-speech/">Text to Speech</a>
          <a class="btn-ghost" href="/speech-to-text/">Speech to Text</a>
          <a class="btn-ghost" href="/teleprompter/">Teleprompter</a>
        </div>
      </div>
    </div>
  </section>
</main>
'''
    write("index.html", head("Sayloud: Text to Speech, Speech to Text and Teleprompter apps", desc, "/",
                             og_title="Sayloud: three apps to listen, speak and read to camera",
                             ld=(ld_main, faq_ld(FAMILY_FAQ)), preload="/img/tts-384.webp") + header() + body + footer())

# ------------------------------------------------------------------ app pages
PAGES = {
 "tts": dict(
    title="Sayloud: Text to Speech for iPhone. Read PDFs and web pages aloud",
    desc="Sayloud: Text to Speech reads PDFs, EPUBs, web pages, photographed pages and pasted text aloud with natural voices that work offline. Free for iPhone and iPad.",
    lede="Paste text, open a PDF or an EPUB, share a web link or photograph a printed page. Sayloud reads it aloud and highlights each word, with natural voices that run on your device.",
    features=[
      ("doc", "Bring anything to read", "Paste text, open a PDF, EPUB, TXT or RTF file, import a web page by its link, or scan a printed page with the camera."),
      ("wave", "Natural voices, offline", "28 natural English voices with American and British accents run on your iPhone, so reading works without a connection. Other languages read with your device's built-in voices."),
      ("speed", "Your pace", "Set the speed from half speed up to 4x and follow the highlighted word, or look away and find your place again."),
      ("moon", "Sleep timer and pronunciations", "Drift off with a sleep timer. Teach Sayloud how to say a name or a term, and it reads it your way."),
      ("lock", "Lock Screen and widgets", "Keep listening with the screen locked, with Lock Screen controls and a Live Activity. Start again from a Home or Lock Screen widget, or with Siri and Shortcuts."),
      ("folder", "A library with folders", "Everything you add lands in your library. Sort it into folders and pick up where you left off."),
      ("type", "Easy on the eyes", "Choose a reading theme and a font, including OpenDyslexic."),
      ("line", "A simple prompter, too", "Open a script and let it scroll at a steady pace, with the text size and mirroring you want."),
      ("phone", "iPhone and iPad", "Works on both, with iOS 18 or later. No account and no sign up."),
    ],
    free=["Every built-in voice", "Two natural voices", "Two prompter sessions a month"],
    full=["No ads", "All 28 natural voices, even offline", "Unlimited prompter sessions"],
    faq=[
      ("Which files can it read?", "PDF, EPUB, TXT and RTF files, web pages by their link, photographed or scanned printed pages and any text you paste."),
      ("Do the voices need an internet connection?", "No. The natural voices and the built-in voices run on your iPhone or iPad, so reading works offline. Importing a web page needs a connection."),
      ("Which languages can it read?", "The natural voices read English, with American and British accents. Text in other languages is read with the built-in voices installed on your device."),
      ("How many voices are free?", "Two natural voices and every built-in voice are free. A Sayloud plan adds all 28 natural voices."),
      ("Can I listen with the screen locked?", "Yes. Playback keeps going with the screen locked, with controls on the Lock Screen and in a Live Activity, including play, pause and 15 second skips."),
      ("How fast can it read?", "Anywhere from half speed up to 4x."),
      ("Is it free?", "Yes, with ads. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and adds every natural voice and unlimited prompter sessions."),
    ]),
 "stt": dict(
    title="Sayloud: Speech to Text for iPhone. Transcribe audio and video",
    desc="Sayloud: Speech to Text turns live speech, audio files and videos into text on your iPhone or iPad, tells speakers apart and exports SRT and WebVTT. Your audio stays on the device.",
    lede="Press record and watch your words appear, or turn a recording or a video into text with timed subtitles. Everything is transcribed on your device.",
    features=[
      ("mic", "Dictate live", "Watch the words appear as you speak. Pause and resume when you like, and choose the language you speak or leave it on Automatic."),
      ("film", "Recordings and videos", "Pick an audio file or a video (MOV, MP4, M4V) and Sayloud writes it out with a progress bar, even for long files. It can detect the language of a file by itself."),
      ("users", "Know who said what", "Identify speakers on the device, let Sayloud count them or pick from two to six, and give each one a name. Included with a Sayloud plan."),
      ("export", "Export text and audio", "Share plain text, export subtitles as SRT or WebVTT with the timing of every line, or export the recording as M4A or WAV."),
      ("edit", "Edit, find and replace", "Fix a word in the editor, find and replace across the transcript, copy or share it, and search your transcripts."),
      ("type", "Your own dictionary", "Add names, jargon and acronyms so Sayloud expects them and spells them your way."),
      ("list", "Tidy up with Apple Intelligence", "Where Apple Intelligence is available, add a title, a summary or key points, or clean up punctuation and paragraphs, on the device."),
      ("folder", "Folders and a calendar", "Sort transcripts into folders, or find one by the day you made it."),
      ("watch", "Apple Watch", "Start a recording on your wrist. The Watch sends it to your iPhone, which turns it into text."),
      ("grid", "Widgets and Control Center", "Start recording from a Home Screen or Lock Screen widget, or from a control in Control Center."),
      ("share", "From any app", "Share an audio file or a video from another app straight into Sayloud to transcribe it."),
      ("send", "Read it back to camera", "Send a transcript to the built-in prompter and read it back at a steady pace."),
      ("shield", "On your device", "Recognition, speaker identification and your recordings stay on your device. Keep the audio with each transcript, or have it deleted once the text is done."),
      ("globe", "Many languages", "Transcribe the languages your device can recognise on the device. Audio is never sent to a server to recognise it."),
      ("phone", "iPhone, iPad and Watch", "Works on iPhone and iPad with iOS 18 or later, with a companion app on Apple Watch. No account and no sign up."),
    ],
    free=["10 minutes of transcription a month", "Files up to 10 minutes", "Two prompter sessions a month"],
    full=["No ads", "Unlimited transcription", "Files up to 3 hours", "Know who said what, with speaker identification", "Unlimited prompter sessions"],
    faq=[
      ("Does my audio leave my phone?", "No. Live and file transcription and speaker identification run on your device. A recording made on Apple Watch goes from the Watch to your iPhone over Apple's own connection between your devices, never to our servers."),
      ("Which files can I transcribe?", "Audio files and videos such as MOV, MP4 and M4V, picked in the app or shared into it from another app. Sayloud takes the sound from the video and writes it out."),
      ("Which export formats are there?", "Plain text, SRT and WebVTT for the transcript, with the timing of every line in SRT and WebVTT. The recording itself exports as M4A or WAV."),
      ("Can it tell speakers apart?", "Yes, with a Sayloud plan. Speaker identification runs on the device: let it count the speakers or choose from two to six, then name them."),
      ("Does it need a connection?", "Live transcription runs on your device. The first time a file needs the on-device speech model, and the first time you identify speakers, the app downloads that model once; after that, everything runs on the device."),
      ("Is the audio kept?", "Yes, on your device, beside its transcript, so you can play it back and export it. Turn on the setting to delete the audio after transcription if you only want the text."),
      ("What can Apple Intelligence do here?", "On devices where Apple Intelligence is available, it can write a title, a summary or key points for a transcript, or clean up punctuation and paragraphs. It runs on the device."),
      ("How long can a file be?", "Up to 10 minutes on the free version, and up to 3 hours with a Sayloud plan. A live session can run for up to 2 hours."),
      ("Is it free?", "Yes, with ads and 10 minutes of transcription a month. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and the limits and adds speaker identification."),
    ]),
 "prompter": dict(
    title="Sayloud: Teleprompter for iPhone. Voice follow video prompter",
    desc="Sayloud: Teleprompter scrolls your script as you speak and records you with the front camera, saved to Photos. Countdown, mirroring, reading line. Free for iPhone and iPad.",
    lede="Your script sits right beside the lens. Turn on voice follow and the text moves when you speak and waits when you pause, while you film your take.",
    features=[
      ("wave", "The text follows your voice", "Voice follow listens on your device. The script moves when you speak and waits when you pause."),
      ("speed", "Or a steady pace", "Prefer a set speed? Let the script scroll by itself, at the pace that suits you."),
      ("camera", "Record your take", "Film with the front camera while you read. The take is saved to Photos or kept ready to share."),
      ("timer", "A countdown first", "A short countdown gives you a breath before the first word."),
      ("mirror", "Mirroring for rigs", "Flip the text for a prompter glass, and set the text size you can read from a distance."),
      ("line", "A reading line", "A line marks where to read, so your eyes always land in the right place."),
      ("folder", "A scripts library", "Type or paste your scripts, keep them in one place and open any of them in a tap."),
      ("keys", "Keyboard control", "Arrow keys on a connected keyboard step a line back or forward, and the space bar pauses."),
      ("phone", "iPhone and iPad", "Prop up either and speak. The screen stays awake while you read. iOS 18 or later."),
    ],
    free=["Two prompter sessions a month", "Voice follow and recording included"],
    full=["No ads", "Unlimited prompter sessions"],
    faq=[
      ("How does voice follow work?", "The app listens with on-device speech recognition and moves the script to the words you are saying. When you pause, the script waits. Your voice is not uploaded."),
      ("Where do my recordings go?", "Takes are saved to your Photos library. The app asks only for permission to add videos and never reads your photos."),
      ("Can I use it with a teleprompter glass?", "Yes. Mirroring flips the text for a prompter rig, and you can set the text size you can read from a distance."),
      ("Can I control it with a keyboard?", "Yes. Arrow keys on a connected keyboard step a line back or forward, and the space bar pauses."),
      ("Does it work on iPad?", "Yes. It runs on iPhone and iPad with iOS 18 or later, and the screen stays awake while you read."),
      ("Is it free?", "Yes, with ads and two prompter sessions a month, voice follow and recording included. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and the session limit."),
    ]),
}

def build_app(a):
    d, p = APPS[a], PAGES[a]
    path = f"/{d['slug']}/"
    feats = "".join(f'<li class="card glass">{glyph(k)}<h3>{t}</h3><p>{x}</p></li>' for k, t, x in p["features"])
    sib = "".join(f'''<li><a class="sibling glass" href="/{APPS[o]['slug']}/"><img src="/img/{APPS[o]['icon']}-160.webp" alt="" width="56" height="56" loading="lazy"><span><strong>{APPS[o]['name']}</strong><span>{APPS[o]['hero']}</span></span></a></li>''' for o in ORDER if o != a)
    body = f'''
<main id="main" class="{d['tint']}">
  <section class="app-hero" aria-labelledby="hero-title">
    <div class="container">
      <div>
        <p class="eyebrow">{d['name']}</p>
        <h1 id="hero-title">{d['hero']}</h1>
        <p class="lede">{p['lede']}</p>
        {checks(d['bullets'])}
        <div class="cta-row">{store_btn(a)}</div>
        <p class="trust-line">Free to download. iPhone and iPad, iOS 18 or later. No account.</p>
      </div>
      <div class="app-hero-art">
        <img class="app-icon" src="/img/{d['icon']}-384.webp" alt="The {esc(d['name'])} app icon" width="272" height="272" fetchpriority="high">
      </div>
    </div>
  </section>

  <section class="block" aria-labelledby="features-title">
    <div class="container">
      <div class="block-head"><h2 id="features-title">Everything it does</h2></div>
      <ul class="grid grid-3">{feats}</ul>
    </div>
  </section>

  <section class="block" aria-labelledby="plans-title">
    <div class="container">
      <div class="block-head">
        <h2 id="plans-title">Free to start</h2>
        <p class="intro">Weekly, monthly or yearly, or one payment for life. Prices are shown in the app for your region.</p>
      </div>
      <div class="plans">
        <section class="plan glass" aria-labelledby="free-title"><h3 id="free-title">Free</h3><p class="sub">Free to download, with ads and a few limits</p>{checks(p['free'])}</section>
        <section class="plan glass is-full" aria-labelledby="full-title"><h3 id="full-title">With a Sayloud plan</h3><p class="sub">Full power, your way</p>{checks(p['full'])}</section>
      </div>
    </div>
  </section>

  <section class="block" aria-labelledby="faq-title">
    <div class="container faq-wrap">
      <h2 id="faq-title">Questions</h2>
      {faq_html(p['faq'])}
    </div>
  </section>

  <section class="block" id="help" aria-labelledby="help-title">
    <div class="container faq-wrap">
      <h2 id="help-title">Help</h2>
      <p class="intro">Write to <a href="mailto:{EMAIL}">{EMAIL}</a> and say that you use {d['name']}, what happened and which iPhone or iPad and iOS version you have.</p>
      {faq_html(SUPPORT_COMMON + SUPPORT_APP[a])}
      <p class="more"><a href="/{d['slug']}/privacy/">Privacy Policy</a> &middot; <a href="/{d['slug']}/terms/">Terms of Use</a></p>
    </div>
  </section>

  <section class="block" aria-labelledby="family-title">
    <div class="container">
      <div class="block-head"><h2 id="family-title">Also from Sayloud</h2></div>
      <ul class="siblings">{sib}</ul>
    </div>
  </section>

  <section class="cta-band" aria-labelledby="closing-title">
    <div class="container">
      <div class="inner glass">
        <h2 id="closing-title">{d['hero']}</h2>
        <div class="cta-row">{store_btn(a)}</div>
      </div>
    </div>
  </section>
</main>
'''
    ld = app_ld(a, p["desc"], [t for _, t, _ in p["features"]])
    write(f"{d['slug']}/index.html", head(p["title"], p["desc"], path, og_title=f"{d['name']}. {d['hero']}",
          og_image=f"/img/og-{d['icon']}.png", og_alt=f"The {d['name']} app icon next to the line: {d['hero']}",
          ld=(ld, faq_ld(p["faq"])), preload=f"/img/{d['icon']}-384.webp", app_id=d["id"]) + header(a) + body + footer(a))

# ------------------------------------------------------------------ support
SUPPORT_COMMON = [
    ("How do I restore my purchase?", "Open the app, go to Settings and tap Restore purchases. Use the same Apple Account you bought with. This works for subscriptions and for the lifetime purchase. Each app has its own purchases: a plan bought in one Sayloud app does not carry over to the others."),
    ("How do I cancel my subscription?", "Subscriptions are managed by Apple. Open the iOS Settings app, tap your name, then Subscriptions, and choose the Sayloud app. Cancel at least 24 hours before the renewal date. Deleting the app does not cancel a subscription."),
    ("How do I change my privacy choices for ads?", "Where your region requires it, open the app's Settings and, under Support, tap Privacy choices to see Google's consent form again. To change whether apps can ask to track you, open the iOS Settings app, then Privacy & Security, Tracking."),
    ("Do I need an account?", "No. None of the Sayloud apps has an account or a sign up."),
]
SUPPORT_APP = {
    "tts": [
        ("A voice does not read my language.", "The natural voices read English. For other languages Sayloud uses the built-in voices on your device; you can add more in the iOS Settings app under Accessibility, Spoken Content, Voices."),
        ("A web page did not import.", "Importing a page needs an internet connection, and some sites block apps or show only part of the article. Copy the text and paste it instead."),
        ("A name is read the wrong way.", "Add a pronunciation in Settings so Sayloud says it the way you want."),
    ],
    "stt": [
        ("My language is not available.", "Sayloud transcribes the languages your device can recognise on the device. If a language is only available on Apple's servers, the app shows it as unavailable instead of sending your audio."),
        ("A file is taking long the first time.", "The first file that needs the on-device speech model downloads it once. Keep the app open with a connection until it finishes; it is not downloaded again after that."),
        ("How do I get subtitles?", "Open a transcript and export it as SRT or WebVTT. The timing of every line is kept."),
    ],
    "prompter": [
        ("The script does not follow my voice.", "Check that Sayloud may use the microphone and speech recognition in the iOS Settings app. If voice follow does not understand your language on this device, the app tells you, and the steady pace works with every language."),
        ("Where is my recording?", "Takes are saved to your Photos library. If saving failed, allow Sayloud to add photos in the iOS Settings app."),
        ("How do I use it with a prompter glass?", "Turn on mirroring in the prompter settings and set a larger text size."),
    ],
}

def build_support():
    sections = ""
    for a in ORDER:
        d = APPS[a]
        sections += f'''
  <section class="support-app {d['tint']}" id="{d['slug']}" aria-labelledby="{a}-title">
    <div class="support-app-head"><img src="/img/{d['icon']}-160.webp" alt="" width="48" height="48" loading="lazy"><h2 id="{a}-title">{d['name']}</h2></div>
    {faq_html(SUPPORT_APP[a])}
    <p><a href="/{d['slug']}/">About {d['name']}</a> &middot; <a href="/{d['slug']}/privacy/">Privacy Policy</a> &middot; <a href="/{d['slug']}/terms/">Terms of Use</a></p>
  </section>'''
    body = f'''
<main id="main" class="legal-page">
  <h1>Support</h1>
  <p class="last-updated">Help with the three Sayloud apps for iPhone and iPad.</p>

  <section class="contact-card glass" aria-labelledby="contact-title">
    <h2 id="contact-title">Write to us</h2>
    <p>Tell us which Sayloud app you use, what happened and which iPhone or iPad and iOS version you have. A screenshot helps.</p>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </section>

  <section aria-labelledby="common-title">
    <h2 id="common-title">All three apps</h2>
    {faq_html(SUPPORT_COMMON)}
  </section>
{sections}

  <p style="margin-top:2.5rem">Each app has its own Privacy Policy and Terms of Use, linked in its section above.</p>
</main>
'''
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Sayloud", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Support", "item": f"{SITE}/support.html"}]}
    allfaq = SUPPORT_COMMON + [x for a in ORDER for x in SUPPORT_APP[a]]
    write("support.html", head("Support | Sayloud", "Help with Sayloud: Text to Speech, Sayloud: Speech to Text and Sayloud: Teleprompter: purchases, privacy choices and common questions for each app.",
                               "/support.html", ld=(bc, faq_ld(allfaq))) + header("support") + body + footer())

def build_404():
    body = '''
<main id="main" class="legal-page not-found">
  <h1>This page is not here.</h1>
  <p>The link may be old or mistyped. Go to the <a href="/">Sayloud home page</a> or <a href="/support.html">Support</a>.</p>
</main>
'''
    t = head("Page not found | Sayloud", "This page does not exist on sayloudapp.com.", "/404.html")
    t = t.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    write("404.html", t + header() + body + footer())

KIND = {"privacy": ("Privacy Policy", "How {name} handles your data: what stays on your device, what ads, analytics and purchases receive, its permissions and your choices."),
        "terms": ("Terms of Use", "The terms for {name}: license, purchases and subscriptions, ads, and your rights.")}

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def build_app_legal(a, kind):
    d = APPS[a]
    label, desc = KIND[kind]
    path = f"/{d['slug']}/{kind}/"
    other = "terms" if kind == "privacy" else "privacy"
    text = (legal.privacy if kind == "privacy" else legal.terms)(dict(d, key=a))
    body = f'''
<main id="main" class="legal-page {d['tint']}">
<!--legal:start-->
<div class="support-app-head legal-app"><img src="/img/{d['icon']}-160.webp" alt="" width="48" height="48"><p>{d['name']}</p></div>
<h1>{label}</h1>
<p class="last-updated">Last updated: {legal.UPDATED}. Also see the <a href="/{d['slug']}/{other}/">{KIND[other][0]}</a> for {d['name']}.</p>
{text}
<!--legal:end-->
</main>
'''
    write(f"{d['slug']}/{kind}/index.html",
          head(f"{label} | {d['name']}", desc.format(name=d["name"]), path,
               ld=(crumbs([("Sayloud", "/"), (d["short"], f"/{d['slug']}/"), (label, path)]),))
          + header(a) + body + footer(a))

def build_chooser(kind):
    label = KIND[kind][0]
    links = "".join(f'''<li><a class="sibling glass" href="/{APPS[a]['slug']}/{kind}/"><img src="/img/{APPS[a]['icon']}-160.webp" alt="" width="56" height="56"><span><strong>{APPS[a]['name']}</strong><span>{label}</span></span></a></li>''' for a in ORDER)
    body = f'''
<main id="main" class="legal-page">
<h1>{label}</h1>
<p class="last-updated">Last updated: {legal.UPDATED}. Each Sayloud app has its own {label}. Choose your app:</p>
<ul class="siblings chooser">{links}</ul>
{legal.chooser_shared(kind)}
</main>
'''
    desc = (f"Choose the {label} for Sayloud: Text to Speech, Sayloud: Speech to Text or Sayloud: Teleprompter. "
            "Each app has its own, and the shared parts are summarised here.")
    write(f"{kind}.html", head(f"{label} | Sayloud", desc, f"/{kind}.html",
                               ld=(crumbs([("Sayloud", "/"), (label, f"/{kind}.html")]),)) + header() + body + footer())


# ------------------------------------------------------------------ business + education
APPCONFIG_XML = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>disableAds</key>
    <true/>
    <key>disableAnalytics</key>
    <true/>
</dict>
</plist>"""

ORGS = {
 "business": dict(
    slug="business", manager="Apple Business Manager", short="Business", icon="briefcase",
    title="Sayloud for Business: transcription, teleprompter and text to speech for teams",
    desc="Buy seats of the Sayloud apps for your team through Apple Business Manager. Transcription, a teleprompter and text to speech that run on the device, with managed configuration for IT.",
    h1="Voice tools for your team. On the device.",
    lede="Buy seats of the three Sayloud apps through Apple Business Manager, assign them with your device management, and keep every word, recording and document on your team's devices.",
    fits=[("stt", "Meetings, interviews, legal and journalism", "Transcribe meetings and interviews on the device, tell speakers apart and name them, and export text, SRT or WebVTT. Record on Apple Watch when a phone on the table would be in the way."),
          ("prompter", "Communications, creators and agencies", "Read statements, updates and client videos to camera while the script follows the speaker's voice, and record the take with the front camera."),
          ("tts", "Accessibility", "Let anyone listen to PDFs, documents and web pages, with the current word highlighted, natural voices that work offline and an OpenDyslexic reading font.")],
    pricing="Volume discounts from 11 seats. Prices depend on the plan and the country, and Apple Business Manager shows them before you buy.",
    who="your organization"),
 "education": dict(
    slug="education", manager="Apple School Manager", short="Education", icon="cap",
    title="Sayloud for Education: text to speech, lecture transcription and a teleprompter for schools",
    desc="Buy seats of the Sayloud apps for your school through Apple School Manager. Listening for dyslexia, lecture notes and presentation practice, all on the device, with managed configuration for IT.",
    h1="Listen, take notes, present. On the device.",
    lede="Buy seats of the three Sayloud apps through Apple School Manager, assign them with your device management, and keep students' documents, recordings and notes on their devices.",
    fits=[("tts", "Dyslexia and studying by listening", "Students listen to readings, PDFs and web pages while each word is highlighted, at their own speed, with an OpenDyslexic reading font and voices that work offline."),
          ("stt", "Lecture notes", "Record a lecture and turn it into text on the device, search it, sort it into folders by course, and export it as text."),
          ("prompter", "Presentations", "Practise and record a talk with the script beside the lens, moving with the student's voice, with a countdown and a reading line.")],
    pricing="Education pricing for verified schools through Apple School Manager, and volume discounts from 11 seats. Prices depend on the plan and the country, and Apple School Manager shows them before you buy.",
    who="your school"),
}

def build_org(k):
    o = ORGS[k]
    path = f"/{o['slug']}/"
    fits = "".join(f"""
        <li class="app-card glass {APPS[a]['tint']}">
          <img class="app-icon" src="/img/{APPS[a]['icon']}-160.webp" alt="" width="72" height="72" loading="lazy">
          <p class="kicker">{team}</p>
          <h3>{APPS[a]['name']}</h3>
          <p class="hero-line">{text}</p>
          <p class="card-legal"><a href="/{APPS[a]['slug']}/">About the app</a><a href="/{APPS[a]['slug']}/privacy/">Privacy Policy<span class="visually-hidden"> for {esc(APPS[a]['name'])}</span></a><a href="/{APPS[a]['slug']}/terms/">Terms of Use<span class="visually-hidden"> for {esc(APPS[a]['name'])}</span></a></p>
        </li>""" for a, team, text in o["fits"])
    privacy_links = "".join(f'<li><a href="/{APPS[a]["slug"]}/privacy/">{APPS[a]["name"]} Privacy Policy</a></li>' for a in ORDER)
    kids = ("<li><strong>Age.</strong> The apps are not designed for children under 13, and their terms ask users to be at least 13. "
            "Deploy them to older students and staff.</li>") if k == "education" else ""
    body = f"""
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="container">
      <p class="eyebrow">Sayloud for {o['short']}</p>
      <h1 id="hero-title">{o['h1']}</h1>
      <p class="lede">{o['lede']}</p>
      <div class="cta-row"><a class="btn-ghost" href="#buy">How to buy</a><a class="btn-ghost" href="#it">Setup for IT</a></div>
      <div class="hero-icons">{"".join(f'<a href="/{APPS[a]["slug"]}/" aria-label="{esc(APPS[a]["name"])}"><img src="/img/{APPS[a]["icon"]}-384.webp" alt="" width="120" height="120"></a>' for a in ORDER)}</div>
    </div>
  </section>

  <section class="block" aria-labelledby="fit-title">
    <div class="container">
      <div class="block-head"><h2 id="fit-title">Which app fits which team</h2></div>
      <ul class="apps">{fits}
      </ul>
    </div>
  </section>

  <section class="block" aria-labelledby="device-title">
    <div class="container">
      <div class="block-head">
        <h2 id="device-title">Everything runs on the device.</h2>
        <p class="intro">The argument for IT: there is no account, no sign in and no server of ours that receives your content.</p>
      </div>
      <ul class="grid grid-3">
        <li class="card glass">{glyph("shield")}<h3>No content leaves the device</h3><p>Reading aloud, transcription, speaker identification and voice follow run on the iPhone or iPad. Documents, recordings, transcripts and scripts stay in each app's storage.</p></li>
        <li class="card glass">{glyph("lock")}<h3>No accounts to manage</h3><p>Nobody signs up or signs in. There is no user directory and no data of ours to export or delete.</p></li>
        <li class="card glass">{glyph("keys")}<h3>Managed configuration</h3><p>Turn off ads and analytics for every managed device with two AppConfig keys, below.</p></li>
      </ul>
    </div>
  </section>

  <section class="block" id="buy" aria-labelledby="buy-title">
    <div class="container">
      <div class="block-head"><h2 id="buy-title">How to buy</h2></div>
      <ol class="steps">
        <li class="card glass"><h3>Find the app</h3><p>In {o['manager']}, open Apps and Books and search for the Sayloud app you need.</p></li>
        <li class="card glass"><h3>Buy seats</h3><p>Choose the plan and the number of seats for {o['who']}, and buy.</p></li>
        <li class="card glass"><h3>Assign with your MDM</h3><p>Assign the seats to devices or people with your device management, and push the managed configuration if you want it.</p></li>
      </ol>
      <p class="pricing glass">{o['pricing']}</p>
    </div>
  </section>

  <section class="block" id="it" aria-labelledby="it-title">
    <div class="container">
      <div class="block-head">
        <h2 id="it-title">Managed configuration for IT</h2>
        <p class="intro">The three apps read the standard managed app configuration (AppConfig) that your MDM sends. Both keys are optional and off unless you set them.</p>
      </div>
      <div class="table-wrap"><table class="legal-table">
        <thead><tr><th scope="col">Key</th><th scope="col">Type</th><th scope="col">When true</th></tr></thead>
        <tbody>
          <tr><th scope="row"><code>disableAds</code></th><td data-label="Type">Boolean</td><td data-label="When true">No ads, no Google consent form and no App Tracking Transparency prompt.</td></tr>
          <tr><th scope="row"><code>disableAnalytics</code></th><td data-label="Type">Boolean</td><td data-label="When true">No analytics and no crash reports leave the device.</td></tr>
        </tbody>
      </table></div>
      <p class="code-label">Ready to paste into your MDM's app configuration for each Sayloud app. If your MDM asks only for the keys, use the part inside <code>&lt;dict&gt;</code>.</p>
      <pre class="code glass" tabindex="0"><code>{esc(APPCONFIG_XML)}</code></pre>
    </div>
  </section>

  <section class="block" aria-labelledby="gdpr-title">
    <div class="container">
      <div class="block-head"><h2 id="gdpr-title">Privacy and GDPR, in short</h2></div>
      <div class="ledger">
        <section class="glass" aria-labelledby="gdpr-a">
          <h3 id="gdpr-a">What stays on the device</h3>
          <ul>
            <li>Every document, recording, transcript, script and setting, in each app's own storage.</li>
            <li>Speech recognition, speaker identification, reading aloud and voice follow.</li>
            <li>No account, so we hold no personal data about your users.</li>
            {kids}
          </ul>
        </section>
        <section class="glass" aria-labelledby="gdpr-b">
          <h3 id="gdpr-b">The few services involved</h3>
          <ul>
            <li><strong>Apple and RevenueCat</strong> check which plan the app has.</li>
            <li><strong>Google AdMob and Firebase</strong> show ads and collect usage statistics and crash reports, unless you turn them off with the keys above.</li>
            <li><strong>Hugging Face</strong> serves the speech models Speech to Text downloads once; the download carries the IP address and no audio.</li>
          </ul>
        </section>
      </div>
      <p class="more">Visto Apps, the brand of Darius Cirjan, is the publisher and data controller. Each app's policy lists exactly what it collects and which permissions it asks for:</p>
      <ul class="plain-links">{privacy_links}</ul>
    </div>
  </section>

  <section class="cta-band" aria-labelledby="contact-title">
    <div class="container">
      <div class="inner glass">
        <h2 id="contact-title">Questions about seats or setup?</h2>
        <p class="cta-note">Write to us with the apps, the number of seats and your country.</p>
        <div class="cta-row"><a class="btn-ghost" href="mailto:{EMAIL}">{EMAIL}</a></div>
      </div>
    </div>
  </section>
</main>
"""
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": o["title"], "description": o["desc"], "inLanguage": "en",
           "publisher": {"@id": "https://vistoapps.com/#org"}},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Sayloud", "item": f"{SITE}/"},
              {"@type": "ListItem", "position": 2, "name": f"Sayloud for {o['short']}", "item": SITE + path}]}]}
    write(f"{o['slug']}/index.html", head(o["title"], o["desc"], path, ld=(ld,), preload="/img/tts-384.webp") + header(k) + body + footer())

if __name__ == "__main__":
    build_index()
    for a in ORDER: build_app(a)
    build_support()
    build_org("business")
    build_org("education")
    build_404()
    for a in ORDER:
        build_app_legal(a, "privacy")
        build_app_legal(a, "terms")
    build_chooser("privacy")
    build_chooser("terms")
