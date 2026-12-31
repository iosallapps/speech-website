#!/usr/bin/env python3
"""Checks the built site, reading only the HTML files and sitemap.xml: python3 tools/check_site.py

For every page in every language: lang and dir, a title and description unique within the language, a self canonical,
a reciprocal hreflang cluster of every language the page exists in, no English sentence from the English twin page left in a translation, no em
dash or dash between phrases, no Pro/Premium/Unlock, valid JSON-LD in the page's language, and every internal link and
asset pointing at a file that exists. Then sitemap.xml: valid XML that lists every page with its alternates.
Prints a summary per language and every failure; exits 1 on any failure."""
import json, re, sys, html
from pathlib import Path
from collections import defaultdict
import xml.etree.ElementTree as ET
sys.path.insert(0, str(Path(__file__).resolve().parent))
from seo.registry import PATHS as SEO_PATHS

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://sayloudapp.com"
RTL = {"ar", "he", "ur"}
SKIP_DIRS = {"tools", "assets", "img", ".git", "node_modules"}
FORBIDDEN_NAMES = re.compile(r"(?i)e[i]ghtpoint|tud[o]soiu|\bvl[a]d\b")

fails = []
def fail(page, msg): fails.append(f"{page}: {msg}")

def page_files():
    out = []
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT)
        if rel.parts[0] in SKIP_DIRS or rel.name.startswith(("google", "naver")):
            continue
        out.append(rel)
    return sorted(out)

def url_path(rel):
    s = "/" + str(rel)
    return s[:-len("index.html")] if s.endswith("index.html") else s

def attr(tag_html, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag_html)
    return html.unescape(m[1]) if m else None

def visible_text(doc):
    body = doc.split("<body", 1)[-1]
    body = re.sub(r"(?s)<script.*?</script>|<style.*?</style>|<pre.*?</pre>|<code>.*?</code>", " ", body)
    body = re.sub(r'(?s)<details class="lang-menu">.*?</details>', " ", body)
    return [html.unescape(t).strip() for t in re.split(r"<[^>]+>", body) if t.strip()]

def segments(texts):
    """Sentences of four or more words, for spotting English left in a translation."""
    out = set()
    for t in texts:
        for s in re.split(r"(?<=[.!?:])\s+", t):
            s = s.strip()
            if len(re.findall(r"[A-Za-z]{2,}", s)) >= 4:
                out.add(s)
    return out

BRAND_OK = re.compile(r"^(Tracking \(App Tracking Transparency\)|Sayloud|Visto Apps|Google|Apple|Firebase|RevenueCat|Hugging Face|Autoritatea|Directive|Kokoro|Apple Standard|Apple Media)")

