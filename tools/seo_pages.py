"""Topic pages (tools/seo/registry.py) rendered with the site's own head, header, footer and styles.

build_pages.py calls build_all(bp) once per language with itself as bp, so these pages share head(), header(), footer(),
write(), the store button, the sitemap and llms.txt. A page is built in a language only when
tools/seo/content/<lang>/<id>.json exists; tools/seo/content/<lang>/_ui.json holds the few labels every page uses.

Content file format (English is the source; a translation keeps every key, block and list length, and translates the
string values only; HTML tags and {placeholders} stay as they are):
  title, desc, h1, lede, card (one line for lists and hubs), blocks: [...], faq: [[question, answer], ...]
  block types: {"type": "p", "h": heading, "p": [paragraph, ...]}
               {"type": "list", "h": heading, "intro": optional, "items": [item, ...]}
               {"type": "steps", "h": heading, "items": [[step name, step text], ...]}
               {"type": "table", "h": heading, "head": [cell, ...], "rows": [[cell, ...], ...], "note": optional}
               {"type": "children"} (a hub's pages) and {"type": "glance"} (price and rating of the compared apps)"""
import json, re
from pathlib import Path
from seo import registry as R
import i18n_core as i18n

CONTENT = Path(__file__).resolve().parent / "seo" / "content"
COMP = json.loads((Path(__file__).resolve().parent / "seo" / "competitors.json").read_text())
TEXT_KEYS = ("title", "desc", "h1", "lede", "card")

_cache = {}


def content(pid, code):
    key = (pid, code)
    if key not in _cache:
        f = CONTENT / code / f"{pid}.json"
        _cache[key] = json.loads(f.read_text()) if f.exists() else None
    return _cache[key]


def ui(code=None):
    return content("_ui", code or i18n.cur)


def langs_of(pid):
    """The languages a page exists in, English first, in the site's order."""
    return [c for c in i18n.CODES if (CONTENT / c / f"{pid}.json").exists()]


def here(pid):
    return (pid == "_ui" or pid in R.ACTIVE) and content(pid, i18n.cur) is not None


TAG = re.compile(r"<[^>]+>")
PH = re.compile(r"\{[a-z_]+\}")


def shape(x):
    """The structure a translation must keep: keys, block types, list lengths, tags and placeholders."""
    if isinstance(x, dict):
        return {k: (v if k == "type" else shape(v)) for k, v in x.items()}
    if isinstance(x, list):
        return [shape(v) for v in x]
    return (tuple(sorted(TAG.findall(x))), tuple(sorted(PH.findall(x))))


def validate(pid, code):
    en, tr = content(pid, "en"), content(pid, code)
    if shape(en) != shape(tr):
        raise SystemExit(f"tools/seo/content/{code}/{pid}.json does not match the English file's keys, blocks, tags or placeholders")


def U(key, **values):
    text = ui()[key]
    for k, v in values.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def number(n, decimals=0):
    """In the page language's separators (_ui: thousands, decimal)."""
    s = f"{n:,.{decimals}f}"
    return s.replace(",", "\0").replace(".", U("decimal")).replace("\0", U("thousands"))


# ------------------------------------------------------------------ pieces
def listing_url(cid):
    return f"https://apps.apple.com/us/app/id{COMP['apps'][cid]['store_id']}"


def page_link(pid):
    p = R.BY_ID[pid]
    return f'<a href="{p["path"]}">{content(pid, i18n.cur)["h1"]}</a>'


def guide_items(bp, slugs):
    out = []
    for g in bp.guide_copy():
        if g["slug"] in slugs and i18n.cur in g.get("langs", i18n.CODES):
            out.append(f'<li><a href="/guides/{g["slug"]}/">{g["h1"]}</a></li>')
    return out


def child_ids(pid):
    return [p["id"] for p in R.PAGES if p["parent"] == pid and here(p["id"])]


