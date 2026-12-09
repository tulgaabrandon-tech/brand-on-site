#!/usr/bin/env python3
"""Static site generator for brand-on.mn. Usage: build.py OUTDIR [--preview]"""
import json, os, re, sys, html, shutil, hashlib

SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC)
OUT = sys.argv[1]
PREVIEW = "--preview" in sys.argv
SITE = "https://brand-on.mn"
S3 = "https://s3.amazonaws.com/webflow-prod-assets/65019d243848d613fb59e79a/"
CDN = "https://cdn.prod.website-files.com/65019d243848d613fb59e7df/"
LOGO = S3 + "67b9956bee80ecd2a17721fa_Logo-02.png"
HERO_BG = S3 + "69f980c3bdcf3c0d2a2d354e_magnific_2921443778.png"
OG = S3 + "6523945ffab9054d1ac853e3_Web-thumb.png"
from build_config import CLIENTS, SERVICES, ANALYTICS_TOKEN, LOGO_DENSITY
VER = hashlib.md5((open(os.path.join(SRC,"assets","site.css"),"rb").read()+open(os.path.join(SRC,"assets","site.js"),"rb").read())).hexdigest()[:8]
_mp = os.path.join(SRC, "img-map.json")
MAP = json.load(open(_mp)) if os.path.exists(_mp) else {}
def im(u, depth, thumb=False):
    """local optimized copy if available: (src, w, h)"""
    m = MAP.get(u)
    if not m: return u, None, None
    if thumb and m.get("thumb"): return "../"*depth + m["thumb"], m.get("tw"), m.get("th")
    return "../"*depth + m["full"], m.get("w"), m.get("h")
def wh(w, h):
    return f' width="{w}" height="{h}"' if w else ""
def og_for(key):
    m = MAP.get(key)
    return SITE + "/" + m["full"] if m else OG
PROJECTS = json.load(open(os.path.join(SRC, "projects.json")))
for p in PROJECTS:
    for k in ("problem","solution","execution","result","short","name"):
        p[k] = p[k].replace("—", ",").replace("–", " to ")

ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
LEFT = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
RIGHT = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
IG = '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg>'
FB = '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8.5V6.8c0-.8.5-1 1-1h2V2.5h-2.8C11.1 2.5 10.5 4.6 10.5 6v2.5H8V12h2.5v9.5H14V12h2.7l.4-3.5H14z"/></svg>'
LI = '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5 8.5h3V20H5zM6.5 3.5a1.8 1.8 0 1 1 0 3.6 1.8 1.8 0 0 1 0-3.6zM10 8.5h2.9v1.6h.1c.4-.8 1.4-1.8 3-1.8 3.2 0 3.8 2.1 3.8 4.8V20h-3v-6c0-1.4 0-3.3-2-3.3s-2.3 1.6-2.3 3.2V20h-3z"/></svg>'
SOCIALS = (f'<div class="socials"><a href="https://www.facebook.com/BrandOnCreativeHouse" aria-label="Facebook" rel="noopener" target="_blank">{FB}</a>'
           f'<a href="https://www.instagram.com/brandoncreativehouse/" aria-label="Instagram" rel="noopener" target="_blank">{IG}</a>'
           f'<a href="https://www.linkedin.com/in/brandon-creativehouse/" aria-label="LinkedIn" rel="noopener" target="_blank">{LI}</a></div>')

e = html.escape

def url(path, depth):
    """path like '' / 'about-us/' / 'projects/x/' -> relative link from page at depth"""
    rel = "../" * depth + path
    if PREVIEW:
        rel = rel + "index.html" if (rel.endswith("/") or rel == "") else rel
    return rel or "./"

def page(path, title, desc, body, active="", og_img=None):
    og_img = og_img or og_for("__og__")
    depth = path.count("/")
    u = lambda p: url(p, depth)
    a = lambda k: ' aria-current="page"' if k == active else ""
    canon = SITE + "/" + path
    head = f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<link rel="icon" type="image/png" sizes="64x64" href="{'../'*depth}assets/favicon.png">
