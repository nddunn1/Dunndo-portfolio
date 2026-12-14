#!/usr/bin/env python3
"""Builds the Dunndo portfolio from content.py.
Usage: python3 -I _tools/build.py   (run from anywhere)"""
import os, re, sys
from html import escape as e

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import SITE, HOME, ABOUT, CATEGORIES, PROJECTS, BRANDS

def img(k, alt='', cls='', lazy=True):
    ext = 'gif' if os.path.exists(os.path.join(ROOT, 'assets/img', k + '.gif')) else 'webp'
    return f'<img src="/assets/img/{k}.{ext}" alt="{e(alt)}"{" loading=lazy" if lazy else ""}{f" class={cls}" if cls else ""}>'

def video(v, cls='', controls=True):
    return (f'<video class="{cls}" src="/assets/video/{v}.mp4" poster="/assets/video/{v}.jpg" '
            f'autoplay muted loop playsinline{" controls" if controls else ""} preload="metadata"></video>')

def link(href):
    return href

NAV = [('Work', '/selectworks/'), ('About', '/about-1/'), ('Contact', '/book-a-commission/')]

def layout(path, title, body, desc=None):
    nav = ''.join(f'<a href="{h}"{" class=active" if path.startswith(h) else ""}>{n}</a>' for n, h in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Portfolio website for a Seattle graphic designer. Visitors scroll an animated photo intro, then browse branding, apparel, poster and automotive projects. Clean, Apple-store-like layout with bold red accents.">
<meta name="description" content="{e(desc or SITE['role'] + ' based in ' + SITE['location'] + '. Brand identity, apparel, posters and campaigns.')}">
<link rel="icon" href="/assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css">
</head>
<body class="{'home' if path == '/' else ''}">
<header class="nav">
  <div class="nav-inner">
    <a class="brand" href="/"><img src="/assets/img/logo.png" alt="Dunndo"></a>
    <nav>{nav}</nav>
    <a class="pill small" href="/book-a-commission/">Start a project</a>
    <button class="burger" aria-label="Menu" onclick="document.body.classList.toggle('open')"><span></span><span></span></button>
  </div>
</header>
<main>
{body}
</main>
<footer class="foot">
  <div class="wrap foot-grid">
    <div><img class="foot-logo" src="/assets/img/logo.png" alt="Dunndo"><p>{e(SITE['role'])}<br>{e(SITE['location'])}</p></div>
    <div><h4>Explore</h4><a href="/selectworks/">Select Works</a><a href="/about-1/">About</a><a href="/book-a-commission/">Start a project</a></div>
    <div><h4>Connect</h4><a href="mailto:{SITE['email']}">{SITE['email']}</a><a href="{SITE['instagram']}" target="_blank" rel="noopener">Instagram</a><a href="{SITE['linkedin']}" target="_blank" rel="noopener">LinkedIn</a></div>
  </div>
  <div class="wrap foot-base">© 2026 Nathan Dunn · Dunndo. All rights reserved.</div>
</footer>
<script src="/assets/js/site.js"></script>
</body>
</html>
'''

def card(p, size=''):
    cats = ' · '.join(p['cat'])
    return (f'<a class="card {size}" href="/{p["slug"]}/" data-cat="{" ".join(c.lower() for c in p["cat"])}">'
            f'<div class="card-media" style="background:{p["cover_bg"]}">{img(p["cover"], p["title"])}</div>'
            f'<div class="card-text"><span class="eyebrow">{e(cats)}</span><h3>{e(p["title"])}</h3><p>{e(p["tagline"])}</p>'
            f'<span class="more">View project</span></div></a>')

def home():
    feat = PROJECTS[0]
    rest = PROJECTS[1:]
    brands = ''.join(f'<div class="logo">{img(b)}</div>' for b in BRANDS)
    body = f'''
<section class="intro" id="intro">
  <div class="intro-sticky">
    <div class="intro-topo"></div>
    <div class="intro-marquee" aria-hidden="true">
      <div class="mq mq-a"><span>Design by Dunn <i>—</i> Design by Dunn <i>—</i> Design by Dunn <i>—</i> Design by Dunn <i>—</i> </span></div>
      <div class="mq mq-b"><span><em>brands</em> · <em>apparel</em> · <em>posters</em> · <em>campaigns</em> · <em>brands</em> · <em>apparel</em> · <em>posters</em> · <em>campaigns</em> · </span></div>
    </div>
    <div class="intro-frame">
      <img class="intro-photo base" src="/assets/img/{HOME['portrait']}.webp" alt="Nathan Dunn">
      <div class="intro-reveal">
      </div>
      <img class="intro-logo" src="/assets/img/logo.png" alt="">
    </div>
    <div class="intro-name"><span>Nathan</span><span>Dunn</span></div>
    <div class="intro-meta"><span class="dot"></span>{e(SITE['role'])}<br>{e(SITE['location'])}</div>
    <a class="intro-scroll" href="#statement">Scroll</a>
  </div>
</section>

<section class="statement" id="statement">
  <div class="wrap">
    <span class="eyebrow">Seattle · 10+ years in design</span>
    <p class="big-words">I design <em>brands,</em> apparel and posters that leave <em>fingerprints</em> on culture. From car clubs to breweries, every piece is built to be <em>remembered</em> <mark>on and off the street.</mark></p>
    <div class="ctas left"><a class="pill light" href="#work">See the work</a><a class="text-link" href="/book-a-commission/">Start a project</a></div>
  </div>
</section>

<section class="section" id="work">
  <div class="wrap">
    <div class="section-head"><h2>The work.</h2><a class="text-link" href="/selectworks/">Browse Select Works</a></div>
    <a class="feature" href="/{feat['slug']}/">
      <div class="feature-media">{video('d0028dcf', 'feature-video', controls=False)}</div>
      <div class="feature-text"><span class="eyebrow">Client highlight</span><h3>{e(feat['title'])}</h3><p>{e(feat['tagline'])} Anthony’s reaction says it all.</p><span class="more">Read the full story</span></div>
    </a>
    <div class="grid two">{''.join(card(p) for p in rest)}</div>
  </div>
</section>

<section class="section grey">
  <div class="wrap center">
    <h2>Brands I’ve worked with.</h2>
    <div class="logos">{brands}</div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-media">{img('416b7c40', 'Nathan in Rome')}</div>
    <div class="split-text">
      <span class="eyebrow">About</span>
      <h2>{e(ABOUT['headline'])}</h2>
      <p class="lead">{e(ABOUT['intro'][0])}</p>
      <a class="text-link" href="/about-1/">More about me</a>
    </div>
  </div>
</section>

{cta()}
'''
    return layout('/', 'Nathan Dunn — Graphic Designer & Creative Director | Dunndo', body)

def cta():
    return f'''<section class="section cta">
  <div class="wrap center">
    <h2>Have something in mind?</h2>
    <p class="lead">Logos, apparel, posters or a custom piece for your car. Let’s make it real.</p>
    <div class="ctas"><a class="pill" href="/book-a-commission/">Start a project</a><a class="text-link" href="mailto:{SITE['email']}">Email me</a></div>
  </div>
</section>'''

def works():
    chips = '<button class="chip active" data-filter="all">All</button>' + ''.join(
        f'<button class="chip" data-filter="{c.lower()}">{c}</button>' for c in CATEGORIES)
    body = f'''
<section class="page-head">
  <div class="wrap center">
    <h1>Select Works.</h1>
    <p class="lead">Brand identities, apparel, posters and commissions, from Seattle breweries to some of the country’s biggest car clubs.</p>
    <div class="chips">{chips}</div>
  </div>
</section>
<section class="section tight">
  <div class="wrap"><div class="grid three" id="works">{''.join(card(p) for p in PROJECTS)}</div></div>
</section>
{cta()}
'''
    return layout('/selectworks/', 'Select Works — Dunndo', body)

def gallery_row(r):
    kind = r[0]
    if kind == 'full':
        return f'<div class="g g-full">{img(r[1])}</div>'
    if kind == 'two':
        return f'<div class="g g-two">{img(r[1])}{img(r[2])}</div>'
    if kind == 'three':
        return f'<div class="g g-three">{img(r[1])}{img(r[2])}{img(r[3])}</div>'
    if kind == 'two-video':
        vids = ''.join(video(v) for v in r[1:] if v)
        return f'<div class="g g-videos">{vids}</div>'
    if kind == 'full-video':
        return f'<div class="g g-full">{video(r[1])}</div>'
    if kind == 'text':
        return f'<blockquote class="pull">{e(r[1])}</blockquote>'
    raise ValueError(kind)

def project(i, p):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    meta = [('Client', p['client']), ('Year', p['year']), ('Location', p['location']), ('Services', p['services'])]
    meta_html = ''.join(f'<div><span>{k}</span><strong>{e(v)}</strong></div>' for k, v in meta if v)
    hero = p['hero'] or p['cover']
    quote = f'<blockquote class="pull">“{e(p["quote"])}”<cite>Nathan Dunn</cite></blockquote>' if p.get('quote') else ''
    body = f'''
<section class="project-head">
  <div class="wrap">
    <a class="back" href="/selectworks/">Select Works</a>
    <span class="eyebrow red">{e(' · '.join(p['cat']))}</span>
    <h1>{e(p['title'])}</h1>
    <p class="lead">{e(p['tagline'])}</p>
  </div>
</section>
<section class="wrap"><div class="project-hero" style="background:{p['cover_bg']}">{img(hero, p['title'], lazy=False)}</div></section>
<section class="section tight">
  <div class="wrap overview">
    <div class="meta">{meta_html}</div>
    <div class="copy">{''.join(f'<p>{e(t)}</p>' for t in p['intro'])}</div>
  </div>
</section>
<section class="wrap gallery">{''.join(gallery_row(r) for r in p['gallery'])}{quote}</section>
<section class="section">
  <div class="wrap">
    <a class="next" href="/{nxt['slug']}/">
      <div><span class="eyebrow">Next project</span><h2>{e(nxt['title'])}</h2><span class="more">View project</span></div>
      <div class="next-media" style="background:{nxt['cover_bg']}">{img(nxt['cover'], nxt['title'])}</div>
    </a>
  </div>
</section>
'''
    return layout(f'/{p["slug"]}/', f'{p["title"]} — Dunndo', body, p['tagline'])

def about():
    photos = ''.join(f'<div>{img(k)}</div>' for k in ABOUT['photos'])
    services = ''.join(f'<li>{e(s)}</li>' for s in ABOUT['services'])
    body = f'''
<section class="page-head">
  <div class="wrap center">
    <span class="eyebrow red">About</span>
    <h1>{e(ABOUT['headline'])}</h1>
    <p class="lead">{e(SITE['role'])} based in {e(SITE['location'])}.</p>
  </div>
</section>
<section class="wrap"><div class="project-hero">{img(HOME['portrait'], 'Nathan Dunn', lazy=False)}</div></section>
<section class="section tight">
  <div class="wrap overview">
    <div class="meta"><div><span>Email</span><strong><a href="mailto:{SITE['email']}">{SITE['email']}</a></strong></div><div><span>Phone</span><strong>{SITE['phone']}</strong></div><div><span>Based in</span><strong>{SITE['location']}</strong></div></div>
    <div class="copy">{''.join(f'<p>{e(t)}</p>' for t in ABOUT['intro'])}<h3>{e(ABOUT['more_title'])}</h3>{''.join(f'<p>{e(t)}</p>' for t in ABOUT['more'])}</div>
  </div>
</section>
<section class="wrap"><div class="g g-three photos">{photos}</div></section>
<section class="section grey">
  <div class="wrap center"><h2>What I do.</h2><ul class="services">{services}</ul></div>
</section>
{cta()}
'''
    return layout('/about-1/', 'About — Nathan Dunn | Dunndo', body)

def contact():
    body = f'''
<section class="page-head">
  <div class="wrap center">
    <span class="eyebrow red">Contact</span>
    <h1>Let’s create something.</h1>
    <p class="lead">Turn your ideas into tangible designs. Tell me a little about your project, your brand or your car, and I’ll get back to you soon.</p>
  </div>
</section>
<section class="section tight">
  <div class="wrap contact">
    <form class="form" name="contact" method="POST" action="/thanks/" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="contact">
      <p hidden><label>Leave empty <input name="bot-field"></label></p>
      <div class="row"><label>First name<input name="first-name" required></label><label>Last name<input name="last-name" required></label></div>
      <label>Email<input type="email" name="email" required></label>
      <label>What do you need?
        <select name="type"><option>Logo / brand identity</option><option>Apparel</option><option>Poster / commission</option><option>Marketing design</option><option>Photo / video</option><option>Something else</option></select></label>
      <label>Tell me about it<textarea name="message" rows="6" required></textarea></label>
      <button class="pill" type="submit">Send message</button>
    </form>
    <aside class="contact-side">
      <h3>Prefer email?</h3>
      <p><a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
      <h3>Call or text</h3>
      <p>{SITE['phone']}</p>
      <h3>Follow along</h3>
      <p><a href="{SITE['instagram']}" target="_blank" rel="noopener">Instagram</a> · <a href="{SITE['linkedin']}" target="_blank" rel="noopener">LinkedIn</a></p>
      <div class="side-media">{img('c1f4b9e1', 'Custom car posters')}</div>
    </aside>
  </div>
</section>
'''
    return layout('/book-a-commission/', 'Start a project — Dunndo', body)

def simple(path, title, h, p):
    body = f'''<section class="page-head tall"><div class="wrap center"><h1>{e(h)}</h1><p class="lead">{e(p)}</p><div class="ctas"><a class="pill" href="/">Back to home</a></div></div></section>'''
    return layout(path, title, body)

def relativize(html, depth):
    pre = '../' * depth
    def fix(m):
        attr, q, url = m.group(1), m.group(2), m.group(3)
        if url.startswith('//'):
            return m.group(0)
        path, frag = (url[1:].split('#', 1) + [''])[:2]
        if not path.startswith('assets/') and not os.path.splitext(path)[1]:
            path = (path.rstrip('/') + '/index.html') if path else 'index.html'
        return f'{attr}{q}{pre}{path}' + (f'#{frag}' if frag else '')
    return re.sub(r'(href=|src=|poster=|action=)(["\'])(/[^"\']*)', fix, html)

def write(rel, html):
    depth = rel.count('/')
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(html if rel == '404.html' else relativize(html, depth))

write('index.html', home())
write('selectworks/index.html', works())
for i, p in enumerate(PROJECTS):
    write(f'{p["slug"]}/index.html', project(i, p))
write('about-1/index.html', about())
write('book-a-commission/index.html', contact())
write('thanks/index.html', simple('/thanks/', 'Thank you — Dunndo', 'Thank you.', 'Your message is on its way. I’ll get back to you soon.'))
write('404.html', simple('/404', 'Page not found — Dunndo', 'Page not found.', 'The page you’re looking for has moved or doesn’t exist.'))
print('built', 5 + len(PROJECTS), 'pages')
