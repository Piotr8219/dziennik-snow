import json, os, glob, html, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
B = os.path.join(R, 'blog'); os.makedirs(B + '/img', exist_ok=True)
P = json.load(open(os.path.join(os.path.dirname(__file__), 'posty.json'), encoding='utf-8'))
e = html.escape
F = "/usr/share/fonts/truetype/dejavu/"
def obraz(p):
    W, H = 1200, 630; img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=(int(16+34*t), int(12+16*t), int(50+70*t)))
    g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse([380, 40, 820, 400], fill=130); g = g.filter(ImageFilter.GaussianBlur(100))
    img = Image.composite(Image.new("RGB", (W, H), (110, 80, 210)), img, g); d = ImageDraw.Draw(img)
    random.seed(sum(map(ord, p['slug'])))
    for _ in range(200):
        x, y = random.randint(0, W), random.randint(0, H); b = random.randint(150, 255); d.ellipse([x-1, y-1, x+1, y+1], fill=(b, b, 255))
    gold = (244, 190, 90)
    m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m); cx, cy, r = 600, 150, 70
    md.ellipse([cx-r, cy-r, cx+r, cy+r], fill=255); md.ellipse([cx-r+42, cy-r-18, cx+r+42, cy+r-18], fill=0)
    img.paste(Image.new("RGB", (W, H), gold), (0, 0), m); d = ImageDraw.Draw(img)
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
def page(title, desc, path, body, img=None):
    og = f'<meta property="og:image" content="https://dzienniksnow.pl{img}">' if img else '<meta property="og:image" content="https://dzienniksnow.pl/og-image.png">'
    return f'<!DOCTYPE html><html lang="pl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#060913"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="https://dzienniksnow.pl{path}"><meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="https://dzienniksnow.pl{path}">{og}<meta property="og:locale" content="pl_PL"><link rel="icon" type="image/png" href="/icon-192.png"><style>{CSS}</style></head><body><div class="w wb">{body}</div><script src="/pixel.js" defer></script></body></html>'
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
for i, p in enumerate(P):
    obraz(p)
    rel = [x for x in P if x['slug'] != p['slug']][-3:]
    main = (f'<h1>{e(p["tytul"])}</h1><div class="meta">{e(p["data"])} · {e(p["kategoria"])}</div>'
            f'<img class="hero" src="/blog/img/{p["slug"]}.jpg" alt="{e(p["tytul"])}">' + blocks(p['tresc']) + hasz(p) + CTA
            + ('<h2>Czytaj dalej</h2>' + ''.join(f'<a class="post" href="/blog/{r["slug"]}.html"><div><b>{e(r["tytul"])}</b><p>{e(r["opis"])}</p></div></a>' for r in rel) if rel else ''))
    body = '<nav><a href="/">Dziennik Snów</a> › <a href="/blog/">Blog</a></nav>' + lay(p["slug"], main)
    open(f'{B}/{p["slug"]}.html', 'w', encoding='utf-8').write(page(p['tytul'] + ' | Dziennik Snów', p['opis'], f'/blog/{p["slug"]}.html', body, f'/blog/img/{p["slug"]}.jpg'))
lista = ''.join(f'<a class="post" href="/blog/{p["slug"]}.html"><img src="/blog/img/{p["slug"]}.jpg" alt="" loading="lazy"><div><b>{e(p["tytul"])}</b><p>{e(p["opis"])}</p><span class="meta">{e(p["data"])} · {e(p["kategoria"])}</span></div></a>' for p in reversed(P))
open(f'{B}/index.html', 'w', encoding='utf-8').write(page('Blog o snach, psychologii i numerologii | Dziennik Snów', 'Artykuły o snach, Carlu Jungu, numerologii, Kronikach Akaszy i świadomym śnieniu. Praktyczne wskazówki, jak zapamiętywać i rozumieć swoje sny.', '/blog/', '<nav><a href="/">Dziennik Snów</a> › Blog</nav>' + lay(None, '<h1>Blog Dziennika Snów</h1><p>O snach, psychologii, numerologii i świadomym śnieniu.</p>' + lista + CTA)))
urls = ['/', '/sennik/', '/blog/'] + [u.replace(R, '') for u in sorted(glob.glob(R + '/sennik/sen-*.html'))] + [f'/blog/{p["slug"]}.html' for p in P]
open(R + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>https://dzienniksnow.pl{u}</loc></url>\n' for u in urls) + '</urlset>\n')
print(len(P), 'artykułów,', len(urls), 'adresów w sitemap')