<link rel="icon" type="image/png" sizes="32x32" href="{'../'*depth}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{'../'*depth}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Architects+Daughter&family=Be+Vietnam+Pro:wght@300;400;700;800;900&display=swap">
<link rel="stylesheet" href="{'../'*depth}assets/site.css?v={VER}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="header"><div class="container nav">
<a class="brand" href="{u('')}" aria-label="BrandOn Creative House home">{logo_html(depth, False)}</a>
<div class="nav-right">
<ul class="menu">
<li><a href="{u('')}"{a('home')}>Home</a></li>
<li><a href="{u('about-us/')}"{a('about')}>About</a></li>
<li><a href="{u('projects/')}"{a('work')}>Work</a></li>
<li><a href="{u('service/')}"{a('services')}>Services</a></li>
</ul>
<a class="contact-btn" href="{u('contact/')}" aria-label="Contact us">{ARROW}</a>
</div>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<main id="main">
'''
    foot = f'''</main>
<footer class="footer"><div class="container">
<div class="f-top">
<a href="{u('')}" aria-label="BrandOn home">{logo_html(depth, True)}</a>
<ul class="f-links">
<li><a href="{u('about-us/')}">About</a></li><li><a href="{u('projects/')}">Work</a></li>
<li><a href="{u('service/')}">Services</a></li><li><a href="{u('contact/')}">Contact</a></li>
</ul>
{SOCIALS}
</div>
<div class="f-bottom"><span>Copyright © 2026 BrandOn Creative House. All rights reserved.</span><span>401, MSN Building, Mahatma Gandhi St, 15th Khoroo, Khan-Uul District, Ulaanbaatar</span></div>
</div></footer>
<script src="{'../'*depth}assets/site.js?v={VER}" defer></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{ANALYTICS_TOKEN}"}}'></script>
</body>
</html>
'''
    out = os.path.join(OUT, path, "index.html") if not path.endswith(".html") else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(head + body.replace("{{", "").replace("}}", "") + foot)

def logo_html(depth, footer):
    m = MAP.get("__logo__")
    if m:
        return f'<img class="logo-img{" f-logo" if footer else ""}" src="{"../"*depth}{m["full"]}" alt="BrandOn" width="{m["w"]}" height="{m["h"]}"{" loading=\"lazy\"" if footer else ""}>'
    return f'<span class="logo{" f-logo" if footer else ""}"><img src="{LOGO}" alt="BrandOn" width="3369" height="1187"></span>'

def btn(href, label):
    return f'<a class="btn" href="{href}"><span class="arr">{ARROW}</span><span>{e(label)}</span></a>'

def head(pill, title, cls=""):
    return f'<div class="sec-head reveal {cls}"><h2>{e(title)}</h2></div>'

def cards(depth, items):
    out = []
    for p in items:
        tags = "".join(f"<span>{e(t)}</span>" for t in p["tags"][:2])
        out.append(f'''<a class="card reveal" href="{url('projects/'+p['slug']+'/', depth)}" data-tags="{e('|'.join(p['tags']))}">
<div class="img"><img src="{im(p['thumb'],depth,True)[0]}" alt="{e(p['name'])}" loading="lazy" decoding="async" width="800" height="680"></div>
<div class="meta"><h3>{e(p['name'])}</h3><div class="tags">{tags}</div></div></a>''')
    return "\n".join(out)

def strip():
    items = []
    for p in PROJECTS:
        src_url = p["main"] if p["main"] != p["thumb"] else (p["gallery"][1] if len(p["gallery"]) > 1 else p["thumb"])
        items.append(f'<a href="{url("projects/"+p["slug"]+"/",0)}" class="strip-item"><img src="{im(src_url,0,True)[0]}" alt="{e(p["name"])}" loading="lazy" decoding="async" height="300"><span>{e(p["name"])}</span></a>')
    row = "".join(items)
    hid = row.replace('class="strip-item"', 'class="strip-item" tabindex="-1" aria-hidden="true"')
    return f'<section class="strip" aria-label="Recent work"><div class="strip-track">{row}{hid}</div></section>'

def cta(depth):
    return f'''<section class="cta"><div class="container"><div class="cta-box reveal"><i class="c1"></i><i class="c2"></i>
