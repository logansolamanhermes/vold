/* VØLD® Framework — docs shell behaviour
   Scroll spy, mobile rail, copy buttons, keyboard nav.
   No dependencies. Nothing here is required to read the page. */

(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- Mobile rail ------------------------------------------------ */
  var rail = document.getElementById('rail');
  var toggle = document.getElementById('railToggle');

  function setRail(open) {
    if (!rail || !toggle) return;
    rail.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.style.overflow = open && window.innerWidth <= 900 ? 'hidden' : '';
  }

  if (toggle) {
    toggle.addEventListener('click', function () {
      setRail(!rail.classList.contains('is-open'));
    });
  }
  if (rail) {
    rail.addEventListener('click', function (e) {
      var a = e.target.closest('a');
      if (a && window.innerWidth <= 900) setRail(false);
    });
    var scrim = document.addEventListener('click', function (e) {
      if (window.innerWidth > 900) return;
      if (!rail.classList.contains('is-open')) return;
      if (rail.contains(e.target) || (toggle && toggle.contains(e.target))) return;
      setRail(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') setRail(false);
    });
  }

  /* --- Scroll spy for on-page TOC --------------------------------- */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.toc a[href^="#"]'));
  if (tocLinks.length) {
    var targets = tocLinks.map(function (a) {
      var id = decodeURIComponent(a.getAttribute('href').slice(1));
      return { link: a, el: document.getElementById(id) };
    }).filter(function (t) { return t.el; });

    var active = null;
    function spy() {
      var offset = 120;
      var current = null;
      for (var i = 0; i < targets.length; i++) {
        var top = targets[i].el.getBoundingClientRect().top;
        if (top - offset <= 0) current = targets[i];
      }
      if (!current && targets.length) current = targets[0];
      if (current === active) return;
      active = current;
      targets.forEach(function (t) { t.link.classList.remove('is-active'); });
      if (active) active.link.classList.add('is-active');
    }

    var queued = false;
    window.addEventListener('scroll', function () {
      if (queued) return;
      queued = true;
      requestAnimationFrame(function () { queued = false; spy(); });
    }, { passive: true });
    spy();
  }

  /* --- Copy buttons on code blocks -------------------------------- */
  document.querySelectorAll('.code__bar [data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var block = btn.closest('.code');
      var pre = block && block.querySelector('pre');
      if (!pre) return;
      var text = pre.innerText;
      var done = function () {
        var old = btn.textContent;
        btn.textContent = 'Copied';
        setTimeout(function () { btn.textContent = old; }, 1400);
      };
      var legacyCopy = function () {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.top = '-1000px';
        document.body.appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
        document.body.removeChild(ta);
        if (ok) done();
      };
      if (navigator.clipboard && navigator.clipboard.writeText && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, legacyCopy);
      } else {
        legacyCopy();
      }
    });
  });

  /* --- Anchor links on headings ----------------------------------- */
  document.querySelectorAll('.doc h2[id], .sheet .sec[id]').forEach(function (h) {
    if (!h.id) return;
    h.style.position = 'relative';
  });

  /* --- Mark external links ---------------------------------------- */
  document.querySelectorAll('a[href^="http"]').forEach(function (a) {
    if (a.hostname === location.hostname) return;
    a.setAttribute('rel', 'noreferrer noopener');
  });
})();
