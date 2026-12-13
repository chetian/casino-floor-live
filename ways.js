/* Casino Floor Live! — the Vision Pro page's four ways to play.
   The keys swap the picture; on its own it steps through them every few
   seconds until somebody picks one (never under Reduce Motion, and only
   while it is on screen). */
(function () {
  'use strict';
  var box = document.querySelector('[data-ways]');
  if (!box) return;
  var keys = [].slice.call(box.querySelectorAll('.way-key'));
  var shots = [].slice.call(box.querySelectorAll('.ways-shot'));
  var EVERY = 6000, at = 0, timer = 0, seen = false;
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  box.style.setProperty('--way-time', EVERY / 1000 + 's');

  function show(i, focus) {
    at = (i + keys.length) % keys.length;
    keys.forEach(function (k, j) {
      var on = j === at;
      k.setAttribute('aria-selected', on ? 'true' : 'false');
      k.tabIndex = on ? 0 : -1;
      shots[j].classList.toggle('is-on', on);
      // Restart the key's clock bar.
      var c = k.querySelector('.way-clock'); if (c) { c.style.animation = 'none'; void c.offsetWidth; c.style.animation = ''; }
    });
    if (focus) keys[at].focus();
  }
  function stop() { box.classList.remove('is-auto'); clearInterval(timer); timer = 0; }
  function run() {
    if (still || !box.classList.contains('is-auto') || timer) return;
    timer = setInterval(function () { show(at + 1); }, EVERY);
  }
  if (still) box.classList.remove('is-auto');

  keys.forEach(function (k, i) {
    k.tabIndex = i === 0 ? 0 : -1;
    k.addEventListener('click', function () { stop(); show(i); });
    k.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      e.preventDefault(); stop(); show(at + d, true);
    });
  });
  // Warm the other pictures once the first is up, so a swap never shows a gap.
  window.addEventListener('load', function () {
    shots.forEach(function (f) { var im = f.querySelector('img'); if (im) im.loading = 'eager'; });
  });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { if (!seen) { seen = true; show(0); } run(); }
        else { clearInterval(timer); timer = 0; }
      });
    }, { threshold: 0.35 }).observe(box);
  } else run();
})();
