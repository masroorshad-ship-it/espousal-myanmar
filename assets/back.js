/* Back button — shown on every page except the two home pages (/ and /en/).
   Goes to the previous page when the visitor came from this website, otherwise to the home page in the same language. */
(function () {
  'use strict';
  var p = location.pathname;
  if (p === '/' || p === '/index.html' || p === '/en/' || p === '/en/index.html') return;
  var MY = document.documentElement.lang === 'my';
  var HOME = MY ? '/' : '/en/';
  var LABEL = MY ? 'နောက်သို့' : 'Back';

  var css = '' +
    '.backbtn{position:fixed;left:20px;bottom:24px;z-index:70;display:inline-flex;align-items:center;gap:8px;' +
    'padding:11px 18px 11px 14px;border:1px solid rgba(201,163,95,.6);background:rgba(11,13,28,.88);' +
    '-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:#f1dcaa;' +
    'font:500 12px/1 Jost,"Noto Sans Myanmar",system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;cursor:pointer;' +
    'box-shadow:0 8px 24px rgba(0,0,0,.35);transition:background .3s,color .3s,transform .3s}' +
    '.backbtn:hover,.backbtn:focus-visible{background:#c9a35f;color:#0b0d1c}' +
    '.backbtn svg{width:16px;height:16px;flex:none}' +
    '@media (max-width:860px){.backbtn{left:16px;padding:10px 14px 10px 11px;font-size:11px}}' +
    '@media print{.backbtn{display:none}}';

  function sameSiteReferrer() {
    try { return document.referrer && new URL(document.referrer).origin === location.origin; } catch (e) { return false; }
  }

  // Keep the button above any bar fixed to the bottom of the screen (e.g. the phone action bar).
  function placeAboveBars(btn) {
    var lift = 0;
    var all = document.body.getElementsByTagName('*');
    for (var i = 0; i < all.length; i++) {
      var el = all[i];
      if (el === btn || btn.contains(el)) continue;
      var cs = getComputedStyle(el);
      if (cs.position !== 'fixed' || cs.display === 'none' || cs.visibility === 'hidden') continue;
      var r = el.getBoundingClientRect();
      if (r.width > innerWidth * 0.6 && r.height > 0 && r.height < 140 && r.bottom >= innerHeight - 2) lift = Math.max(lift, r.height);
    }
    btn.style.bottom = (lift ? lift + 12 : (innerWidth <= 860 ? 16 : 24)) + 'px';
  }

  function init() {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'backbtn'; btn.setAttribute('aria-label', MY ? 'နောက်သို့ ပြန်သွားရန်' : 'Go back');
    btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>' + LABEL;
    btn.addEventListener('click', function () {
      if (sameSiteReferrer() && history.length > 1) history.back();
      else location.href = HOME;
    });
    document.body.appendChild(btn);
    placeAboveBars(btn);
    var t; addEventListener('resize', function () { clearTimeout(t); t = setTimeout(function () { placeAboveBars(btn); }, 150); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
