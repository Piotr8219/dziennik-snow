import json, os, glob, html, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
B = os.path.join(R, 'blog'); os.makedirs(B + '/img', exist_ok=True)
P = json.load(open(os.path.join(os.path.dirname(__file__), 'posty.json'), encoding='utf-8'))
e = html.escape
F = "/usr/share/fonts/truetype/dejavu/"
PALETY = [  # (gradient góra, gradient dół, poświata, akcent)
    ((16,12,50),(50,28,120),(110,80,210),(244,190,90)),
    ((8,30,50),(20,70,110),(40,150,170),(250,215,140)),
    ((40,12,40),(110,34,90),(220,90,150),(255,200,120)),
    ((10,36,34),(26,90,80),(70,180,140),(240,210,110)),
    ((12,20,60),(30,60,150),(90,140,240),(255,225,150)),
    ((30,14,56),(90,40,110),(180,110,230),(150,230,230)),
]
MOTYWY = ["ksiezyc", "slonce", "planeta", "gwiazda", "chmury", "gory"]
def motyw(img, m, gold, rng):
    W, H = img.size; cx, cy = 600, 150; d = ImageDraw.Draw(img)
    if m == "ksiezyc":
        r = 70; mk = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mk)
        md.ellipse([cx-r, cy-r, cx+r, cy+r], fill=255); md.ellipse([cx-r+42, cy-r-18, cx+r+42, cy+r-18], fill=0)
        img.paste(Image.new("RGB", (W, H), gold), (0, 0), mk)
    elif m == "slonce":
        import math
        for k in range(16):
            an = k*math.pi/8; r1, r2 = 62, 100 if k % 2 == 0 else 84
            d.line([(cx+r1*math.cos(an), cy+r1*math.sin(an)), (cx+r2*math.cos(an), cy+r2*math.sin(an))], fill=gold, width=5)
        d.ellipse([cx-50, cy-50, cx+50, cy+50], fill=gold)
    elif m == "planeta":
        d.ellipse([cx-120, cy-22, cx+120, cy+22], outline=gold, width=5)
        d.ellipse([cx-58, cy-58, cx+58, cy+58], fill=gold)
        d.arc([cx-120, cy-22, cx+120, cy+22], 180, 360, fill=(30, 20, 70), width=0)
        d.arc([cx-120, cy-22, cx+120, cy+22], 0, 180, fill=gold, width=5)
        d.pieslice([cx-58, cy-58, cx+58, cy+58], 200, 340, fill=(255, 225, 150))
    elif m == "gwiazda":
        import math
        pts = []
        for k in range(8):
            an = k*math.pi/4 - math.pi/2; r = 95 if k % 2 == 0 else 22
            pts.append((cx+r*math.cos(an), cy+r*math.sin(an)))
        d.polygon(pts, fill=gold)
        d.ellipse([cx-14, cy-14, cx+14, cy+14], fill=(255, 240, 200))
    elif m == "chmury":
        for (ox, oy, rr) in [(-70, 10, 40), (-20, -14, 54), (40, 0, 46), (86, 14, 34)]:
            d.ellipse([cx+ox-rr, cy+oy-rr, cx+ox+rr, cy+oy+rr], fill=(232, 228, 255))
        d.rectangle([cx-104, cy+12, cx+116, cy+48], fill=(232, 228, 255))
        d.ellipse([cx+120, cy-90, cx+160, cy-50], fill=gold)
    elif m == "gory":
        d.polygon([(cx-170, cy+70), (cx-70, cy-50), (cx+10, cy+30), (cx+80, cy-70), (cx+180, cy+70)], fill=(24, 16, 60))
        d.polygon([(cx+80, cy-70), (cx+58, cy-34), (cx+80, cy-42), (cx+100, cy-34)], fill=(235, 232, 255))
        d.ellipse([cx-150, cy-96, cx-100, cy-46], fill=gold)
    return img