def children_html(bp, pid):
    lis = ""
    for cid in child_ids(pid):
        p, c = R.BY_ID[cid], content(cid, i18n.cur)
        icon = bp.APPS[p["app"]]["icon"] if p["app"] else "stt"
        lis += (f'<li><a class="sibling glass" href="{p["path"]}"><img src="/img/{icon}-160.webp" alt="" width="56" height="56" loading="lazy">'
                f'<span><strong>{c["h1"]}</strong><span>{c["card"]}</span></span></a></li>')
    return f'<ul class="siblings guide-list">{lis}</ul>'


def glance_html(p):
    rows = ""
    for cid in p["competitors"]:
        a = COMP["apps"][cid]
        price = U("price_free") if not a["price_usd"] else U("price_paid", price="$" + number(a["price_usd"], 2))
        rating = U("rating", rating=number(a["rating"], 1), count=number(a["rating_count"]))
        rows += (f'<tr><th scope="row">{a["name"]}</th><td>{a["developer"]}</td><td>{price}</td><td>{rating}</td></tr>')
    return (f'<h2>{U("glance_h")}</h2><div class="table-wrap"><table class="legal-table"><thead><tr><th scope="col">{U("col_app")}</th>'
            f'<th scope="col">{U("col_developer")}</th><th scope="col">{U("col_price")}</th><th scope="col">{U("col_rating")}</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="cta-note">{U("glance_note")}</p>')


def sources_html(p):
    lis = "".join(f'<li>{COMP["apps"][cid]["name"]}: <a href="{listing_url(cid)}" rel="noopener">{U("source_listing")}</a>, '
                  f'<a href="{COMP["apps"][cid]["site"]}" rel="noopener nofollow">{U("source_site")}</a></li>' for cid in p["competitors"])
    return (f'<section class="guide-section"><h2>{U("sources_h")}</h2><p>{U("sources_intro")}</p><ul>{lis}</ul>'
            f'<p>{U("disclaimer")}</p></section>')


def block_html(bp, p, b):
    t = b["type"]
    if t == "children":
        return children_html(bp, p["id"]) if child_ids(p["id"]) else ""
    if t == "glance":
        return glance_html(p)
    h = f'<h2>{b["h"]}</h2>' if b.get("h") else ""
    if t == "p":
        return f'<section class="guide-section">{h}{"".join(f"<p>{x}</p>" for x in b["p"])}</section>'
    if t == "list":
        intro = f'<p>{b["intro"]}</p>' if b.get("intro") else ""
        return f'<section class="guide-section">{h}{intro}<ul>{"".join(f"<li>{x}</li>" for x in b["items"])}</ul></section>'
    if t == "steps":
        steps = "".join(f'<li id="step-{i + 1}"><h3>{n}</h3><p>{x}</p></li>' for i, (n, x) in enumerate(b["items"]))
        return f'{h}<ol class="guide-steps">{steps}</ol>'
    if t == "table":
        head = "".join(f'<th scope="col">{x}</th>' for x in b["head"])
        rows = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in b["rows"])
        note = f'<p class="cta-note">{b["note"]}</p>' if b.get("note") else ""
        return f'{h}<div class="table-wrap"><table class="legal-table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>{note}'
    raise SystemExit(f"{p['id']}: unknown block type {t}")


def trail(bp, p):
    """(name, path) from the app overview down to this page."""
    items = []
    if p["app"]:
        items.append((bp.APPS[p["app"]]["short"], R.APP_ROOT[p["app"]]))
    chain, q = [], p
    while q["parent"]:
        q = R.BY_ID[q["parent"]]
        chain.insert(0, q)
    items += [(content(x["id"], i18n.cur)["h1"] if x["id"] != "blog" else U("blog"), x["path"]) for x in chain]
    return items


