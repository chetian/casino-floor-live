/* Casino Floor Live! — the home page, one stop at a time.

   On for everyone (?snap=0 turns it off for the tab; ?snap=1 turns it back on).
   A flick of the wheel, a swipe or a key glides the page to the next stop and
   holds it there: the landing, each stop's card, then the top of the Vision Pro
   band, below which the page scrolls freely as it always did. The film behind
   (film.js) follows the scroll, so a glide plays the flight between two stops
   as one camera move. Off under Reduce Motion. */
(function () {
  'use strict';
  var q = location.search, on = true;         // on for everyone; ?snap=0 turns it off for the tab, ?snap=1 back on
  try {
    if (/[?&]snap=0\b/.test(q)) sessionStorage.setItem('cfl-snap', '0');
    else if (/[?&]snap=1\b/.test(q)) sessionStorage.removeItem('cfl-snap');
    on = sessionStorage.getItem('cfl-snap') !== '0';
  } catch (e) {}
  if (!on) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var root = document.documentElement;
  root.style.scrollBehavior = 'auto';          // the glide is ours; the page's smooth scroll would fight it
  root.classList.add('snap-on');

  var stopEls = [].slice.call(document.querySelectorAll('main > .stop'));
  var outro = document.querySelector('main > .outro');
  var points = [], ids = [];                    // scroll y of each stop, and the anchor that names it
  function vh() { return window.innerHeight; }
  function top(el) { return el.getBoundingClientRect().top + window.pageYOffset; }
  function measure() {
    points = [0]; ids = ['top'];
    stopEls.forEach(function (el) {
      // The card is whole while the pin sticks: [top, top + 0.75 vh]. Rest in the middle of it,
      // well inside the film's rest window for this stop (film.js target()).
      points.push(Math.round(top(el) + 0.375 * vh()));
      ids.push(el.id);
    });
    if (outro) { points.push(Math.round(top(outro))); ids.push(outro.id); }
  }
  var FREE = function () { return points[points.length - 1]; };   // at or past here, the page is free

  function nearest(y) {
    var best = 0;
    for (var i = 1; i < points.length; i++) if (Math.abs(points[i] - y) < Math.abs(points[best] - y)) best = i;
    return best;
  }
  // Which stop a gesture leaves from: the one the page sits at, or between two, the one behind it.
  function from(y, dir) {
    for (var i = 0; i < points.length; i++) if (Math.abs(points[i] - y) < 4) return i;
    if (dir > 0) { for (i = points.length - 1; i >= 0; i--) if (points[i] < y) return i; return -1; }
    for (i = 0; i < points.length; i++) if (points[i] > y) return i;
    return points.length;
  }

  // ---- The glide ----
  var anim = null, quietUntil = 0;
  // Sine in-out: its fastest moment is half the old cubic's, so the flight never rushes (Dan, 12-13: "too fast").
  function ease(t) { return -(Math.cos(Math.PI * t) - 1) / 2; }
  function glide(to) {
    var y0 = window.pageYOffset, dy = to - y0;
    if (Math.abs(dy) < 2) return;
    // Longer flights take longer: a stop to the next (about three screens) is ~3.5 s, 5.6 s at most.
    // Dan, 12-13, of the first cut (~1.8 s): "still way too fast, double it".
    var dur = Math.max(1800, Math.min(5600, 1400 + 760 * Math.abs(dy) / vh()));
    var t0 = performance.now();
    anim = { to: to };
    (function frame(now) {
      if (!anim || anim.to !== to) return;
      var t = Math.min(1, (now - t0) / dur);
      window.scrollTo(0, y0 + dy * ease(t));
      if (t < 1) requestAnimationFrame(frame);
      else { anim = null; quietUntil = performance.now() + 350; }
    })(t0);
  }
  function go(dir) {
    measure();
    var y = window.pageYOffset, i = from(y, dir) + dir;
    if (i < 0 || i >= points.length) return false;
    glide(points[i]);
    return true;
  }
  // Is this gesture ours? Inside the stops always; at the free part's top only going up.
  function ours(dir) {
    var y = window.pageYOffset, f = FREE();
    if (y < f - 2) return true;
    return dir < 0 && y <= f + 2;
  }

  // ---- Wheel and trackpad: one flick, one stop. A trackpad's momentum keeps sending
  //      wheel events after the glide; they are swallowed until the wheel goes quiet. ----
  var lastWheel = 0, acc = 0;
  window.addEventListener('wheel', function (e) {
    if (e.ctrlKey) return;                      // pinch zoom
    var now = performance.now(), dir = e.deltaY > 0 ? 1 : -1;
    var gap = now - lastWheel; lastWheel = now;
    if (!points.length) measure();
    if (!ours(dir) && !anim) return;
    e.preventDefault();
    if (anim) return;
    if (now < quietUntil || (quietUntil && gap < 120)) { quietUntil = Math.max(quietUntil, now + 120); return; }
    quietUntil = 0;
    if (gap > 250) acc = 0;
    acc += e.deltaMode === 1 ? e.deltaY * 16 : e.deltaY;
    if (Math.abs(acc) < 24) return;
    acc = 0;
    go(dir);
  }, { passive: false });

  // ---- Touch: a swipe is a gesture; the page does not move under the finger in the stops ----
  var touchY = null, touchOurs = false;
  window.addEventListener('touchstart', function (e) {
    if (e.touches.length !== 1) { touchY = null; return; }
    measure();
    touchY = e.touches[0].clientY;
    touchOurs = window.pageYOffset < FREE() - 2 || anim;
  }, { passive: true });
  window.addEventListener('touchmove', function (e) {
    if (touchY === null) return;
    var dy = touchY - e.touches[0].clientY;      // > 0: the finger went up, the page would go down
    if (touchOurs || anim || (dy < 0 && ours(-1))) e.preventDefault();
  }, { passive: false });
  window.addEventListener('touchend', function (e) {
    if (touchY === null) return;
    var dy = touchY - e.changedTouches[0].clientY;
    touchY = null;
    if (anim || Math.abs(dy) < 36) return;
    var dir = dy > 0 ? 1 : -1;
    if (ours(dir)) go(dir);
  }, { passive: true });

  // ---- Keys ----
  window.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    var t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    var dir = 0;
    if (e.key === 'ArrowDown' || e.key === 'PageDown' || (e.key === ' ' && !e.shiftKey)) dir = 1;
    else if (e.key === 'ArrowUp' || e.key === 'PageUp' || (e.key === ' ' && e.shiftKey)) dir = -1;
    else if (e.key === 'Home') { e.preventDefault(); glide(0); return; }
    if (!dir || !ours(dir)) return;
    e.preventDefault();
    if (!anim) go(dir);
  });

  // ---- The cue and the pips: glide to the stop, not jump to its anchor ----
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    measure();
    var i = ids.indexOf(a.getAttribute('href').slice(1));
    if (i < 0) return;
    e.preventDefault();
    glide(points[i]);
  });

  // ---- Anything else that leaves the page between two stops (the scrollbar, momentum
  //      carried up out of the free part) settles on the nearest one once it is still ----
  var idle = 0;
  window.addEventListener('scroll', function () {
    clearTimeout(idle);
    if (anim) return;
    idle = setTimeout(function () {
      if (anim || touchY !== null) return;
      measure();
      var y = window.pageYOffset;
      if (y >= FREE() - 2) return;
      var i = nearest(y);
      if (Math.abs(points[i] - y) > 3) glide(points[i]);
    }, 220);
  }, { passive: true });

  window.addEventListener('resize', measure);
  window.addEventListener('load', function () {
    measure();
    // A reload part-way down lands on the nearest stop.
    var y = window.pageYOffset;
    if (y > 2 && y < FREE() - 2) glide(points[nearest(y)]);
  });
  measure();
})();
