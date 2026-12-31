#!/usr/bin/env python3
"""Builds every HTML page of sayloudapp.com in every language, plus sitemap.xml and llms.txt: python3 tools/build_pages.py

Edit English copy here (define_copy, GUIDES) or the legal text in tools/legal/content.py, then run this script and commit the
regenerated pages. Every visible string goes through _() (tools/i18n_core.py): the English run writes tools/i18n/en.json,
and each other language reads tools/i18n/<code>.json. A string missing in any language fails the build. English lives at
the root URLs, every other language under /<code>/ (lowercase). Header, footer and head tags are shared, so change them
once here. Bump V to bust caches."""
import json, sys, html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "legal"))
import i18n_core as i18n
from i18n_core import _, LANGS, CODES, INFO, folder
import content as legal

SITE = "https://sayloudapp.com"
V = "20261226a"
EMAIL = "iosallapps@icloud.com"
LASTMOD = "2026-12-06"
LASTMOD_OF = {}   # path -> lastmod for pages with their own date (topic pages, seo_pages.py)
NAMES = json.loads((ROOT / "tools" / "i18n" / "names.json").read_text())

APP_BASE = {
    # live: the App Store page resolves. False shows "Coming soon" and no store link, meta tag or install URL.
    "tts": dict(slug="text-to-speech", id="6832241608", icon="tts", tint="app-tts", home="Sayloud TTS", live=False),
    "stt": dict(slug="speech-to-text", id="6840684756", icon="stt", tint="app-stt", home="Sayloud STT", live=True),
    "prompter": dict(slug="teleprompter", id="6840685000", icon="prompter", tint="app-prompter", home="Sayloud Cue", live=True),
}
ORDER = ["tts", "stt", "prompter"]

CUR = ' aria-current="page"'
VH = '{label}<span class="visually-hidden"> for {name}</span>'
HERO_H1 = 'Listen. Speak. <span class="soft">Read to camera.</span>'
def store_url(a): return f"https://apps.apple.com/app/id{APPS[a]['id']}"
def esc(s): return html.escape(s, quote=True)
def L(): return INFO[i18n.cur]
def P(): return folder(i18n.cur)

LOGO = ('<svg class="logo-mark" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<rect x="2.5" y="9" width="3.6" height="6" rx="1.8"/><rect x="7.7" y="5.5" width="3.6" height="13" rx="1.8"/>'
        '<rect x="12.9" y="2.5" width="3.6" height="19" rx="1.8"/><rect x="18.1" y="7" width="3.6" height="10" rx="1.8"/></svg>')
APPLE = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.37 1.43c0 1.14-.5 2.27-1.18 3.08-.74.9-1.99 '
         '1.57-2.99 1.57-.12 0-.23-.02-.3-.03-.01-.06-.04-.22-.04-.39 0-1.15.57-2.27 1.21-2.98.8-.94 2.14-1.64 3.25-1.68.03.13.05.28.05.43zm4.56 '
         '15.71c-.03.07-.46 1.58-1.52 3.12-.94 1.34-1.94 2.71-3.43 2.71-1.52 0-1.9-.88-3.63-.88-1.7 0-2.3.91-3.67.91-1.38 0-2.33-1.26-3.43-2.8-1.29-1.82-2.32-4.63-2.32-7.28 '
         '0-4.28 2.8-6.55 5.55-6.55 1.45 0 2.68.95 3.6.95.87 0 2.22-1.01 3.9-1.01.61 0 2.89.06 4.37 2.19-.13.09-2.38 1.37-2.38 4.19 0 3.26 2.85 4.42 2.96 4.45z"/></svg>')
GLOBE = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
         'aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>')

PROVIDER_TOKEN = "127986706"  # the account's App Store provider id; App Analytics counts ct= only with pt=

def store_btn(a, ct=None):
    """ct: the App Store campaign token, to count downloads from one page in App Analytics."""
    if not APPS[a]["live"]:
        return f'<span class="btn-store is-soon">{APPLE}<span>{_("Coming soon to the App Store")}</span></span>'
    # the accessible name starts with the visible text (WCAG 2.5.3), the app name follows for screen readers
    label = _(VH, label=_("<small>Download on the</small>App Store"), name=esc(APPS[a]["name"]))
    href = store_url(a) + (f"?pt={PROVIDER_TOKEN}&amp;ct={ct}" if ct else "")
    return f'<a class="btn-store" href="{href}" rel="noopener">{APPLE}<span>{label}</span></a>'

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
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h7M8 11h7"/>',
}
def glyph_svg(k):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{I[k]}</svg>')

def glyph(k):
    return f'<span class="glyph" aria-hidden="true">{glyph_svg(k)}</span>'

def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def faq_html(faqs):
    out = '<div class="faq-list">'
    for q, a in faqs:
        out += f'<details class="faq-item glass"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
    return out + "</div>"

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L()["code"],
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

ORG = {"@type": "Organization", "@id": "https://vistoapps.com/#org", "name": "Visto Apps", "url": "https://vistoapps.com", "email": EMAIL}

MEDIA = json.loads((ROOT / "tools" / "media_sizes.json").read_text())   # written by build_assets.py
HERO_OBJ = {"tts": "headphones", "stt": "mic", "prompter": "clapper"}
HERO_PHONE = {"tts": "tts-reader", "stt": "stt-live", "prompter": "prompter-follow"}

def _load(eager, lazy):
    return ' fetchpriority="high"' if eager else (' loading="lazy"' if lazy else "")

def obj3d(name, sizes, cls="", alt="", eager=False, lazy=True):
    """A transparent 3D object, 240 and 480 px wide WebP, drawn at its own aspect ratio."""
    w, h = MEDIA[f"obj-{name}"]
    return (f'<img class="obj {cls}" src="/img/obj-{name}-240.webp" srcset="/img/obj-{name}-240.webp 240w, /img/obj-{name}-480.webp 480w" '
            f'sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}" decoding="async"{_load(eager, lazy)}>')

def phone(name, sizes, cls="", eager=False, lazy=True):
    """A real app screen in its iPhone frame, 320 and 640 px wide WebP. Decorative: the text next to it says what it shows."""
    w, h = MEDIA[f"phone-{name}"]
    return (f'<img class="phone {cls}" src="/img/phone-{name}-320.webp" srcset="/img/phone-{name}-320.webp 320w, /img/phone-{name}-640.webp 640w" '
            f'sizes="{sizes}" alt="" width="{w}" height="{h}" decoding="async"{_load(eager, lazy)}>')

def obj_img(a, sizes, alt="", eager=False, width=600, lazy=True):
    """The app's hero object (support pages)."""
    return obj3d(HERO_OBJ[a], sizes, alt=alt, eager=eager, lazy=lazy)

def url_for(code, path):
    return SITE + folder(code) + path

PAGES_BUILT = []   # (unprefixed path, its languages) of every indexable page, in build order (English run)
PAGE_PATH = "/"
PAGE_LANGS = CODES  # the languages the current page exists in

def head(title, desc, path, og_title=None, og_image="/img/og-sayloud.jpg", og_alt=None, ld=(), preload=None, app_id=None, a=None,
         index=True, langs=CODES):
    global PAGE_PATH, PAGE_LANGS
    PAGE_PATH = path if index else "/"   # the 404 page exists only in English; its language links go to each home page
    PAGE_LANGS = langs if index else CODES
    if index and i18n.cur == "en":
        PAGES_BUILT.append((path, langs))
    og_alt = og_alt or _("The three Sayloud objects: a black speaker with blue light, a microphone with a mint ring and a teleprompter with amber text lines.")
    url = url_for(i18n.cur, path)
    og_title = og_title or title
    lds = "".join(f'<script type="application/ld+json">\n{json.dumps(x, indent=1, ensure_ascii=False)}\n</script>\n' for x in ld)
    if isinstance(preload, tuple):
        src, srcset, sizes = preload
        pre = f'<link rel="preload" as="image" href="{src}" imagesrcset="{srcset}" imagesizes="{sizes}" fetchpriority="high">\n'
    else:
        pre = f'<link rel="preload" href="{preload}" as="image" fetchpriority="high">\n' if preload else ""
    itunes = f'<meta name="apple-itunes-app" content="app-id={app_id}">\n' if app_id else ""
    # every page uses the Visto Apps studio icon (owner, 2026-12-23); /favicon.ico is the same image for browsers that ask for it.
    # ?v=2 makes browsers drop the old cached square icon; bump it whenever the icon files change
    icons = ('<link rel="icon" href="/favicon.ico?v=2" sizes="48x48">\n'
             '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=2">\n'
             '<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png?v=2">\n'
             '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2">\n')
    site_name, web_title = (APPS[a]["name"], APPS[a]["home"]) if a else ("Sayloud", "Sayloud")
    if index:
        alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{url_for(c, path)}">\n' for c in langs)
        alts += f'<link rel="alternate" hreflang="x-default" href="{url_for("en", path)}">\n'
        robots = "index, follow, max-image-preview:large"
    else:
        alts, robots = "", "noindex"
    info = L()
    dir_attr = ' dir="rtl"' if info["dir"] == "rtl" else ""
    return f'''<!doctype html>
<html lang="{info['code']}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Visto Apps">
<meta name="naver-site-verification" content="416b544142a3aa47404ec56b5e6ef8c2ce93133c">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
{alts}<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f5f5f7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b0b0c" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-title" content="{esc(web_title)}">
{itunes}{icons}<meta property="og:type" content="{'article' if path.startswith('/guides/') and path != '/guides/' else 'website'}">
<meta property="og:site_name" content="{esc(site_name)}">
<meta property="og:title" content="{esc(og_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(og_alt)}">
<meta property="og:locale" content="{info['og']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(og_title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}{og_image}">
{pre}<link rel="stylesheet" href="/styles.css?v={V}">
{lds}</head>
'''

def menu_btn():
    return (f'<button class="mobile-menu-btn" type="button" aria-label="{esc(_("Menu"))}" aria-expanded="false" aria-controls="site-nav">'
            '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>')