def main():
    files = page_files()
    pages = {}
    for rel in files:
        doc = (ROOT / rel).read_text()
        first = rel.parts[0] if len(rel.parts) > 1 else ""
        pages[rel] = doc
    # language folders are those whose index.html declares a lang different from en
    lang_of_folder = {}
    for rel, doc in pages.items():
        if len(rel.parts) == 2 and rel.name == "index.html":
            lang = attr(re.search(r"<html[^>]*>", doc)[0], "lang")
            if lang and lang != "en":
                lang_of_folder[rel.parts[0]] = lang
    by_lang = defaultdict(list)
    titles, descs = defaultdict(dict), defaultdict(dict)
    clusters = {}
    en_text = {}
    for rel, doc in pages.items():
        folder = rel.parts[0] if rel.parts[0] in lang_of_folder else ""
        code = lang_of_folder.get(folder, "en")
        by_lang[code].append(rel)
        tag = re.search(r"<html[^>]*>", doc)[0]
        if attr(tag, "lang") != code:
            fail(rel, f"lang {attr(tag, 'lang')} != {code}")
        want_dir = "rtl" if code in RTL else None
        if attr(tag, "dir") != want_dir:
            fail(rel, f"dir {attr(tag, 'dir')} != {want_dir}")
        noindex = 'content="noindex"' in doc
        title = re.search(r"<title>(.*?)</title>", doc)
        desc = re.search(r'<meta name="description" content="([^"]*)"', doc)
        if not title or not title[1].strip(): fail(rel, "no title")
        if not desc or not desc[1].strip(): fail(rel, "no description")
        if not noindex:
            if title and title[1] in titles[code]: fail(rel, f"title duplicates {titles[code][title[1]]}")
            if desc and desc[1] in descs[code]: fail(rel, f"description duplicates {descs[code][desc[1]]}")
            if title: titles[code][title[1]] = rel
            if desc: descs[code][desc[1]] = rel
            canon = re.search(r'<link rel="canonical" href="([^"]+)"', doc)
            if not canon or canon[1] != SITE + url_path(rel):
                fail(rel, f"canonical {canon[1] if canon else None} != {SITE + url_path(rel)}")
            alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', doc))
            clusters[rel] = alts
            if alts.get(code) != SITE + url_path(rel):
                fail(rel, "hreflang cluster does not include the page itself")
        # JSON-LD
        for block in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', doc):
            try:
                data = json.loads(block)
            except ValueError as e:
                fail(rel, f"JSON-LD invalid: {e}")
                continue
            for lang in re.findall(r'"inLanguage": "([^"]+)"', block):
                if lang != code: fail(rel, f"JSON-LD inLanguage {lang} != {code}")
        # text rules
        text = visible_text(doc)
        meta = " ".join(html.unescape(x) for x in re.findall(r'(?:content|alt|aria-label|title)="([^"]*)"', doc))
        ld = " ".join(re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', doc))
        alltext = " ".join(text) + " " + meta + " " + ld + " " + (title[1] if title else "")
        if re.search(r"—|――| – | - ", alltext):
            m = re.search(r".{0,40}(?:—|――| – | - ).{0,40}", alltext)
            fail(rel, f"dash between phrases: {m[0]!r}")
        pro = r"(?:^|[.!?:]\s+)Pro(?![\w-])" if code in ("cs", "sk") else r"(?<![\w-])Pro(?![\w-])"  # cs/sk "pro" = "for"
        if any(re.search(pro, t) for t in text + [title[1] if title else ""]): fail(rel, "the word Pro")
        if re.search(r"(?i)premium|unlock", alltext): fail(rel, "Premium or Unlock")
        if FORBIDDEN_NAMES.search(doc): fail(rel, "a forbidden name")
        if "@@" in doc: fail(rel, "unreplaced @@ link marker")
        # links and assets
        for ref in re.findall(r'(?:href|src)="(/[^"]*)"', doc) + [u.split()[0] for s in re.findall(r'srcset="([^"]+)"', doc) for u in s.split(",")]:
            path = ref.split("#")[0].split("?")[0]
            if not path.startswith("/"):
                continue
            target = ROOT / path.lstrip("/")
            if path.endswith("/"): target = target / "index.html"
            if not target.exists(): fail(rel, f"broken link {ref}")
        if code == "en":
            en_text[url_path(rel)] = segments(text)
    # English left in translations: any 4+ word sentence of the English twin page, except brand lines
    for code, rels in by_lang.items():
        if code == "en": continue
        prefix = "/" + [f for f, c in lang_of_folder.items() if c == code][0]
        for rel in rels:
            twin = url_path(rel)[len(prefix):]
            left = [s for s in segments(visible_text(pages[rel])) & en_text.get(twin, set()) if not BRAND_OK.match(s)]
            if left: fail(rel, f"English left: {left[:3]}")
    # hreflang reciprocity and completeness: every language the page exists in, plus x-default
    prefix_of = {c: "/" + f for f, c in lang_of_folder.items()}
    def twin(rel, code): return url_path(rel)[len(prefix_of.get(code, "")):]
    langs_of = defaultdict(set)
    for code, rels in by_lang.items():
        for rel in rels:
            if rel in clusters: langs_of[twin(rel, code)].add(code)
    want_n = {}
    for code, rels in by_lang.items():
        for rel in rels:
            if rel in clusters:  # only guides (guides.py STT_WAVE1) and topic pages (seo/registry.py) may exist in fewer languages
                t = twin(rel, code)
                fewer = (t.startswith("/guides/") and t != "/guides/") or t in SEO_PATHS
                want_n[SITE + url_path(rel)] = (len(langs_of[t]) if fewer else len(by_lang)) + 1
    for rel, alts in clusters.items():
        if len(alts) != want_n[SITE + url_path(rel)] or "x-default" not in alts:
            fail(rel, f"hreflang cluster has {len(alts)} entries, want {want_n[SITE + url_path(rel)]}")
        for lang, href in alts.items():
            other = Path(href[len(SITE) + 1:] + ("index.html" if href.endswith("/") else ""))
            if other not in clusters:
                fail(rel, f"hreflang {lang} points to a missing or unindexed page {href}")
            elif clusters[other] != alts:
                fail(rel, f"hreflang not reciprocal with {other}")
    # sitemap
    try:
        tree = ET.parse(ROOT / "sitemap.xml")
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
        locs = {}
        for u in tree.getroot().findall("s:url", ns):
            locs[u.find("s:loc", ns).text] = len(u.findall("x:link", ns))
        want = {SITE + url_path(r) for r in clusters}
        if set(locs) != want:
            fail("sitemap.xml", f"{len(want - set(locs))} pages missing, {len(set(locs) - want)} extra")
        bad_alts = [l for l, n in locs.items() if n != want_n.get(l)]
        if bad_alts: fail("sitemap.xml", f"{len(bad_alts)} urls without a full alternate set")
        print(f"sitemap.xml: valid XML, {len(locs)} urls")
    except ET.ParseError as e:
        fail("sitemap.xml", f"invalid XML: {e}")
    for code in sorted(by_lang, key=lambda c: (c != "en", c)):
        n_fail = sum(1 for f in fails if any(f.startswith(str(r) + ":") for r in by_lang[code]))
        print(f"{code:8} {len(by_lang[code]):3} pages  {'OK' if not n_fail else str(n_fail) + ' failures'}")
    print(f"{len(pages)} pages in {len(by_lang)} languages, {len(fails)} failures")
    for f in fails[:200]: print("FAIL", f)
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
