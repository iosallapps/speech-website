#!/usr/bin/env python3
"""Checks the topic pages' content files: python3 tools/seo/check_seo.py [code ...]

English: every registry page has a file, words in the page body (lede, blocks, FAQ) between MIN and MAX (hubs and
language pages are allowed fewer), no two pages sharing more than MAX_SHARED of their 6-word phrases, the copy rules
(no em dash or dash between phrases, no Pro, Premium or Unlock, no free-plan minute counts).
Other languages: the same keys, blocks, list lengths, tags and placeholders as English, and the copy rules.
Exits 1 on any failure."""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from seo import registry as R

DIR = Path(__file__).resolve().parent / "content"
MIN, MAX, MIN_HUB = 400, 1000, 150
MAX_SHARED = 0.35
DASH = re.compile(r"—|–| - ")
BANNED = re.compile(r"(?<![\w-])Pro(?![\w-])|(?i:premium|unlock)")
MINUTES_FREE = re.compile(r"(?i)\b\d+\s+(?:free\s+)?minutes?\b[^.]*\bfree\b|\bfree\b[^.]*\b\d+\s+minutes?\b")
TAG = re.compile(r"<[^>]+>")


def strings(x):
    if isinstance(x, dict):
        for k, v in x.items():
            if k != "type":
                yield from strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)
    else:
        yield x


def body_words(c):
    parts = [c["lede"]] + list(strings(c["blocks"])) + list(strings(c.get("faq", [])))
    return re.findall(r"[\w']+", TAG.sub(" ", " ".join(parts)))


def shingles(words, n=6):
    w = [x.lower() for x in words]
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def rules(code, pid, c, fails):
    for s in strings(c):
        if DASH.search(s): fails.append(f"{code}/{pid}: dash between phrases: {s[:80]}")
        if BANNED.search(s): fails.append(f"{code}/{pid}: Pro, Premium or Unlock: {s[:80]}")
        if MINUTES_FREE.search(TAG.sub(" ", s)): fails.append(f"{code}/{pid}: a free minute count: {s[:80]}")


def main():
    from seo_pages import shape
    fails, sh, counts = [], {}, {}
    for p in R.PAGES:
        f = DIR / "en" / f"{p['id']}.json"
        if not f.exists():
            fails.append(f"en/{p['id']}: no content file"); continue
        c = json.loads(f.read_text())
        rules("en", p["id"], c, fails)
        n = len(body_words(c))
        counts[p["id"]] = n
        low = MIN_HUB if p["kind"] == "hub" else MIN
        if not low <= n <= MAX: fails.append(f"en/{p['id']}: {n} words, want {low} to {MAX}")
        sh[p["id"]] = shingles(body_words(c))
        live = [r for r in p["related"] if r in R.ACTIVE] + p["guides"]
        if len(live) < 3: fails.append(f"en/{p['id']}: {len(live)} live related pages, want 3 or more")
    ids = list(sh)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if not sh[a] or not sh[b]: continue
            shared = len(sh[a] & sh[b]) / min(len(sh[a]), len(sh[b]))
            if shared > MAX_SHARED: fails.append(f"en/{a} and {b} share {shared:.0%} of their phrases")
    codes = sys.argv[1:] or sorted(d.name for d in DIR.iterdir() if d.is_dir() and d.name != "en")
    for code in codes:
        for f in sorted((DIR / code).glob("*.json")):
            pid = f.stem
            en = json.loads((DIR / "en" / f.name).read_text())
            c = json.loads(f.read_text())
            if shape(en) != shape(c): fails.append(f"{code}/{pid}: keys, blocks, tags or placeholders differ from English")
            rules(code, pid, c, fails)
    print(f"{len(counts)} English pages, {sum(counts.values())} words, median {sorted(counts.values())[len(counts) // 2] if counts else 0}")
    for x in fails: print("FAIL", x)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