def header(current=None, a=None):
    """Family header (Sayloud mark, the three apps, Guides, Support) or, with a, the app's own header:
    its icon and name, Overview, Support, Privacy, Terms and a way back to the family page."""
    if a:
        d = APPS[a]
        base = f"/{d['slug']}/"
        items = [(base, _("Overview"), "overview"), (base + "support/", _("Support"), "support"),
                 (base + "privacy/", _("Privacy", ctx="nav"), "privacy"), (base + "terms/", _("Terms", ctx="nav"), "terms")]
        lis = "".join(f'<li><a href="{h}"{CUR if k == current else ""}>{t}</a></li>' for h, t, k in items)
        lis += f'<li class="nav-family"><a href="/">{_("All Sayloud apps")}</a></li>'
        brand = (f'<a href="{base}" class="logo" aria-label="{esc(_("{name}, overview", name=d["name"]))}">'
                 f'<img class="logo-icon" src="/img/{d["icon"]}-160.webp" alt="" width="30" height="30">'
                 f'<span class="logo-name"><span class="logo-family">Sayloud </span>{d["short"]}</span></a>')
        cta = (f'<a class="btn-header" href="{store_url(a)}" rel="noopener">{_("Get the app")}</a>' if d["live"]
               else f'<span class="btn-header is-soon">{_("Coming soon")}</span>')
        body_cls = f' class="{d["tint"]}"'
        nav_label = d["short"]
    else:
        items = [(f"/{APPS[x]['slug']}/", APPS[x]["short"], x) for x in ORDER] + [
                 ("/guides/", _("Guides"), "guides"), ("/support.html", _("Support"), "support")]
        lis = "".join(f'<li><a href="{h}"{CUR if k == current else ""}>{t}</a></li>' for h, t, k in items)
        brand = f'<a href="/" class="logo" aria-label="{esc(_("Sayloud home"))}">{LOGO}Sayloud</a>'
        cta, body_cls, nav_label = "", "", _("Main", ctx="nav")
    return f'''<body{body_cls}>
<a href="#main" class="skip-link">{_("Skip to main content")}</a>
<header class="site">
  <div class="container">
    {brand}
    {menu_btn()}
    <nav aria-label="{esc(nav_label)}">
      <ul class="nav-links" id="site-nav">{lis}</ul>
    </nav>
    {cta}
  </div>
</header>
'''

def lang_menu():
    """Plain links to the same page in every language. No cookies, no storage, no redirect."""
    me = L()
    lis = "".join(f'<li><a href="@@{folder(c)}{PAGE_PATH}" hreflang="{c}" lang="{c}"{CUR if c == me["code"] else ""}>'
                  f'{INFO[c]["autonym"]}</a></li>' for c in PAGE_LANGS)
    return (f'<details class="lang-menu"><summary aria-label="{esc(_("Language: {language}", language=me["autonym"]))}">'
            f'{GLOBE}<span>{me["autonym"]}</span></summary><ul>{lis}</ul></details>')

def footer(a=None):
    year = _("© 2026 Visto Apps, the brand of Darius Cirjan. All rights reserved.")
    if a:
        d = APPS[a]
        base = f"/{d['slug']}/"
        others = "".join(f'<li><a href="/{APPS[o]["slug"]}/">{APPS[o]["name"]}</a></li>' for o in ORDER if o != a)
        cols = f'''<div class="footer-section">
        <p class="footer-brand"><img src="/img/{d['icon']}-160.webp" alt="" width="32" height="32" loading="lazy">{d['name']}</p>
        <p>{d['hero']}{"" if i18n.cur in ("ja", "zh-Hans", "zh-Hant") else " "}{_("For iPhone and iPad.")}</p>
        {store_btn(a)}
      </div>
      <div class="footer-section">
        <h3 class="footer-h">{d['short']}</h3>
        <ul>
          <li><a href="{base}">{_("Overview")}</a></li>
          <li><a href="{base}support/">{_("Support")}</a></li>
          <li><a href="{base}privacy/">{_("Privacy Policy")}</a></li>
          <li><a href="{base}terms/">{_("Terms of Use")}</a></li>
        </ul>
      </div>
      <div class="footer-section">
        <h3 class="footer-h">{_("Contact")}</h3>
        <ul>
          <li><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></li>
          <li><a href="{base}support/#purchases">{_("Restore or cancel a plan")}</a></li>
          <li><a href="{base}support/#privacy">{_("Your data")}</a></li>
        </ul>
      </div>
      <div class="footer-section">
        <h3 class="footer-h">Sayloud</h3>
        <ul>
          <li><a href="/">{_("All Sayloud apps")}</a></li>
          {others}
          <li><a href="/guides/">{_("Guides")}</a></li>
          {seo_pages.blog_link()}
          <li><a href="/business/">{_("For Business")}</a></li>
          <li><a href="/education/">{_("For Education")}</a></li>
        </ul>
      </div>'''
        cls = "footer-content"
    else:
        per_app = "".join(f'''
      <div class="footer-section">
        <h3 class="footer-h">{APPS[k]['short']}</h3>
        <ul>
          <li><a href="/{APPS[k]['slug']}/">{_(VH, label=_("Overview"), name=esc(APPS[k]['name']))}</a></li>
          <li><a href="/{APPS[k]['slug']}/support/">{_(VH, label=_("Support"), name=esc(APPS[k]['name']))}</a></li>
          <li><a href="/{APPS[k]['slug']}/privacy/">{_(VH, label=_("Privacy Policy"), name=esc(APPS[k]['name']))}</a></li>
          <li><a href="/{APPS[k]['slug']}/terms/">{_(VH, label=_("Terms of Use"), name=esc(APPS[k]['name']))}</a></li>
        </ul>
      </div>''' for k in ORDER)
        cols = f'''<div class="footer-section">
        <p class="footer-brand">{LOGO}Sayloud</p>
        <p>{_("Three apps for iPhone and iPad: text to speech, speech to text and a teleprompter.")}</p>
      </div>{per_app}
      <div class="footer-section">
        <h3 class="footer-h">Sayloud</h3>
        <ul>
          <li><a href="/guides/">{_("Guides")}</a></li>
          {seo_pages.blog_link()}
          <li><a href="/business/">{_("For Business")}</a></li>
          <li><a href="/education/">{_("For Education")}</a></li>
          <li><a href="/support.html">{_("Support")}</a></li>
          <li><a href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></li>
        </ul>
      </div>'''
        cls = "footer-content cols-5"
    return f'''<footer class="site">
  <div class="container">
    <div class="{cls}">
      {cols}
    </div>
    <div class="footer-bottom">
      <p>{year}</p>
      {lang_menu()}
      <p>{_("Made by {studio}", studio='<a href="https://vistoapps.com" rel="noopener">Visto Apps</a>')}</p>
    </div>
  </div>
</footer>
<script src="/script.js?v={V}" defer></script>
</body>
</html>
'''

ICON_IMG = re.compile(r'<img ([^>]*?)src="/img/(tts|stt|prompter)-(160|384)\.webp"([^>]*)>')

def dark_icons(text):
    """Every app icon gets its dark twin in dark mode (<picture> is display: contents, so layout is unchanged)."""
    return ICON_IMG.sub(lambda m: (f'<picture><source srcset="/img/{m[2]}-dark-{m[3]}.webp" media="(prefers-color-scheme: dark)">'
                                   f'<img {m[1]}src="/img/{m[2]}-{m[3]}.webp"{m[4]}></picture>'), text)

PAGE_ROOTS = ("text-to-speech/", "speech-to-text/", "teleprompter/", "business/", "education/", "guides/", "blog/",
              "support.html", "privacy.html", "terms.html")

def localize_links(text):
    """Page links get the language folder; images, styles, scripts and favicons stay at the root."""
    p = P()
    if p:
        def rep(m):
            path = m[1]
            if path == "" or path.startswith("#") or path.startswith(PAGE_ROOTS):
                return f'href="{p}/{path}'
            return m[0]
        text = re.sub(r'href="/([^"]*)', rep, text)
    return text.replace('href="@@/', 'href="/')

def write(rel, text):
    text = localize_links(dark_icons(text))
    p = ROOT / P().lstrip("/") / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url_for(i18n.cur, u)} for i, (n, u) in enumerate(items)]}

def app_ld(a, desc, features):
    d = APPS[a]
    u = url_for(i18n.cur, f"/{d['slug']}/")
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "MobileApplication", "@id": f"{u}#app", "name": d["name"], "description": desc,
         "operatingSystem": "iOS 18.0 or later", "applicationCategory": "UtilitiesApplication",
         "url": u, **({"downloadUrl": store_url(a), "installUrl": store_url(a)} if d["live"] else {}),
         "image": f"{SITE}/img/{d['icon']}-384.webp", "featureList": features, "inLanguage": L()["code"],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "author": {"@id": "https://vistoapps.com/#org"}, "publisher": {"@id": "https://vistoapps.com/#org"}},
        ORG,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Sayloud", "item": url_for(i18n.cur, "/")},
            {"@type": "ListItem", "position": 2, "name": d["short"], "item": u}]}]}