<div><h2>Let's build something people remember.</h2><p>Tell us about your brand and what you need.</p>{btn(url('contact/', depth), 'Start a project')}</div>
<div class="contact-list">
<div><h4>Ulaanbaatar</h4><a href="https://www.google.com/maps/search/?api=1&amp;query=MSN%20Building%2C%20Mahatma%20Gandhi%20Street%2C%20Khan-Uul%2C%20Ulaanbaatar" target="_blank" rel="noopener">401, MSN Building, Mahatma Gandhi St, 15th Khoroo, Khan-Uul District</a></div>
<div><h4><a href="tel:+97699075821">(+976) 9907 5821</a></h4><a href="mailto:contact@brand-on.mn">contact@brand-on.mn</a>{SOCIALS}</div>
</div></div></div></section>'''

def facts():
    return '''<section class="section"><div class="container"><div class="facts reveal">
<div class="fact"><b>200+</b><span>Projects completed</span></div>
<div class="fact"><b>7</b><span>Years of experience</span></div>
<div class="fact"><b>100+</b><span>Brands</span></div>
<div class="fact"><b class="small">Young Spikes Mongolia</b><span>National winner</span></div>
</div></div></section>'''

def services_grid(depth=0):
    return '<div class="svc-grid">' + "".join(
        f'<div class="svc reveal"><img src="{im(ic,depth)[0]}" alt="" width="44" height="44" loading="lazy"><h3>{e(n)}</h3><p>{e(t)}</p></div>'
        for n, ic, t in SERVICES) + '</div>'

if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"))

# HOME
def logo_size(name, r):
    """Visual weight rule: each logo gets the same weight, where weight is the
    geometric mean of its box area and its ink area (box area x fill share).
    Dense, solid marks shrink; light, thin ones grow. Then clamp for sanity."""
    A, d_ref = 3800, 0.32
    d = LOGO_DENSITY.get(name, d_ref)
    h = (A / (r * (d / d_ref) ** 0.5)) ** 0.5
    h = max(22, min(56, h)); w = h * r
    if w > 190: w = 190; h = w / r
    return round(h), round(w)
logos = "".join(f'<img src="{im(c[1],0)[0] if c[1].startswith("http") else c[1]}" alt="{e(c[0])}"{" class=\"tones\"" if len(c) > 3 else ""} style="height:{logo_size(c[0],c[2])[0]}px;width:{logo_size(c[0],c[2])[1]}px" loading="lazy">' for c in CLIENTS)
page("", "BrandOn Creative House | Branding agency in Ulaanbaatar",
 "Ulaanbaatar based creative house. Strategy-first branding, packaging, campaigns and content, built to be remembered.", f'''
<section class="hero" style="background-image:url('{im(HERO_BG,0)[0]}')"><div class="container">
<h1>Your partner<br>in <em class="accent">creativity.</em></h1>
<p>BrandOn is an Ulaanbaatar creative house. Strategy-first branding, campaigns, and content, built to be remembered.</p>
{btn(url('contact/',0),'Contact us')}
</div></section>
{strip()}
<section class="section" id="about"><div class="container about-grid">
{head('Empowerment','Who we are')}
<p class="reveal">Our team has represented Mongolia at Cannes Young Lions twice, in Design in 2023 and Media in 2026, and won Young Spikes at the national level. We bring that same level of thinking to every brand we build at home. After 200+ projects, our approach hasn't changed: sharp strategy, bold craft, and work that moves people.</p>
</div></section>
{facts()}
<section class="section"><div class="container">
{head('Work','Selected projects')}
<div class="grid">{cards(0, PROJECTS[:6])}</div>
<div class="btn-wrap">{btn(url('projects/',0),'View all work')}</div>
</div></section>
<section class="section"><div class="container">{head('Trusted partners','Our customers','center')}</div>
<div class="marquee" aria-label="Client logos"><div class="track">{logos}{re.sub(r'alt="[^"]*"', 'alt="" aria-hidden="true"', logos)}</div></div></section>
<section class="section"><div class="container">
{head('What we do','Our services')}
<p class="svc-intro reveal">From brand identity to packaging, campaigns, and content. One team that takes ideas from strategy to shelf.</p>
{services_grid()}
</div></section>
{cta(0)}
''', "home")

# ABOUT
page("about-us/", "About | BrandOn Creative House",
 "Meet the Ulaanbaatar creative house behind 200+ projects for 100+ brands across Mongolia.", f'''
