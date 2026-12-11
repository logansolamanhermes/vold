/* ==========================================================================
   VØLD® docs runtime v1.2 — pure static HTML edition.
   The article, nav, crumbs, pager and footer are baked into each .html
   page at build time (tools/build_pages.py). This script only does
   progressive enhancement: theme, mobile drawer, search, TOC highlight
   and heading-anchor clicks. It fetches NOTHING to render content, so a
   page shows its full text with JavaScript disabled, with any fetch
   failing, and with no content/_config.json available at runtime.
   Site config is inlined as window.SITE; the search index is inlined
   in <script type="application/json" id="search-index">. Search falls
   back to fetching content/_search.json only if that inline copy is
   absent, and to an empty index if that fetch fails too.
   ========================================================================== */
(function () {
  "use strict";

  var ROOT = document.body.getAttribute("data-root") || "";
  var PAGE = document.body.getAttribute("data-page") || "index";
  var SITE = window.SITE || {};

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  var ICONS = {
    search: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.4 15.4 4.1 4.1"/></svg>',
    menu: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M3.5 6.5h17M3.5 12h17M3.5 17.5h17"/></svg>'
  };

  /* icons that must exist before any content loads */
  function initChrome() {
    var sb = document.getElementById("searchbtn");
    if (sb && !sb.querySelector("svg")) sb.insertAdjacentHTML("afterbegin", ICONS.search);
    var bg = document.getElementById("burger");
    if (bg && !bg.querySelector("svg")) bg.innerHTML = ICONS.menu;
  }

  /* ---- theme ----------------------------------------------------------- */
  function initTheme() {
    var saved = null;
    try { saved = localStorage.getItem("vold-theme"); } catch (e) {}
    var theme = saved || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    apply(theme);

    Array.prototype.forEach.call(document.querySelectorAll("[data-set-theme]"), function (b) {
      b.addEventListener("click", function () { apply(b.getAttribute("data-set-theme"), true); });
    });

    function apply(t, persist) {
      document.documentElement.setAttribute("data-theme", t);
      Array.prototype.forEach.call(document.querySelectorAll("[data-set-theme]"), function (b) {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-set-theme") === t));
      });
      if (persist) { try { localStorage.setItem("vold-theme", t); } catch (e) {} }
    }
  }

  /* ---- TOC scroll-spy (TOC itself is baked into the page) ------------- */
  function initTOC() {
    var toc = document.getElementById("toclist");
    if (!toc) return;
    var links = Array.prototype.slice.call(toc.querySelectorAll("a"));
    if (!links.length) {
      var nav = document.getElementById("toc");
      if (nav) nav.style.display = "none";
      return;
    }
    var map = {};
    links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    if (!("IntersectionObserver" in window)) return;
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (a) { a.classList.remove("active"); });
        var a = map[en.target.id];
        if (a) a.classList.add("active");
      });
    }, { rootMargin: "-72px 0px -70% 0px", threshold: 0 });
    links.forEach(function (a) {
      var h = document.getElementById(a.getAttribute("href").slice(1));
      if (h) obs.observe(h);
    });
  }

  function wireHeadingLinks() {
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest(".anchor");
      if (!a) return;
      e.preventDefault();
      history.replaceState(null, "", a.getAttribute("href"));
      var target = document.getElementById(a.getAttribute("href").slice(1));
      if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      if (navigator.clipboard) navigator.clipboard.writeText(location.href).catch(function () {});
    });
  }

  /* ---- search ---------------------------------------------------------- */
  var INDEX = null;
  function initSearch() {
    var wrap = document.getElementById("searchwrap");
    var input = document.getElementById("searchinput");
    var results = document.getElementById("results");
    var btn = document.getElementById("searchbtn");
    if (!wrap || !input || !results || !btn) return;

    function open() {
      wrap.setAttribute("data-open", "true");
      if (!INDEX) loadIndex().then(function () { run(""); });
      else run(input.value);
      setTimeout(function () { input.focus(); }, 20);
    }
    function close() {
      wrap.setAttribute("data-open", "false");
      input.value = "";
      results.innerHTML = "";
    }

    btn.addEventListener("click", open);
    wrap.addEventListener("mousedown", function (e) { if (e.target === wrap) close(); });
    document.addEventListener("keydown", function (e) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); open(); }
      else if (e.key === "Escape" && wrap.getAttribute("data-open") === "true") close();
      else if (e.key === "/" && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) {
        e.preventDefault(); open();
      }
    });
    input.addEventListener("input", function () { run(input.value); });
    input.addEventListener("keydown", function (e) {
      var items = Array.prototype.slice.call(results.querySelectorAll("a"));
      var cur = items.findIndex(function (x) { return x.getAttribute("aria-selected") === "true"; });
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (!items.length) return;
        var n = e.key === "ArrowDown" ? Math.min(cur + 1, items.length - 1) : Math.max(cur - 1, 0);
        items.forEach(function (x) { x.removeAttribute("aria-selected"); });
        items[n].setAttribute("aria-selected", "true");
        items[n].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter") {
        var pick = items[cur >= 0 ? cur : 0];
        if (pick) { location.href = pick.href; }
      }
    });

    function loadIndex() {
      // Prefer the index baked into the page; fall back to a fetch,
      // and to an empty index if that fails. Search never blocks content.
      var el = document.getElementById("search-index");
      if (el) {
        try { INDEX = JSON.parse(el.textContent || "[]"); } catch (e) { INDEX = []; }
        return Promise.resolve();
      }
      return fetch(ROOT + "content/_search.json", { cache: "no-cache" })
        .then(function (r) { return r.json(); })
        .then(function (d) { INDEX = d; })
        .catch(function () { INDEX = []; });
    }

    function run(q) {
      var term = q.trim().toLowerCase();
      q = q || "";
      var list = (INDEX || []).filter(function (d) {
        if (!term) return true;
        return (d.title + " " + d.text + " " + (d.group || "")).toLowerCase().indexOf(term) > -1;
      }).slice(0, 40);

      if (!list.length) {
        results.innerHTML = '<div class="none">No entries match “' + esc(q) + '”</div>';
        return;
      }
      results.innerHTML = list.map(function (d) {
        var snippet = "";
        if (term) {
          var at = d.text.toLowerCase().indexOf(term);
          if (at > -1) {
            var from = Math.max(0, at - 34);
            snippet = (from > 0 ? "… " : "") + d.text.slice(from, at + 74) + " …";
          }
        }
        return '<a href="' + ROOT + (d.href || d.slug + ".html") + '">' +
          '<span class="rnum">' + esc(d.num || "") + "</span>" +
          '<span class="rmain"><span class="rtitle">' + esc(d.title) + "</span>" +
          (snippet ? '<span class="rsnippet">' + esc(snippet) + "</span>" : "") + "</span>" +
          '<span class="rdesc">' + esc(d.group || "") +
          (d.minutes ? " · " + d.minutes + " min" : "") + "</span></a>";
      }).join("");
      var first = results.querySelector("a");
      if (first) first.setAttribute("aria-selected", "true");
    }
  }

  /* ---- mobile drawer --------------------------------------------------- */
  function initDrawer() {
    var b = document.getElementById("burger");
    if (!b) return;
    var open = false;
    var setDrawer = function (state) {
      open = state;
      document.body.setAttribute("data-drawer", state ? "open" : "closed");
    };

    b.addEventListener("click", function (e) {
      e.stopPropagation();
      setDrawer(!open);
    });

    var _sb = document.getElementById("sidebar");
    if (_sb) _sb.addEventListener("click", function (e) {
      if (e.target.closest("a")) setDrawer(false);
    });

    document.addEventListener("click", function (e) {
      if (!open) return;
      if (!e.target.closest || !e.target.closest) return;
      if (e.target.closest(".sidebar") || e.target.closest("#burger")) return;
      setDrawer(false);
    });
  }

  /* ---- boot ------------------------------------------------------------ */
  document.addEventListener("DOMContentLoaded", function () {
    initTheme();
    initDrawer();
    initSearch();
    initChrome();
    initTOC();
    wireHeadingLinks();
  });
})();