# ------------------------------------------------------------------ copy (rebuilt per language)
def define_copy():
    global APPS, FAMILY_FAQ, TRIAL_FAQ, PAGES, SUPPORT_COMMON, SUPPORT_APP, SUPPORT_DATA, ORGS, KIND
    names = NAMES[i18n.cur]
    APPS = {k: dict(v, name=names[k], short=names[k].split(": ", 1)[1]) for k, v in APP_BASE.items()}
    APPS["tts"].update(
        art_alt=_("A pair of glossy blue headphones."), kicker=_("Read aloud", ctx="kicker"),
        hero=_("Hear anything you would rather not read."),
        bullets=[_("PDFs, EPUBs, web pages and photographed pages"),
                 _("Natural voices that work offline, speed up to 4x, sleep timer"),
                 _("Lock Screen controls and a library with folders")])
    APPS["stt"].update(
        art_alt=_("A glossy blue studio microphone."), kicker=_("Transcribe", ctx="kicker"),
        hero=_("Say it. Get the text."),
        bullets=[_("Live dictation, transcribed on your device"),
                 _("Audio and video files to text, with SRT and WebVTT export"),
                 _("Edit, copy and share, and tidy up with Apple Intelligence where available")])
    APPS["prompter"].update(
        art_alt=_("A black film clapperboard."), kicker=_("Read to camera", ctx="kicker"),
        hero=_("Look at the lens. Your script follows your voice."),
        bullets=[_("Voice follow scrolling, on your device"),
                 _("Record with the front camera, saved to Photos"),
                 _("Countdown, mirroring, reading line and a scripts library")])
    n = {k: APPS[k]["name"] for k in ORDER}

    TRIAL_FAQ = (_("Is there a free trial?"), _("Yes. The weekly, monthly and yearly plans start with a 7-day free trial for eligible Apple Accounts. The app shows the trial and the price before you subscribe and, if you allow notifications, reminds you 2 days before the trial ends. Cancel at least 24 hours before it ends and you pay nothing. The lifetime purchase has no trial."))
    FAMILY_FAQ = [
        (_("Are these three separate apps?"), _("Yes. {tts}, {stt} and {prompter} are three apps on the App Store. Install the one you need, or all three. Each is free to download.", **n)),
        (_("Do I need an account?"), _("No. None of the apps has an account or a sign up. Your documents, transcripts and scripts stay on your device.")),
        (_("Is Sayloud free?"), _("Each app is free to download, with ads and a few monthly limits. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and the limits in that app. A purchase in one app does not carry over to the other two.")),
        TRIAL_FAQ,
        (_("Does my voice or my text leave my phone?"), _("Speech recognition, voice follow and the natural reading voices all run on your device. Ads, usage statistics, crash reports and purchases go through Google and RevenueCat, as the privacy policy explains.")),
        (_("Do the apps work on iPad?"), _("Yes. All three run on iPhone and iPad with iOS 18 or later.")),
    ]

    PAGES = {
     "tts": dict(
        title=_("{name} for iPhone. Read PDFs and web pages aloud", name=n["tts"]),
        desc=_("{name} reads PDFs, EPUBs, web pages, photographed pages and pasted text aloud with natural voices that work offline. Free for iPhone and iPad.", name=n["tts"]),
        lede=_("Paste text, open a PDF or an EPUB, share a web link or photograph a printed page. Sayloud reads it aloud and highlights each word, with natural voices that run on your device."),
        features=[
          ("doc", _("Bring anything to read"), _("Paste text, open a PDF, EPUB, TXT or RTF file, import a web page by its link, or scan a printed page with the camera.")),
          ("wave", _("Natural voices, offline"), _("35 natural voices in American and British English, Spanish, French and Brazilian Portuguese run on your iPhone, so reading works without a connection. Other languages read with your device's built-in voices.")),
          ("speed", _("Your pace"), _("Set the speed from half speed up to 4x and follow the highlighted word, or look away and find your place again.")),
          ("moon", _("Sleep timer and pronunciations"), _("Drift off with a sleep timer. Teach Sayloud how to say a name or a term, and it reads it your way.")),
          ("lock", _("Lock Screen and widgets"), _("Keep listening with the screen locked, with Lock Screen controls and a Live Activity. Start again from a Home or Lock Screen widget, or with Siri and Shortcuts.")),
          ("folder", _("A library with folders"), _("Everything you add lands in your library. Sort it into folders and pick up where you left off.")),
          ("type", _("Easy on the eyes"), _("Choose a reading theme and a font, including OpenDyslexic.")),
          ("phone", _("iPhone and iPad", ctx="feature"), _("Works on both, with iOS 18 or later. No account and no sign up.")),
        ],
        free=[_("Every built-in voice"), _("Four natural voices"), _("Two audio downloads with subtitles")],
        full=[_("No ads"), _("All 35 natural voices, even offline"), _("Unlimited audio downloads and voiceovers"), _("Unlimited scan pages")],
        faq=[
          (_("Which files can it read?"), _("PDF, EPUB, TXT and RTF files, web pages by their link, photographed or scanned printed pages and any text you paste.")),
          (_("Do the voices need an internet connection?"), _("No. The natural voices and the built-in voices run on your iPhone or iPad, so reading works offline. Importing a web page needs a connection.")),
          (_("Which languages can it read?"), _("The natural voices read English with American and British accents, Spanish, French and Brazilian Portuguese. Text in other languages is read with the built-in voices installed on your device.")),
          (_("How many voices are free?"), _("Four natural voices are free, two in English, one in Spanish and one in Brazilian Portuguese, along with every built-in voice. A Sayloud plan includes all 35 natural voices.")),
          (_("Can I listen with the screen locked?"), _("Yes. Playback keeps going with the screen locked, with controls on the Lock Screen and in a Live Activity, including play, pause and 15 second skips.")),
          (_("How fast can it read?"), _("Anywhere from half speed up to 4x.")),
        ],
        faq_free=(_("Is it free?"), _("Yes, with ads. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and adds every natural voice, unlimited audio downloads and voiceovers with subtitles, and unlimited scan pages."))),
     "stt": dict(
        title=_("{name} for iPhone. Transcribe audio and video", name=n["stt"]),
        desc=_("{name} turns live speech, audio files and videos into text on your iPhone or iPad, tells speakers apart and exports SRT and WebVTT. Your audio stays on the device.", name=n["stt"]),
        lede=_("Press record and watch your words appear, or turn a recording or a video into text with timed subtitles. Everything is transcribed on your device."),
        features=[
          ("mic", _("Dictate live"), _("Watch the words appear as you speak. Pause and resume when you like, and choose the language you speak or leave it on Automatic.")),
          ("film", _("Recordings and videos"), _("Pick an audio file or a video (MOV, MP4, M4V) and Sayloud writes it out with a progress bar, even for long files. It can detect the language of a file by itself.")),
          ("users", _("Know who said what"), _("Identify speakers on the device, let Sayloud count them or pick from two to six, and give each one a name. Included with a Sayloud plan.")),
          ("export", _("Export text and audio"), _("Share plain text or a PDF, export subtitles as SRT or WebVTT with the timing of every line, or export the recording as M4A or WAV.")),
          ("edit", _("Edit, find and replace"), _("Fix a word in the editor, find and replace across the transcript, copy or share it, and search your transcripts.")),
          ("type", _("Your own dictionary"), _("Add names, jargon and acronyms so Sayloud expects them and spells them your way.")),
          ("list", _("Tidy up with Apple Intelligence"), _("Where Apple Intelligence is available, add a title, a summary or key points, or clean up punctuation and paragraphs, on the device.")),
          ("folder", _("Folders and a calendar"), _("Sort transcripts into folders, or find one by the day you made it.")),
          ("watch", _("Apple Watch"), _("Start a recording on your wrist. The Watch sends it to your iPhone, which turns it into text.")),
          ("grid", _("Widgets and Control Center"), _("Start recording from a Home Screen or Lock Screen widget, or from a control in Control Center.")),
          ("share", _("From any app"), _("Share an audio file or a video from another app straight into Sayloud to transcribe it.")),
          ("shield", _("On your device"), _("Recognition, speaker identification and your recordings stay on your device. Keep the audio with each transcript, or have it deleted once the text is done.")),
          ("globe", _("Many languages"), _("Transcribe the languages your device can recognise on the device. Audio is never sent to a server to recognise it.")),
          ("phone", _("iPhone, iPad and Watch"), _("Works on iPhone and iPad with iOS 18 or later, with a companion app on Apple Watch. No account and no sign up.")),
        ],
        free=[_("10 minutes of transcription a month"), _("Files up to 10 minutes")],
        full=[_("No ads"), _("Unlimited transcription"), _("Files up to 3 hours"), _("Know who said what, with speaker identification")],
        faq=[
          (_("Does my audio leave my phone?"), _("No. Live and file transcription and speaker identification run on your device. A recording made on Apple Watch goes from the Watch to your iPhone over Apple's own connection between your devices, never to our servers.")),
          (_("Which files can I transcribe?"), _("Audio files and videos such as MOV, MP4 and M4V, picked in the app or shared into it from another app. Sayloud takes the sound from the video and writes it out.")),
          (_("Which export formats are there?"), _("Plain text, PDF, SRT and WebVTT for the transcript, with the timing of every line in SRT and WebVTT. The recording itself exports as M4A or WAV.")),
          (_("Can it tell speakers apart?"), _("Yes, with a Sayloud plan. Speaker identification runs on the device: let it count the speakers or choose from two to six, then name them.")),
          (_("Does it need a connection?"), _("Live transcription runs on your device. The first time a file needs the on-device speech model, and the first time you identify speakers, the app downloads that model once; after that, everything runs on the device.")),
          (_("Is the audio kept?"), _("Yes, on your device, beside its transcript, so you can play it back and export it. Turn on the setting to delete the audio after transcription if you only want the text.")),
          (_("What can Apple Intelligence do here?"), _("On devices where Apple Intelligence is available, it can write a title, a summary or key points for a transcript, or clean up punctuation and paragraphs. It runs on the device.")),
          (_("How long can a file be?"), _("Up to 10 minutes on the free version, as long as it fits in the minutes you have left that month, and up to 3 hours with a Sayloud plan. A live session can run for up to 2 hours.")),
        ],
        faq_free=(_("Is it free?"), _("Yes, with ads and 10 minutes of transcription a month. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and the limits and adds speaker identification."))),
     "prompter": dict(
        title=_("{name} for iPhone. Voice follow video prompter", name=n["prompter"]),
        desc=_("{name} scrolls your script as you speak and records you with the front camera, saved to Photos. Countdown, mirroring, reading line. Free for iPhone and iPad.", name=n["prompter"]),
        lede=_("Your script sits right beside the lens. Turn on voice follow and the text moves when you speak and waits when you pause, while you film your take."),
        features=[
          ("wave", _("The text follows your voice"), _("Voice follow listens on your device. The script moves when you speak and waits when you pause.")),
          ("speed", _("Or a steady pace"), _("Prefer a set speed? Let the script scroll by itself, at the pace that suits you.")),
          ("camera", _("Record your take"), _("Film with the front camera while you read. The take is saved to Photos or kept ready to share.")),
          ("timer", _("A countdown first"), _("A short countdown gives you a breath before the first word.")),
          ("mirror", _("Mirroring for rigs"), _("Flip the text for a prompter glass, and set the text size you can read from a distance.")),
          ("line", _("A reading line"), _("A line marks where to read, so your eyes always land in the right place.")),
          ("folder", _("A scripts library"), _("Type or paste your scripts, keep them in one place and open any of them in a tap.")),
          ("keys", _("Keyboard control"), _("Arrow keys on a connected keyboard step a line back or forward, and the space bar pauses.")),
          ("phone", _("iPhone and iPad", ctx="feature"), _("Prop up either and speak. The screen stays awake while you read. iOS 18 or later.")),
        ],
        free=[_("Two prompter sessions a month"), _("Voice follow and recording included"), _("Recording in Full HD")],
        full=[_("No ads"), _("Unlimited prompter sessions"), _("Recording in 4K on supported devices")],
        faq=[
          (_("How does voice follow work?"), _("The app listens with on-device speech recognition and moves the script to the words you are saying. When you pause, the script waits. Your voice is not uploaded.")),
          (_("Where do my recordings go?"), _("Takes are saved to your Photos library. The app asks only for permission to add videos and never reads your photos.")),
          (_("Can I use it with a teleprompter glass?"), _("Yes. Mirroring flips the text for a prompter rig, and you can set the text size you can read from a distance.")),
          (_("Can I control it with a keyboard?"), _("Yes. Arrow keys on a connected keyboard step a line back or forward, and the space bar pauses.")),
          (_("Does it work on iPad?"), _("Yes. It runs on iPhone and iPad with iOS 18 or later, and the screen stays awake while you read.")),
        ],
        faq_free=(_("Is it free?"), _("Yes, with ads and two prompter sessions a month, voice follow and recording included. A weekly, monthly or yearly subscription, or a one-time lifetime purchase, removes the ads and the session limit and records in 4K on supported devices."))),
    }

    SUPPORT_COMMON = [
        (_("How do I restore my purchase?"), _("Open the app, go to Settings and tap Restore purchases. Use the same Apple Account you bought with. This works for subscriptions and for the lifetime purchase. Each app has its own purchases: a plan bought in one Sayloud app does not carry over to the others.")),
        (_("How do I cancel my subscription?"), _("Subscriptions are managed by Apple. Open the iOS Settings app, tap your name, then Subscriptions, and choose the Sayloud app. Cancel at least 24 hours before the renewal date. Deleting the app does not cancel a subscription.")),
        (_("How do I change my privacy choices for ads?"), _("Where your region requires it, open the app's Settings and, under Legal, tap Privacy choices to see Google's consent form again. To change whether apps can ask to track you, open the iOS Settings app, then Privacy & Security, Tracking.")),
        (_("Do I need an account?"), _("No. None of the Sayloud apps has an account or a sign up.")),
    ]
    SUPPORT_APP = {
        "tts": [
            (_("A voice does not read my language."), _("The natural voices read English, Spanish, French and Brazilian Portuguese. For other languages Sayloud uses the built-in voices on your device; you can add more in the iOS Settings app under Accessibility, Spoken Content, Voices.")),
            (_("A web page did not import."), _("Importing a page needs an internet connection, and some sites block apps or show only part of the article. Copy the text and paste it instead.")),
            (_("A name is read the wrong way."), _("Add a pronunciation in Settings so Sayloud says it the way you want.")),
        ],
        "stt": [
            (_("My language is not available."), _("Sayloud transcribes the languages your device can recognise on the device. If a language is only available on Apple's servers, the app shows it as unavailable instead of sending your audio.")),
            (_("A file is taking long the first time."), _("The first file that needs the on-device speech model downloads it once. Keep the app open with a connection until it finishes; it is not downloaded again after that.")),
            (_("How do I get subtitles?"), _("Open a transcript and export it as SRT or WebVTT. The timing of every line is kept.")),
        ],
        "prompter": [
            (_("The script does not follow my voice."), _("Check that Sayloud may use the microphone and speech recognition in the iOS Settings app. If voice follow does not understand your language on this device, the app tells you, and the steady pace works with every language.")),
            (_("Where is my recording?"), _("Takes are saved to your Photos library. If saving failed, allow Sayloud to add photos in the iOS Settings app.")),
            (_("How do I use it with a prompter glass?"), _("Turn on mirroring in the prompter settings and set a larger text size.")),
        ],
    }
    # Per-app support facts. Each line comes from the app pages above or the legal sources, which were checked against the code.
    SUPPORT_DATA = {
        "tts": dict(
            plan=_("The free version has ads, every built-in voice, four natural voices and two audio downloads with subtitles. A Sayloud plan removes the ads and adds all 35 natural voices, which work offline, unlimited audio downloads and voiceovers with subtitles, and unlimited scan pages."),
            delete=_("Delete any document from the Library in the app. Deleting the app removes everything it stored on your device."),
            reqs=[_("An iPhone or iPad with iOS 18 or later."),
                  _("The natural voices read English with American and British accents, Spanish, French and Brazilian Portuguese. Other languages use the voices installed on your device; add more in the iOS Settings app under Accessibility, Spoken Content, Voices."),
                  _("Reading works offline. Importing a web page needs a connection."),
                  _("The camera, only if you want to scan printed pages.")]),
        "stt": dict(
            plan=_("The free version has ads, 10 minutes of transcription a month and files up to 10 minutes. A Sayloud plan removes the ads and the limits, takes files up to 3 hours, and adds speaker identification."),
            delete=_("Delete any transcript in the app. To keep only the text, turn on the setting that deletes the audio once the transcription is done. Deleting the app removes everything it stored on your device."),
            reqs=[_("An iPhone or iPad with iOS 18 or later. The Apple Watch app records on your wrist and sends the recording to your iPhone."),
                  _("The languages your device can recognise on the device. Audio is never sent to a server to recognise it."),
                  _("A connection the first time a file needs the on-device speech model, and the first time you identify speakers. Each model downloads once."),
                  _("Title, summary, key points and clean up need a device where Apple Intelligence is available.")]),
        "prompter": dict(
            plan=_("The free version has ads and two prompter sessions a month, with voice follow and recording included. A Sayloud plan removes the ads and the session limit, and records in 4K on supported devices."),
            delete=_("Delete any script in the app. Videos you record are in your Photos library, where you manage them. Deleting the app removes everything it stored on your device."),
            reqs=[_("An iPhone or iPad with iOS 18 or later."),
                  _("The microphone and speech recognition for voice follow. The steady pace works without them, in every language."),
                  _("The front camera and permission to add to Photos, only if you record your take."),
                  _("A keyboard is optional: arrow keys step a line, the space bar pauses.")]),
    }

    KIND = {"privacy": (_("Privacy Policy"), _("How {name} handles your data: what stays on your device, what ads, analytics and purchases receive, its permissions and your choices.")),
            "terms": (_("Terms of Use"), _("The terms for {name}: license, purchases and subscriptions, ads, and your rights."))}

    ORGS = {
     "business": dict(
        slug="business", icon="briefcase",
        eyebrow=_("Sayloud for Business"),
        title=_("Sayloud for Business: transcription, teleprompter and text to speech for teams"),
        desc=_("Buy seats of the Sayloud apps for your team through Apple Business Manager. Transcription, a teleprompter and text to speech that run on the device, with managed configuration for IT."),
        h1=_("Voice tools for your team. On the device."),
        lede=_("Buy seats of the three Sayloud apps through Apple Business Manager, assign them with your device management, and keep every word, recording and document on your team's devices."),
        fits=[("stt", _("Meetings, interviews, legal and journalism"), _("Transcribe meetings and interviews on the device, tell speakers apart and name them, and export text, SRT or WebVTT. Record on Apple Watch when a phone on the table would be in the way.")),
              ("prompter", _("Communications, creators and agencies"), _("Read statements, updates and client videos to camera while the script follows the speaker's voice, and record the take with the front camera.")),
              ("tts", _("Accessibility"), _("Let anyone listen to PDFs, documents and web pages, with the current word highlighted, natural voices that work offline and an OpenDyslexic reading font."))],
        pricing=_("Volume discounts from 11 seats. Prices depend on the plan and the country, and Apple Business Manager shows them before you buy."),
        step1=_("In Apple Business Manager, open Apps and Books and search for the Sayloud app you need."),
        step2=_("Choose the plan and the number of seats for your organization, and buy.")),
     "education": dict(
        slug="education", icon="cap",
        eyebrow=_("Sayloud for Education"),
        title=_("Sayloud for Education: text to speech, lecture transcription and a teleprompter for schools"),
        desc=_("Buy seats of the Sayloud apps for your school through Apple School Manager. Listening for dyslexia, lecture notes and presentation practice, all on the device, with managed configuration for IT."),
        h1=_("Listen, take notes, present. On the device."),
        lede=_("Buy seats of the three Sayloud apps through Apple School Manager, assign them with your device management, and keep students' documents, recordings and notes on their devices."),
        fits=[("tts", _("Dyslexia and studying by listening"), _("Students listen to readings, PDFs and web pages while each word is highlighted, at their own speed, with an OpenDyslexic reading font and voices that work offline.")),
              ("stt", _("Lecture notes"), _("Record a lecture and turn it into text on the device, search it, sort it into folders by course, and export it as text.")),
              ("prompter", _("Presentations"), _("Practise and record a talk with the script beside the lens, moving with the student's voice, with a countdown and a reading line."))],
        pricing=_("Education pricing for verified schools through Apple School Manager, and volume discounts from 11 seats. Prices depend on the plan and the country, and Apple School Manager shows them before you buy."),
        step1=_("In Apple School Manager, open Apps and Books and search for the Sayloud app you need."),
        step2=_("Choose the plan and the number of seats for your school, and buy.")),
    }

