# Generator stron sennika + indeks + sitemap + dane do apki. Uruchom: python3 narzedzia/sennik/gen.py
import re, json, sys, random, html as H_
sys.path.insert(0, 'narzedzia/sennik')
import hasla2
HAS = hasla2.H
ROOT = '.'
TPL = open(f'{ROOT}/sennik/sen-o-deszczu.html', encoding='utf8').read()
DATA = '2026-12-16'
GRP = {'zwierzeta':'Zwierzęta','ludzie':'Ludzie','miejsca':'Miejsca i podróże','zywioly':'Żywioły i niebo','przedmioty':'Przedmioty i symbole','czynnosci':'Czynności i emocje','cialo':'Ciało i zdrowie'}
e = lambda t: H_.escape(t, quote=False)
def short(t, n=155):
    if len(t) <= n: return t
    c = t[:n].rsplit(' ', 1)[0]; return c.rstrip(',;:') + '…'
by_grp = {}
for h in HAS: by_grp.setdefault(h[2], []).append(h)
OLDL = {'pieniadzach':'o pieniądzach','samochodzie':'o samochodzie','lesie':'o lesie','gorach':'o górach','pajaku':'o pająku','rybach':'o rybach','schodach':'o schodach','lustrze':'o lustrze','drodze':'o drodze','wodzie':'o wodzie','ogniu':'o ogniu','psie':'o psie'}
old = ['pieniadzach','samochodzie','lesie','gorach','pajaku','rybach','schodach','lustrze','drodze','wodzie','ogniu','psie']
def make(h):
    slug, o, grp, intro, meanings, qs, kw = h
    name = f'Sen {o}'
    title = f'{name} – co oznacza? Znaczenie i interpretacja'
    desc = short(f'{name}: co może oznaczać? ' + intro.split('. ')[0].rstrip('.') + '. Możliwe znaczenia, pytania do siebie i wskazówki.')
    s = TPL
    s = s.replace('Sen o deszczu – co oznacza? Znaczenie i interpretacja', title)
    s = s.replace('Sen o deszczu: co może oznaczać? Psychologiczne znaczenie symbolu, pytania do siebie i wskazówki, jak go zapisać i zrozumieć.', e(desc).replace('"','&quot;'))
    s = s.replace('sen-o-deszczu.html', f'sen-o-{slug}.html')
    s = s.replace('2026-11-29', DATA).replace('2026-12-14', DATA)
    i = s.index('<h1>'); j = s.index('<div class="cta">')
    body = f'<h1>{name} – co oznacza?</h1><p>{e(intro)}</p><h2>Możliwe znaczenia</h2>' + ''.join(f'<div class="k"><b>{e(t)}</b><p>{e(d)}</p></div>' for t, d in meanings)
    body += '<h2>Zadaj sobie pytania</h2><ul>' + ''.join(f'<li>{e(q)}</li>' for q in qs) + '</ul>'
    body += f'<h2>Jak pracować z tym snem</h2><p>Zapisz sen {o} zaraz po przebudzeniu, zanim wspomnienie się rozmyje. Zanotuj obrazy, ale też emocje: czy czułeś spokój, ciekawość, czy napięcie. Dopisz jedno zdanie o tym, z czym ten motyw kojarzy Ci się w Twoim życiu. Po kilku tygodniach zobaczysz, czy wraca i co próbuje Ci pokazać.</p>'
    s = s[:i] + body + s[j:]
    rel = [x for x in by_grp[grp] if x[0] != slug]
    k = by_grp[grp].index(h)
    pick = [by_grp[grp][(k + d) % len(by_grp[grp])] for d in (1, 2, 3)]
    links = ''.join(f'<a href="/sennik/sen-o-{x[0]}.html">Sen {x[1]}</a>' for x in pick)
    links += f'<a href="/sennik/sen-o-{old[k % len(old)]}.html">Sen {OLDL[old[k % len(old)]]}</a>'
    s = re.sub(r'<h2>Zobacz też</h2><p class="rel">.*?</p>', f'<h2>Zobacz też</h2><p class="rel">{links}</p>', s, count=1, flags=re.S)
    s = s.replace('Sen o deszczu', name)
    return s
for h in HAS:
    open(f'{ROOT}/sennik/sen-o-{h[0]}.html', 'w', encoding='utf8').write(make(h))
# indeks
idx = open(f'{ROOT}/sennik/index.html', encoding='utf8').read()
idx = re.sub(r'<!--nowe-->.*?<!--/nowe-->', '', idx, flags=re.S)
extra = '<!--nowe-->' + ''.join(f'<h2>{GRP[g]}</h2><div class="g">' + ''.join(f'<a href="/sennik/sen-o-{x[0]}.html">Sen {x[1]}</a>' for x in by_grp[g]) + '</div>' for g in GRP) + '<!--/nowe-->'
m = re.search(r'(<div class="g">.*?</div>)', idx, re.S)
idx = idx[:m.end()] + extra + idx[m.end():]
open(f'{ROOT}/sennik/index.html', 'w', encoding='utf8').write(idx)
# sitemap
sm = open(f'{ROOT}/sitemap.xml', encoding='utf8').read()
for h in HAS:
    u = f'https://dzienniksnow.pl/sennik/sen-o-{h[0]}.html'
    if u not in sm: sm = sm.replace('</urlset>', f'<url><loc>{u}</loc><lastmod>{DATA}</lastmod></url>\n</urlset>')
open(f'{ROOT}/sitemap.xml', 'w', encoding='utf8').write(sm)
print('stron:', len(HAS))
