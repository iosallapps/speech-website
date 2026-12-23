#!/usr/bin/env python3
"""Builds the site's images from the App Store screenshot sources and the app icons: python3 tools/build_assets.py

Sources (override with the env vars SHOTS and ICONS):
  SHOTS  ~/Developer/ASO/Sayloud/screenshots/v6-kipply-style, with obj/<name>.png (transparent 3D objects) and
         framed/<app>/iphone-en-US/<screen>.png (real app captures in a real iPhone frame, transparent outside)
  ICONS  ~/Developer/SpeechApp-ci/Apps, with <TTS|STT|Prompter>/Assets.xcassets/AppIcon.appiconset/AppIcon-1024(-dark).png
Writes into img/: obj-<name>-<w>.webp and phone-<app>-<screen>-<w>.webp (aspect ratio kept, never squashed),
<app>-160/384.webp and <app>-dark-160/384.webp, og-<app>.jpg and og-sayloud.jpg. The tab and touch icons are the
Visto Apps studio icon at the root (favicon.ico, favicon-16/32.png, apple-touch-icon.png), not built here. Every resize keeps the source aspect ratio: the stretched Speech to Text microphone came from a
non-square object forced into a square."""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SITE = Path(__file__).resolve().parent.parent
IMG = SITE / "img"
SHOTS = Path(os.environ.get("SHOTS", Path.home() / "Developer/ASO/Sayloud/screenshots/v6-kipply-style"))
ICONS = Path(os.environ.get("ICONS", Path.home() / "Developer/SpeechApp-ci/Apps"))

APPS = {
    "tts": dict(icon="TTS", hero="headphones-blue", glow=(47, 107, 219), name="Sayloud: Text to Speech", line="Hear anything you would rather not read."),
    "stt": dict(icon="STT", hero="mic-blue2", glow=(47, 107, 219), name="Sayloud: Speech to Text", line="Say it. Get the text."),
    "prompter": dict(icon="Prompter", hero="clapper-real", glow=(224, 123, 0), name="Sayloud: Teleprompter", line="Your script follows your voice."),
}
# 3D objects used on the pages: source name -> site name
OBJECTS = {
    "headphones-blue": "headphones", "mic-blue2": "mic", "clapper-real": "clapper", "script-real": "script",
    "bubbles-blue2": "bubbles", "books-blue": "books", "globe-blue2": "globe", "shield-blue2": "shield",
    "speed-blue": "speed", "lock-blue": "lock", "camera-real": "camera", "checklist-blue2": "checklist",
    "voice-blue": "voice", "tripod-real": "tripod",
}
OBJECT_WIDTHS = (240, 480)
# framed iPhone screens: (app folder, source file) -> site name
PHONES = {
    ("tts", "readerPlaying"): "tts-reader", ("tts", "voicePicker"): "tts-voices", ("tts", "speedMenu"): "tts-speed",
    ("tts", "lockReading"): "tts-lock", ("tts", "pronunciations"): "tts-names", ("tts", "library"): "tts-library",
    ("stt", "recordLiveL"): "stt-live", ("stt", "speakers"): "stt-speakers", ("stt", "fileProgressL"): "stt-file",
    ("stt", "exportMenu"): "stt-export", ("stt", "dictionary"): "stt-dictionary", ("stt", "languageL"): "stt-languages",
    ("pr", "voiceFollow"): "prompter-follow", ("pr", "recordVF"): "prompter-record", ("pr", "runMirror"): "prompter-mirror",
    ("pr", "editor"): "prompter-editor",
}
PHONE_WIDTHS = (320, 640)


def fit_width(im, w):
    """Resize to width w, height from the source ratio."""
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def trimmed(path):
    im = Image.open(path).convert("RGBA")
    return im.crop(im.split()[3].getbbox())


def save_webp(im, path, q=80):
    im.save(path, "WEBP", quality=q, method=6)


def font(size, bold=True):
    f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", size)
    try:
        f.set_variation_by_axes([100, min(96, size), 400, 700 if bold else 400])
    except Exception:
        pass
    return f


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def glow_layer(size, center, radius, color, alpha):
    g = Image.new("RGBA", size, color + (0,))
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).ellipse([center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius], fill=alpha)
    g.putalpha(m.filter(ImageFilter.GaussianBlur(radius * .45)))
    return g