# ------------------------------------------------------------------ family page
HOME_PHONE_SIZES = "(max-width: 700px) 40vw, 17rem"
CARD_PHONE = {"tts": "tts-voices", "stt": "stt-speakers", "prompter": "prompter-record"}
CARD_OBJ = {"tts": "voice", "stt": "bubbles", "prompter": "camera"}

def build_index():
    desc = _("Sayloud is three focused apps for iPhone and iPad: Text to Speech reads anything aloud, Speech to Text turns your voice and recordings into text, Teleprompter follows your voice while you film.")
    cards = ""
    for a in ORDER:
        d = APPS[a]
        hidden = lambda label: _(VH, label=label, name=esc(d["name"]))
        cards += f'''
        <li class="app-card glass {d['tint']}">
          <div class="card-shot" aria-hidden="true">{phone(CARD_PHONE[a], "(max-width: 1000px) 60vw, 13rem")}{obj3d(CARD_OBJ[a], "(max-width: 1000px) 30vw, 7rem")}</div>
          <div class="card-title">
            <img src="/img/{d['icon']}-160.webp" alt="" width="44" height="44" loading="lazy">
            <div><p class="kicker">{d['kicker']}</p><h3><a href="/{d['slug']}/">{d['name']}</a></h3></div>
          </div>
          <p class="hero-line">{d['hero']}</p>
          {checks(d['bullets'])}
          <div class="cta-row">
            {store_btn(a)}
          </div>
          <p class="card-legal"><a href="/{d['slug']}/support/">{hidden(_("Support"))}</a><a href="/{d['slug']}/privacy/">{hidden(_("Privacy Policy"))}</a><a href="/{d['slug']}/terms/">{hidden(_("Terms of Use"))}</a></p>
        </li>'''
    trio = "".join(f'<li class="hs hs-{a} {APPS[a]["tint"]}"><a href="/{APPS[a]["slug"]}/">'
                   f'{phone(HERO_PHONE[a], HOME_PHONE_SIZES, eager=a == "stt", lazy=False)}'
                   f'{obj3d(HERO_OBJ[a], "(max-width: 700px) 22vw, 9rem", "o-" + a, lazy=False)}'
                   f'<span class="hs-label">{APPS[a]["short"]}</span></a></li>' for a in ORDER)
    ld_main = {"@context": "https://schema.org", "@graph": [
        ORG,
        {"@type": "WebSite", "@id": f"{SITE}/#site", "url": url_for(i18n.cur, "/"), "name": "Sayloud", "inLanguage": L()["code"], "publisher": {"@id": "https://vistoapps.com/#org"}},
        {"@type": "ItemList", "name": _("Sayloud apps"), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": url_for(i18n.cur, f"/{APPS[a]['slug']}/"), "name": APPS[a]["name"]} for i, a in enumerate(ORDER)]}]}
    body = f'''
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="container">
      <p class="eyebrow">{_("Three apps for iPhone and iPad")}</p>
      <h1 id="hero-title">{_(HERO_H1)}</h1>
      <p class="lede">{_("Sayloud is a family of three focused apps. One reads to you, one writes down what you say, and one keeps your script with your voice while you film. No account, and the speech work happens on your device.")}</p>
      <div class="cta-row"><a class="btn-ghost" href="#apps">{_("Choose your app")}</a></div>
      <ul class="hero-stage">{trio}</ul>
    </div>
  </section>

  <section class="block" id="apps" aria-labelledby="apps-title">
    <div class="container">
      <div class="block-head center">
        <h2 id="apps-title">{_("One job each, done well.")}</h2>
        <p class="intro">{_("Pick the app for what you do today. Each one is free to download.")}</p>
      </div>
      <ul class="apps">{cards}
      </ul>
    </div>
  </section>

  <section class="block" aria-labelledby="orgs-title">
    <div class="container">
      <div class="block-head">
        <h2 id="orgs-title">{_("For teams and schools.")}</h2>
        <p class="intro">{_("Buy seats for your organization through Apple Business Manager or Apple School Manager, and set the apps up with your device management.")}</p>
      </div>
      <ul class="siblings">
        <li><a class="sibling glass" href="/business/"><span class="org-mark" aria-hidden="true">{glyph_svg("briefcase")}</span><span><strong>{_("Sayloud for Business")}</strong><span>{_("Meetings, interviews, video and accessibility, on the device.")}</span></span></a></li>
        <li><a class="sibling glass" href="/education/"><span class="org-mark" aria-hidden="true">{glyph_svg("cap")}</span><span><strong>{_("Sayloud for Education")}</strong><span>{_("Listening, lecture notes and presentations, on the device.")}</span></span></a></li>
      </ul>
    </div>
  </section>

  <section class="block" aria-labelledby="private-title">
    <div class="container">
      <div class="block-head">
        <h2 id="private-title">{_("Your words stay on your device.")}</h2>
        <p class="intro">{_("No account, no sign up, and no server of ours that receives your documents, your voice or your videos.")}</p>
      </div>
      <div class="ledger">
        <section class="glass" aria-labelledby="stays-title">
          <h3 id="stays-title">{_("Runs on your iPhone or iPad")}</h3>
          <ul>
            <li>{_("Reading aloud, with the natural voices and the built-in voices")}</li>
            <li>{_("Live and file transcription")}</li>
            <li>{_("Voice follow in the Teleprompter")}</li>
            <li>{_("Your documents, transcripts, scripts and settings")}</li>
          </ul>
        </section>
        <section class="glass" aria-labelledby="leaves-title">
          <h3 id="leaves-title">{_("What leaves it")}</h3>
          <ul>
            <li>{_("<strong>Ads</strong> from Google AdMob in the free versions, with your consent where the law asks for it.")}</li>
            <li>{_("<strong>Usage statistics and crash reports</strong> through Google Firebase.")}</li>
            <li>{_("<strong>Purchases</strong> through Apple and RevenueCat.")}</li>
            <li>{_("<strong>Downloads you ask for:</strong> a web page you import, and the speech model Speech to Text fetches once for files.")}</li>
          </ul>
        </section>
      </div>
      <p class="more"><a href="/privacy.html">{_("Read the full privacy policy")}</a></p>
    </div>
  </section>

  <section class="block" aria-labelledby="guides-title">
    <div class="container">
      <div class="block-head">
        <h2 id="guides-title">{_("How-to guides")}</h2>
        <p class="intro">{_("Short, honest walkthroughs of the things people do most with Sayloud.")}</p>
      </div>
      {guide_links()}
    </div>
  </section>

  <section class="block" aria-labelledby="faq-title">
    <div class="container faq-wrap">
      <h2 id="faq-title">{_("Questions")}</h2>
      {faq_html(FAMILY_FAQ)}
    </div>
  </section>

  <section class="cta-band" aria-labelledby="closing-title">
    <div class="container">
      <div class="inner glass">
        <h2 id="closing-title">{_("Start with the one you need today.")}</h2>
        <div class="cta-row">
          {"".join(f'<a class="btn-ghost" href="/{APPS[a]["slug"]}/">{APPS[a]["short"]}</a>' for a in ORDER)}
        </div>
      </div>
    </div>
  </section>
</main>
'''
    write("index.html", head(_("Sayloud: Text to Speech, Speech to Text and Teleprompter apps"), desc, "/",
                             og_title=_("Sayloud: three apps to listen, speak and read to camera"),
                             preload=("/img/phone-stt-live-320.webp", "/img/phone-stt-live-320.webp 320w, /img/phone-stt-live-640.webp 640w", HOME_PHONE_SIZES),
                             ld=(ld_main, faq_ld(FAMILY_FAQ))) + header() + body + footer())

# ------------------------------------------------------------------ app pages
HERO_SIZES = "(max-width: 860px) 62vw, 20rem"
# feature rows with a real screen: (index in PAGES[a]["features"], phone, 3D object). The rest stay in the grid.
SHOW = {
    "tts": [(0, "tts-library", "books"), (1, "tts-voices", "voice"), (2, "tts-speed", "speed"), (3, "tts-names", "bubbles"), (4, "tts-lock", "lock")],
    "stt": [(1, "stt-file", "voice"), (2, "stt-speakers", "bubbles"), (3, "stt-export", "script"), (5, "stt-dictionary", "books"), (12, "stt-languages", "globe")],
    "prompter": [(2, "prompter-record", "camera"), (4, "prompter-mirror", "tripod"), (6, "prompter-editor", "script")],
}

def showcase(a, feats):
    rows = ""
    for n, (i, ph, ob) in enumerate(SHOW[a]):
        k, t, x = feats[i]
        rows += (f'<li class="show-row{" is-flip" if n % 2 else ""}"><div class="show-copy">{glyph(k)}<h3>{t}</h3><p>{x}</p></div>'
                 f'<div class="show-visual" aria-hidden="true">{phone(ph, "(max-width: 860px) 58vw, 18rem")}'
                 f'{obj3d(ob, "(max-width: 860px) 28vw, 9rem")}</div></li>')
    used = {i for i, _p, _o in SHOW[a]}
    rest = "".join(f'<li class="card glass">{glyph(k)}<h3>{t}</h3><p>{x}</p></li>' for j, (k, t, x) in enumerate(feats) if j not in used)
    return f'<ul class="show-rows">{rows}</ul><ul class="grid grid-3">{rest}</ul>'


def build_app(a):
    d, p = APPS[a], PAGES[a]
    path = f"/{d['slug']}/"
    k = d["icon"]
    faqs = p["faq"] + [p["faq_free"], TRIAL_FAQ]
    body = f'''
<main id="main">
  <section class="app-hero" aria-labelledby="hero-title">
    <div class="container hero-grid">
      <div class="hero-copy">
        <p class="eyebrow"><img src="/img/{k}-160.webp" alt="" width="32" height="32">{d['name']}</p>
        <h1 id="hero-title">{d['hero']}</h1>
        <p class="lede">{p['lede']}</p>
        <div class="cta-row">{store_btn(a)}<a class="text-link" href="#features">{_("See what it does")}</a></div>
        <p class="trust-line">{_("Free to download. iPhone and iPad, iOS 18 or later. No account.")}</p>
      </div>
      <div class="hero-visual">{phone(HERO_PHONE[a], HERO_SIZES, eager=True)}{obj3d(HERO_OBJ[a], "(max-width: 860px) 26vw, 10rem", "o-hero", alt=d['art_alt'], lazy=False)}</div>
    </div>
  </section>

  <section class="block" id="features" aria-labelledby="features-title">
    <div class="container">
      <div class="block-head center"><h2 id="features-title">{_("Everything it does")}</h2></div>
      {showcase(a, p["features"])}
    </div>
  </section>

  <section class="block" aria-labelledby="plans-title">
    <div class="container">
      <div class="block-head">
        <h2 id="plans-title">{_("Free to start")}</h2>
        <p class="intro">{_("Weekly, monthly or yearly, or one payment for life. Prices are shown in the app for your region.")}</p>
        <p class="intro">{_("Weekly, monthly and yearly plans start with a 7-day free trial for eligible Apple Accounts.")}</p>
      </div>
      <div class="plans">
        <section class="plan glass" aria-labelledby="free-title"><h3 id="free-title">{_("Free", ctx="plan")}</h3><p class="sub">{_("Free to download, with ads and a few limits")}</p>{checks(p['free'])}</section>
        <section class="plan glass is-full" aria-labelledby="full-title"><h3 id="full-title">{_("With a Sayloud plan")}</h3><p class="sub">{_("Full power, your way")}</p>{checks(p['full'])}</section>
      </div>
    </div>
  </section>

  <section class="block" aria-labelledby="faq-title">
    <div class="container faq-wrap">
      <h2 id="faq-title">{_("Questions")}</h2>
      {faq_html(faqs)}
    </div>
  </section>

  <section class="block" aria-labelledby="guides-title">
    <div class="container">
      <div class="block-head"><h2 id="guides-title">{_("How-to guides")}</h2></div>
      {guide_links(a)}
    </div>
  </section>
{seo_pages.app_section(BP, a)}
  <section class="block" id="help" aria-labelledby="help-title">
    <div class="container">
      <div class="help-card glass">
        <div>
          <h2 id="help-title">{_("Need a hand?")}</h2>
          <p class="intro">{_("Support for {name} covers your plan, your data, permissions and the questions people ask most. Or write to us and say that you use {short}.", name=d['name'], short=d['short'])}</p>
          <div class="cta-row"><a class="btn-ghost" href="{path}support/">{_("Open Support")}</a><a class="text-link" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></div>
        </div>
        {faq_html(SUPPORT_APP[a])}
      </div>
    </div>
  </section>

  <section class="cta-band" aria-labelledby="closing-title">
    <div class="container">
      <div class="inner glass">
        <img class="app-icon cta-icon" src="/img/{k}-160.webp" alt="" width="72" height="72" loading="lazy">
        <h2 id="closing-title">{d['hero']}</h2>
        <div class="cta-row">{store_btn(a)}</div>
      </div>
    </div>
  </section>
</main>
'''
    ld = app_ld(a, p["desc"], [t for _k, t, _x in p["features"]])
    write(f"{d['slug']}/index.html", head(p["title"], p["desc"], path, og_title=f"{d['name']}. {d['hero']}",
          og_image=f"/img/og-{k}.jpg", og_alt=_("{art} Next to it: {name}. {hero}", art=d['art_alt'], name=d['name'], hero=d['hero']),
          ld=(ld, faq_ld(faqs)), preload=(f"/img/phone-{HERO_PHONE[a]}-320.webp", f"/img/phone-{HERO_PHONE[a]}-320.webp 320w, /img/phone-{HERO_PHONE[a]}-640.webp 640w", HERO_SIZES),
          app_id=d["id"] if d["live"] else None, a=a) + header("overview", a) + body + footer(a))

# ------------------------------------------------------------------ support
def support_purchases(a):
    d = APPS[a]
    return [
        (_("What is free, and what does a plan add?"), SUPPORT_DATA[a]["plan"]),
        (_("How do I restore my purchase?"), _("Open the app, go to Settings and, under Support, tap Restore purchases. Use the same Apple Account you bought with. This works for subscriptions and for the lifetime purchase.")),
        (_("I paid in another Sayloud app. Why does this one still have ads and limits?"), _("Each Sayloud app sells its own plan. A plan bought in {name} works only in {name}, and a plan from one of the other two apps does not carry over.", name=d['name'])),
        (_("How do I cancel or change my subscription?"), _("Subscriptions are managed by Apple. While you subscribe, Settings in the app shows your plan with a Manage button that opens Apple's subscription screen. You can also open the iOS Settings app, tap your name, then Subscriptions. Cancel at least 24 hours before the renewal date. Deleting the app does not cancel a subscription.")),
        TRIAL_FAQ,
        (_("Is there a one-time purchase?"), _("Yes. Besides the weekly, monthly and yearly subscriptions, there is a lifetime purchase: one payment, no renewal. Prices for your region are shown in the app before you buy.")),
        (_("How do I ask for a refund?"), _("Apple handles payments and refunds, at reportaproblem.apple.com. We cannot issue refunds ourselves.")),
    ]

def support_privacy(a):
    d = APPS[a]
    return [
        (_("Do I need an account?"), _("No. {name} has no account and no sign up.", name=d['name'])),
        (_("How do I change my privacy choices for ads?"), _("Where your region requires it, open the app's Settings and, under Legal, tap Privacy choices to see Google's consent form again. To change whether apps can ask to track you, open the iOS Settings app, then Privacy & Security, Tracking. A Sayloud plan removes the ads.")),
        (_("How do I delete my data?"), SUPPORT_DATA[a]["delete"] + " " + _("For data held by Google or RevenueCat, write to {email}, say that you use {name}, and we forward the request.", email=EMAIL, name=d['name'])),
    ]

def support_using(a):
    return PAGES[a]["faq"] + SUPPORT_APP[a]

def build_app_support(a):
    d = APPS[a]
    base = f"/{d['slug']}/"
    path = base + "support/"
    k = d["icon"]
    pv = legal.app_privacy(a)
    perms = "".join(f"<li>{x}</li>" for x in pv["permissions"])
    reqs = "".join(f"<li>{esc(x)}</li>" for x in SUPPORT_DATA[a]["reqs"])
    using, buy, priv = support_using(a), support_purchases(a), support_privacy(a)
    body = f'''
<main id="main" class="legal-page support-page">
  <div class="support-hero">
    <div>
      <div class="page-kicker"><img src="/img/{k}-160.webp" alt="" width="40" height="40"><p>{d['name']}</p></div>
      <h1>{_("Support")}</h1>
      <p class="lede">{_("Help with {name} for iPhone and iPad. On your Home Screen the app is called {home}.", name=d['name'], home=d['home'])}</p>
    </div>
    <div class="stage">{obj_img(a, "11rem", alt="")}</div>
  </div>
  <nav aria-label="{esc(_("On this page"))}"><ul class="jump">
    <li><a href="#contact">{_("Contact")}</a></li><li><a href="#using">{_("Using the app")}</a></li><li><a href="#purchases">{_("Purchases", ctx="support")}</a></li><li><a href="#privacy">{_("Data and privacy")}</a></li><li><a href="#requirements">{_("Requirements")}</a></li>
  </ul></nav>

  <section class="contact-card glass support-section" id="contact" aria-labelledby="contact-title">
    <h2 id="contact-title">{_("Write to us")}</h2>
    <p>{_("In the app, Settings, Support, Contact support starts an email for you. Or write to:")}</p>
    <p><a class="mail" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></p>
    <p>{_("Say that you use {name}, what happened, which iPhone or iPad and iOS version you have, and the app version shown at the bottom of Settings. A screenshot helps.", name=d['name'])}</p>
  </section>

  <section class="support-section" id="using" aria-labelledby="using-title">
    <h2 id="using-title">{_("Using {short}", short=d['short'])}</h2>
    {faq_html(using)}
  </section>

  <section class="support-section" id="purchases" aria-labelledby="purchases-title">
    <h2 id="purchases-title">{_("Purchases and your plan")}</h2>
    {faq_html(buy)}
  </section>

  <section class="support-section" id="privacy" aria-labelledby="privacy-title">
    <h2 id="privacy-title">{_("Data and privacy")}</h2>
    <p>{esc(pv['glance_extra'])} {_("What you create in the app and your settings stay on your device.")}</p>
    <div class="list-card glass"><h3>{_("Permissions it may ask for")}</h3><ul>{perms}</ul><p>{_("Each one is asked only when you use the feature, and you can change it in the iOS Settings app.")}</p></div>
    {faq_html(priv)}
    <p style="margin-top:1.25rem">{_("The full details are in the {privacy} and the {terms}.", privacy=f'<a href="{base}privacy/">' + _("Privacy Policy for {name}", name=d['name']) + "</a>", terms=f'<a href="{base}terms/">' + _("Terms of Use") + "</a>")}</p>
  </section>

  <section class="support-section" id="requirements" aria-labelledby="req-title">
    <h2 id="req-title">{_("What you need")}</h2>
    <div class="list-card glass"><ul>{reqs}</ul></div>
  </section>

  <section class="cta-band" aria-labelledby="closing-title" style="padding-bottom:0;margin-top:3rem">
    <div class="inner glass">
      <h2 id="closing-title">{d['hero']}</h2>
      <div class="cta-row">{store_btn(a)}<a class="btn-ghost" href="{base}">{_("Back to the overview")}</a></div>
    </div>
  </section>
</main>
'''
    desc = _("Support for {name}: contact, restoring and managing your plan, your data and permissions, and answers about the app's features.", name=d['name'])
    write(f"{d['slug']}/support/index.html",
          head(_("Support | {name}", name=d['name']), desc, path, og_image=f"/img/og-{k}.jpg",
               og_alt=_("{art} Next to it: {name}.", art=d['art_alt'], name=d['name']),
               ld=(crumbs([("Sayloud", "/"), (d["short"], base), (_("Support"), path)]), faq_ld(using + buy + priv)), a=a)
          + header("support", a) + body + footer(a))

def build_support():
    links = "".join(f'''<li id="{APPS[a]['slug']}"><a class="sibling glass" href="/{APPS[a]['slug']}/support/"><img src="/img/{APPS[a]['icon']}-160.webp" alt="" width="56" height="56"><span><strong>{APPS[a]['name']}</strong><span>{_("Support, called {home} on your Home Screen", home=APPS[a]['home'])}</span></span></a></li>''' for a in ORDER)
    body = f'''
<main id="main" class="legal-page">
  <h1>{_("Support")}</h1>
  <p class="last-updated">{_("Each Sayloud app has its own Support page. Choose your app:")}</p>
  <ul class="siblings chooser">{links}</ul>

  <section class="contact-card glass" aria-labelledby="contact-title">
    <h2 id="contact-title">{_("Write to us")}</h2>
    <p>{_("Tell us which Sayloud app you use, what happened and which iPhone or iPad and iOS version you have. A screenshot helps.")}</p>
    <p><a class="mail" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></p>
  </section>

  <section aria-labelledby="common-title">
    <h2 id="common-title">{_("All three apps")}</h2>
    {faq_html(SUPPORT_COMMON)}
  </section>
</main>
'''
    desc = _("Choose the Support page for {tts}, {stt} or {prompter}, or write to us.", **{k: APPS[k]["name"] for k in ORDER})
    write("support.html", head(_("Support | Sayloud"), desc, "/support.html",
                               ld=(crumbs([("Sayloud", "/"), (_("Support"), "/support.html")]), faq_ld(SUPPORT_COMMON))) + header("support") + body + footer())

def build_404():
    body = '''
<main id="main" class="legal-page not-found">
  <h1>This page is not here.</h1>
  <p>The link may be old or mistyped. Go to the <a href="/">Sayloud home page</a> or <a href="/support.html">Support</a>.</p>
</main>
'''
    write("404.html", head("Page not found | Sayloud", "This page does not exist on sayloudapp.com.", "/404.html", index=False)
          + header() + body + footer())

def prevails(path):
    """For translated legal pages: the English text is the binding one."""
    note = _("This is a translation. If it differs from the {english}, the English version prevails.",
             english=f'<a href="@@{path}" hreflang="en">' + _("English version", ctx="link") + '</a>')
    return f'<p class="lang-note">{note}</p>' if i18n.cur != "en" else ""

def build_app_legal(a, kind):
    d = APPS[a]
    label, desc = KIND[kind]
    path = f"/{d['slug']}/{kind}/"
    other = "terms" if kind == "privacy" else "privacy"
    text = (legal.privacy if kind == "privacy" else legal.terms)(dict(d, key=a))
    body = f'''
<main id="main" class="legal-page">
<!--legal:start-->
<div class="page-kicker"><img src="/img/{d['icon']}-160.webp" alt="" width="40" height="40"><p>{d['name']}</p></div>
<h1>{label}</h1>
<p class="last-updated">{_("Last updated: {date}. Also see the {other} for {name}.", date=legal.updated(), other=f'<a href="/{d["slug"]}/{other}/">{KIND[other][0]}</a>', name=d['name'])}</p>
{prevails(path)}
{text}
<!--legal:end-->
</main>
'''
    write(f"{d['slug']}/{kind}/index.html",
          head(f"{label} | {d['name']}", desc.replace("{name}", d["name"]), path,
               og_image=f"/img/og-{d['icon']}.jpg", og_alt=_("{art} Next to it: {name}.", art=d['art_alt'], name=d['name']),
               ld=(crumbs([("Sayloud", "/"), (d["short"], f"/{d['slug']}/"), (label, path)]),), a=a)
          + header(kind, a) + body + footer(a))

def build_chooser(kind):
    label = KIND[kind][0]
    links = "".join(f'''<li><a class="sibling glass" href="/{APPS[a]['slug']}/{kind}/"><img src="/img/{APPS[a]['icon']}-160.webp" alt="" width="56" height="56"><span><strong>{APPS[a]['name']}</strong><span>{label}</span></span></a></li>''' for a in ORDER)
    intro = (_("Last updated: {date}. Each Sayloud app has its own Privacy Policy. Choose your app:", date=legal.updated()) if kind == "privacy"
             else _("Last updated: {date}. Each Sayloud app has its own Terms of Use. Choose your app:", date=legal.updated()))
    body = f'''
<main id="main" class="legal-page">
<h1>{label}</h1>
<p class="last-updated">{intro}</p>
{prevails(f"/{kind}.html")}
<ul class="siblings chooser">{links}</ul>
{legal.chooser_shared(kind)}
</main>
'''
    names = {k: APPS[k]["name"] for k in ORDER}
    desc = (_("Choose the Privacy Policy for {tts}, {stt} or {prompter}. Each app has its own, and the shared parts are summarised here.", **names)
            if kind == "privacy" else
            _("Choose the Terms of Use for {tts}, {stt} or {prompter}. Each app has its own, and the shared parts are summarised here.", **names))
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

def build_org(k):
    o = ORGS[k]
    path = f"/{o['slug']}/"
    fits = "".join(f"""
        <li class="app-card glass {APPS[a]['tint']}">
          <img class="app-icon" src="/img/{APPS[a]['icon']}-160.webp" alt="" width="72" height="72" loading="lazy">
          <p class="kicker">{team}</p>
          <h3>{APPS[a]['name']}</h3>
          <p class="hero-line">{text}</p>
          <p class="card-legal"><a href="/{APPS[a]['slug']}/">{_("About the app")}</a><a href="/{APPS[a]['slug']}/privacy/">{_(VH, label=_("Privacy Policy"), name=esc(APPS[a]['name']))}</a><a href="/{APPS[a]['slug']}/terms/">{_(VH, label=_("Terms of Use"), name=esc(APPS[a]['name']))}</a></p>
        </li>""" for a, team, text in o["fits"])
    privacy_links = "".join(f'<li><a href="/{APPS[a]["slug"]}/privacy/">{_("{name} Privacy Policy", name=APPS[a]["name"])}</a></li>' for a in ORDER)
    kids = ("<li>" + _("<strong>Age.</strong> The apps are not designed for children under 13, and their terms ask users to be at least 13. "
                       "Deploy them to older students and staff.") + "</li>") if k == "education" else ""
    body = f"""
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="container">
      <p class="eyebrow">{o['eyebrow']}</p>
      <h1 id="hero-title">{o['h1']}</h1>
      <p class="lede">{o['lede']}</p>
      <div class="cta-row"><a class="btn-ghost" href="#buy">{_("How to buy")}</a><a class="btn-ghost" href="#it">{_("Setup for IT")}</a></div>
      <ul class="hero-stage is-small">{"".join(f'<li class="hs hs-{a} {APPS[a]["tint"]}"><a href="/{APPS[a]["slug"]}/">{phone(HERO_PHONE[a], HOME_PHONE_SIZES)}{obj3d(HERO_OBJ[a], "(max-width: 700px) 22vw, 9rem", "o-" + a)}<span class="hs-label">{APPS[a]["short"]}</span></a></li>' for a in ORDER)}</ul>
    </div>
  </section>

  <section class="block" aria-labelledby="fit-title">
    <div class="container">
      <div class="block-head"><h2 id="fit-title">{_("Which app fits which team")}</h2></div>
      <ul class="apps">{fits}
      </ul>
    </div>
  </section>

  <section class="block" aria-labelledby="device-title">
    <div class="container">
      <div class="block-head">
        <h2 id="device-title">{_("Everything runs on the device.")}</h2>
        <p class="intro">{_("The argument for IT: there is no account, no sign in and no server of ours that receives your content.")}</p>
      </div>
      <ul class="grid grid-3">
        <li class="card glass">{glyph("shield")}<h3>{_("No content leaves the device")}</h3><p>{_("Reading aloud, transcription, speaker identification and voice follow run on the iPhone or iPad. Documents, recordings, transcripts and scripts stay in each app's storage.")}</p></li>
        <li class="card glass">{glyph("lock")}<h3>{_("No accounts to manage")}</h3><p>{_("Nobody signs up or signs in. There is no user directory and no data of ours to export or delete.")}</p></li>
        <li class="card glass">{glyph("keys")}<h3>{_("Managed configuration")}</h3><p>{_("Turn off ads and analytics for every managed device with two AppConfig keys, below.")}</p></li>
      </ul>
    </div>
  </section>

  <section class="block" id="buy" aria-labelledby="buy-title">
    <div class="container">
      <div class="block-head"><h2 id="buy-title">{_("How to buy")}</h2></div>
      <ol class="steps">
        <li class="card glass"><h3>{_("Find the app")}</h3><p>{o['step1']}</p></li>
        <li class="card glass"><h3>{_("Buy seats")}</h3><p>{o['step2']}</p></li>
        <li class="card glass"><h3>{_("Assign with your MDM")}</h3><p>{_("Assign the seats to devices or people with your device management, and push the managed configuration if you want it.")}</p></li>
      </ol>
      <p class="pricing glass">{o['pricing']}</p>
    </div>
  </section>

  <section class="block" id="it" aria-labelledby="it-title">
    <div class="container">
      <div class="block-head">
        <h2 id="it-title">{_("Managed configuration for IT")}</h2>
        <p class="intro">{_("The three apps read the standard managed app configuration (AppConfig) that your MDM sends. Both keys are optional and off unless you set them.")}</p>
      </div>
      <div class="table-wrap"><table class="legal-table">
        <thead><tr><th scope="col">{_("Key", ctx="table")}</th><th scope="col">{_("Type", ctx="table")}</th><th scope="col">{_("When true")}</th></tr></thead>
        <tbody>
          <tr><th scope="row"><code>disableAds</code></th><td data-label="{_("Type", ctx="table")}">Boolean</td><td data-label="{_("When true")}">{_("No ads, no Google consent form and no App Tracking Transparency prompt.")}</td></tr>
          <tr><th scope="row"><code>disableAnalytics</code></th><td data-label="{_("Type", ctx="table")}">Boolean</td><td data-label="{_("When true")}">{_("No analytics and no crash reports leave the device.")}</td></tr>
        </tbody>
      </table></div>
      <p class="code-label">{_("Ready to paste into your MDM's app configuration for each Sayloud app. If your MDM asks only for the keys, use the part inside {dict}.", dict="<code>&lt;dict&gt;</code>")}</p>
      <pre class="code glass" tabindex="0" dir="ltr"><code>{esc(APPCONFIG_XML)}</code></pre>
    </div>
  </section>

  <section class="block" aria-labelledby="gdpr-title">
    <div class="container">
      <div class="block-head"><h2 id="gdpr-title">{_("Privacy and GDPR, in short")}</h2></div>
      <div class="ledger">
        <section class="glass" aria-labelledby="gdpr-a">
          <h3 id="gdpr-a">{_("What stays on the device")}</h3>
          <ul>
            <li>{_("Every document, recording, transcript, script and setting, in each app's own storage.")}</li>
            <li>{_("Speech recognition, speaker identification, reading aloud and voice follow.")}</li>
            <li>{_("No account, so we hold no personal data about your users.")}</li>
            {kids}
          </ul>
        </section>
        <section class="glass" aria-labelledby="gdpr-b">
          <h3 id="gdpr-b">{_("The few services involved")}</h3>
          <ul>
            <li>{_("<strong>Apple and RevenueCat</strong> check which plan the app has.")}</li>
            <li>{_("<strong>Google AdMob and Firebase</strong> show ads and collect usage statistics and crash reports, unless you turn them off with the keys above.")}</li>
            <li>{_("<strong>Hugging Face</strong> serves the speech models Speech to Text downloads once; the download carries the IP address and no audio.")}</li>
          </ul>
        </section>
      </div>
      <p class="more">{_("Visto Apps, the brand of Darius Cirjan, is the publisher and data controller. Each app's policy lists exactly what it collects and which permissions it asks for:")}</p>
      <ul class="plain-links">{privacy_links}</ul>
    </div>
  </section>

  <section class="cta-band" aria-labelledby="contact-title">
    <div class="container">
      <div class="inner glass">
        <h2 id="contact-title">{_("Questions about seats or setup?")}</h2>
        <p class="cta-note">{_("Write to us with the apps, the number of seats and your country.")}</p>
        <div class="cta-row"><a class="btn-ghost" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a></div>
      </div>
    </div>
  </section>
</main>
"""
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "WebPage", "@id": url_for(i18n.cur, path), "url": url_for(i18n.cur, path), "name": o["title"], "description": o["desc"],
           "inLanguage": L()["code"], "publisher": {"@id": "https://vistoapps.com/#org"}},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Sayloud", "item": url_for(i18n.cur, "/")},
              {"@type": "ListItem", "position": 2, "name": o["eyebrow"], "item": url_for(i18n.cur, path)}]}]}
    write(f"{o['slug']}/index.html", head(o["title"], o["desc"], path, ld=(ld,)) + header(k) + body + footer())

