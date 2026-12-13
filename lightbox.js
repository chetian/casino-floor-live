/* Casino Floor Live! — the picture viewer.

   A tapped screenshot opens on the page, over a dark backdrop, never as the
   bare file. Any <a data-view href="big.webp"> is a picture; the links inside
   one [data-gallery] step through together (arrows, swipe, ← →). Its <img alt>
   is the caption. On the press page [data-download] adds a link to the full
   file. Without JavaScript the link still opens the picture. */
(function () {
  'use strict';
  var box, img, cap, count, dl, prevBtn, nextBtn, list = [], at = 0, opener = null, touchX = null;

  function build() {
    box = document.createElement('div');
    box.className = 'lb';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-label', 'Screenshot');
    box.hidden = true;
    box.innerHTML =
      '<button class="lb-close" type="button" aria-label="Close">✕</button>' +
      '<button class="lb-step lb-prev" type="button" aria-label="Previous picture">‹</button>' +
      '<figure class="lb-fig"><img class="lb-img" alt="" /><figcaption class="lb-cap">' +
      '<span class="lb-text"></span><span class="lb-count"></span>' +
      '<a class="lb-dl" download>Download full size</a></figcaption></figure>' +
      '<button class="lb-step lb-next" type="button" aria-label="Next picture">›</button>';
    document.body.appendChild(box);
    img = box.querySelector('.lb-img');
    cap = box.querySelector('.lb-text');
    count = box.querySelector('.lb-count');
    dl = box.querySelector('.lb-dl');
    prevBtn = box.querySelector('.lb-prev');
    nextBtn = box.querySelector('.lb-next');
    box.querySelector('.lb-close').addEventListener('click', close);
    prevBtn.addEventListener('click', function (e) { e.stopPropagation(); step(-1); });
    nextBtn.addEventListener('click', function (e) { e.stopPropagation(); step(1); });
    // A tap on the backdrop (not the picture or its plate) closes it.
    box.addEventListener('click', function (e) { if (e.target === box || e.target.classList.contains('lb-fig')) close(); });
    box.addEventListener('touchstart', function (e) { touchX = e.touches[0].clientX; }, { passive: true });
    box.addEventListener('touchend', function (e) {
      if (touchX === null) return;
      var dx = e.changedTouches[0].clientX - touchX;
      touchX = null;
      if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
    });
    document.addEventListener('keydown', function (e) {
      if (box.hidden) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft') step(-1);
      else if (e.key === 'ArrowRight') step(1);
    });
  }

  function show() {
    var a = list[at], thumb = a.querySelector('img');
    img.src = a.getAttribute('href');
    img.alt = thumb ? thumb.alt : '';
    cap.textContent = a.getAttribute('data-caption') || (thumb ? thumb.alt : '');
    count.textContent = list.length > 1 ? (at + 1) + ' / ' + list.length : '';
    var file = a.getAttribute('data-download');
    dl.hidden = !file;
    if (file) dl.href = file;
    prevBtn.hidden = nextBtn.hidden = list.length < 2;
    // Warm the next picture so stepping is instant.
    if (list.length > 1) { var n = new Image(); n.src = list[(at + 1) % list.length].getAttribute('href'); }
  }

  function step(d) { at = (at + d + list.length) % list.length; show(); }

  function open(a) {
    if (!box) build();
    var g = a.closest('[data-gallery]');
    list = g ? Array.prototype.slice.call(g.querySelectorAll('a[data-view]')) : [a];
    at = Math.max(0, list.indexOf(a));
    opener = a;
    show();
    box.hidden = false;
    document.documentElement.classList.add('lb-open');
    box.querySelector('.lb-close').focus();
  }

  function close() {
    box.hidden = true;
    img.removeAttribute('src');
    document.documentElement.classList.remove('lb-open');
    if (opener) opener.focus();
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-view]');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    e.preventDefault();
    open(a);
  });
})();
