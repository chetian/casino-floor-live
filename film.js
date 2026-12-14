/* Casino Floor Live! — the film behind the home page.

   The picture is the game's own engine, filmed headless frame by frame
   (tools/film/README.md) and packed by tools/film/pack.py. One canvas behind
   the page shows it, and the scroll flies it:

     the landing   the tower turning (hero.mp4, one lap, looping)
     a flight      frames scrubbed by the scroll (AVIF stills), the camera
                   gliding to wherever the scroll rests
     a stop        the camera still and the room alive (a looping video)

   Leaving the landing, the scroll first unwinds the turn from wherever the
   tower stands to the angle the dive leaves from (the ring frames), so the
   move is one move: turn, then dive, as the app opens.

   The frames are filmed clean and posterised HERE, through the engine's own
   4x4 ordered-dither cell (Shaders.swift): a dither locked to the screen over
   a moving picture is noise to every codec. The picture is drawn at the art's
   own size and blown up a whole number of times, hard-edged, as the app does.

   The videos are planes, not pictures: Y | Cb | Cr side by side as grey, put
   back together here (pack.py says why: full colour at every art pixel, and
   the same colour in every browser).

   Where AVIF or motion is not on offer (an old browser, Reduce Motion,
   Save-Data) the page shows one still a stop and dissolves between them. */