# ------------------------------------------------------------------ guides
from guides import guides as guide_copy
import seo_pages
BP = sys.modules[__name__]   # seo_pages renders with this module's head, header, footer and write

def guide_links(app=None):
    items = [g for g in guide_copy() if app is None or g["app"] == app]
    lis = "".join(f'''<li><a class="sibling glass" href="/guides/{g['slug']}/"><img src="/img/{APPS[g['app']]['icon']}-160.webp" alt="" width="56" height="56" loading="lazy"><span><strong>{g['h1']}</strong><span>{g['card']}</span></span></a></li>''' for g in items)
    return f'<ul class="siblings guide-list">{lis}</ul>'

def build_guides_index():
    path = "/guides/"
    gs = guide_copy()
    body = f'''
<main id="main" class="legal-page">
  <h1>{_("Guides")}</h1>
  <p class="lede">{_("Short, honest walkthroughs of the things people do most with Sayloud: listening to documents, turning recordings into text and reading to camera.")}</p>
  {guide_links()}
</main>
'''
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "CollectionPage", "@id": url_for(i18n.cur, path), "url": url_for(i18n.cur, path), "name": _("Sayloud guides"),
           "inLanguage": L()["code"], "publisher": {"@id": "https://vistoapps.com/#org"},
           "hasPart": [{"@type": "HowTo", "name": g["h1"], "url": url_for(i18n.cur, f"/guides/{g['slug']}/")} for g in gs]},
          crumbs([("Sayloud", "/"), (_("Guides"), path)])]}
    write("guides/index.html", head(_("Sayloud guides: listen, transcribe and read to camera on iPhone"),
                                     _("How-to guides for iPhone and iPad: have a PDF read aloud, transcribe a voice memo, make SRT subtitles from a video and use your iPhone as a teleprompter."),
                                     path, ld=(ld,)) + header("guides") + body + footer())

