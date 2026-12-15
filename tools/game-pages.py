#!/usr/bin/env python3
"""Write a page per game (games/<slug>.html, served at /games/<slug>) and the
hub's tile wall and rule cards in games.html, from one table: tools/game_data.py.

Every rule and payout in that table is checked against the shipped game's code
(CasinoCore). If the math changes in the game, change the table and re-run:

    python3 tools/game-pages.py

It also rewrites the game pages' entries in sitemap.xml. Nothing else is touched.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, "tools"))
from game_data import GAMES, GROUPS, COMMON_FAQ, LASTMOD  # noqa: E402

SITE = 'https://casinofloor.live'
APP_STORE = 'https://apps.apple.com/app/id6794734494'
PLAY = 'https://play.google.com/store/apps/details?id=chetian.casinofloorlive'
V_ICON = '20261212'
BY_SLUG = {g['slug']: g for g in GAMES}


def text(s):
    """Visible HTML to plain text, for the structured data."""
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(re.sub(r'\s+', ' ', s)).strip()


def attr(s):
    return html.escape(s, quote=True)


HEAD_SCRIPT = """  <script>
    (function () {
      var ua = navigator.userAgent || '', html = document.documentElement;
      if (/Android/i.test(ua)) {
        html.classList.add('os-android');
        document.addEventListener('DOMContentLoaded', function () {
          document.querySelectorAll('a[data-get]').forEach(function (a) { a.href = '%s'; });
        });
      } else if (/iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1)) {
        html.classList.add('os-ios');
      }
    })();
  </script>""" % PLAY

NAV = """  <header class="sitenav">
    <a class="sn-brand" href="/" aria-label="Casino Floor Live! home"><span class="sn-crown" aria-hidden="true"></span><span class="sn-name">Casino Floor Live!</span></a>
    <nav class="sn-links" aria-label="Site">
      <a class="sn-games" href="/games" aria-current="page">Games</a>
      <a class="sn-link" href="/play-with-friends">Multiplayer</a>
      <a class="sn-link sn-as-is" href="/vision-pro">Vision Pro</a>
      <a class="sn-link sn-wider" href="/support">Support</a>
      <a class="sn-link sn-wider sn-age" href="/age-rating">18+</a>
      <a class="sn-get" href="%s" rel="noopener" data-get><span class="sn-long">Get it free</span><span class="sn-short">Download</span></a>
    </nav>
  </header>""" % APP_STORE

FOOTER = """  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-inner">
        <a class="brand" href="/">
          <span class="crown" aria-hidden="true"></span>
          <span class="brand-text">Casino Floor <em>Live!</em></span>
        </a>
        <div class="footer-links">
          <a href="/games">The games</a>
          <a href="/play-with-friends">Play with friends</a>
          <a href="/vision-pro">Vision Pro</a>
          <a href="/privacy">Privacy Policy</a>
          <a href="/terms">Terms of Use</a>
          <a href="/support">Support</a>
          <a href="/age-rating">Is it real gambling?</a>
          <a href="%s" rel="noopener">App Store</a>
          <a href="%s" rel="noopener">Google Play</a>
          <a href="https://chetianholdings.com/" rel="noopener">The studio</a>
        </div>
      </div>
      <p class="footer-note">© 2026 <a href="https://chetianholdings.com/" rel="noopener">Chetian Holdings LLC</a>. Casino Floor Live! is an entertainment game featuring simulated casino play with virtual currency. It does not offer real-money gambling or an opportunity to win real money or prizes. Practice or success at social casino gaming does not imply future success at real-money gambling. Intended for adults (18+).</p>
      <p class="footer-note">Apple, the Apple logo, iPhone, iPad and Apple Vision Pro are trademarks of Apple Inc., registered in the U.S. and other countries and regions. App Store is a service mark of Apple Inc. Google Play, the Google Play logo and Android are trademarks of Google LLC.</p>
    </div>
  </footer>""" % (APP_STORE, PLAY)

GET_BAND = """        <div class="get-band">
          <img class="get-icon" src="/apple-touch-icon.png?v=%s" alt="" width="96" height="96" loading="lazy" />
          <h2>%s</h2>
          <p>Free on iPhone, iPad, Android and Apple&nbsp;Vision&nbsp;Pro. Virtual chips only — no real money anywhere in it.</p>
          <div class="stores">
            <a class="store store-apple" href="%s" rel="noopener"><img src="/badges/app-store.svg" alt="Download on the App Store" width="120" height="40" /></a>
            <a class="store store-play" href="%s" rel="noopener"><img src="/badges/google-play.png" alt="Get it on Google Play" width="564" height="168" /></a>
          </div>
        </div>"""


def faq_for(g):
    return g['faq'] + COMMON_FAQ


def ld_json(g):
    url = '%s/games/%s' % (SITE, g['slug'])
    graph = [
        {
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Casino Floor Live!', 'item': SITE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'The games', 'item': SITE + '/games'},
                {'@type': 'ListItem', 'position': 3, 'name': g['name'], 'item': url},
            ],
        },
        {
            '@type': 'WebPage',
            '@id': url + '#page',
            'url': url,
            'name': g['title'],
            'description': g['description'],
            'isPartOf': {'@id': SITE + '/#website'},
            'about': {'@id': SITE + '/#game'},
        },
        {
            '@type': 'FAQPage',
            '@id': url + '#faq',
            'mainEntity': [
                {'@type': 'Question', 'name': text(q),
                 'acceptedAnswer': {'@type': 'Answer', 'text': text(a)}}
                for q, a in faq_for(g)
            ],
        },
    ]
    graph[1]['primaryImageOfPage'] = SITE + '/' + g['shot']['full']
    body = json.dumps({'@context': 'https://schema.org', '@graph': graph}, indent=2, ensure_ascii=False)
    return '\n'.join('  ' + line for line in body.splitlines())


def tile(g, here=None):
    cur = ' aria-current="page"' if here == g['slug'] else ''
    return ('<a class="gtile" href="/games/%s"%s><img src="/sprites/emblems/%s.webp" alt="" width="128" height="128" loading="lazy" /><span>%s</span></a>'
            % (g['slug'], cur, g['emblem'], html.escape(g['tile'])))


def rule_card(g, link=False):
    """The rules as the hub shows them (summary + link) or the page (in full)."""
    head = ('<header class="rule-head"><img src="/sprites/emblems/%s.webp" alt="" width="128" height="128" loading="lazy" /><h%d>%s</h%d></header>'
            % (g['emblem'], 3 if link else 2, html.escape(g['name']), 3 if link else 2))
    if link:
        body = ('<p>%s</p>\n              <p class="rule-more"><a href="/games/%s">%s rules, payouts and FAQ →</a></p>'
                % (g['summary'], g['slug'], html.escape(g['tile'])))
        return ('          <article class="rule" id="%s">\n            %s\n            <div class="rule-body prose">\n              %s\n            </div>\n          </article>'
                % (g['slug'], head, body))
    items = '\n'.join('              <li>%s</li>' % li for li in g['rules'])
    intro = '\n'.join('              <p>%s</p>' % p for p in g['rules_intro'])
    return ('        <article class="rule">\n          %s\n          <div class="rule-body prose">\n%s\n              <ul>\n%s\n              </ul>\n          </div>\n        </article>'
            % (head, intro, items))


def page(g):
    url = '%s/games/%s' % (SITE, g['slug'])
    og = g.get('og', 'og-floor.jpg?v=20261212')
    og_alt = g.get('og_alt', "Casino Floor Live!: a casino at the top of a tower at night, a golden crown turning over it, the HIGH ROLLER airship moored beside it and the city all round.")
    badges = '\n'.join('          <span class="badge"><strong>%s</strong> %s</span>' % b for b in g['badges'])
    lede = '\n'.join('        <p class="lede">%s</p>' % p for p in g['lede'])
    sh = g['shot']
    cap = sh.get('caption', g['tile'])
    shot = ('<figure class="gshot ghero-shot" data-gallery><figcaption>%s</figcaption>'
            '<a href="/%s" data-view data-caption="%s"><img src="/%s" srcset="/%s 400w, /%s 1032w" '
            'sizes="(min-width: 900px) 420px, (min-width: 520px) 400px, 86vw" alt="%s" width="400" height="534" fetchpriority="high" /></a></figure>'
            % (html.escape(cap), sh['full'], attr(cap), sh['small'], sh['small'], sh['full'], attr(sh['alt'])))
    friends = '\n'.join('          <p>%s</p>' % p for p in g['friends'])
    faq = '\n'.join('          <h3>%s</h3>\n          <p>%s</p>' % (q, a) for q, a in faq_for(g))
    related = '\n'.join('          ' + tile(BY_SLUG[s]) for s in g['related'])
    return '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <!-- Written by tools/game-pages.py from tools/game_data.py: edit those, not this. -->
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{url}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <meta name="theme-color" content="#0a0612" />
  <meta name="apple-itunes-app" content="app-id=6794734494" />
  <meta property="og:site_name" content="Casino Floor Live!" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{site}/{og}" />
  <meta property="og:image:alt" content="{og_alt}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{site}/{og}" />
  <meta name="twitter:image:alt" content="{og_alt}" />
  <link rel="icon" href="/favicon.ico?v={vi}" sizes="16x16 32x32 48x48" />
  <link rel="icon" href="/favicon-96.png?v={vi}" type="image/png" sizes="96x96" />
  <link rel="icon" href="/favicon-192.png?v={vi}" type="image/png" sizes="192x192" />
  <link rel="manifest" href="/site.webmanifest?v={vi}" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png?v={vi}" />
  <link rel="stylesheet" href="/styles.css?v=20261125" />
  <link rel="stylesheet" href="/pixel-theme.css?v=20261212" />
  <link rel="stylesheet" href="/lightbox.css?v=20261213" />
  <link rel="stylesheet" href="/nav.css?v=20261213" />
  <link rel="stylesheet" href="/games.css?v=20261215" />
{head_script}
  <script type="application/ld+json">
{ld}
  </script>
</head>
<body>
{nav}

  <main>
    <div class="wrap ghero">
      <div class="page-head">
        <a class="eyebrow center" href="/games">The games</a>
        <h1>{h1}</h1>
{lede}
        <div class="badges">
{badges}
        </div>
      </div>
      {shot}
    </div>
    <hr class="divider" />

    <section>
      <div class="wrap">
        <h2 class="section-title">The rules and payouts</h2>
        <p class="section-sub">Taken from the game's own code. Nothing is tilted toward the player.</p>
        <div class="rules">
{rules}
        </div>
      </div>
    </section>

    <hr class="divider" />

    <section>
      <div class="wrap">
        <div class="prose">
          <h2>{friends_h}</h2>
{friends}
        </div>
      </div>
    </section>

    <hr class="divider" />

    <section>
      <div class="wrap">
        <div class="prose">
          <h2>Questions</h2>
{faq}
        </div>
      </div>
    </section>

    <hr class="divider" />

    <section>
      <div class="wrap">
        <h2 class="section-title">More on the floor</h2>
        <nav class="gindex" aria-label="More games">
{related}
          <a class="gtile gtile-all" href="/games"><img src="/sprites/emblems/floorMap.webp" alt="" width="128" height="128" loading="lazy" /><span>All games</span></a>
        </nav>
      </div>
    </section>

    <hr class="divider" />

    <section>
      <div class="wrap">
{get_band}
        <div class="more-links" style="margin-top: 44px;">
          <a href="/play-with-friends">Playing with friends →</a>
          <a href="/vision-pro">On Apple Vision Pro →</a>
          <a href="/age-rating">Is it real gambling? →</a>
        </div>
      </div>
    </section>
  </main>

{footer}
  <script src="/lightbox.js?v=20261213" defer></script>
</body>
</html>
'''.format(
        title=attr(g['title']), desc=attr(g['description']), url=url, site=SITE, og=og,
        og_alt=attr(og_alt), vi=V_ICON, head_script=HEAD_SCRIPT, ld=ld_json(g), nav=NAV,
        h1=g['h1'], lede=lede, badges=badges, shot=shot, rules=rule_card(g),
        friends_h=g.get('friends_h', 'Playing it with friends'), friends=friends, faq=faq,
        related=related, get_band=GET_BAND % (V_ICON, g.get('cta', 'Pull up a seat'), APP_STORE, PLAY),
        footer=FOOTER)


def hub_block():
    """The tile wall and the rule cards in games.html, between the markers."""
    tiles = '\n'.join('          ' + tile(g) for g in GAMES)
    sections = []
    for key, title, sub in GROUPS:
        cards = '\n\n'.join(rule_card(g, link=True) for g in GAMES if g['group'] == key)
        sections.append('''    <section>
      <div class="wrap">
        <h2 class="section-title">%s</h2>
        <p class="section-sub">%s</p>
        <div class="rules">

%s
        </div>
      </div>
    </section>''' % (title, sub, cards))
    return tiles, '\n\n    <hr class="divider" />\n\n'.join(sections)


def replace_between(s, name, new):
    pat = re.compile(r'(<!-- %s:begin -->\n).*?(\n\s*<!-- %s:end -->)' % (name, name), re.S)
    if not pat.search(s):
        sys.exit('games.html has no %s markers' % name)
    return pat.sub(lambda m: m.group(1) + new + m.group(2), s)


def sitemap():
    path = os.path.join(ROOT, 'sitemap.xml')
    s = open(path).read()
    s = re.sub(r'  <url>\n    <loc>%s/games/[^<]+</loc>.*?</url>\n' % re.escape(SITE), '', s, flags=re.S)
    entries = ''.join('''  <url>
    <loc>%s/games/%s</loc>
    <lastmod>%s</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
''' % (SITE, g['slug'], g.get('lastmod', LASTMOD)) for g in GAMES)
    s = s.replace('</urlset>', entries + '</urlset>')
    open(path, 'w').write(s)


def main():
    slugs = [g['slug'] for g in GAMES]
    assert len(slugs) == len(set(slugs)), 'duplicate slug'
    for g in GAMES:
        for s in g['related']:
            assert s in BY_SLUG and s != g['slug'], (g['slug'], s)
        assert len(g['title']) <= 65, ('title too long', g['slug'], len(g['title']))
        assert len(g['description']) <= 160, ('description too long', g['slug'], len(g['description']))
        assert os.path.exists(os.path.join(ROOT, 'sprites/emblems', g['emblem'] + '.webp')), g['emblem']
        assert g.get('shot'), ('every game page shows its game', g['slug'])
        for k in ('full', 'small'):
            assert os.path.exists(os.path.join(ROOT, g['shot'][k].split('?')[0])), g['shot'][k]
        open(os.path.join(ROOT, 'games', g['slug'] + '.html'), 'w').write(page(g))
    hub = os.path.join(ROOT, 'games.html')
    s = open(hub).read()
    tiles, cards = hub_block()
    s = replace_between(s, 'game-tiles', tiles)
    s = replace_between(s, 'game-rules', cards)
    open(hub, 'w').write(s)
    sitemap()
    print('wrote %d game pages, the hub and the sitemap' % len(GAMES))


if __name__ == '__main__':
    main()