<section class="page-hero"><div class="container"><h1>Seven years,<br>one <em class="accent">standard.</em></h1></div></section>
<section class="section" style="padding-top:40px"><div class="container story">
<p class="reveal">BrandOn started in Ulaanbaatar with a simple belief: Mongolian brands deserve world-class creative. Seven years and more than two hundred projects later, that belief hasn't changed.</p>
<p class="reveal">We work strategy first. Every identity, campaign, and piece of content starts with a sharp answer to one question: what should this brand mean to people? Craft carries the answer the rest of the way.</p>
<p class="reveal">The work has taken us from national dairy shelves to the international stage, and we hold everything we make to the same standard we compete at.</p>
</div></section>
<section class="section"><div class="container">
{head('Recognition','Recognition')}
<div class="recog">
<div class="reveal"><h3>Cannes Young Lions 2026</h3><p>Represented Mongolia, Media</p></div>
<div class="reveal"><h3>Cannes Young Lions 2023</h3><p>Represented Mongolia, Design</p></div>
<div class="reveal"><h3>Young Spikes Mongolia</h3><p>National winner</p></div>
</div></div></section>
<section class="section"><div class="container">{head('Services','What we do')}{services_grid(1)}</div></section>
{cta(1)}
''', "about")

# PROJECTS LIST
alltags = []
for p in PROJECTS:
    for t in p["tags"]:
        if t not in alltags: alltags.append(t)
order = ["Branding","Logo","Package Design","Campaign","Social Media","Poster","Video","Marketing"]
alltags = [t for t in order if t in alltags]
filt = '<button aria-pressed="true" data-tag="all">All</button>' + "".join(f'<button aria-pressed="false" data-tag="{e(t)}">{e(t)}</button>' for t in alltags)
page("projects/", "Work | BrandOn Creative House",
 "Selected work from BrandOn: branding, packaging, and campaign projects.", f'''
<section class="page-hero"><div class="container"><h1>Selected <em class="accent">projects.</em></h1>
<p>Identities, packaging, campaigns and content for brands across Mongolia.</p></div></section>
<section class="section" style="padding-top:50px"><div class="container">
<div class="filters" role="group" aria-label="Filter projects">{filt}</div>
<div class="grid">{cards(1, PROJECTS)}</div>
</div></section>
{cta(1)}
''', "work")

# CASE STUDIES
for i, p in enumerate(PROJECTS):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    gal = "".join((lambda r: f'<img src="{r[0]}"{wh(r[1],r[2])} alt="{e(p["name"])} image {n+1}" loading="{"eager" if n<2 else "lazy"}" decoding="async">')(im(g,2)) for n, g in enumerate(p["gallery"]))
    link = f'<div><small>Link</small><a href="{e(p["link"])}" target="_blank" rel="noopener">Visit</a></div>' if p.get("link") and "brand-on.mn" not in p["link"] and "webflow.io" not in p["link"] else ""
    page(f"projects/{p['slug']}/", f"{p['name']} | BrandOn Creative House", p["short"], f'''
<section class="cs-hero"><div class="container">
<h1>{e(p['name'])}</h1>
<p class="lead">{e(p['short'])}</p>
<div class="cs-info"><div><small>Client</small><span>{e(p['client'])}</span></div><div><small>Year</small><span>{e(p['year'])}</span></div><div><small>Services</small><span>{e(', '.join(p['tags']))}</span></div>{link}</div>
</div></section>
<div class="gallery"><div class="g-track" tabindex="0" aria-label="Project gallery">{gal}</div>
<div class="g-nav"><button data-dir="-1" aria-label="Previous images">{LEFT}</button><button data-dir="1" aria-label="Next images">{RIGHT}</button></div></div>
<section class="section" style="padding-top:70px"><div class="container"><div class="cs-grid reveal">
<section><h2>Problem</h2>{p['problem']}</section>
<section><h2>Solution</h2>{p['solution']}</section>
<section><h2>Execution</h2>{p['execution']}</section>
<section><h2>Result</h2>{p['result']}</section>
</div>
<a class="next" href="{url('projects/'+nxt['slug']+'/', 2)}" style="margin-top:90px"><span><small>Next project</small><strong>{e(nxt['name'])}</strong></span><span class="btn"><span class="arr">{ARROW}</span></span></a>
</div></section>
{cta(2)}
''', "work", og_img=og_for("__og__"+p["slug"]))

# SERVICES
page("service/", "Services | BrandOn Creative House",
 "Branding, package design, social media, video, campaigns and product photography for ambitious brands.", f'''