def build_guide(g):
    a = g["app"]
    d = APPS[a]
    path = f"/guides/{g['slug']}/"
    u = url_for(i18n.cur, path)
    needs = "".join(f"<li>{x}</li>" for x in g["needs"])
    steps = "".join(f'<li id="step-{i + 1}"><h3>{name}</h3><p>{text}</p></li>' for i, (name, text) in enumerate(g["steps"]))
    sections = "".join(f'<section class="guide-section"><h2>{h}</h2>{"".join(f"<p>{p}</p>" for p in ps)}</section>' for h, ps in g["sections"])
    others = [x for x in guide_copy() if x["slug"] != g["slug"]]
    more = "".join(f'<li><a href="/guides/{x["slug"]}/">{x["h1"]}</a></li>' for x in others)
    body = f'''
<main id="main" class="legal-page guide-page">
  <nav aria-label="{esc(_("Breadcrumb"))}" class="crumbs"><a href="/guides/">{_("Guides")}</a></nav>
  <div class="page-kicker"><img src="/img/{d['icon']}-160.webp" alt="" width="40" height="40"><p><a href="/{d['slug']}/">{d['name']}</a></p></div>
  <h1>{g['h1']}</h1>
  <p class="lede">{g['intro']}</p>
  <div class="list-card glass"><h2 class="h3">{_("What you need")}</h2><ul>{needs}</ul></div>
  <h2>{_("Step by step")}</h2>
  <ol class="guide-steps">{steps}</ol>
  {sections}
  <section class="cta-band" aria-labelledby="closing-title" style="padding-bottom:0;margin-top:3rem">
    <div class="inner glass">
      <img class="app-icon cta-icon" src="/img/{d['icon']}-160.webp" alt="" width="72" height="72" loading="lazy">
      <h2 id="closing-title">{d['hero']}</h2>
      <div class="cta-row">{store_btn(a, ct=f"web-{g['slug']}-{i18n.cur}" if g.get("ct") else None)}<a class="btn-ghost" href="/{d['slug']}/">{_("About {short}", short=d['short'])}</a></div>
    </div>
  </section>
  {seo_pages.guide_section(BP, g['slug'], a)}
  <section class="guide-section"><h2>{_("More guides")}</h2><ul class="plain-links">{more}</ul></section>
</main>
'''
    howto = {"@context": "https://schema.org", "@type": "HowTo", "@id": f"{u}#howto", "name": g["h1"], "description": g["desc"],
             "inLanguage": L()["code"], "image": f"{SITE}/img/og-{d['icon']}.jpg",
             "tool": [{"@type": "HowToTool", "name": t} for t in g["tools"]],
             "step": [{"@type": "HowToStep", "position": i + 1, "name": name, "text": re.sub(r"<[^>]+>", "", text), "url": f"{u}#step-{i + 1}"}
                      for i, (name, text) in enumerate(g["steps"])]}
    article = {"@context": "https://schema.org", "@graph": [ORG,
               {"@type": "Article", "@id": f"{u}#article", "headline": g["h1"], "description": g["desc"], "inLanguage": L()["code"],
                "datePublished": g.get("published", "2026-12-01"), "dateModified": max(g.get("published", ""), LASTMOD), "mainEntityOfPage": u, "image": f"{SITE}/img/og-{d['icon']}.jpg",
                "author": {"@id": "https://vistoapps.com/#org"}, "publisher": {"@id": "https://vistoapps.com/#org"},
                "about": {"@type": "MobileApplication", "name": d["name"], "url": url_for(i18n.cur, f"/{d['slug']}/"),
                          "operatingSystem": "iOS 18.0 or later", "applicationCategory": "UtilitiesApplication"}},
               crumbs([("Sayloud", "/"), (_("Guides"), "/guides/"), (g["h1"], path)])]}
    write(f"guides/{g['slug']}/index.html",
          head(f"{g['title']} | Sayloud", g["desc"], path, og_image=f"/img/og-{d['icon']}.jpg",
               og_alt=_("{art} Next to it: {name}.", art=d['art_alt'], name=d['name']), ld=(howto, article), a=a,
               langs=g.get("langs", CODES))
          + header("guides") + body + footer())

