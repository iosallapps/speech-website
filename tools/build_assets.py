#!/usr/bin/env python3
"""Builds the site's per-app images from the app art: python3 tools/build_assets.py ART_DIR ICON_DIR

ART_DIR holds the transparent object PNGs (sayloud-tts-speaker-square.png, sayloud-stt-mic.png, sayloud-cue-teleprompter.png).
ICON_DIR holds the app icons icon-light-<tts|stt|cue>.png and icon-dark-<tts|stt|cue>.png.
Writes into img/: obj-<app>-600/1200.webp, <app>-160/384.webp and <app>-dark-160/384.webp, favicons (light and dark),
the 180 px touch icon and og-<app>.jpg, plus og-sayloud.jpg for the family page."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
SITE = str(Path(__file__).resolve().parent.parent)
ART = sys.argv[1].rstrip('/') + '/'
ICONS = sys.argv[2].rstrip('/') + '/'
def icon_path(k, variant='light'):
    return f"{ICONS}icon-{variant}-{APPS[k]['file']}.png"
APPS = {
 'tts': dict(art='sayloud-tts-speaker-square', file='tts', glow=(10, 110, 255), name='Sayloud: Text to Speech', line='Hear anything you would rather not read.'),
 'stt': dict(art='sayloud-stt-mic', file='stt', glow=(40, 205, 140), name='Sayloud: Speech to Text', line='Say it. Get the text.'),
 'prompter': dict(art='sayloud-cue-teleprompter', file='cue', glow=(255, 160, 30), name='Sayloud: Teleprompter', line='Your script follows your voice.'),
}
FADE = {'prompter': 0.16}

def obj(k):
    im = Image.open(ART + APPS[k]['art'] + '.png').convert('RGBA')
    f = FADE.get(k)
    if f:
        w, h = im.size
        a = im.split()[3]
        mask = Image.new('L', (w, h), 255)
        d = ImageDraw.Draw(mask)
        start = int(h * (1 - f))
        for y in range(start, h):
            d.line([(0, y), (w, y)], fill=int(255 * (h - y) / (h - start)))
        im.putalpha(ImageChops.multiply(a, mask))
    return im

def font(size, bold=True):
    f = ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', size)
    try: f.set_variation_by_axes([100, min(96, size), 400, 700 if bold else 400])
    except Exception: pass
    return f

def wrap(d, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def glow_layer(size, center, radius, color, alpha):
    g = Image.new('RGBA', size, color + (0,))
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).ellipse([center[0]-radius, center[1]-radius, center[0]+radius, center[1]+radius], fill=alpha)
    g.putalpha(m.filter(ImageFilter.GaussianBlur(radius * .45)))
    return g

def og(k):
    a = APPS[k]
    W, Hh = 1200, 630
    im = Image.new('RGBA', (W, Hh), (245, 245, 247, 255))
    im.alpha_composite(glow_layer((W, Hh), (880, 330), 260, a['glow'], 70))
    o = obj(k); o.thumbnail((560, 560), Image.LANCZOS)
    im.alpha_composite(o, (880 - o.width // 2, 330 - o.height // 2 + 20))
    d = ImageDraw.Draw(im)
    ic = Image.open(icon_path(k)).convert('RGBA').resize((96, 96), Image.LANCZOS)
    m = Image.new('L', (96, 96), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 95, 95], 22, fill=255); ic.putalpha(m)
    sh = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([80, 96, 175, 191], 22, fill=(0, 0, 0, 60))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    im.alpha_composite(ic, (80, 90))
    ol = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    ImageDraw.Draw(ol).rounded_rectangle([80, 90, 175, 185], 22, outline=(0, 0, 0, 26), width=1)
    im.alpha_composite(ol)
    d.text((80, 214), a['name'], font=font(30, False), fill=(110, 110, 115))
    y = 262
    for ln in wrap(d, a['line'], font(64), 600):
        d.text((80, y), ln, font=font(64), fill=(29, 29, 31)); y += 74
    d.text((80, 540), 'sayloudapp.com', font=font(26, False), fill=(110, 110, 115))
    im.convert('RGB').save(f'{SITE}/img/og-{k}.jpg', quality=84, optimize=True, progressive=True)

def og_family():
    W, Hh = 1200, 630
    im = Image.new('RGBA', (W, Hh), (245, 245, 247, 255))
    xs = [230, 600, 970]
    for k, x in zip(['tts', 'stt', 'prompter'], xs):
        im.alpha_composite(glow_layer((W, Hh), (x, 400), 170, APPS[k]['glow'], 55))
        o = obj(k); o.thumbnail((330, 330), Image.LANCZOS)
        im.alpha_composite(o, (x - o.width // 2, 420 - o.height // 2))
    d = ImageDraw.Draw(im)
    t = 'Listen. Speak. Read to camera.'
    f = font(60); d.text(((W - d.textlength(t, font=f)) / 2, 70), t, font=f, fill=(29, 29, 31))
    s = 'Sayloud: three apps for iPhone and iPad'
    f2 = font(28, False); d.text(((W - d.textlength(s, font=f2)) / 2, 150), s, font=f2, fill=(110, 110, 115))
    im.convert('RGB').save(f'{SITE}/img/og-sayloud.jpg', quality=84, optimize=True, progressive=True)

def save_webp(im, path, q=80):
    im.save(path, 'WEBP', quality=q, method=6)

for k, a in APPS.items():
    o = obj(k)
    for s in (600, 1200):
        save_webp(o.resize((s, s), Image.LANCZOS), f'{SITE}/img/obj-{k}-{s}.webp')
    for variant, suffix in (('light', ''), ('dark', '-dark')):
        ic = Image.open(icon_path(k, variant)).convert('RGB')
        for s in (160, 384):
            save_webp(ic.resize((s, s), Image.LANCZOS), f'{SITE}/img/{k}{suffix}-{s}.webp', 85)
        if variant == 'light':
            ic.resize((180, 180), Image.LANCZOS).save(f'{SITE}/img/{k}-touch-180.png', optimize=True)
        for s in (32, 16):
            # rounded so it reads as an app icon in a tab
            f = ic.resize((s * 4, s * 4), Image.LANCZOS).convert('RGBA')
            m = Image.new('L', f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, f.width - 1, f.height - 1], int(f.width * .225), fill=255)
            f.putalpha(m); f.resize((s, s), Image.LANCZOS).save(f'{SITE}/img/{k}{suffix}-favicon-{s}.png', optimize=True)
    og(k)
og_family()