def obraz(p):
    W, H = 1200, 630; i = [q['slug'] for q in P].index(p['slug'])
    if i < 6 or i % 2 == 0:  # stałe: dotychczasowe palety i motywy (artykuły 1-6 bez zmian), potem co drugi
        top, bot, glow, gold = PALETY[(i*5+2) % len(PALETY)]
        mot = p.get('motyw') or MOTYWY[(i*5+3) % len(MOTYWY)]
    else:  # nowe: co drugi artykuł dostaje świeżo wymyślone kolory (z nazwy artykułu) i losowy motyw
        import colorsys
        rg = random.Random(p['slug']); h = rg.random()
        c = lambda hh, l, sat: tuple(int(255*v) for v in colorsys.hls_to_rgb(hh % 1, l, sat))
        top, bot, glow, gold = c(h, .08, .6), c(h+.04, .24, .55), c(h+.08, .52, .6), c(h+.5+rg.uniform(-.08, .08), .72, .8)
        mot = p.get('motyw') or rg.choice(MOTYWY)
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(top[k]+(bot[k]-top[k])*t) for k in range(3)))
    random.seed(sum(map(ord, p['slug'])))
    gx = random.randint(-120, 120)
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse([380+gx, 40, 820+gx, 400], fill=130); g = g.filter(ImageFilter.GaussianBlur(100))
    img = Image.composite(Image.new("RGB", (W, H), glow), img, g); d = ImageDraw.Draw(img)
    for _ in range(200):
        x, y = random.randint(0, W), random.randint(0, H); b = random.randint(150, 255); d.ellipse([x-1, y-1, x+1, y+1], fill=(b, b, 255))
    img = motyw(img, mot, gold, random); d = ImageDraw.Draw(img)
    fT = ImageFont.truetype(F+"DejaVuSerif-Bold.ttf", 58); fP = ImageFont.truetype(F+"DejaVuSans.ttf", 30); fU = ImageFont.truetype(F+"DejaVuSans-Bold.ttf", 28)
    L = p['obraz_tytul'].split('\n'); y0 = 330 if len(L) == 2 else 360
    for i, l in enumerate(L):
        d.text((602, y0+i*72+2), l, font=fT, fill=(10, 8, 30), anchor="mm"); d.text((600, y0+i*72), l, font=fT, fill=(255, 255, 255), anchor="mm")
    yp = y0 + len(L)*72 + 8; d.line([(500, yp), (700, yp)], fill=gold, width=3)
    d.text((600, yp+42), p['obraz_pod'], font=fP, fill=(225, 220, 255), anchor="mm"); d.text((600, 580), "dzienniksnow.pl", font=fU, fill=gold, anchor="mm")
    img.save(f"{B}/img/{p['slug']}.jpg", quality=88)
CSS = open(os.path.join(R, 'sennik', 'index.html'), encoding='utf-8').read().split('<style>')[1].split('</style>')[0]
CSS += ".hero{width:100%;border-radius:16px;margin:8px 0 18px}.meta{color:#9ca3af;font-size:.85rem}.post{display:block;text-decoration:none;color:#f3f4f6;background:rgba(17,24,39,.72);border:1px solid rgba(255,255,255,.1);border-radius:16px;overflow:hidden;margin:14px 0}.post img{width:100%;display:block}.post div{padding:14px 18px}.post b{font-size:1.1rem}.post p{margin:.3em 0 0;color:#9ca3af}"
CSS += ".hash{color:#a5b4fc;font-size:.9rem;margin:18px 0 6px;line-height:1.9}"
CSS += ".w.wb{max-width:1080px}.lay{display:grid;grid-template-columns:270px minmax(0,1fr);gap:34px;align-items:start}.side{position:sticky;top:18px}.side summary{font-weight:700;color:#fbbf24;margin-bottom:10px;list-style:none;cursor:default}.side summary::-webkit-details-marker{display:none}.side a{display:block;color:#d1d5db;text-decoration:none;padding:10px 12px;border-radius:10px;border-left:3px solid transparent;font-size:.95rem;line-height:1.35}.side a:hover{background:rgba(255,255,255,.06)}.side a.cur{background:rgba(168,85,247,.18);border-left-color:#a855f7;color:#fff}@media(max-width:820px){.lay{grid-template-columns:1fr;gap:10px}.side{position:static;background:rgba(17,24,39,.72);border:1px solid rgba(255,255,255,.1);border-radius:14px;padding:12px 14px}.side summary{cursor:pointer;margin:0}.side[open] summary{margin-bottom:10px}}"
CTA = '<div class="cta"><b>🌙 Zapisz swój sen, zanim zniknie</b><p>Dziennik Snów to darmowa aplikacja: nagrywasz sen głosem po przebudzeniu, a ona pomaga zauważać symbole i powtarzające się motywy. Działa na telefonie, bez konta, a Twoje sny zostają tylko u Ciebie.</p><a class="btn" href="https://dzienniksnow.pl/?z=blog">Zainstaluj Dziennik Snów</a></div>'
def sidebar(cur=None):
    li = ''.join(f'<a href="/blog/{p["slug"]}.html"{" class=cur" if p["slug"]==cur else ""}>{e(p["tytul"])}</a>' for p in reversed(P))
    return f'<details class="side" id="sd" open><summary>📚 Artykuły ({len(P)})</summary>{li}</details><script>if(innerWidth<=820)document.getElementById("sd").open=false</script>'