def icon_src(k, variant=""):
    return ICONS / APPS[k]["icon"] / "Assets.xcassets/AppIcon.appiconset" / f"AppIcon-1024{variant}.png"


def hero_obj(k):
    return trimmed(SHOTS / "obj" / f"{APPS[k]['hero']}.png")


def og(k):
    a = APPS[k]
    W, H = 1200, 630
    im = Image.new("RGBA", (W, H), (244, 248, 255, 255))
    im.alpha_composite(glow_layer((W, H), (880, 330), 260, a["glow"], 60))
    o = hero_obj(k)
    o.thumbnail((440, 440), Image.LANCZOS)
    im.alpha_composite(o, (880 - o.width // 2, 330 - o.height // 2))
    ic = Image.open(icon_src(k)).convert("RGBA").resize((96, 96), Image.LANCZOS)
    m = Image.new("L", (96, 96), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, 95, 95], 22, fill=255)
    ic.putalpha(m)
    im.alpha_composite(ic, (80, 90))
    d = ImageDraw.Draw(im)
    d.text((80, 214), a["name"], font=font(30, False), fill=(81, 98, 127))
    y = 262
    for ln in wrap(d, a["line"], font(64), 600):
        d.text((80, y), ln, font=font(64), fill=(14, 26, 51))
        y += 74
    d.text((80, 540), "sayloudapp.com", font=font(26, False), fill=(81, 98, 127))
    im.convert("RGB").save(IMG / f"og-{k}.jpg", quality=84, optimize=True, progressive=True)


def og_family():
    W, H = 1200, 630
    im = Image.new("RGBA", (W, H), (244, 248, 255, 255))
    for k, x in zip(["tts", "stt", "prompter"], [230, 600, 970]):
        im.alpha_composite(glow_layer((W, H), (x, 410), 170, APPS[k]["glow"], 50))
        o = hero_obj(k)
        o.thumbnail((290, 290), Image.LANCZOS)
        im.alpha_composite(o, (x - o.width // 2, 420 - o.height // 2))
    d = ImageDraw.Draw(im)
    t = "Listen. Speak. Read to camera."
    f = font(60)
    d.text(((W - d.textlength(t, font=f)) / 2, 70), t, font=f, fill=(14, 26, 51))
    s = "Sayloud: three apps for iPhone and iPad"
    f2 = font(28, False)
    d.text(((W - d.textlength(s, font=f2)) / 2, 150), s, font=f2, fill=(81, 98, 127))
    im.convert("RGB").save(IMG / "og-sayloud.jpg", quality=84, optimize=True, progressive=True)


def icons(k):
    for variant, suffix in (("", ""), ("-dark", "-dark")):
        ic = Image.open(icon_src(k, variant)).convert("RGB")
        for s in (160, 384):
            save_webp(ic.resize((s, s), Image.LANCZOS), IMG / f"{k}{suffix}-{s}.webp", 85)


def main():
    sizes = {}
    for src, name in OBJECTS.items():
        o = trimmed(SHOTS / "obj" / f"{src}.png")
        for w in OBJECT_WIDTHS:
            save_webp(fit_width(o, w), IMG / f"obj-{name}-{w}.webp", 82)
        sizes[f"obj-{name}"] = (OBJECT_WIDTHS[0], round(o.height * OBJECT_WIDTHS[0] / o.width))
    for (app, src), name in PHONES.items():
        p = trimmed(SHOTS / "framed" / app / "iphone-en-US" / f"{src}.png")
        for w in PHONE_WIDTHS:
            save_webp(fit_width(p, w), IMG / f"phone-{name}-{w}.webp", 80)
        sizes[f"phone-{name}"] = (PHONE_WIDTHS[0], round(p.height * PHONE_WIDTHS[0] / p.width))
    for k in APPS:
        icons(k)
        og(k)
    og_family()
    # intrinsic sizes for width/height attributes (no layout shift), read by build_pages.py
    import json
    (SITE / "tools" / "media_sizes.json").write_text(json.dumps(sizes, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
