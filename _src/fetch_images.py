#!/usr/bin/env python3
"""Download every remote image the site uses, shrink it to web size as WebP,
and write _src/img-map.json so build.py serves local copies.
Also builds the cropped logo and the link-preview (Open Graph) images.
Run from the repo root: python3 _src/fetch_images.py"""
import hashlib, io, json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = os.getcwd()
SRC = os.path.join(ROOT, "_src")
IMG = os.path.join(ROOT, "img")
os.makedirs(IMG, exist_ok=True)
sys.path.insert(0, SRC)

S3 = "https://s3.amazonaws.com/webflow-prod-assets/65019d243848d613fb59e79a/"
LOGO = S3 + "67b9956bee80ecd2a17721fa_Logo-02.png"
HERO_BG = S3 + "69f980c3bdcf3c0d2a2d354e_magnific_2921443778.png"
LOGO_BOX = (353, 236, 3000, 951)  # visible part of the logo file
FULL_MAX = 1600   # longest side for gallery and hero images
THUMB_W = 900     # width of card thumbnails
FONT_URL = "https://github.com/google/fonts/raw/main/ofl/bevietnampro/BeVietnamPro-ExtraBold.ttf"
FONT_URL2 = "https://github.com/google/fonts/raw/main/ofl/bevietnampro/BeVietnamPro-Regular.ttf"

projects = json.load(open(os.path.join(SRC, "projects.json")))
import build_config as cfg  # client logos and service icons

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def key(url):
    return hashlib.md5(url.encode()).hexdigest()[:12]

mp_path = os.path.join(SRC, "img-map.json")
mp = json.load(open(mp_path)) if os.path.exists(mp_path) else {}

def save_webp(im, path, q=80):
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA")
    im.save(path, "WEBP", quality=q, method=6)

def process(url, thumb=False, max_side=FULL_MAX):
    if url in mp and os.path.exists(os.path.join(ROOT, mp[url]["full"])) and (not thumb or mp[url].get("thumb")):
        return
    try:
        raw = get(url)
    except Exception as ex:
        print("SKIP", url, ex); return
    k = key(url)
    if url.lower().endswith(".svg"):
        txt = raw.decode("utf-8", "ignore")
        vb = getattr(cfg, "LOGO_VIEWBOX", {}).get(url)
        if vb:
            import re
            txt = re.sub(r'viewBox="[^"]*"', f'viewBox="{vb}"', txt, count=1)
            txt = re.sub(r'(<svg[^>]*?)\s(width|height)="[^"]*"', r'\1', txt, count=1)
            txt = re.sub(r'(<svg[^>]*?)\s(width|height)="[^"]*"', r'\1', txt, count=1)
        p = f"img/{k}.svg"; open(os.path.join(ROOT, p), "w").write(txt)
        mp[url] = {"full": p}; return
    im = Image.open(io.BytesIO(raw)); im = ImageOps.exif_transpose(im)
    im.thumbnail((max_side, max_side), Image.LANCZOS)
    entry = {"full": f"img/{k}.webp", "w": im.width, "h": im.height}
    save_webp(im, os.path.join(ROOT, entry["full"]))
    if thumb:
        t = im.copy()
        if t.width > THUMB_W:
            t = t.resize((THUMB_W, round(t.height * THUMB_W / t.width)), Image.LANCZOS)
        entry["thumb"] = f"img/{k}-t.webp"; entry["tw"], entry["th"] = t.width, t.height
        save_webp(t, os.path.join(ROOT, entry["thumb"]))
    mp[url] = entry
    print("OK", url, entry["w"], entry["h"])

for p in projects:
    process(p["thumb"], thumb=True)
    process(p["main"], thumb=True)
    for g in p["gallery"]:
        process(g)
for c in cfg.CLIENTS:
    u = c[1]
    if u.startswith("http"):
        process(u, max_side=400)
for _, u, _ in cfg.SERVICES:
    process(u)
process(HERO_BG, max_side=2000)

# cropped logo
logo_raw = Image.open(io.BytesIO(get(LOGO))).convert("RGBA")
crop = logo_raw.crop(LOGO_BOX)
lh = 120
lg = crop.resize((round(crop.width * lh / crop.height), lh), Image.LANCZOS)
save_webp(lg, os.path.join(IMG, "logo.webp"), q=90)
lg.save(os.path.join(IMG, "logo.png"), optimize=True)
mp["__logo__"] = {"full": "img/logo.webp", "w": lg.width, "h": lg.height}

# link-preview images
def font(url, size):
    path = os.path.join(SRC, os.path.basename(url))
    if not os.path.exists(path):
        open(path, "wb").write(get(url))
    return ImageFont.truetype(path, size)

W, H = 1200, 630
og = Image.new("RGB", (W, H), "#000000")
try:
    bg = Image.open(os.path.join(ROOT, mp[HERO_BG]["full"])).convert("RGB")
    bg = ImageOps.fit(bg, (W, H), Image.LANCZOS)
    og = Image.blend(og, bg, 0.45)
except Exception as ex:
    print("no hero bg for og", ex)
d = ImageDraw.Draw(og)
big, small = font(FONT_URL, 84), font(FONT_URL2, 30)
lgo = crop.resize((round(crop.width * 90 / crop.height), 90), Image.LANCZOS)
og.paste(lgo, (80, 80), lgo)
d.text((80, 270), "Your partner", font=big, fill="#ffffff")
d.text((80, 365), "in creativity.", font=big, fill="#ff1a1e")
d.text((80, 500), "Branding, packaging, campaigns and content. Ulaanbaatar.", font=small, fill="#bdbdbd")
og.save(os.path.join(IMG, "og.jpg"), "JPEG", quality=86, optimize=True)
mp["__og__"] = {"full": "img/og.jpg"}

for p in projects:
    try:
        src = Image.open(io.BytesIO(get(p["thumb"]))).convert("RGB")
        card = ImageOps.fit(src, (W, H), Image.LANCZOS)
        shade = Image.new("RGB", (W, H), "#000000")
        mask = Image.linear_gradient("L").resize((W, H)).point(lambda v: int(v * 0.85))
        card = Image.composite(shade, card, mask)
        dd = ImageDraw.Draw(card)
        card.paste(lgo.resize((round(lgo.width * .6), 54)), (60, 50), lgo.resize((round(lgo.width * .6), 54)))
        name = p["name"]
        fs = 64 if len(name) < 26 else 48
        dd.text((60, H - 170), name, font=font(FONT_URL, fs), fill="#ffffff")
        dd.text((60, H - 80), p["client"] + "  /  " + p["year"], font=small, fill="#cfcfcf")
        out = f"img/og-{p['slug']}.jpg"
        card.save(os.path.join(ROOT, out), "JPEG", quality=84, optimize=True)
        mp["__og__" + p["slug"]] = {"full": out}
    except Exception as ex:
        print("og fail", p["slug"], ex)

json.dump(mp, open(mp_path, "w"), indent=1)
print("images:", len(mp))