def lay(cur, main):
    return f'<div class="lay">{sidebar(cur)}<main>{main}</main></div>'
def page(title, desc, path, body, img=None, extra=''):
    og = f'<meta property="og:image" content="https://dzienniksnow.pl{img}">' if img else '<meta property="og:image" content="https://dzienniksnow.pl/og-image.png">'
    return f'<!DOCTYPE html><html lang="pl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#060913"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="https://dzienniksnow.pl{path}"><meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="https://dzienniksnow.pl{path}">{og}<meta property="og:locale" content="pl_PL">{extra}<link rel="icon" type="image/png" href="/icon-192.png"><style>{CSS}</style></head><body><div class="w wb">{body}</div><script src="/pixel.js" defer></script></body></html>'
def hasz(p):
    h = p.get('hasztagi') or []
    return ('<p class="hash">' + ' '.join('#' + e(x.lstrip('#')) for x in h) + '</p>') if h else ''
def blocks(t):
    o = ''
    for b in t:
        if b[0] == 'h': o += f'<h2>{e(b[1])}</h2>'
        elif b[0] == 'p': o += f'<p>{e(b[1])}</p>'
        elif b[0] == 'li': o += '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in b[1]) + '</ul>'
    return o

import subprocess
SITE = "https://dzienniksnow.pl"
def jl(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(',', ':')) + '</script>'
def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": k+1, "name": n, "item": SITE + u} for k, (n, u) in enumerate(items)]}
ORG = {"@type": "Organization", "name": "Dziennik Snów", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/icon-512.png"}}
def seo_head(title, desc, path, img, pub=None, mod=None, crumb=(), kind="Article", slowa=None):
    art = {"@type": kind, "headline": title[:110], "description": desc, "inLanguage": "pl-PL", "mainEntityOfPage": SITE + path,
           "image": [SITE + img], "author": ORG, "publisher": ORG}
    if pub: art["datePublished"] = pub
    if mod or pub: art["dateModified"] = mod or pub
    if slowa: art["keywords"] = ", ".join(slowa)
    g = {"@context": "https://schema.org", "@graph": [art, crumbs(crumb)]}
    return ('<!--seo--><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}{img}">'
            '<meta property="og:site_name" content="Dziennik Snów"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            + (f'<meta property="article:published_time" content="{pub}"><meta property="article:modified_time" content="{mod or pub}">' if pub else '')
            + jl(g) + '<!--/seo-->')
def git_date(path, first=False):
    try:
        a = ['git', '-C', R, 'log', '--format=%cs'] + (['--diff-filter=A'] if first else ['-1']) + ['--', path]
        o = subprocess.run(a, capture_output=True, text=True).stdout.split()
        return (o[-1] if first else o[0]) if o else None
    except Exception: return None
SENNIK = []
for u in sorted(glob.glob(R + '/sennik/sen-*.html')):
    t = open(u, encoding='utf-8').read(); m = re.search(r'<h1>(.*?)</h1>', t)
    SENNIK.append((os.path.basename(u), html.unescape(re.sub('<.*?>', '', m.group(1))) if m else os.path.basename(u)))
def sennik_blok(i):
    pick = [SENNIK[(i*7+k*5) % len(SENNIK)] for k in range(6)] if SENNIK else []
    if not pick: return ''
    return ('<h2>Sprawdź w senniku</h2><p>Zajrzyj do <a href="/sennik/">sennika Dziennika Snów</a>: ' + ', '.join(f'<a href="/sennik/{a}">{e(t.lower() if t[:3]=="Sen" else t)}</a>' for a, t in pick) + '.</p>')

for i, p in enumerate(P):
    obraz(p)
    rel = [x for x in P if x['slug'] != p['slug']][-3:]
    main = (f'<h1>{e(p["tytul"])}</h1><div class="meta">{e(p["data"])} · {e(p["kategoria"])}</div>'
            f'<img class="hero" src="/blog/img/{p["slug"]}.jpg" alt="{e(p["tytul"])}">' + blocks(p['tresc']) + hasz(p) + sennik_blok(i) + CTA
            + ('<h2>Czytaj dalej</h2>' + ''.join(f'<a class="post" href="/blog/{r["slug"]}.html"><div><b>{e(r["tytul"])}</b><p>{e(r["opis"])}</p></div></a>' for r in rel) if rel else ''))
    body = '<nav><a href="/">Dziennik Snów</a> › <a href="/blog/">Blog</a></nav>' + lay(p["slug"], main)
    open(f'{B}/{p["slug"]}.html', 'w', encoding='utf-8').write(page(p['tytul'] + ' | Dziennik Snów', p['opis'], f'/blog/{p["slug"]}.html', body, f'/blog/img/{p["slug"]}.jpg',
        seo_head(p['tytul'], p['opis'], f'/blog/{p["slug"]}.html', f'/blog/img/{p["slug"]}.jpg', p['data'], None, [('Dziennik Snów', '/'), ('Blog', '/blog/'), (p['tytul'], f'/blog/{p["slug"]}.html')], "BlogPosting", p.get('hasztagi'))))
lista = ''.join(f'<a class="post" href="/blog/{p["slug"]}.html"><img src="/blog/img/{p["slug"]}.jpg" alt="" loading="lazy"><div><b>{e(p["tytul"])}</b><p>{e(p["opis"])}</p><span class="meta">{e(p["data"])} · {e(p["kategoria"])}</span></div></a>' for p in reversed(P))
open(f'{B}/index.html', 'w', encoding='utf-8').write(page('Blog o snach, psychologii i numerologii | Dziennik Snów', 'Artykuły o snach, Carlu Jungu, numerologii, Kronikach Akaszy i świadomym śnieniu. Praktyczne wskazówki, jak zapamiętywać i rozumieć swoje sny.', '/blog/', '<nav><a href="/">Dziennik Snów</a> › Blog</nav>' + lay(None, '<h1>Blog Dziennika Snów</h1><p>O snach, psychologii, numerologii i świadomym śnieniu.</p>' + lista + CTA), None,
    jl({"@context": "https://schema.org", "@graph": [{"@type": "Blog", "name": "Blog Dziennika Snów", "url": SITE + "/blog/", "inLanguage": "pl-PL", "publisher": ORG,
        "blogPost": [{"@type": "BlogPosting", "headline": q['tytul'], "url": f'{SITE}/blog/{q["slug"]}.html', "datePublished": q['data']} for q in P]}, crumbs([('Dziennik Snów', '/'), ('Blog', '/blog/')])]})))

# --- sennik: dane strukturalne, linki do bloga (idempotentnie, znaczniki <!--seo--> i <!--blog-->) ---
def wstaw(t, tag, blok, przed):
    t = re.sub(r'<!--%s-->.*?<!--/%s-->' % (tag, tag), '', t, flags=re.S)
    return t.replace(przed, blok + przed, 1) if przed in t else t
def blog_blok():
    return '<!--blog--><h2>Z bloga Dziennika Snów</h2><p class="rel">' + ''.join(f'<a href="/blog/{r["slug"]}.html">{e(r["tytul"])}</a>' for r in reversed(P[-3:])) + '</p><!--/blog-->'
lastmod = {}
for u in ['/sennik/index.html'] + ['/sennik/' + a for a, _ in SENNIK]:
    fp = R + u; t = open(fp, encoding='utf-8').read()
    ti = html.unescape(re.search(r'<title>(.*?)</title>', t).group(1)); de = html.unescape(re.search(r'<meta name="description" content="(.*?)">', t).group(1))
    path = u.replace('index.html', ''); pub = git_date('sennik' + u[7:], True); mod = git_date('sennik' + u[7:])
    cr = [('Dziennik Snów', '/'), ('Sennik', '/sennik/')] + ([] if u.endswith('index.html') else [(ti.split(' – ')[0], path)])
    t = wstaw(t, 'seo', seo_head(ti, de, path, '/og-image.png', pub, mod, cr, "Article" if not u.endswith('index.html') else "CollectionPage"), '</head>')
    t = wstaw(t, 'blog', blog_blok(), '<script src="/pixel.js"')
    t = t.replace('<script src="/pixel.js"', '<script src="/pixel.js"', 1)
    open(fp, 'w', encoding='utf-8').write(t); lastmod[path] = mod
# --- strona główna: canonical, tytuł, dane strukturalne (WebSite, aplikacja, FAQ) ---
fp = R + '/index.html'; t = open(fp, encoding='utf-8').read()
faq = re.findall(r'<details><summary>(.*?)</summary>\s*<p>(.*?)</p></details>', t, flags=re.S)
home = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "name": "Dziennik Snów", "url": SITE + "/", "inLanguage": "pl-PL", "publisher": ORG},
    ORG,
    {"@type": "SoftwareApplication", "name": "Dziennik Snów", "applicationCategory": "LifestyleApplication", "operatingSystem": "Android, iOS, Web", "inLanguage": "pl-PL",
     "url": SITE + "/", "image": SITE + "/og-image.png", "description": "Darmowy dziennik snów: nagrywaj sny głosem po przebudzeniu, odkrywaj symbole, numerologię i powracające motywy. Działa offline, bez rejestracji.",
     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PLN"}},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": html.unescape(q.strip()), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub('<.*?>', '', a).strip())}} for q, a in faq]}]}