# ------------------------------------------------------------------ page
def build_page(bp, p):
    pid, code = p["id"], i18n.cur
    c = content(pid, code)
    if code != "en":
        validate(pid, code)
    a = p["app"]
    d = bp.APPS[a] if a else None
    path, u = p["path"], bp.url_for(code, p["path"])
    langs = langs_of(pid)
    crumbs_items = trail(bp, p)
    crumb_nav = '<span aria-hidden="true"> › </span>'.join(f'<a href="{x}">{n}</a>' for n, x in crumbs_items)
    kicker = (f'<div class="page-kicker"><img src="/img/{d["icon"]}-160.webp" alt="" width="40" height="40">'
              f'<p><a href="/{d["slug"]}/">{d["name"]}</a></p></div>') if d else ""
    asof = f'<p class="last-updated">{U("checked_on")}</p>' if p["competitors"] else ""
    soon = f'<p class="cta-note">{U("soon", name=d["name"])}</p>' if d and not d["live"] else ""
    blocks = "".join(block_html(bp, p, b) for b in c["blocks"])
    if p["kind"] == "hub" and child_ids(pid) and not any(b["type"] == "children" for b in c["blocks"]):
        blocks += children_html(bp, pid)
    faq = f'<section class="guide-section"><h2>{U("faq_h")}</h2>{bp.faq_html(c["faq"])}</section>' if c.get("faq") else ""
    sources = sources_html(p) if p["competitors"] else (f'<p class="cta-note">{U("disclaimer")}</p>' if p["id"].endswith("alternatives") else "")
    related = [f"<li>{page_link(r)}</li>" for r in p["related"] if here(r)] + guide_items(bp, p["guides"])
    rel = f'<section class="guide-section"><h2>{U("related_h")}</h2><ul class="plain-links">{"".join(related)}</ul></section>' if related else ""
    if d:
        cta = f'''<section class="cta-band" aria-labelledby="closing-title" style="padding-bottom:0;margin-top:3rem">
    <div class="inner glass">
      <img class="app-icon cta-icon" src="/img/{d['icon']}-160.webp" alt="" width="72" height="72" loading="lazy">
      <h2 id="closing-title">{d['hero']}</h2>
      <p class="cta-note">{U("free_to_try")}</p>
      <div class="cta-row">{bp.store_btn(a, ct=f"web-{p.get('ct', pid)}-{code}")}<a class="btn-ghost" href="/{d['slug']}/">{U("about", short=d['short'])}</a></div>
    </div>
  </section>'''
    else:
        cta = ""
    body = f'''
<main id="main" class="legal-page guide-page">
  {f'<nav aria-label="{bp.esc(U("breadcrumb"))}" class="crumbs">{crumb_nav}</nav>' if crumb_nav else ""}
  {kicker}
  <h1>{c['h1']}</h1>
  {asof}<p class="lede">{c['lede']}</p>
  {soon}{blocks}
  {faq}
  {sources}
  {cta}
  {rel}
</main>
'''
    org = {"@id": "https://vistoapps.com/#org"}
    image = f"{bp.SITE}/img/og-{d['icon']}.jpg" if d else f"{bp.SITE}/img/og-sayloud.jpg"
    graph = [bp.ORG]
    plain = lambda s: re.sub(r"<[^>]+>", "", s)
    if p["kind"] == "hub":
        graph.append({"@type": "CollectionPage", "@id": u, "url": u, "name": c["h1"], "description": c["desc"], "inLanguage": code,
                      "publisher": org, "hasPart": [{"@type": "WebPage", "name": content(x, code)["h1"], "url": bp.url_for(code, R.BY_ID[x]["path"])}
                                                    for x in child_ids(pid)]})
    else:
        art = {"@type": "Article", "@id": f"{u}#article", "headline": c["h1"], "description": c["desc"], "inLanguage": code,
               "datePublished": R.PUBLISHED, "dateModified": p.get("modified", R.PUBLISHED), "mainEntityOfPage": u, "image": image,
               "author": org, "publisher": org}
        if d:
            app = {"@type": "MobileApplication", "name": d["name"], "url": bp.url_for(code, f"/{d['slug']}/"),
                   "operatingSystem": "iOS 18.0 or later", "applicationCategory": "UtilitiesApplication"}
            if d["live"]:
                app["installUrl"] = bp.store_url(a)
            art["about"] = app
        if p["competitors"]:
            art["mentions"] = [{"@type": "SoftwareApplication", "name": COMP["apps"][x]["name"], "operatingSystem": "iOS",
                                "url": listing_url(x)} for x in p["competitors"]]
        graph.append(art)
        if p["kind"] == "roundup":
            names = [(COMP["apps"][x]["name"], listing_url(x)) for x in p["competitors"]] + [(d["name"], bp.url_for(code, f"/{d['slug']}/"))]
            graph.append({"@type": "ItemList", "name": c["h1"], "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "url": l} for i, (n, l) in enumerate(names)]})
    graph.append(bp.crumbs([("Sayloud", "/")] + crumbs_items + [(c["h1"], path)]))
    lds = [{"@context": "https://schema.org", "@graph": graph}]
    if c.get("faq"):
        lds.append(bp.faq_ld([(plain(q), plain(x)) for q, x in c["faq"]]))
    title = c["title"] if "Sayloud" in c["title"] else f"{c['title']} | Sayloud"
    og_alt = U("og_alt", name=d["name"]) if d else None
    bp.LASTMOD_OF[path] = p.get("modified", R.PUBLISHED)
    bp.write(path.lstrip("/") + "index.html",
             bp.head(title, c["desc"], path, og_image=image[len(bp.SITE):], og_alt=og_alt, ld=lds, a=a, langs=langs)
             + bp.header(a) + body + bp.footer())


def build_all(bp):
    if not (CONTENT / i18n.cur / "_ui.json").exists():
        return
    for p in R.PAGES:
        if here(p["id"]):
            build_page(bp, p)


# ------------------------------------------------------------------ links from the existing pages
def app_section(bp, a):
    """Links from an app's overview to its topic pages, in the languages that have them (empty elsewhere)."""
    if ui() is None:
        return ""
    ids = [p["id"] for p in R.PAGES if p["app"] == a and p["parent"] is None and p["kind"] in ("topic", "hub") and here(p["id"])]
    if not ids:
        return ""
    lis = "".join(f"<li>{page_link(x)}</li>" for x in ids)
    return f'''
  <section class="block" aria-labelledby="topics-title">
    <div class="container">
      <div class="block-head"><h2 id="topics-title">{U("topics_h", short=bp.APPS[a]["short"])}</h2></div>
      <ul class="plain-links topic-links">{lis}</ul>
    </div>
  </section>
'''


def guide_section(bp, slug, app):
    """Links from a how-to guide to its topic and comparison pages, in the languages that have them (empty elsewhere)."""
    if ui() is None:
        return ""
    ids = [p["id"] for p in R.PAGES if slug in p["guides"]] + R.GUIDE_TOPICS.get(slug, []) + R.COMPARE.get(app, [])
    ids = [x for i, x in enumerate(ids) if x not in ids[:i] and here(x)]
    if not ids:
        return ""
    lis = "".join(f"<li>{page_link(x)}</li>" for x in ids)
    return f'<section class="guide-section"><h2>{U("related_h")}</h2><ul class="plain-links">{lis}</ul></section>'


def blog_link():
    """The footer's Blog link, in the languages that have the blog."""
    return f'<li><a href="{R.BY_ID["blog"]["path"]}">{U("blog")}</a></li>' if ui() is not None and here("blog") else ""


def llms_section(bp):
    """English topic pages for llms.txt, grouped by app."""
    i18n.set_lang("en")
    out = "\n## Topic pages (English)\n"
    groups = [("stt", "Sayloud: Speech to Text"), ("tts", "Sayloud: Text to Speech"), ("prompter", "Sayloud: Teleprompter"), (None, "Roundups")]
    for a, name in groups:
        rows = [p for p in R.PAGES if here(p["id"]) and
                ((p["kind"] == "roundup" or p["id"] == "blog") if a is None else (p["app"] == a and p["kind"] != "roundup"))]
        if rows:
            out += f"### {name}\n" + "".join(f"- [{content(p['id'], 'en')['h1']}]({bp.SITE}{p['path']}): {content(p['id'], 'en')['desc']}\n" for p in rows)
    return out