<section class="page-hero"><div class="container"><h1>One team, every <em class="accent">touchpoint.</em></h1>
<p>One team for identity, packaging, campaigns and content, so your brand looks and sounds like itself everywhere.</p></div></section>
<section class="section" style="padding-top:50px"><div class="container">{services_grid(1)}</div></section>
<section class="section"><div class="container">{head('Work','Recent projects')}<div class="grid">{cards(1, PROJECTS[:4])}</div>
<div class="btn-wrap">{btn(url('projects/',1),'View all work')}</div></div></section>
{cta(1)}
''', "services")

# CONTACT
page("contact/", "Contact | BrandOn Creative House",
 "Start a project with BrandOn. Get in touch with our Ulaanbaatar studio.", f'''
<section class="page-hero"><div class="container"><h1>Let's <em class="accent">talk.</em></h1>
<p>Tell us about your brand and what you need.</p></div></section>
<section class="section" style="padding-top:50px"><div class="container"><div class="cta-box" style="align-items:start"><i class="c1"></i><i class="c2"></i>
<form class="form" action="https://formsubmit.co/contact@brand-on.mn" method="POST">
<input type="hidden" name="_subject" value="New project inquiry from brand-on.mn">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{SITE}/contact/?sent=1">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off">
<div class="row"><input name="name" placeholder="Your name" required autocomplete="name"><input name="company" placeholder="Company" autocomplete="organization"></div>
<div class="row"><input type="email" name="email" placeholder="Email" required autocomplete="email"><input type="tel" name="phone" placeholder="Phone" autocomplete="tel"></div>
<select name="service" aria-label="What do you need?"><option value="">What do you need?</option>{''.join(f'<option>{e(n)}</option>' for n,_,_ in SERVICES)}<option>Something else</option></select>
<textarea name="message" placeholder="Tell us about the project" required></textarea>
<button type="submit">Send message</button>
<p id="sent" style="display:none;color:#fff">Thank you. Your message is on its way, we'll be in touch soon.</p>
</form>
<div class="contact-list" style="grid-template-columns:1fr">
<div><h4>Studio</h4><a href="https://www.google.com/maps/search/?api=1&amp;query=MSN%20Building%2C%20Mahatma%20Gandhi%20Street%2C%20Khan-Uul%2C%20Ulaanbaatar" target="_blank" rel="noopener">401, MSN Building, Mahatma Gandhi St, 15th Khoroo, Khan-Uul District, Ulaanbaatar</a></div>
<div><h4>Phone</h4><a href="tel:+97699075821">(+976) 9907 5821</a></div>
<div><h4>Email</h4><a href="mailto:contact@brand-on.mn">contact@brand-on.mn</a></div>
<div><h4>Follow</h4>{SOCIALS}</div>
</div></div></div></section>
<script>if(location.search.indexOf('sent=1')>-1){{document.getElementById('sent').style.display='block'}}</script>
<div style="height:120px"></div>
''', "")

# 404
page("404.html", "Page not found | BrandOn Creative House", "The page you're looking for doesn't exist.", f'''
<section class="notfound"><div class="container"><h1><span class="accent">404</span></h1><p>This page doesn't exist, or it moved.</p><div class="btn-wrap" style="margin-top:30px">{btn('/','Back home')}</div></div></section>
''')

# root-relative fix for 404 (served from any path)
p404 = os.path.join(OUT, "404.html")
s = open(p404).read().replace('href="./', 'href="/').replace('src="assets/', 'src="/assets/').replace('href="assets/', 'href="/assets/')
s = s.replace('href="about-us/', 'href="/about-us/').replace('href="projects/', 'href="/projects/').replace('href="service/', 'href="/service/').replace('href="contact/', 'href="/contact/')
open(p404, "w").write(s)

red=os.path.join(OUT,'projects','lanima'); os.makedirs(red,exist_ok=True)
open(os.path.join(red,'index.html'),'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><title>Wettrust | BrandOn Creative House</title><link rel="canonical" href="'+SITE+'/projects/wettrust/"><meta http-equiv="refresh" content="0; url=../wettrust/"></head><body><a href="../wettrust/">Wettrust</a></body></html>')

if not PREVIEW:
    open(os.path.join(OUT, "CNAME"), "w").write("brand-on.mn\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    urls = ["", "about-us/", "projects/", "service/", "contact/"] + [f"projects/{p['slug']}/" for p in PROJECTS]
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", OUT)