# ------------------------------------------------------------------ sitemap + llms.txt
def write_sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path, langs in PAGES_BUILT:
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{url_for(c, path)}"/>' for c in langs)
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url_for("en", path)}"/>'
        for c in langs:
            out.append(f"  <url>\n    <loc>{url_for(c, path)}</loc>\n    <lastmod>{LASTMOD_OF.get(path, LASTMOD)}</lastmod>{alts}\n  </url>")
    out.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(out))

LLMS_HEAD = """# Sayloud

> Three apps for iPhone and iPad by Visto Apps (https://vistoapps.com): Sayloud: Text to Speech, Sayloud: Speech to Text and Sayloud: Teleprompter. Each is a separate App Store app, free to download, with no account.

## Sayloud: Text to Speech
Reads PDFs, EPUBs, TXT and RTF files, web pages by link, scanned printed pages and pasted text aloud, highlighting each word. 35 natural voices (American and British English, Spanish from Spain, French and Brazilian Portuguese) run on the device and work offline; other languages use the device's built-in voices. Speed from 0.5x to 4x, sleep timer, custom pronunciations, Lock Screen controls and a Live Activity, Home and Lock Screen widgets, Siri and Shortcuts, a library with folders, and reading themes including OpenDyslexic. Free with ads, four natural voices (two English, one Spanish, one Brazilian Portuguese), two audio downloads with subtitles and the first 3 pages of each scan; a plan removes ads and adds all natural voices, unlimited audio downloads and voiceovers with subtitles and unlimited scan pages. Coming soon to the App Store.

## Sayloud: Speech to Text
Live transcription and audio or video file transcription on the device (Apple speech recognition, plus an on-device speech model downloaded once for files), with automatic language detection for files. Speaker identification on the device (with a plan), a custom dictionary, find and replace, folders and a calendar, title, summary, key points and clean up with Apple Intelligence where available. Export as plain text, text in paragraphs, PDF, SRT or WebVTT, and the audio as M4A or WAV; recordings keep their audio on the device unless set to delete it after transcription. Apple Watch app, widgets, a Control Center control and a share extension. Free with ads, 10 minutes of transcription a month and files up to 10 minutes; a plan removes ads and limits, with files up to 3 hours and speaker identification. App Store: https://apps.apple.com/app/id6840684756

## Sayloud: Teleprompter
A teleprompter whose script follows your voice (on-device speech recognition) or scrolls at a set pace, with recording from the front camera saved to Photos, a countdown, mirroring for prompter glass, a reading line, text size, a scripts library and keyboard control. Free with ads and two sessions a month, voice follow and Full HD recording included; a plan removes ads and the session limit and records in 4K on supported devices. App Store: https://apps.apple.com/app/id6840685000

Plans in each app: weekly, monthly or yearly subscription, or a one-time lifetime purchase. The weekly, monthly and yearly subscriptions start with a 7-day free trial for eligible Apple Accounts; the lifetime purchase has no trial. A plan applies only to the app it was bought in. All three need iOS 18 or later. Each app has its own Support page, Privacy Policy and Terms of Use. On the Home Screen the apps are called Sayloud TTS, Sayloud STT and Sayloud Cue.

## For organizations
Organizations buy seats of the three apps through Apple Business Manager or Apple School Manager and assign them with their MDM. Volume discounts from 11 seats; education pricing for verified schools. Managed app configuration (AppConfig) keys, both Boolean: disableAds (no ads, no consent form, no tracking prompt) and disableAnalytics (no analytics or crash reports leave the device).

## Pages
- [Sayloud for Business](https://sayloudapp.com/business/)
- [Sayloud for Education](https://sayloudapp.com/education/)
- [Home](https://sayloudapp.com/)
- [Sayloud: Text to Speech](https://sayloudapp.com/text-to-speech/)
- [Sayloud: Speech to Text](https://sayloudapp.com/speech-to-text/)
- [Sayloud: Teleprompter](https://sayloudapp.com/teleprompter/)
- [Support chooser, all three apps](https://sayloudapp.com/support.html)
- [Sayloud: Text to Speech Support](https://sayloudapp.com/text-to-speech/support/)
- [Sayloud: Text to Speech Privacy Policy](https://sayloudapp.com/text-to-speech/privacy/)
- [Sayloud: Text to Speech Terms of Use](https://sayloudapp.com/text-to-speech/terms/)
- [Sayloud: Speech to Text Support](https://sayloudapp.com/speech-to-text/support/)
- [Sayloud: Speech to Text Privacy Policy](https://sayloudapp.com/speech-to-text/privacy/)
- [Sayloud: Speech to Text Terms of Use](https://sayloudapp.com/speech-to-text/terms/)
- [Sayloud: Teleprompter Support](https://sayloudapp.com/teleprompter/support/)
- [Sayloud: Teleprompter Privacy Policy](https://sayloudapp.com/teleprompter/privacy/)
- [Sayloud: Teleprompter Terms of Use](https://sayloudapp.com/teleprompter/terms/)
- [Privacy Policy chooser, all three apps](https://sayloudapp.com/privacy.html)
- [Terms of Use chooser, all three apps](https://sayloudapp.com/terms.html)
- [Visto Apps, the studio](https://vistoapps.com)
"""

