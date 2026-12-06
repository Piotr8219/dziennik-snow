# Grafiki do postów na Facebooka (silnik stylów)

Plik `grafiki.js` rysuje kwadratowe grafiki 1080×1080 w 8 różnych stylach: noc, swit, szmaragd, papier, zloto, morze, liczba, pytanie
(podgląd: przyklady-stylow.jpg). Dodatkowo 3 ilustracje bez dużego tekstu (gory, kosmos, lapacz; tekst opcjonalny, mały) — do postów „same obrazki” (podgląd: przyklady-ilustracji.jpg).

Użycie (w stronie, np. przez javascript_tool w Meta Business Suite — wklej całą zawartość pliku, potem):
    const cv = dsGrafika({styl:'swit', l:['Dzień dobry,','*jaki sen Ci się śnił?'], p:'Zapisz go, zanim ucieknie'});
    // linie zaczynające się od * mają kolor akcentu; pole big:'9' tylko dla stylu 'liczba'
    cv.toBlob(b => window.__plik = new File([b],'post.png',{type:'image/png'}));
Potem wgranie pliku jak dotychczas (podmiana HTMLInputElement.prototype.click + DataTransfer).

Zasady (zlecenie Piotra z 6.12.2026): grafiki mają być ZMIENNE i zaskakujące — nigdy ten sam styl dwa razy z rzędu,
mieszaj formaty (pytanie do komentarzy, liczba numerologiczna, cytat, symbol snu, życzenia), zmieniaj tytuły i układ.
Co jakiś czas post z ekranem aplikacji w ramce telefonu albo ze zdjęciem (licencja komercyjna) i nakładką tekstu.
Teksty pozytywne, bez słów negatywnych.
