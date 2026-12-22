/* ==========================================================================
   Sanju Digital Studio — main.js
   Header, mobile navigation, availability search validation, enquiry form,
   gallery filters and an accessible lightbox. No dependencies.
   ========================================================================== */
(function () {
  'use strict';

  var $ = function (sel, ctx) { return (ctx || document).querySelector(sel); };
  var $$ = function (sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); };
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  document.documentElement.classList.add('js');

  /* ---------- Header shadow on scroll ---------- */
  var header = $('#siteHeader');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Mobile navigation ---------- */
  var toggle = $('#navToggle');
  var nav = $('#mainNav');
  if (toggle && nav) {
    var icon = $('i', toggle);
    var setOpen = function (open) {
      nav.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      $('.sr-only', toggle).textContent = open ? 'Close menu' : 'Menu';
      if (icon) icon.className = open ? 'fas fa-xmark' : 'fas fa-bars';
      document.body.style.overflow = open ? 'hidden' : '';
    };
    toggle.addEventListener('click', function () { setOpen(!nav.classList.contains('is-open')); });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { setOpen(false); }); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { setOpen(false); toggle.focus(); }
    });
    window.addEventListener('resize', function () {
      if (window.innerWidth > 1023 && nav.classList.contains('is-open')) setOpen(false);
    });
  }

  /* ---------- Helpers for inline field errors ---------- */
  function showError(input, errorEl, show) {
    if (!errorEl) return;
    errorEl.hidden = !show;
    if (show) input.setAttribute('aria-invalid', 'true');
    else input.removeAttribute('aria-invalid');
  }
  function todayISO() {
    var d = new Date();
    d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
    return d.toISOString().slice(0, 10);
  }

  /* ---------- Homepage availability search ---------- */
  var searchForm = $('#availabilityForm');
  if (searchForm) {
    var occasion = $('#hs-occasion', searchForm);
    var date = $('#hs-date', searchForm);
    var occasionErr = $('#hs-occasion-error', searchForm);
    var dateErr = $('#hs-date-error', searchForm);

    var validateSearch = function () {
      var okOccasion = !!occasion.value;
      var okDate = !date.value || date.value >= todayISO();
      showError(occasion, occasionErr, !okOccasion);
      showError(date, dateErr, !okDate);
      return { ok: okOccasion && okDate, first: !okOccasion ? occasion : (!okDate ? date : null) };
    };
    searchForm.addEventListener('submit', function (e) {
      var result = validateSearch();
      if (!result.ok) { e.preventDefault(); result.first.focus(); return; }
      if (!date.value) date.disabled = true;   // keep the URL tidy
    });
    occasion.addEventListener('change', function () { if (occasion.value) showError(occasion, occasionErr, false); });
    date.addEventListener('change', function () { if (!date.value || date.value >= todayISO()) showError(date, dateErr, false); });
    window.addEventListener('pageshow', function () { date.disabled = false; });
  }

  /* ---------- Enquiry form: focus errors, prevent double submit ---------- */
  var enquiry = $('#enquiryForm');
  if (enquiry) {
    var dateInput = $('input[type="date"]', enquiry);
    if (dateInput) dateInput.min = todayISO();

    var summary = $('#formErrorSummary');
    var firstInvalid = $('[aria-invalid="true"]', enquiry);
    if (summary && firstInvalid) firstInvalid.focus();

    enquiry.addEventListener('submit', function (e) {
      var btn = $('button[type="submit"]', enquiry);
      if (enquiry.dataset.submitting === '1') { e.preventDefault(); return; }
      enquiry.dataset.submitting = '1';
      if (btn) {
        btn.setAttribute('aria-disabled', 'true');
        btn.dataset.label = btn.innerHTML;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin" aria-hidden="true"></i> ' + (btn.dataset.loadingText || 'Sending…');
      }
    });
    // Restore the button if the visitor comes back from WhatsApp via Back.
    window.addEventListener('pageshow', function () {
      var btn = $('button[type="submit"]', enquiry);
      enquiry.dataset.submitting = '';
      if (btn && btn.dataset.label) { btn.innerHTML = btn.dataset.label; btn.removeAttribute('aria-disabled'); }
    });
  }

  /* ---------- Gallery filters ---------- */
  var chips = $$('.chip[data-filter]');
  var items = $$('.gal-item');
  var status = $('#galleryStatus');
  var empty = $('#galleryEmpty');

  function applyFilter(filter, push) {
    var shown = 0;
    chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c.dataset.filter === filter)); });
    items.forEach(function (item) {
      var match = filter === 'all' || item.dataset.category === filter;
      item.hidden = !match;
      if (match) shown++;
    });
    if (empty) empty.hidden = shown > 0;
    if (status) status.textContent = shown + (shown === 1 ? ' photo' : ' photos') + ' shown';
    if (push && window.history.replaceState) {
      var url = new URL(window.location.href);
      if (filter === 'all') url.searchParams.delete('filter'); else url.searchParams.set('filter', filter);
      window.history.replaceState(null, '', url);
    }
  }
  if (chips.length) {
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () { applyFilter(chip.dataset.filter, true); });
    });
  }

  /* ---------- Lightbox ---------- */
  var lightbox = $('#lightbox');
  if (lightbox && items.length) {
    var lbImg = $('#lbImg');
    var lbCaption = $('#lbCaption');
    var current = 0;
    var opener = null;

    var visible = function () { return items.filter(function (i) { return !i.hidden; }); };
    var show = function (idx) {
      var list = visible();
      if (!list.length) return;
      current = (idx + list.length) % list.length;
      var btn = $('.gal-open', list[current]);
      var img = $('img', btn);
      lbImg.src = btn.dataset.src;
      lbImg.alt = img.alt;
      lbCaption.textContent = btn.dataset.title + ' (' + (current + 1) + ' of ' + list.length + ')';
    };
    var open = function (idx, trigger) {
      opener = trigger;
      show(idx);
      lightbox.hidden = false;
      document.body.style.overflow = 'hidden';
      $('#lbClose').focus();
    };
    var close = function () {
      lightbox.hidden = true;
      document.body.style.overflow = '';
      if (opener) opener.focus();
    };

    items.forEach(function (item) {
      var btn = $('.gal-open', item);
      btn.addEventListener('click', function () { open(visible().indexOf(item), btn); });
    });
    $('#lbClose').addEventListener('click', close);
    $('#lbPrev').addEventListener('click', function () { show(current - 1); });
    $('#lbNext').addEventListener('click', function () { show(current + 1); });
    lightbox.addEventListener('click', function (e) { if (e.target === lightbox) close(); });

    document.addEventListener('keydown', function (e) {
      if (lightbox.hidden) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft') show(current - 1);
      else if (e.key === 'ArrowRight') show(current + 1);
      else if (e.key === 'Tab') {            // keep focus inside the dialog
        var focusables = $$('button', lightbox);
        var first = focusables[0], last = focusables[focusables.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });

    var startX = 0, startY = 0;
    lightbox.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; startY = e.touches[0].clientY; }, { passive: true });
    lightbox.addEventListener('touchend', function (e) {
      var dx = e.changedTouches[0].clientX - startX;
      var dy = e.changedTouches[0].clientY - startY;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(current + (dx < 0 ? 1 : -1));
      else if (dy > 90) close();
    }, { passive: true });
  }

  /* ---------- Gentle section reveal ---------- */
  if (!reduceMotion && 'IntersectionObserver' in window) {
    var targets = $$('.section-head, .occasion-tile, .step, .card, .split-media, .split-copy, .cta-band');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('in-view'); io.unobserve(entry.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    targets.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight) return;   // already on screen: never hide it
      el.classList.add('reveal');
      io.observe(el);
    });
  }
})();