def write_llms():
    i18n.set_lang("en")
    define_copy()
    gs = "".join(f"- [{g['h1']}]({SITE}/guides/{g['slug']}/): {g['desc']}"
                 + (f" (only in {', '.join(INFO[c]['autonym'] for c in g['langs'])})" if "langs" in g else "") + "\n"
                 for g in guide_copy())
    langs = ", ".join(f"{INFO[c]['autonym']} ({SITE}{folder(c)}/)" for c in CODES if c != "en")
    text = (LLMS_HEAD + f"\n## Guides\n- [All guides]({SITE}/guides/)\n" + gs +
            f"\n## Languages\nEvery page, except the guides marked with their languages and the topic pages listed above, is also available in 46 other languages, under a language folder with the same paths "
            f"(for example {SITE}/de/speech-to-text/). Home pages: {langs}.\n" + seo_pages.llms_section(BP))
    (ROOT / "llms.txt").write_text(text)

# ------------------------------------------------------------------ main
def build_all():
    define_copy()
    build_index()
    for a in ORDER: build_app(a)
    for a in ORDER: build_app_support(a)
    build_support()
    build_org("business")
    build_org("education")
    for a in ORDER:
        build_app_legal(a, "privacy")
        build_app_legal(a, "terms")
    build_chooser("privacy")
    build_chooser("terms")
    build_guides_index()
    for g in guide_copy(): build_guide(g)
    seo_pages.build_all(BP)
    if i18n.cur == "en":
        build_404()

if __name__ == "__main__":
    only = sys.argv[1:]   # optional language codes; English always builds first (it writes the catalog)
    i18n.set_lang("en")
    build_all()
    i18n.write_catalog()
    targets = [c for c in CODES if c != "en" and (not only or c in only)]
    built = []
    for code in targets:
        if not (ROOT / "tools" / "i18n" / f"{code}.json").exists():
            print(f"skip {code}: no tools/i18n/{code}.json yet")
            continue
        built.append(code)
        i18n.set_lang(code)
        build_all()
    write_sitemap()
    write_llms()
    miss = i18n.missing()
    if miss:
        by = {}
        for c, k in miss: by.setdefault(c, set()).add(k)
        for c, ks in by.items(): print(f"MISSING {c}: {len(ks)} strings, e.g. {sorted(ks)[:3]}")
        sys.exit(1)
    print(f"built {len(PAGES_BUILT)} pages in English and in {len(built)} other languages")
