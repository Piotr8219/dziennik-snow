// Dziennik Snów: anonimowy licznik odwiedzin (bez IP, bez ciasteczek, bez danych osobowych)
(function () {
  try {
    if (localStorage.getItem("ds_bezstat") === "1") return;          // właściciel może wyłączyć liczenie siebie
    if (/bot|crawl|spider|preview|facebookexternalhit|WhatsApp\/|TelegramBot|Slackbot/i.test(navigator.userAgent)) return;
    const strona = location.pathname.replace(/^\/|\.html$/g, "") || "strona główna";
    // Aplikacja liczy się raz dziennie na urządzenie, strona przy każdym wejściu
    const dzis = new Date().toISOString().slice(0, 10);
    if (strona === "app") { if (localStorage.getItem("ds_stat_app") === dzis) return; localStorage.setItem("ds_stat_app", dzis); }
    let id = localStorage.getItem("ds_vid"), nowy = false;
    if (!id) { id = Math.random().toString(36).slice(2) + Date.now().toString(36); localStorage.setItem("ds_vid", id); nowy = true; }
    const ua = navigator.userAgent, ref = document.referrer, q = new URLSearchParams(location.search);
    let zrodlo = q.get("z") || q.get("utm_source") || "";
    if (!zrodlo && ref) {
      const h = new URL(ref).hostname.replace(/^www\./, "");
      if (h === location.hostname || h.endsWith("github.io")) zrodlo = "";
      else if (/whatsapp|wa\.me/.test(h)) zrodlo = "WhatsApp";
      else if (/facebook|fb\.com|fb\.me/.test(h)) zrodlo = "Facebook";
      else if (/instagram/.test(h)) zrodlo = "Instagram";
      else if (/google\./.test(h)) zrodlo = "Google";
      else if (/t\.co|twitter|x\.com/.test(h)) zrodlo = "X / Twitter";
      else if (/tiktok/.test(h)) zrodlo = "TikTok";
      else zrodlo = h;
    }
    if (!zrodlo) zrodlo = /WhatsApp/i.test(ua) ? "WhatsApp" : /FBAN|FBAV/i.test(ua) ? "Facebook" : /Instagram/i.test(ua) ? "Instagram" : "bezpośrednio / komunikator";
    const urzadzenie = /iPad/i.test(ua) ? "iPad" : /iPhone|iPod/i.test(ua) ? "iPhone" : /Android/i.test(ua) ? "Android" : "Komputer";
    const przegladarka = /FBAN|FBAV/i.test(ua) ? "Facebook" : /Instagram/i.test(ua) ? "Instagram" : /; wv\)/.test(ua) ? "w aplikacji" :
      /SamsungBrowser/i.test(ua) ? "Samsung" : /EdgA?\//i.test(ua) ? "Edge" : /Firefox|FxiOS/i.test(ua) ? "Firefox" :
      /CriOS|Chrome/i.test(ua) ? "Chrome" : /Safari/i.test(ua) ? "Safari" : "inna";
    const tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || "");
    const KRAJE = { "Europe/Warsaw": "Polska", "Europe/Amsterdam": "Holandia", "Europe/Berlin": "Niemcy", "Europe/London": "Wielka Brytania",
      "Europe/Dublin": "Irlandia", "Europe/Oslo": "Norwegia", "Europe/Stockholm": "Szwecja", "Europe/Brussels": "Belgia", "Europe/Paris": "Francja",
      "Europe/Vienna": "Austria", "Europe/Prague": "Czechy", "Europe/Copenhagen": "Dania", "Europe/Rome": "Włochy", "Europe/Madrid": "Hiszpania",
      "Europe/Zurich": "Szwajcaria", "Europe/Kiev": "Ukraina", "Europe/Kyiv": "Ukraina", "America/New_York": "USA (wsch.)", "America/Chicago": "USA (centr.)",
      "America/Los_Angeles": "USA (zach.)", "America/Toronto": "Kanada" };
    const region = KRAJE[tz] || tz || "?";
    const zainstalowana = matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
    const kampania = (q.get("utm_campaign") || "").slice(0, 80) || null, reklama = (q.get("utm_content") || "").slice(0, 80) || null;
    // Pierwsze źródło zapamiętujemy, żeby przypisać instalację i sny do reklamy
    if (zrodlo && !/bezpośrednio/.test(zrodlo) && !localStorage.getItem("ds_zr")) localStorage.setItem("ds_zr", JSON.stringify({ z: zrodlo, k: kampania, r: reklama }));
    fetch("https://qtbjrwcwatxgsuwaxklf.supabase.co/rest/v1/wizyty", {
      method: "POST", keepalive: true,
      headers: { apikey: "sb_publishable_AY0XDT4l0agvrRNAkUfjAg_65SUa3zf", "Content-Type": "application/json", Prefer: "return=minimal" },
      body: JSON.stringify({ strona: strona.slice(0, 40), odwiedzajacy: id.slice(0, 40), nowy, zrodlo: zrodlo.slice(0, 60), urzadzenie, przegladarka,
        region: region.slice(0, 60), jezyk: (navigator.language || "").slice(0, 12), zainstalowana, kampania, reklama })
    }).catch(() => {});
  } catch (e) { /* statystyki nigdy nie psują strony */ }
})();

