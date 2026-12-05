# Blog Dziennika Snów

- Artykuły: `posty.json` (lista, najnowszy na końcu). Pola: slug (bez polskich znaków), tytul, opis (do 155 znaków), data (RRRR-MM-DD), kategoria, obraz_tytul (krótki napis na grafice, \n = nowa linia), obraz_pod (podtytuł), hasztagi = lista 5–8 hasztagów BEZ polskich znaków i bez # (np. ["sny","jung","dziennikSnow"]; zawsze dziennikSnow), tresc = lista bloków: ["h","Nagłówek"] albo ["p","Akapit"] albo ["li",["punkt","punkt"]].
- Generowanie: `python3 narzedzia/blog/gen.py` (z katalogu głównego repo) tworzy `blog/*.html`, grafiki `blog/img/*.jpg` i `sitemap.xml`.
- Zasady: własne teksty po polsku, 500–800 słów, pozytywny ton, bez cytowania cudzych książek, grafiki rysowane (bez zdjęć osób), na końcu CTA do aplikacji (https://dzienniksnow.pl/?z=blog).
- Grafiki: generator sam zmienia paletę i motyw (księżyc, słońce, planeta, gwiazda, chmury, góry) wg kolejności artykułu; opcjonalnie pole "motyw" w posty.json wymusza motyw.
- Od artykułu nr 7: na zmianę grafika w stałej palecie (jedna z 6 dotychczasowych) i w świeżo wymyślonych kolorach (losowy odcień i motyw z nazwy artykułu).
- SEO (automatycznie przy każdym uruchomieniu gen.py): dane strukturalne JSON-LD (BlogPosting/Article, BreadcrumbList, WebSite, aplikacja, FAQ na stronie głównej), tagi robots/twitter/og, canonical, sitemap z lastmod, linki blog <-> sennik (sekcje „Sprawdź w senniku” i „Z bloga Dziennika Snów”). Znaczniki <!--seo--> i <!--blog--> w stronach sennika są nadpisywane, nie duplikowane.
