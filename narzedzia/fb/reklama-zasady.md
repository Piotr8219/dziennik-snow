# Reklamy Dziennika Snów – zasady (zapisane z ustaleń Piotra, stan 21.12.2026)

- Konto reklamowe: „Dziennik Snów" w portfolio Meta DziennikSnow.pl. Na razie reklamy tylko na Instagramie (wizyty w profilu i obserwujący), Polska.
- Budżet: ok. 8 zł dziennie od 18.12.2026 (zastępuje wcześniejsze ok. 2 zł dziennie i limit 50 zł na miesiąc). Claude ma wolną rękę w optymalizacji pod więcej instalacji i obserwujących. Nic płatnego bez zgody Piotra na konkretną kwotę. W Meta zawsze „Może później", nigdy „Promuj" bez jego zgody.
- Rola Claude'a: profesjonalny reklamodawca Facebooka i Instagrama. Używa wszystkich opcji Mety (targetowanie, formaty, warianty A/B, miejsca wyświetlania, popularne dźwięki i Inspiracja), sprawdza, jak działają algorytmy, proponuje nowe pomysły sam, maksymalizuje wyświetlenia, polubienia i obserwujących.
- Imię i nazwisko Piotra nie mogą być widoczne nigdzie: reklamy, pola reklamodawcy i płatnika, strony publiczne. Tylko „Dziennik Snów".
- Linki: także do artykułów z bloga i przekierowania wewnętrzne (?z=...), żeby maksymalnie zoptymalizować stronę.
- Rolki mają znacznie lepszy zasięg niż zwykłe posty, więc częściej też jako reklamy. Muzyka zawsze wesoła, skoczna, za każdym razem inna.
- Teksty pozytywne: bez słów stres, problem, nerwy, strach, lęk.
- Hasztagi pisane bez polskich znaków.
- Po kilku dniach porównać liczbę instalacji z wydatkiem (źródło instalacji: Supabase i Kampanix).

## Stan
- Reklama „Rolka – Obserwuj A" trwa do 24.12.2026.
- Plan reklamy „Polub stronę" na 6.01.2027: cel „Polub stronę" już nie istnieje w Meta (16.12), trzeba wybrać inny cel.
- Kampanix (bot do reklam) uczy się na koncie Dziennik Snów, tryb „pytaj przed zmianą", codzienna kontrola o 5:00. Ręczne zmiany Claude'a i bot mają działać na wspólnej wiedzy.

## Dane techniczne (z rozmowy o Kampanixie, stan na 18.12.2026)
- Kampanix: https://kampanix.vercel.app (panel: /panel), repozytorium Piotr8219/kampanix, osobna baza Neon. Ramka „Autopilot" w projekcie „Dziennik snow": tryb „pytaj przed zmianą", kontrola codziennie ok. 5:00 (cron 03:50 UTC; po zmianie na czas letni przesunąć).
- Meta: portfolio „Kampanix" (dawniej Nanoskala) ID 761522564756672, aplikacja Kampanix ID 1176703241980737, użytkownik systemowy „Kampanix Bot" (tylko reklamy i statystyki, bez płatności, postów i wiadomości).
- Konto reklamowe Dziennik Snów: act_1677832873891120. Strona Facebook 1373597572512831, Instagram 17841450561687633.
- Reklamy 18.12: „Reklama wideo v5" (zwycięzca, ok. 0,99 zł za wejście, budżet 80 zł do 24.12, ok. 8 zł dziennie), rolka „Obserwuj A" wstrzymana (3,77 zł za wejście), Instagram Feed wyłączony (6,22 zł bez wejść). Miejsca: Instagram Reels i Stories, Facebook Feed, Stories i Reels.
- Do zrobienia przez Piotra (Meta wymaga właściciela): doładować saldo przedpłaty i podnieść limit konta z 50 do 100 zł (przy 8 zł dziennie reklamy stają).
- Płatności w Kampanixie wyłączone (wersja testowa za darmo), strony prawne pokazują tylko nazwę Kampanix i e-mail. Weryfikacja firmy w Meta odłożona.
- Pomysły z tamtej rozmowy: strona /start dla reklam (zrobiona 18.12 jako ekran startowy), nowe rolki z nagrań ekranu, tygodniowy wpis liczby obserwujących Instagrama, za ok. tydzień ewentualnie pełny autopilot z limitem dziennym 10 zł.
