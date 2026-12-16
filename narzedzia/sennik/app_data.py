# Wstawia dane sennika do app.html (osadzone, działa offline). Uruchom z katalogu repo: python3 narzedzia/sennik/app_data.py
import re, json, glob, sys
sys.path.insert(0, 'narzedzia/sennik')
import hasla2
EXTRA = {'placzu':'plakac,plakalem,plakalam,plakal,plakala,lzy','jedzeniu':'jadlem,jadlam,jadl,jadla,jem','kapieli':'kapac,kapalem,kapalam,kapal','bojce':'bilem,bilam,bil sie,bije,bic','smiechu':'smialem,smialam,smial,smiala','wilku':'wilka','koniu':'konia','zlodzieju':'zlodzieja,okradli,okradziono'}
newkw = {h[0]: h[6].split(',') for h in hasla2.H}
a = open('app.html', encoding='utf8').read()
m = re.search(r'const SENNIK = (\[.*?\]);\n', a, re.S)
oldw = {x['s']: x['w'] for x in json.loads(m.group(1))}
items = []
for f in sorted(glob.glob('sennik/sen-o-*.html')):
    slug = f.split('sen-o-')[1][:-5]
    s = open(f, encoding='utf8').read()
    t = re.search(r'<h1>(.*?)</h1>', s).group(1).replace(' – co oznacza?', '')
    body = s[s.find('<h1>'):]
    intro = re.search(r'</h1><p>(.*?)</p>', body).group(1)
    ks = re.findall(r'<div class="k"><b>(.*?)</b><p>(.*?)</p></div>', body)
    qs = re.findall(r'<li>(.*?)</li>', body.split('Zadaj sobie pytania')[1].split('</ul>')[0])
    w = list(oldw.get(slug) or newkw[slug])
    for x in EXTRA.get(slug, '').split(','):
        if x and x not in w: w.append(x)
    items.append({'s': slug, 't': t, 'i': intro, 'k': ks, 'q': qs, 'w': w})
a = a[:m.start()] + 'const SENNIK = ' + json.dumps(items, ensure_ascii=False, separators=(',', ':')) + ';\n' + a[m.end():]
open('app.html', 'w', encoding='utf8').write(a)
print(len(items), 'haseł w apce')