(function () {
  'use strict';

  var holder = document.querySelector('.film');
  var canvas = holder && holder.querySelector('canvas');
  if (!canvas || !canvas.getContext) return;
  var out = canvas.getContext('2d', { alpha: false });
  var src = holder.getAttribute('data-src') || 'film/';
  var v = holder.getAttribute('data-v');
  var q = v ? '?v=' + v : '';
  var reels = holder.querySelector('.film-reels');

  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var conn = navigator.connection || {};
  // ?film=stills shows the stills path on any machine, for checking it.
  var lean = !!conn.saveData || /(^|-)2g$/.test(conn.effectiveType || '') || /[?&]film=stills\b/.test(location.search);

  var heroEl = document.querySelector('[data-film="hero"]');
  var flyEls = [].slice.call(document.querySelectorAll('[data-fly]'));
  var stopEls = [].slice.call(document.querySelectorAll('[data-loop]'));
  var pips = [].slice.call(document.querySelectorAll('.pips li'));

  var CROSS = 12;        // steps in a dissolve between two storeys, inside a flight
  var GLIDE = 0.11;      // seconds: how the camera closes on where the scroll is
  var LEAP = 150;        // frames: further than this is a dissolve, not a flight
  var REST = 0.3;        // seconds at a stop before its loop starts
  var STILL = 0.16;      // seconds without scrolling before the camera settles on a sharp frame

  // ---- The engine's posterise: nine levels through its 4x4 cell ----
  var CELL = new Float32Array(16), LUT = new Uint8Array(16 * 256);
  (function () {
    function b2(x, y) { var n = Math.floor(x) / 2 + Math.floor(y) * Math.floor(y) * 0.75; return n - Math.floor(n); }
    for (var cy = 0; cy < 4; cy++) for (var cx = 0; cx < 4; cx++) {
      var b = b2(0.5 * cx, 0.5 * cy) * 0.25 + b2(cx, cy), at = (cy << 2 | cx);
      CELL[at] = b;
      for (var n = 0; n < 256; n++) {
        var s = Math.floor(Math.sqrt(n / 255) * 9 + (b - 0.5) * 0.75 + 0.5) / 9;
        LUT[at << 8 | n] = Math.max(0, Math.min(255, Math.round(s * s * 255)));
      }
    }
  })();

  var film = null;
  fetch(src + 'film.json' + q).then(function (r) { return r.json(); }).then(function (manifest) {
    function shape() { return holder.clientWidth < holder.clientHeight ? 'tall' : 'wide'; }
    film = boot(manifest, shape());
    var wait = 0;
    window.addEventListener('resize', function () {
      clearTimeout(wait);
      wait = setTimeout(function () {
        if (shape() !== film.shape) { film.stop(); film = boot(manifest, shape()); } else film.fit();
      }, 120);
    });
  }).catch(function () { /* no film: the page stands on its night sky */ });

  function boot(manifest, shapeName) {
    var S = manifest.shapes[shapeName], W = S.w, H = S.h, dir = src + shapeName + '/';
    var alive = true, stills = reduce || lean;
    var motion = !reduce && !lean;

    var work = document.createElement('canvas'); work.width = W; work.height = H;
    var wctx = work.getContext('2d', { willReadFrequently: true });
    var side = document.createElement('canvas'); side.width = W; side.height = H;
    var sctx = side.getContext('2d', { willReadFrequently: true });
    // Under a reel's frame, from the next multiple of 16 rows down, are CAL rows of grey
    // ramp (pack.py): see calibrate().
    var CAL = manifest.cal || 0, RAMP = CAL ? H + (16 - H % 16) % 16 : H, DEEP = RAMP + CAL;
    var wide3 = document.createElement('canvas'); wide3.width = W * 3; wide3.height = DEEP;
    var rctx = wide3.getContext('2d', { willReadFrequently: true });
    var pic = wctx.createImageData(W, H);
    var clean = new Uint8ClampedArray(W * H * 4);   // the last picture, before the posterise
    var held = new Uint8ClampedArray(W * H * 4);    // what a dissolve leaves from
    var wanted = new Uint8ClampedArray(W * H * 4);  // the last picture a dissolve goes to (unmixed)
    var drawn = false, lastKey = '', k = 1;

    function fit() {
      var vw = holder.clientWidth, vh = holder.clientHeight;
      var s = Math.max(vw / W, vh / H), dpr = Math.min(window.devicePixelRatio || 1, 3);
      k = Math.max(1, Math.min(6, Math.ceil(s * dpr - 0.01)));
      while (k > 1 && W * k * H * k > 9e6) k--;
      canvas.width = W * k; canvas.height = H * k;
      canvas.style.width = W * s + 'px'; canvas.style.height = H * s + 'px';
      canvas.style.left = (vw - W * s) / 2 + 'px'; canvas.style.top = (vh - H * s) / 2 + 'px';
      canvas.style.imageRendering = k >= s * dpr - 0.01 ? 'auto' : 'pixelated';
      lastKey = '';
      measure();
    }

    // ---- Frames ----
    // One record a frame: st 0 not asked for, 1 on its way, 2 here, 3 never coming.
    var seqs = {};
    function frame(seq, i) {
      var list = seqs[seq] || (seqs[seq] = []);
      return list[i] || (list[i] = { seq: seq, i: i, st: 0, img: null });
    }
    function url(f) {
      if (f.seq === 'still') return dir + 'still/' + f.i + '.webp' + q;
      return dir + f.seq + '/' + ('00' + f.i).slice(-3) + '.avif' + q;
    }
    function load(f, done) {
      if (f.st) return;
      f.st = 1;
      var img = new Image();
      img.decoding = 'async';
      img.onload = function () { f.img = img; f.st = 2; lastKey = ''; if (done) done(true); };
      img.onerror = function () { f.st = 3; if (done) done(false); };
      img.src = url(f);
    }
    // The nearest frame of this one's sequence that is here.
    function near(f) {
      if (f.st === 2) return f;
      var list = seqs[f.seq];
      for (var d = 1; d < list.length; d++) {
        var a = list[f.i - d], b = list[f.i + d];
        if (a && a.st === 2) return a;
        if (b && b.st === 2) return b;
      }
      return null;
    }

    // ---- The track: every flight's frames end to end; a stop is where a flight ends ----
    var flights = [], ringN = S.ring, lead = [], leadAt = 0;
    function build() {
      flights = flyEls.map(function (el, j) {
        var items = [];
        if (stills) {
          items.push({ f: frame('still', stopEls[j].getAttribute('data-loop')) });
        } else {
          var cross = false;
          el.getAttribute('data-fly').split(',').forEach(function (name) {
            if (name === '~') { cross = true; return; }
            var n = S.seqs[name];
            if (cross && items.length) {
              var from = items[items.length - 1].f, to = frame(name, 0);
              for (var c = 1; c <= CROSS; c++) items.push({ f: from, g: to, mix: c / (CROSS + 1) });
              cross = false;
            }
            for (var i = 0; i < n; i++) items.push({ f: frame(name, i) });
          });
        }
        return { el: el, own: items, items: items, base: 0, start: 0, end: 1, loop: stopEls[j].getAttribute('data-loop') };
      });
      if (!stills) for (var i = 0; i < ringN; i++) frame('ring', i);
      rebase();
    }
    function rebase() {
      var at = 0;
      flights.forEach(function (fl, j) {
        fl.items = j === 0 && lead.length ? lead.concat(fl.own) : fl.own;
        fl.base = at; at += fl.items.length;
        fl.rest = at - 1;
      });
    }
    function itemAt(pos) {
      var n = Math.round(pos);
      for (var j = 0; j < flights.length; j++) {
        var fl = flights[j];
        if (n <= fl.rest) return fl.items[Math.max(0, n - fl.base)];
      }
      var last = flights[flights.length - 1];
      return last.items[last.items.length - 1];
    }
    function flightOf(pos) {
      for (var j = 0; j < flights.length; j++) if (pos <= flights[j].rest) return j;
      return flights.length - 1;
    }

    // ---- Where the scroll says the camera should be ----
    var vh = 1;
    function measure() {
      vh = holder.clientHeight;
      var y = window.pageYOffset;
      flights.forEach(function (fl, j) {
        var r = fl.el.getBoundingClientRect();
        fl.start = j === 0 ? 0 : r.top + y - 0.65 * vh;
        fl.end = r.bottom + y - 0.35 * vh;
      });
    }
    // Frames seen only in motion are packed light. When the scroll stops between two
    // stops, the camera glides on to the nearest frame packed to be looked at.
    var EVERY = manifest.rest || 4, scrollY0 = -1, stillFor = 0;
    function settle(fl, pos) {
      if (stillFor < STILL) return pos;
      var n = Math.round(pos) - fl.base;
      for (var d = 0; d <= EVERY; d++) for (var s = -1; s <= 1; s += 2) {
        var it = fl.items[n + s * d];
        if (it && !it.g && (it.f.i % EVERY === 0 || n + s * d === fl.items.length - 1)) return fl.base + n + s * d;
      }
      return pos;
    }
    var HERO = -1;
    function target() {
      var y = window.pageYOffset;
      if (y <= 1) return HERO;
      for (var j = 0; j < flights.length; j++) {
        var fl = flights[j];
        if (y >= fl.end) continue;
        var p = (y - fl.start) / (fl.end - fl.start);
        if (stills) return p < 0.5 ? (j ? flights[j - 1].rest : HERO) : fl.rest;
        if (p <= 0) return j ? flights[j - 1].rest : HERO;
        return settle(fl, fl.base + p * (fl.items.length - 1));
      }
      return flights[flights.length - 1].rest;
    }

    // ---- Reels: the landing's turn, and a loop a stop ----
    function reel(name, autoplay) {
      var el = document.createElement('video');
      el.muted = true; el.defaultMuted = true; el.loop = true; el.playsInline = true;
      el.setAttribute('muted', ''); el.setAttribute('playsinline', ''); el.setAttribute('aria-hidden', 'true');
      el.preload = 'auto';
      el.tabIndex = -1;
      el.src = dir + name + '.mp4' + q;
      var r = { el: el, name: name, shown: 0, seen: -1, playing: false };
      if (el.requestVideoFrameCallback) {
        var tick = function () { r.shown++; if (alive) el.requestVideoFrameCallback(tick); };
        el.requestVideoFrameCallback(tick);
      }
      reels.appendChild(el);
      if (autoplay) play(r);
      return r;
    }
    function play(r) {
      if (r.refused > 2) return;       // autoplay is off here (Low Power Mode): the still stays
      var p = r.el.play();
      r.playing = true;
      if (p && p.catch) p.catch(function () { r.playing = false; r.refused = (r.refused || 0) + 1; });
    }
    // Has the reel a picture newer than the one last drawn?
    function fresh(r) {
      if (r.el.readyState < 2) return false;
      if (r.el.requestVideoFrameCallback) return r.shown !== r.seen;
      return true;
    }
    var hero = motion ? reel('hero', true) : null;
    var loops = {};
    function loopOf(name) { return loops[name] || (loops[name] = reel(name, false)); }

    // ---- What is on now ----
    var cur = HERO, onHero = true, heroWait = false;
    var showing = null;        // the loop on the glass, once it has a picture
    var rested = 0;            // seconds the scroll has rested on this stop
    var fade = null;           // { t0, dur }: dissolving from `held` to what is wanted
    var touched = false, last = 0;

    function heroFrame() {
      return stills ? frame('still', 'hero') : frame('ring', leadAt % ringN);
    }
    // Leaving the landing: the turn unwinds, the short way, to where the dive leaves from.
    function leave() {
      lead = [];
      leadAt = 0;
      if (hero && hero.el.readyState >= 2 && !stills) {
        leadAt = Math.round(hero.el.currentTime / S.hero * ringN) % ringN;
        var i;
        if (leadAt <= ringN / 2) for (i = leadAt; i >= 1; i--) lead.push({ f: frame('ring', i) });
        else for (i = leadAt; i < ringN; i++) lead.push({ f: frame('ring', i) });
        hero.el.pause(); hero.playing = false;
      }
      rebase();
      onHero = false;
      cur = 0;
    }
    function land() {
      onHero = true; cur = HERO;
      if (hero) {
        try { hero.el.currentTime = leadAt / ringN * S.hero; } catch (e) {}
        heroWait = true; hero.seen = hero.shown;
        play(hero);
      }
    }
    function dissolve(seconds) {
      if (!drawn) return;
      held.set(clean);
      fade = { t0: performance.now(), dur: seconds * 1000 };
    }

    // ---- Painting ----
    function put(ctx, source) { ctx.drawImage(source, 0, 0, W, H); return ctx.getImageData(0, 0, W, H); }
    // Browsers put their own curve on decoded video: Safari lifts every grey (128 comes
    // back 139) whatever the file's tags say, and that is +11 on both colour planes, a
    // purple wash over the whole picture. So every reel carries a ramp under its frame:
    // grey 0, 4 ... 252, 255 in 16-pixel patches. Read it once a reel, and the curve
    // that came out is undone. Returns false where the ramp comes back as written.
    function calibrate(p) {
      var got = [], k, x, y, sum, straight = true;
      for (k = 0; k < 65; k++) {
        sum = 0;
        for (y = RAMP + 4; y < RAMP + CAL - 4; y++) for (x = k * 16 + 4; x < k * 16 + 12; x++) sum += p[(y * W * 3 + x) * 4];
        got.push(sum / ((CAL - 8) * 8));
        if (k && got[k] < got[k - 1] - 2) return null;                // not a ramp: no picture yet
        if (k && got[k] < got[k - 1]) got[k] = got[k - 1];
        if (Math.abs(got[k] - Math.min(k * 4, 255)) > 1.5) straight = false;
      }
      if (got[64] - got[0] < 128) return null;
      if (straight) return false;
      var lut = new Float32Array(256), seg = 0;
      for (var v = 0; v < 256; v++) {
        while (seg < 63 && got[seg + 1] < v) seg++;
        var lo = got[seg], hi = got[seg + 1], a = seg * 4, b = Math.min(a + 4, 255);
        lut[v] = v <= lo ? a : v >= hi ? b : a + (b - a) * (v - lo) / (hi - lo);
      }
      return lut;
    }
    var straightLut = new Float32Array(256);
    for (var sl = 0; sl < 256; sl++) straightLut[sl] = sl;
    // A reel's frame is three grey planes side by side: Y, Cb, Cr.
    function unpack(el) {
      rctx.drawImage(el, 0, 0, W * 3, DEEP);
      var p = rctx.getImageData(0, 0, W * 3, DEEP).data, d = pic.data, i = 0, w4 = W * 4, w8 = W * 8;
      if (CAL && el.filmLut === undefined) { var found = calibrate(p); if (found !== null) el.filmLut = found; }
      var L = el.filmLut || straightLut;
      for (var y = 0; y < H; y++) {
        var at = y * W * 12;
        for (var x = 0; x < W; x++, i += 4, at += 4) {
          var l = L[p[at]], b = l + (L[p[at + w4]] - 128) * 1.7730, r = l + (L[p[at + w8]] - 128) * 1.4025;
          d[i] = r; d[i + 1] = (l - 0.299 * r - 0.114 * b) * 1.7036; d[i + 2] = b; d[i + 3] = 255;
        }
      }
      return pic;
    }
    // `into` takes `from` wherever the cell is under `level`.
    function blend(into, from, level) {
      var i = 0;
      for (var y = 0; y < H; y++) {
        var row = (3 - (y & 3)) << 2;
        for (var x = 0; x < W; x++, i += 4) {
          if (CELL[row | (x & 3)] < level) { into[i] = from[i]; into[i + 1] = from[i + 1]; into[i + 2] = from[i + 2]; }
        }
      }
    }
    // `into` becomes `from` blended over `into` by `t` (0..1).
    function crossfade(from, into, t) {
      var u = 1 - t;
      for (var i = 0, n = into.length; i < n; i += 4) {
        into[i] = from[i] * u + into[i] * t;
        into[i + 1] = from[i + 1] * u + into[i + 1] * t;
        into[i + 2] = from[i + 2] * u + into[i + 2] * t;
      }
    }
    function posterise(d) {
      var i = 0;
      for (var y = 0; y < H; y++) {
        var row = (3 - (y & 3)) << 2;
        for (var x = 0; x < W; x++, i += 4) {
          var o = (row | (x & 3)) << 8;
          d[i] = LUT[o | d[i]]; d[i + 1] = LUT[o | d[i + 1]]; d[i + 2] = LUT[o | d[i + 2]];
        }
      }
    }
    function paint(now) {
      var live = null, a = null, b = null, mix = 0, key;
      if (showing && fresh(showing)) live = showing;
      // Once the turn has shown a picture it owns the landing. A frame arriving for
      // later clears lastKey (load()); between two of the turn's frames that used to
      // put the ring's still of where the lap starts back up, so the tower jumped
      // back and forth while the page loaded. Now it redraws the turn where it is.
      else if (onHero && hero && hero.playing && !heroWait &&
               (fresh(hero) || (hero.shown > 0 && hero.el.readyState >= 2 && lastKey.indexOf('reel:hero') !== 0))) live = hero;
      if (showing && !live) { if (!fade) return; }
      if (live) {
        key = 'reel:' + live.name + ':' + live.shown + ':' + live.el.currentTime;
      } else if (showing) {
        key = 'hold';
      } else if (onHero) {
        if (hero && heroWait && fresh(hero) && !hero.el.seeking) { heroWait = false; return paint(now); }
        if (hero && hero.playing && !heroWait && drawn && lastKey.indexOf('reel:hero') === 0 && !fade) return;
        a = near(heroFrame());
        key = a ? 'f:' + a.seq + a.i : '';
      } else {
        var it = itemAt(cur);
        a = near(it.f);
        if (it.g) { b = near(it.g); mix = it.mix; }
        key = a ? 'f:' + a.seq + a.i + (b ? '+' + b.seq + b.i + ':' + mix : '') : '';
      }
      var level = 1;
      if (fade) {
        level = Math.min(1, (now - fade.t0) / fade.dur);
        level = Math.ceil(level * 60) / 60;
        key += '~' + level;
      }
      if (!key || key === lastKey) { if (fade && level >= 1) fade = null; return; }

      var data;
      if (live) { data = unpack(live.el); live.seen = live.shown; }
      else if (a) {
        data = put(wctx, a.img);
        if (b) blend(data.data, put(sctx, b.img).data, mix);
      } else {
        // Nothing new (a loop between two of its frames): the last picture wanted, not
        // what is on the glass, or a fade would mix itself back toward where it left
        // from on every frame the video had nothing new and flicker between the two.
        data = wctx.getImageData(0, 0, W, H); data.data.set(wanted);
      }
      wanted.set(data.data);
      if (fade) {
        // Out of what was held, into what is wanted: a true cross-fade, eased at both
        // ends, made before the posterise so the dither moves through the colours.
        if (level < 1) crossfade(held, data.data, level * level * (3 - 2 * level));
        else fade = null;
      }
      // What is on the glass now (before the posterise), so a fade that starts
      // in the middle of another leaves from where that one had got to.
      clean.set(data.data);
      posterise(data.data);
      wctx.putImageData(data, 0, 0);
      out.imageSmoothingEnabled = false;
      out.drawImage(work, 0, 0, W, H, 0, 0, W * k, H * k);
      drawn = true; lastKey = key;
    }

    // ---- Loading: what the scroll is about to need, coarse first ----
    var busy = 0, horizon = 0, LANES = 6;
    // Not on a fast line: every other frame is enough to fly on.
    var finest = conn.effectiveType && conn.effectiveType !== '4g' ? 2 : 3;
    function tier(f, n) {
      if (f.i === n - 1 || f.i % 8 === 0) return 0;
      return f.i % 4 === 0 ? 1 : f.i % 2 === 0 ? 2 : 3;
    }
    function pump() {
      if (!alive || stills) return;
      var here = onHero ? 0 : flightOf(cur);
      var reach = Math.max(here + 1, horizon);
      while (busy < LANES) {
        var best = null, score = 1e9;
        for (var j = 0; j <= Math.min(reach, flights.length - 1); j++) {
          var own = flights[j].own, away = j >= here ? (j - here) * 1.2 : (here - j) * 2.5;
          for (var n = 0; n < own.length; n++) {
            var f = own[n].f;
            if (f.st) continue;
            var t = tier(f, seqs[f.seq].length);
            if (t > finest) continue;
            var s = t + away;
            if (s < score) { score = s; best = f; }
          }
        }
        // The ring is only for leaving the landing: after the dive's first pass.
        if (here === 0) for (var r = 0; r < ringN; r++) {
          var g = seqs.ring[r];
          if (g.st) continue;
          var gs = tier(g, ringN) + 0.6;
          if (gs < score) { score = gs; best = g; }
        }
        if (!best) {
          // All of that is here. Once the page has been scrolled, keep going down the tower.
          if (touched && reach < flights.length - 1) { horizon = reach + 1; reach = horizon; continue; }
          return;
        }
        busy++;
        load(best, function () { busy--; pump(); });
      }
    }

    // ---- The clock ----
    function step(now) {
      if (!alive) return;
      requestAnimationFrame(step);
      var dt = Math.min(0.1, (now - last) / 1000 || 0.016); last = now;
      if (window.pageYOffset === scrollY0) stillFor += dt; else { stillFor = 0; scrollY0 = window.pageYOffset; }
      var want = target();

      if (onHero) {
        if (want !== HERO) { touched = true; leave(); pump(); }
      } else if (want === HERO && cur <= 0.02) {
        land();
      }
      if (!onHero) {
        var to = want === HERO ? 0 : want;
        if (stills) {
          if (Math.round(to) !== Math.round(cur)) { dissolve(0.7); cur = to; }
        } else if (Math.abs(to - cur) > LEAP) {
          dissolve(0.7); cur = to; pump();
        } else {
          cur += (to - cur) * (1 - Math.exp(-dt / GLIDE));
          if (Math.abs(to - cur) < 0.02) cur = to;
        }
      }

      // A stop: the scroll resting where a flight ends.
      var at = -1;
      if (!onHero) for (var j = 0; j < flights.length; j++) {
        if (Math.abs(want - flights[j].rest) < 0.5 && Math.abs(cur - flights[j].rest) < 0.6) at = j;
      }
      if (at >= 0 && motion) {
        rested += dt;
        var r = loopOf(flights[at].loop);
        if (flights[at + 1]) loopOf(flights[at + 1].loop);
        if (rested > REST && showing !== r) {
          if (!r.playing) {
            try { r.el.currentTime = S.loops[r.name].start; } catch (e) {}
            r.seen = r.shown;
            play(r);
          } else if (fresh(r) && !r.el.seeking && r.el.currentTime > S.loops[r.name].start + 0.05) {
            dissolve(0.9);
            showing = r;
          }
        }
      } else {
        rested = 0;
        if (showing) {
          dissolve(0.5);
          showing.el.pause(); showing.playing = false; showing = null; lastKey = '';
        }
        for (var name in loops) if (loops[name].playing) { loops[name].el.pause(); loops[name].playing = false; }
      }

      mark(onHero || want === HERO ? -1 : at >= 0 ? at : flightOf(want) - 1);
      paint(now);
    }
    var marked = -2;
    function mark(n) {
      if (n === marked) return;
      marked = n;
      pips.forEach(function (li, i) { li.classList.toggle('is-here', i === n + 1); });
    }

    function stop() {
      alive = false;
      while (reels.firstChild) { reels.firstChild.pause(); reels.firstChild.removeAttribute('src'); reels.firstChild.load(); reels.removeChild(reels.firstChild); }
    }

    build();
    fit();
    // The first picture: the landing. If AVIF is not on offer, the stills path.
    var first = heroFrame();
    load(first, function (ok) {
      if (!alive) return;
      if (!ok && !stills) { stills = true; motion = false; lead = []; build(); measure(); load(heroFrame()); }
      flights.forEach(function (fl) { if (stills) load(fl.own[0].f); });
      pump();
    });
    window.addEventListener('scroll', function () { if (!touched) { touched = true; pump(); } }, { passive: true, once: true });
    window.addEventListener('load', measure);
    requestAnimationFrame(step);

    return { shape: shapeName, fit: fit, stop: stop };
  }
})();
