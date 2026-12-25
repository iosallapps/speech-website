#!/usr/bin/env python3
"""Checks translation catalogs against the English one: python3 tools/check_i18n.py [code ...] [--parts DIR] [--write]

With --parts DIR, the catalog is assembled from DIR/part-*.json (and then DIR/qa*.json, later files win) instead of
tools/i18n/<code>.json; --write then saves the assembled catalog to tools/i18n/<code>.json if it has no errors.
Errors: a missing key, a placeholder or HTML tag that differs from English, a number from English that is missing,
an em dash or a dash between phrases, the words Pro, Premium or Unlock. Warnings: text left identical to English,
Latin words left in a non-Latin script."""
import json, re, sys
from pathlib import Path

DIR = Path(__file__).resolve().parent / "i18n"
EN = json.loads((DIR / "en.json").read_text())
SCOPED = json.loads((DIR / "langs.json").read_text())  # key -> the only languages whose pages use it
NON_LATIN = {"ar", "bn", "el", "gu", "he", "hi", "ja", "kn", "ko", "ml", "mr", "or", "pa", "ru", "ta", "te", "th", "uk", "ur",
             "zh-Hans", "zh-Hant"}
KEEP = set("""Sayloud Visto Apps Apple iPhone iPad iOS Watch App Store AdMob Google Firebase Crashlytics RevenueCat Hugging Face
Whisper Kokoro-82M GDPR IDFA IAB TCF PDF PDFs EPUB EPUBs TXT RTF SRT WebVTT M4A WAV MOV MP4 M4V ZIP MDM AppConfig OpenDyslexic
Siri Intelligence Business Manager School Manager GitHub Pages HTTPS WatchConnectivity Darius Cirjan ANSPDCP ANPC OUG
Autoritatea Națională Supraveghere Prelucrării Datelor Caracter Personal Ireland Ltd LLC Inc USA Distribution International
Analytics User Messaging Platform Transparency Framework Consent Privacy Data EU-U.S. Boolean disableAds disableAnalytics
TTS STT Cue Full HD 4K Live Activity Shortcuts Spoken Content Control Center Lock Screen Home Screen Account
sayloudapp.com vistoapps.com reportaproblem.apple.com dataprotection.ro edpb.europa.eu anpc.ro iosallapps icloud.com
FLAC watchOS Teleprompter Prompter Standard Licensed Application End License Agreement Media Services Terms OS ID Mail Files Photos""".split())
PH = re.compile(r"\{[a-z_]+\}")
TAG = re.compile(r"<(/?)([a-z0-9]+)((?:\s+[a-z-]+=\"[^\"]*\")*)\s*/?>")
NUM = re.compile(r"\d+(?:[.,]\d+)*")
DASH = re.compile(r"—|――|——| – | - |\s–\s|\s-\s")
BANNED = [(re.compile(r"(?i)premium"), "Premium"), (re.compile(r"(?i)unlock"), "Unlock"), (re.compile(r"(?i)e[i]ghtpoint|tud[o]soiu|\bvl[a]d\b"), "a forbidden name")]
PRO = re.compile(r"(?<![\w-])Pro(?![\w-])")
PRO_START = re.compile(r"(?:^|[.!?:>]\s*)Pro(?![\w-])")  # Czech and Slovak "pro" means "for"; a capitalised one still reads as a tier name


def tags(s):
    out = []
    for close, name, attrs in TAG.findall(s):
        href = re.search(r'href="([^"]*)"', attrs)
        cls = re.search(r'class="([^"]*)"', attrs)
        out.append((close, name, href[1] if href else "", cls[1] if cls else ""))
    return sorted(out)


def assemble(code, parts):
    cat = {}
    if parts:
        d = Path(parts)
        files = sorted(d.glob("part-*.json")) + sorted(d.glob("qa*.json"))
        for f in files:
            cat.update(json.loads(f.read_text()))
    else:
        cat = json.loads((DIR / f"{code}.json").read_text())
    return cat


def check(code, cat):
    errors, warns = [], []
    for key, en in EN.items():
        if key in SCOPED and code not in SCOPED[key]:
            continue
        t = cat.get(key)
        if not t:
            errors.append(f"missing: {key[:80]}")
            continue
        if sorted(PH.findall(t)) != sorted(PH.findall(en)):
            errors.append(f"placeholders differ: {key[:70]} -> {PH.findall(t)}")
        if tags(t) != tags(en):
            errors.append(f"HTML tags differ: {key[:70]}")
        en_nums = NUM.findall(re.sub(r"<[^>]+>|\{[a-z_]+\}", "", en))
        tr_text = re.sub(r"<[^>]+>|\{[a-z_]+\}", "", t)
        for n in en_nums:
            if n == "2" and code in ("ar", "he"):
                continue  # the dual form (ساعتين, שעתיים) carries the number
            if n not in tr_text and n.replace(",", "") not in tr_text.replace(",", "").replace(".", "").replace(" ", "").replace(" ", "") \
                    and n.replace(".", ",") not in tr_text:
                errors.append(f"number {n} missing: {key[:70]}")
        if DASH.search(t):
            errors.append(f"dash between phrases: {t[:90]}")
        for rx, word in BANNED:
            if rx.search(t) and not rx.search(en):
                errors.append(f"{word}: {t[:90]}")
        if (PRO_START if code in ("cs", "sk") else PRO).search(t):
            errors.append(f"Pro: {t[:90]}")
        plain = re.sub(r"<[^>]+>|\{[a-z_]+\}", " ", en)
        if t == en and len(re.findall(r"[A-Za-z]{3,}", plain)) >= 3 and not all(w in KEEP for w in re.findall(r"[A-Za-z][\w.-]*", plain)):
            warns.append(f"same as English: {en[:80]}")
        if code in NON_LATIN:
            text = re.sub(r"<[^>]+>|\{[a-z_]+\}|https?://\S+|\S+@\S+", " ", t)
            latin = [w for w in re.findall(r"[A-Za-z][A-Za-z.-]{3,}", text) if w.strip(".-") not in KEEP]
            if latin:
                warns.append(f"Latin words {latin[:4]}: {key[:60]}")
    extra = [k for k in cat if k not in EN]
    if extra:
        warns.append(f"{len(extra)} keys not in English (ignored), e.g. {extra[:2]}")
    return errors, warns


def main():
    args = sys.argv[1:]
    parts = None
    if "--parts" in args:
        i = args.index("--parts"); parts = args[i + 1]; del args[i:i + 2]
    do_write = "--write" in args
    args = [a for a in args if a != "--write"]
    codes = args or sorted(p.stem for p in DIR.glob("*.json") if p.stem not in ("en", "names", "langs"))
    bad = 0
    for code in codes:
        cat = assemble(code, parts)
        errors, warns = check(code, cat)
        print(f"{code}: {len(cat)} strings, {len(errors)} errors, {len(warns)} warnings")
        for e in errors[:60]: print("  ERROR", e)
        for w in warns[:40]: print("  warn ", w)
        if errors:
            bad += 1
        elif do_write:
            out = {k: cat[k] for k in EN if k in cat}
            (DIR / f"{code}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
            print(f"  wrote tools/i18n/{code}.json")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
