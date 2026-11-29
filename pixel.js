// Dziennik Snów — Piksel Meta ładowany dopiero po zgodzie odwiedzającego (RODO).
(function () {
  var ID = "2068120407210664";
  var KLUCZ = "ds_cookies_zgoda"; // "tak" albo "nie"
  var zgoda = null;
  try { zgoda = localStorage.getItem(KLUCZ); } catch (e) {}

  function pixel() {
    if (window.fbq) return;
    !function (f, b, e, v, n, t, s) {
      if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = [];
      t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
    }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
    fbq("init", ID);
    fbq("track", "PageView");
  }

  function pasek() {
    var d = document.createElement("div");
    d.setAttribute("role", "dialog");
    d.setAttribute("aria-label", "Zgoda na pliki cookies");
    d.style.cssText = "position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;max-width:560px;margin:0 auto;background:#141a33;color:#e8e8f5;border:1px solid #3a3f6b;border-radius:14px;padding:14px 16px;font:14px/1.45 system-ui,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.45)";
    d.innerHTML = '<div style="margin-bottom:10px">🍪 Pomóż nam dotrzeć do osób, którym Dziennik Snów da najwięcej radości. Ciasteczka Mety pokażą nam, które posty zachwycają. Włączamy je wyłącznie za Twoją zgodą.</div>' +
      '<div style="display:flex;gap:14px;justify-content:flex-end;align-items:center;flex-wrap:wrap">' +
      '<button id="dsCookNie" style="background:none;border:0;color:#8f93b8;font:12px system-ui,sans-serif;text-decoration:underline;cursor:pointer;padding:4px">Nie teraz</button>' +
      '<button id="dsCookTak" style="background:#8b7bff;color:#0b0d1c;border:0;border-radius:10px;padding:10px 22px;font:inherit;font-weight:700;cursor:pointer">Chętnie pomogę 💜</button></div>';
    document.body.appendChild(d);
    function zamknij(w) {
      try { localStorage.setItem(KLUCZ, w); } catch (e) {}
      d.remove();
      if (w === "tak") pixel();
    }
    document.getElementById("dsCookTak").onclick = function () { zamknij("tak"); };
    document.getElementById("dsCookNie").onclick = function () { zamknij("nie"); };
  }

  if (zgoda === "tak") pixel();
  else if (zgoda !== "nie") {
    if (document.body) pasek(); else document.addEventListener("DOMContentLoaded", pasek);
  }
})();