// Zdarzenia lejka (anonimowo) + Piksel Meta, jeśli odwiedzający się zgodził
window.dsZdarzenie = function (nazwa) {
  try {
    if (localStorage.getItem("ds_bezstat") === "1") return;
    let id = localStorage.getItem("ds_vid");
    if (!id) { id = Math.random().toString(36).slice(2) + Date.now().toString(36); localStorage.setItem("ds_vid", id); }
    const ua = navigator.userAgent, q = new URLSearchParams(location.search);
    let zr = {}; try { zr = JSON.parse(localStorage.getItem("ds_zr") || "{}"); } catch (e) {}
    const zrodlo = zr.z || q.get("z") || q.get("utm_source") || (/Instagram/i.test(ua) ? "Instagram" : /FBAN|FBAV/i.test(ua) ? "Facebook" : "bezpośrednio / komunikator");
    const urzadzenie = /iPhone|iPod|iPad/i.test(ua) ? "iPhone" : /Android/i.test(ua) ? "Android" : "Komputer";
    fetch("https://qtbjrwcwatxgsuwaxklf.supabase.co/rest/v1/zdarzenia", {
      method: "POST", keepalive: true,
      headers: { apikey: "sb_publishable_AY0XDT4l0agvrRNAkUfjAg_65SUa3zf", "Content-Type": "application/json", Prefer: "return=minimal" },
      body: JSON.stringify({ odwiedzajacy: id.slice(0, 40), zdarzenie: nazwa, zrodlo: String(zrodlo).slice(0, 60), kampania: zr.k || q.get("utm_campaign") || null, reklama: zr.r || q.get("utm_content") || null, urzadzenie })
    }).catch(() => {});
    if (window.fbq) {
      const std = { instalacja: "CompleteRegistration", nowy_sen: "Lead", kreator: "ViewContent" }[nazwa];
      if (std) window.fbq("track", std, { content_name: nazwa });
      window.fbq("trackCustom", { kreator: "OtwarcieKreatora", pasek_klik: "PrzejscieDoPrzegladarki", instalacja_klik: "KlikInstaluj", instalacja: "Instalacja", nowy_sen: "PierwszySen", powrot: "Powrot" }[nazwa] || nazwa);
    }
  } catch (e) { /* nigdy nie psuje strony */ }
};
// Instalacja: pierwsze uruchomienie z ikony; powrót: kolejny dzień w aplikacji
(function () {
  try {
    const st = matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
    if (!st) return;
    const dzis = new Date().toISOString().slice(0, 10);
    if (!localStorage.getItem("ds_inst")) { localStorage.setItem("ds_inst", dzis); localStorage.setItem("ds_ostatni", dzis); setTimeout(() => window.dsZdarzenie("instalacja"), 1500); }
    else if (localStorage.getItem("ds_ostatni") !== dzis) { localStorage.setItem("ds_ostatni", dzis); setTimeout(() => window.dsZdarzenie("powrot"), 1500); }
  } catch (e) {}
})();