blok = '<!--seo--><link rel="canonical" href="https://dzienniksnow.pl/"><meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:site_name" content="Dziennik Snów"><meta name="twitter:title" content="Dziennik Snów 🌙 Nagraj sen, zanim zniknie"><meta name="twitter:description" content="Twoje sny mówią więcej, niż myślisz. Nagraj je po przebudzeniu i odkryj symbole, cykle i ukryte przesłania. Za darmo, bez rejestracji."><meta name="twitter:image" content="https://dzienniksnow.pl/og-image.png">' + jl(home) + '<!--/seo-->'
t = wstaw(t, 'seo', blok, '</head>')
t = re.sub(r'<title>.*?</title>', '<title>Dziennik Snów – darmowy dziennik snów, sennik i numerologia</title>', t, count=1)
t = re.sub(r'<meta name="description" content=".*?" />', '<meta name="description" content="Darmowy dziennik snów: nagraj sen głosem zaraz po przebudzeniu, poznaj symbole i powracające motywy. Sennik, numerologia, Kroniki Akaszy. Bez rejestracji." />', t, count=1)
open(fp, 'w', encoding='utf-8').write(t)
urls = ['/', '/sennik/', '/blog/'] + ['/sennik/' + a for a, _ in SENNIK] + [f'/blog/{p["slug"]}.html' for p in P]
lm = {'/': max(lastmod.values()) if lastmod else None, '/blog/': P[-1]['data']}
for p in P: lm[f'/blog/{p["slug"]}.html'] = p['data']
for k, v in lastmod.items(): lm[k] = v
for a, _ in SENNIK: lm.setdefault('/sennik/' + a, git_date('sennik/' + a))
def lmx(u): return f'<lastmod>{lm[u]}</lastmod>' if lm.get(u) else ''
open(R + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>https://dzienniksnow.pl{u}</loc>{lmx(u)}</url>\n' for u in urls) + '</urlset>\n')
print(len(P), 'artykułów,', len(urls), 'adresów w sitemap')
