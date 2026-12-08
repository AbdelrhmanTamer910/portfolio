/* Renders the page body from content.json so the CMS can change it without code.
   If content.json is missing or invalid, the static HTML stays as it is. */
(function () {
  "use strict";

  var esc = function (s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  };
  var ext = 'target="_blank" rel="noopener noreferrer"';

  function render(c) {
    var m = c.meta || {};
    var hero = c.hero || {};
    var about = c.about || {};
    var services = c.services || {};
    var work = c.work || {};
    var exp = c.experience || {};
    var certs = c.certificates || {};
    var awards = c.awards || {};
    var edu = c.education || {};
    var contact = c.contact || {};

    var out = [];

    out.push('<section class="hero" data-reveal><div class="wrap hero-inner">');
    if (hero.photo) out.push('<div class="hero-avatar"><img src="' + esc(hero.photo) + '" alt="Portrait of ' + esc(hero.title || m.name) + '" width="168" height="168"></div>');
    out.push('<p class="kicker">' + esc(hero.kicker) + "</p>");
    out.push("<h1>" + esc(hero.title || m.name) + "</h1>");
    out.push('<p class="role">' + esc(hero.role || m.title) + "</p>");
    out.push('<p class="lede">' + esc(hero.lede) + "</p>");
    out.push('<div class="hero-actions">');
    var ICO_WA = '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-2-1.2 7.4 7.4 0 0 1-1.3-1.7c-.1-.2 0-.4.1-.5l.4-.5.3-.4v-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4 5.2 5.2 0 0 0 3.2.6 2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3Z"/></svg>';
    var ICO_EM = '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><path fill="currentColor" d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm9 7.2 7.5-4.7H4.5L12 12.2ZM4 8.3V17h16V8.3l-7.4 4.6a1 1 0 0 1-1.2 0L4 8.3Z"/></svg>';
    var ICO_LI = '<svg viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3V9Zm7 0h3.8v1.7h.1a4.2 4.2 0 0 1 3.7-2c4 0 4.7 2.5 4.7 5.8V21h-4v-5.8c0-1.4 0-3.2-2-3.2s-2.3 1.5-2.3 3.1V21h-4V9Z"/></svg>';
    out.push('<a class="btn btn-primary" href="' + esc(m.whatsapp) + '" ' + ext + '>' + ICO_WA + 'WhatsApp me</a>');
    out.push('<a class="btn" href="mailto:' + esc(m.email) + '">' + ICO_EM + 'Email</a>');
    out.push('<a class="btn" href="' + esc(m.linkedin) + '" ' + ext + '>' + ICO_LI + 'LinkedIn</a>');
    out.push("</div>");
    out.push('<p class="hero-note">' + esc(hero.note) + "</p>");
    out.push("</div></section>");

    if (c.stats && c.stats.length) {
      out.push('<section class="stats" aria-label="Numbers"><div class="wrap stats-grid">');
      c.stats.forEach(function (s) {
        out.push('<div class="stat"><span class="stat-num">' + esc(s.value) +
          '</span><span class="stat-label">' + esc(s.label) + "</span></div>");
      });
      out.push("</div></section>");
    }

    out.push('<section id="about" class="section"><div class="wrap about-grid"><div>');
    out.push('<p class="label">About</p>');
    out.push("<h2>" + esc(about.heading) + "</h2>");
    out.push("<p>" + esc(about.intro) + "</p>");
    (about.blocks || []).forEach(function (b) {
      out.push("<p><strong>" + esc(b.label) + "</strong> " + esc(b.text) + "</p>");
    });
    out.push("<p>" + esc(about.closing) + "</p>");
    out.push('</div><aside class="fact-card"><p class="label">At a glance</p><dl>');
    (about.facts || []).forEach(function (f) {
      out.push("<div><dt>" + esc(f.term) + "</dt><dd>" + esc(f.value) + "</dd></div>");
    });
    out.push("</dl></aside></div></section>");

    out.push('<section id="services" class="section section-alt"><div class="wrap">');
    out.push('<p class="label">Services</p>');
    out.push("<h2>" + esc(services.heading) + "</h2>");
    out.push('<p class="section-intro">' + esc(services.intro) + "</p>");
    out.push('<div class="cards">');
    (services.items || []).forEach(function (s) {
      out.push('<article class="card"><h3>' + esc(s.title) + "</h3><p>" + esc(s.blurb) + "</p><ul>");
      (s.points || []).forEach(function (p) { out.push("<li>" + esc(p) + "</li>"); });
      out.push("</ul></article>");
    });
    out.push("</div>");
    out.push('<p class="services-note">' + esc(services.note) + "</p>");
    out.push("</div></section>");

    out.push('<section id="work" class="section" data-reveal><div class="wrap">');
    out.push('<p class="label">Selected work</p>');
    out.push("<h2>" + esc(work.heading) + "</h2>");
    out.push('<div class="work-grid">');
    (work.items || []).forEach(function (w) {
      out.push('<article class="work-card' + (w.feature ? ' work-feature' : '') + '" data-reveal><p class="work-tag">' + esc(w.tag) + "</p><h3>" +
        esc(w.title) + "</h3><p>" + esc(w.text) + '</p><p class="work-metric">' + esc(w.metric) +
        "</p></article>");
    });
    out.push("</div></div></section>");

    out.push('<section id="experience" class="section section-alt"><div class="wrap">');
    out.push('<p class="label">Experience</p>');
    out.push("<h2>" + esc(exp.heading) + "</h2>");
    out.push('<ol class="timeline">');
    (exp.items || []).forEach(function (e) {
      out.push("<li><div class=\"tl-head\"><h3>" + esc(e.role) + '</h3><span class="tl-when">' +
        esc(e.when) + '</span></div><p class="tl-org">' + esc(e.org) + "</p><p>" + esc(e.text) +
        "</p></li>");
    });
    out.push("</ol></div></section>");

    out.push('<section id="certificates" class="section" data-reveal><div class="wrap">');
    out.push('<p class="label">Certificates</p>');
    out.push("<h2>" + esc(certs.heading) + "</h2>");
    out.push('<p class="section-intro">' + esc(certs.intro) + "</p>");
    out.push('<div class="cert-grid">');
    (certs.items || []).forEach(function (k) {
      out.push('<button class="cert" type="button" data-full="' + esc(k.img) + '" data-title="' +
        esc(k.title + " — " + k.detail) + '"><img src="' + esc(k.img) + '" alt="' + esc(k.title) +
        ' certificate" loading="lazy"><span class="cert-body"><strong>' + esc(k.title) +
        "</strong><span>" + esc(k.detail) + "</span></span>" + (k.desc ? '<p class="cert-desc">' + esc(k.desc) + '</p>' : '') + "</button>");
    });
    out.push("</div>");
    out.push('<p class="also">' + esc(certs.also) + "</p>");
    out.push("</div></section>");

    out.push('<section id="awards" class="section section-alt"><div class="wrap">');
    out.push('<p class="label">Awards &amp; recognition</p>');
    out.push("<h2>" + esc(awards.heading) + "</h2>");
    out.push('<ul class="awards">');
    (awards.items || []).forEach(function (a) {
      out.push('<li><span class="aw-when">' + esc(a.when) + '</span><span class="aw-what">' +
        esc(a.what) + "</span></li>");
    });
    out.push("</ul></div></section>");

    out.push('<section id="education" class="section"><div class="wrap two-col"><div>');
    out.push('<p class="label">Education</p><h2>Study</h2>');
    (edu.items || []).forEach(function (e) {
      out.push('<div class="edu"><h3>' + esc(e.school) + '</h3><p class="tl-org">' +
        esc(e.programme) + "</p><p>" + esc(e.text) + "</p></div>");
    });
    out.push('</div><div><p class="label">Skills &amp; tools</p><h2>What I work in</h2><ul class="chips">');
    (edu.skills || []).forEach(function (s) { out.push("<li>" + esc(s) + "</li>"); });
    out.push('</ul><ul class="chips chips-soft">');
    (edu.strengths || []).forEach(function (s) { out.push("<li>" + esc(s) + "</li>"); });
    out.push("</ul></div></div></section>");

    out.push('<section id="contact" class="section contact"><div class="wrap contact-inner">');
    out.push('<p class="label">Contact</p>');
    out.push("<h2>" + esc(contact.heading) + "</h2>");
    out.push('<p class="contact-lede">' + esc(contact.lede) + "</p>");
    out.push('<div class="contact-cards">');
    out.push('<a class="contact-card" href="' + esc(m.whatsapp) + '" ' + ext +
      '><span class="cc-label">WhatsApp</span><span class="cc-value">' + esc(m.phone_display) +
      '</span><span class="cc-hint">Opens a chat with me directly</span></a>');
    out.push('<a class="contact-card" href="mailto:' + esc(m.email) +
      '"><span class="cc-label">Email</span><span class="cc-value">' + esc(m.email) +
      '</span><span class="cc-hint">Opens your mail app</span></a>');
    out.push('<a class="contact-card" href="' + esc(m.linkedin) + '" ' + ext +
      '><span class="cc-label">LinkedIn</span><span class="cc-value">' + esc(m.linkedin_display) +
      '</span><span class="cc-hint">Full profile and recommendations</span></a>');
    out.push("</div></div></section>");

    return out.join("");
  }

  function wire() {
    var nav = document.getElementById("nav");
    var toggle = document.getElementById("navToggle");
    if (nav && toggle) {
      toggle.addEventListener("click", function () {
        var open = nav.classList.toggle("open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
      nav.addEventListener("click", function (e) {
        if (e.target.tagName === "A") {
          nav.classList.remove("open");
          toggle.setAttribute("aria-expanded", "false");
        }
      });
    }
    var lb = document.getElementById("lightbox");
    var lbImg = document.getElementById("lbImg");
    var lbCap = document.getElementById("lbCap");
    var lbClose = document.getElementById("lbClose");
    var lastFocus = null;
    function openBox(src, title, alt) {
      if (!lb || !lbImg) return;
      lastFocus = document.activeElement;
      lbImg.src = src;
      lbImg.alt = alt || title || "Certificate";
      if (lbCap) lbCap.textContent = title || "";
      lb.hidden = false;
      document.body.style.overflow = "hidden";
      if (lbClose) lbClose.focus();
    }
    function closeBox() {
      if (!lb) return;
      lb.hidden = true;
      lbImg.src = "";
      document.body.style.overflow = "";
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    }
    document.querySelectorAll(".cert").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var img = btn.querySelector("img");
        openBox(btn.getAttribute("data-full"), btn.getAttribute("data-title"), img ? img.alt : "");
      });
    });
    if (lbClose) lbClose.addEventListener("click", closeBox);
    if (lb) lb.addEventListener("click", function (e) { if (e.target === lb) closeBox(); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && lb && !lb.hidden) closeBox();
    });
    var year = document.getElementById("year");
    if (year) year.textContent = String(new Date().getFullYear());
  }

  function boot() {
    fetch("content.json", { cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (data && data.meta && data.hero && data.about) {
          var main = document.getElementById("main");
          if (main) {
            main.innerHTML = render(data);
            if (window.instinctReveal) window.instinctReveal();
            if (data.meta.name) {
              document.title = data.meta.name + " — " + (data.meta.title || "Portfolio");
            }
          }
        }
      })
      .catch(function () { /* keep the static HTML */ })
      .then(wire);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
