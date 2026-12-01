/* News & Offers — reads the same live feed as espousalsobha.com/news (window.ESPOUSAL_NEWS)
   and shows the current posts. Posts disappear by themselves when their offer ends. */
(function () {
  'use strict';
  var BASE = 'https://espousalsobha.com/news/';
  var MY = document.documentElement.lang === 'my';
  var HOME = MY ? '/' : '/en/';
  var L = MY ? {
    ends: 'ကမ်းလှမ်းချက် ကုန်ဆုံးရန်', days: 'ရက်', hours: 'နာရီ', mins: 'မိနစ်',
    terms: 'စည်းကမ်းချက်များ', ask: 'ကျွန်ုပ်တို့ အဖွဲ့ကို မေးမြန်းရန်', empty: 'လက်ရှိ သတင်း မရှိသေးပါ။ မကြာမီ ပြန်လည် ကြည့်ရှုပါ။',
    tags: { Offer: 'ကမ်းလှမ်းချက်', Launch: 'ပရောဂျက်သစ်', Update: 'သတင်း', 'Price Update': 'စျေးနှုန်း', Event: 'ပွဲ' }
  } : {
    ends: 'Offer ends in', days: 'days', hours: 'hours', mins: 'mins',
    terms: 'Terms & conditions', ask: 'Ask our team', empty: 'No current news. Please check back soon.', tags: {}
  };
  // Pages that exist on this site (the rest open on espousalsobha.com).
  var PAGES = { sobhacentral: 'sobha-central.html', 'sobha-sanctuary': 'sobha-sanctuary.html', 'sobha-elwood': 'sobha-elwood.html', 'sobha-city': 'sobha-city.html', 'the-element': 'the-element.html' };

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  // Indian-rupee amounts are for the India site only.
  function clean(s) { return String(s).replace(/\s*\((?:≈|about)\s*₹[^)]*\)/g, '').replace(/,?\s*≈\s*₹[\d.,]+\s*(?:Cr|Lakh|crore|lakh)\*?/g, ''); }
  function media(u) { try { return new URL(u, BASE).href; } catch (e) { return ''; } }
  function link(h) {
    if (!h || h.charAt(0) === '#') return '#contact';
    var m = h.match(/^\/([^\/#]+)\/?(#.*)?$/);
    if (m && PAGES[m[1]]) return HOME + PAGES[m[1]] + (m[2] === '#phase-2' ? m[2] : '');
    try { return new URL(h, 'https://espousalsobha.com/').href; } catch (e) { return '#contact'; }
  }
  function fmtDate(d) {
    var t = new Date(d + 'T12:00:00+04:00');
    return isNaN(t) ? '' : t.toLocaleDateString(MY ? 'my-MM' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
  }
  function left(ends) {
    var ms = Date.parse(ends) - Date.now(); if (ms <= 0) return '';
    var m = Math.floor(ms / 60000), d = Math.floor(m / 1440), h = Math.floor(m % 1440 / 60), mi = m % 60;
    return '<b>' + d + '</b> ' + L.days + ' <b>' + h + '</b> ' + L.hours + ' <b>' + mi + '</b> ' + L.mins;
  }

  var box = document.getElementById('newsList');
  if (!box) return;
  var items = (window.ESPOUSAL_NEWS || []).filter(function (n) { return !n.ends || Date.parse(n.ends) > Date.now(); });
  if (!items.length) { box.innerHTML = '<p class="note">' + L.empty + '</p>'; return; }

  box.innerHTML = items.map(function (n) {
    var img = n.video
      ? '<div class="nw__media"><video controls playsinline preload="none" poster="' + esc(media(n.image || '')) + '"><source src="' + esc(media(n.video)) + '" type="video/mp4"></video></div>'
      : (n.image ? '<a class="nw__media' + (n.fit === 'contain' ? ' nw__media--contain' : '') + '" href="' + esc(media(n.image)) + '" target="_blank" rel="noopener"><img src="' + esc(media(n.image)) + '" alt="' + esc(n.title) + '" loading="lazy"></a>' : '');
    var body = (n.body || []).map(function (p) { return '<p>' + esc(clean(p)) + '</p>'; }).join('');
    var terms = (n.terms || []).filter(function (t) { return !/rupee|₹/i.test(t); });
    var termsHtml = terms.length ? '<details class="nw__terms"><summary>' + L.terms + '</summary><ul>' + terms.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul></details>' : '';
    var cd = n.ends && !n.noCountdown ? '<p class="nw__ends" data-ends="' + esc(n.ends) + '">' + L.ends + ': ' + left(n.ends) + '</p>' : '';
    var links = (n.links || (n.link ? [n.link] : [])).map(function (k) {
      var href = link(k.href), ext = /^https?:/.test(href);
      return '<a class="btn btn--gold" href="' + esc(href) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + esc(k.label) + '</a>';
    }).join('');
    var ask = '<button class="btn btn--line" data-enquire="general" data-item="' + esc(n.project || n.title) + '">' + L.ask + '</button>';
    return '<article class="nw">' + img + '<div class="nw__body">' +
      '<p class="nw__meta"><span class="nw__tag">' + esc(L.tags[n.tag] || n.tag) + '</span>' + esc(n.project || '') + ' · ' + fmtDate(n.date) + '</p>' +
      '<h2 class="nw__title">' + esc(clean(n.title)) + '</h2>' + body + cd + termsHtml +
      '<div class="nw__actions">' + links + ask + '</div></div></article>';
  }).join('');

  setInterval(function () {
    Array.prototype.forEach.call(box.querySelectorAll('[data-ends]'), function (el) {
      var t = left(el.getAttribute('data-ends'));
      if (t) el.innerHTML = L.ends + ': ' + t; else el.closest('.nw').remove();
    });
  }, 30000);
})();
