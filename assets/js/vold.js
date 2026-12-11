/* ==========================================================================
   VØLD® docs runtime — no build step, no framework.
   Loads content/*.md, renders Markdown, builds nav, TOC, search, pager.
   ========================================================================== */
(function () {
  "use strict";

  var ROOT = document.body.getAttribute("data-root") || "";
  var PAGE = document.body.getAttribute("data-page") || "index";
  var SITE = window.SITE || {};

  var slugify = function (s) {
    var out = String(s).toLowerCase().trim()
      .replace(/[®™©]/g, "")
      .replace(/[*_`~]/g, "")
      .replace(/&amp;/g, "and")
      .replace(/[^a-z0-9\u00c0-\u024f\s-]/g, "")
      .replace(/\s+/g, "-")
      .replace(/-+/g, "-")
      .replace(/^-|-$/g, "");
    return out || "section";
  };

  /* ---- 1. config ------------------------------------------------------- */
  function boot() {
    initChrome();
    fetch(ROOT + "content/_config.json", { cache: "no-cache" })
      .then(function (r) { if (!r.ok) throw new Error("config " + r.status); return r.json(); })
      .then(function (cfg) {
        window.CFG = cfg;
        document.title = (PAGE === "index" ? cfg.title : (metaTitle() || cfg.title));
        buildChrome(cfg);
        renderPage(cfg);
      })
      .catch(function (e) {
        document.getElementById("article").innerHTML =
          '<div class="note warn"><span class="notelabel">Load failure</span><p>' +
          "Could not read <code>content/_config.json</code> (" + e.message + ")." +
          "</p><p><em>If you opened this file straight from disk, the browser blocks local fetches. " +
          "Run a local server — see the README — or use the GitHub Pages build.</em></p></div>";
        console.error(e);
      });
  }

  function metaTitle() { return document.body.getAttribute("data-title"); }

  /* ---- 2. navigation + header ----------------------------------------- */
  function buildChrome(cfg) {
    var nav = cfg.nav || [];
    var side = document.getElementById("navlist");
    var groups = {};

    nav.forEach(function (item) {
      var g = item.group || "Guidelines";
      (groups[g] = groups[g] || []).push(item);
    });

    Object.keys(groups).forEach(function (g) {
      var wrap = document.createElement("div");
      wrap.className = "navgroup";
      var label = document.createElement("div");
      label.className = "grouplabel";
      label.textContent = g;
      wrap.appendChild(label);

      var ul = document.createElement("ul");
      ul.className = "navlist";

      groups[g].forEach(function (item) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = ROOT + (item.href || (item.slug + ".html"));
        if (item.slug === PAGE) a.className = "active";
        a.innerHTML = '<span class="num">' + esc(item.num || "") + "</span><span>" + esc(item.title) + "</span>";
        li.appendChild(a);
        ul.appendChild(li);
      });

      wrap.appendChild(ul);
      side.appendChild(wrap);
    });

    // header links
    var top = document.getElementById("topnav");
    (cfg.header || []).forEach(function (l) {
      var a = document.createElement("a");
      a.href = l.href;
      if (/^https?:/.test(l.href)) {
        a.target = "_blank";
        a.rel = "noopener";
        a.className = "ext";
      }
      a.textContent = l.label;
      top.appendChild(a);
    });

    // socials
    var soc = document.getElementById("socials");
    (cfg.socials || []).forEach(function (s) {
      var a = document.createElement("a");
      a.className = "iconlink";
      a.href = s.href;
      a.target = "_blank";
      a.rel = "noopener";
      a.setAttribute("aria-label", s.label || s.icon);
      a.innerHTML = ICONS[s.icon] || ICONS.link;
      soc.appendChild(a);
    });

    document.getElementById("brand").innerHTML =
      '<span class="slash" aria-hidden="true"></span>' +
      "<span>VØLD<span class='reg'>®</span></span>" +
      '<span class="mantra">| ' + esc(cfg.mantra || "SEALED.") + "</span>";

    window.__cfg = cfg;
  }

  var ICONS = {
    sun: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.4v2.6M12 19v2.6M2.4 12H5M19 12h2.6M5.2 5.2l1.9 1.9M16.9 16.9l1.9 1.9M18.8 5.2l-1.9 1.9M7.1 16.9l-1.9 1.9"/></svg>',
    moon: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M20.5 14.6A8.6 8.6 0 1 1 9.4 3.5a7 7 0 0 0 11.1 11.1z"/></svg>',
    github: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.4c.58.1.79-.25.79-.55v-2c-3.2.7-3.87-1.4-3.87-1.4-.52-1.34-1.28-1.7-1.28-1.7-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.7 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.18 1.18a10.9 10.9 0 0 1 5.79 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.12 3.05.74.81 1.18 1.84 1.18 3.1 0 4.43-2.69 5.4-5.25 5.69.41.36.78 1.06.78 2.14v3.17c0 .3.21.66.8.55A11.5 11.5 0 0 0 12 .5z"/></svg>',
    discord: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.3 4.4A19.8 19.8 0 0 0 15.4 3c-.2.4-.5.9-.6 1.3a14.6 14.6 0 0 0-4.3 0C10.3 3.9 10 3.4 9.8 3a19.7 19.7 0 0 0-4.9 1.4C1.7 9 .7 13.5 1.2 17.9A19.9 19.9 0 0 0 7.2 21c.5-.6.9-1.3 1.2-2-.7-.3-1.3-.6-1.9-1 .2-.1.3-.3.5-.4a14.2 14.2 0 0 0 12 0l.5.4c-.6.4-1.3.7-1.9 1 .4.7.8 1.4 1.2 2a19.9 19.9 0 0 0 6-3.1c.6-5.1-.9-9.5-4.5-13.5zM8.4 15.3c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4c1.2 0 2.2 1.1 2.1 2.4 0 1.3-.9 2.4-2.1 2.4zm7.2 0c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4c1.2 0 2.2 1.1 2.1 2.4 0 1.3-.9 2.4-2.1 2.4z"/></svg>',
    link: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M9.5 14.5 14.5 9.5M7 13l-1.6 1.6a3.9 3.9 0 0 0 5.5 5.5L12.5 19M17 11l1.6-1.6a3.9 3.9 0 0 0-5.5-5.5L11.5 5"/></svg>',
    search: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.4 15.4 4.1 4.1"/></svg>',
    menu: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M3.5 6.5h17M3.5 12h17M3.5 17.5h17"/></svg>'
  };

  /* ---- 3. markdown rendering ------------------------------------------ */
  function renderPage(cfg) {
    var url = ROOT + "content/" + PAGE + ".md";

    marked.use({
      gfm: true,
      breaks: false,
      headerIds: false,
      mangle: false
    });

    fetch(url, { cache: "no-cache" })
      .then(function (r) { if (!r.ok) throw new Error("content " + r.status); return r.text(); })
      .then(function (md) {
        var body = md;
        var meta = {};
        var m = md.match(/^---\n([\s\S]*?)\n---\n/);
        if (m) {
          m[1].split("\n").forEach(function (line) {
            var i = line.indexOf(":");
            if (i > 0) meta[line.slice(0, i).trim()] = line.slice(i + 1).trim();
          });
          body = md.slice(m[0].length);
        }

        var html = marked.parse(body);
        html = DOMPurify.sanitize(html, { ADD_ATTR: ["target", "rel", "id"] });
        document.getElementById("article").innerHTML = html;

        // external links + heading ids
        var article = document.getElementById("article");
        Array.prototype.forEach.call(article.querySelectorAll("a[href^='http']"), function (a) {
          if (!a.target) { a.target = "_blank"; a.rel = "noopener"; }
        });
        Array.prototype.forEach.call(article.querySelectorAll("a:not([class])"), function (a) {
          a.classList.add("inline");
        });

        var used = {};
        var heads = Array.prototype.slice.call(article.querySelectorAll("h1, h2, h3"));
        heads.forEach(function (h, i) {
          var base = slugify(h.textContent);
          if (used[base]) { base += "-" + i; }
          used[base] = true;
          h.id = h.id || base;
          var anchor = document.createElement("a");
          anchor.className = "anchor";
          anchor.href = "#" + h.id;
          anchor.setAttribute("aria-label", "Link to " + h.textContent);
          anchor.textContent = "#";
          h.appendChild(anchor);
        });

        // crumbs from h1 + config
        var h1 = article.querySelector("h1");
        var pageTitle = (h1 ? h1.textContent : (meta.title || PAGE)).replace(/#$/, "").trim();
        document.title = pageTitle + " – " + cfg.title;

        var crumb = document.getElementById("crumbs");
        var item = (cfg.nav || []).filter(function (n) { return n.slug === PAGE; })[0] || {};
        crumb.innerHTML =
          '<a href="' + ROOT + 'index.html">' + esc(cfg.title) + "</a>" +
          (item.group ? '<span class="sep">/</span>' + esc(item.group) : "") +
          '<span class="sep">/</span>' + esc(pageTitle);

        // lede = first paragraph after h1
        var firstP = h1 && h1.nextElementSibling;
        if (firstP && firstP.tagName === "P") firstP.classList.add("lede");

        resolveSlots(article);
        buildTOC(article);
        buildPager(cfg, pageTitle);
        buildPageFoot(cfg, meta);
        wireHeadingLinks();
      })
      .catch(function (e) {
        window.__renderError = (e && e.stack) || String(e);
        console.error(e);
        document.getElementById("article").innerHTML =
          '<h1>Section unavailable</h1><div class="note warn"><span class="notelabel">Missing source</span>' +
          "<p>No content file at <code>content/" + esc(PAGE) + ".md</code>. " +
          '<span style="font-family:monospace;font-size:11px">' + esc(String(e && e.message || e)) + "</span></p></div>";
      });
  }

  /* artwork slots: annotate, then swap in assets/img/<file> when it exists */
  function resolveSlots(article) {
    Array.prototype.forEach.call(article.querySelectorAll(".figslot"), function (slot) {
      var placeholder = slot.textContent.trim();
      if (!slot.querySelector(".slotnote")) {
        slot.textContent = "";
        var note = document.createElement("span");
        note.className = "slotnote";
        note.textContent = placeholder;
        slot.appendChild(note);
      }
      var asset = slot.getAttribute("data-asset");
      if (!asset) return;
      var probe = new Image();
      probe.onload = function () {
        var img = document.createElement("img");
        img.src = ROOT + "assets/img/" + asset;
        img.alt = placeholder;
        img.loading = "lazy";
        img.decoding = "async";
        slot.replaceWith(img);
      };
      probe.src = ROOT + "assets/img/" + asset;
    });
  }

  function buildTOC(article) {
    var toc = document.getElementById("toclist");
    var heads = Array.prototype.slice.call(article.querySelectorAll("h2, h3"));
    if (!heads.length) {
      document.getElementById("toc").style.display = "none";
      return;
    }
    heads.forEach(function (h) {
      var li = document.createElement("li");
      li.className = h.tagName.toLowerCase() === "h3" ? "lvl3" : "lvl2";
      var a = document.createElement("a");
      a.href = "#" + h.id;
      a.textContent = h.textContent.replace(/#$/, "");
      li.appendChild(a);
      toc.appendChild(li);
    });

    var links = Array.prototype.slice.call(toc.querySelectorAll("a"));
    var map = {};
    links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });

    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (a) { a.classList.remove("active"); });
        var a = map[en.target.id];
        if (a) a.classList.add("active");
      });
    }, { rootMargin: "-72px 0px -70% 0px", threshold: 0 });

    heads.forEach(function (h) { obs.observe(h); });
  }

  function buildPager(cfg, title) {
    var nav = cfg.nav || [];
    var i = -1;
    nav.forEach(function (n, k) { if (n.slug === PAGE) i = k; });
    var prev = i > 0 ? nav[i - 1] : null;
    var next = i > -1 && i < nav.length - 1 ? nav[i + 1] : null;
    var pager = document.getElementById("pager");
    pager.innerHTML =
      (prev ? '<a class="prev" href="' + ROOT + (prev.href || prev.slug + ".html") + '">' +
        '<span class="dir">← Previous</span><span class="t">' + esc(prev.title) + "</span></a>"
        : '<a class="empty"></a>') +
      (next ? '<a class="next" href="' + ROOT + (next.href || next.slug + ".html") + '">' +
        '<span class="dir">Next →</span><span class="t">' + esc(next.title) + "</span></a>"
        : '<a class="empty"></a>');
  }

  function buildPageFoot(cfg, meta) {
    var foot = document.getElementById("pagefoot");
    var links = "";
    if (cfg.editBase && meta.file) {
      links += '<a href="' + cfg.editBase + meta.file + '" target="_blank" rel="noopener">Edit this page</a>';
    }
    if (cfg.feedback) {
      links += '<a href="' + cfg.feedback + '" target="_blank" rel="noopener">Question? Give us feedback →</a>';
    }
    foot.innerHTML =
      '<span>' + esc(meta.updated || cfg.updatedLabel || "") + "</span>" +
      '<span class="footlinks">' + links + "</span>" +
      '<div class="sitefoot"><span>© ' + esc(cfg.copyright || cfg.title) + "</span>" +
      '<span class="sysver">' + esc(cfg.version || "") + "</span></div>";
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

  /* icons that must exist before any content loads */
  function initChrome() {
    var sb = document.getElementById("searchbtn");
    if (sb && !sb.querySelector("svg")) sb.insertAdjacentHTML("afterbegin", ICONS.search);
    var bg = document.getElementById("burger");
    if (bg && !bg.querySelector("svg")) bg.innerHTML = ICONS.menu;
  }

  /* ---- 4. theme ------------------------------------------------------- */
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

  /* ---- 5. search ------------------------------------------------------ */
  var INDEX = null;
  function initSearch() {
    var wrap = document.getElementById("searchwrap");
    var input = document.getElementById("searchinput");
    var results = document.getElementById("results");
    var btn = document.getElementById("searchbtn");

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

  /* ---- 6. mobile drawer ----------------------------------------------- */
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

    document.getElementById("sidebar").addEventListener("click", function (e) {
      if (e.target.closest("a")) setDrawer(false);
    });

    document.addEventListener("click", function (e) {
      if (!open) return;
      if (e.target.closest && (e.target.closest(".sidebar") || e.target.closest("#burger"))) return;
      setDrawer(false);
    });
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  /* ---- boot ----------------------------------------------------------- */
  document.addEventListener("DOMContentLoaded", function () {
    initTheme();
    initDrawer();
    initSearch();
    boot();
  });
})();