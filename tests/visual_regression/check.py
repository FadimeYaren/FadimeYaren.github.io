"""Offline checks for WEB-019/025. Run with Python -B."""
import argparse
import base64
import json
import mimetypes
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
BASE = 'c35d92455b48f8e7c08a3089702cd603c5fd3ee5'
ORIGIN = 'https://site.invalid/'
LANGS = ('tr', 'en', 'de')
WIDTHS = (320, 375, 430, 768, 1024, 1280, 1920)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def local(root, name):
    path = root / name
    require(path.resolve() == path.absolute() and path.is_relative_to(root)
            and '..' not in path.parts and '.git' not in path.parts, name)
    return path


def serve(route):
    url = route.request.url
    if url == ORIGIN:
        return route.fulfill(content_type='text/html', body='<title>QA</title>')
    if not url.startswith(ORIGIN):
        return route.abort()
    name = unquote(urlsplit(url).path[1:])
    if name.startswith('/') or any(part.startswith('.') for part in Path(name).parts):
        return route.abort()
    try:
        path = local(ROOT, name)
        if path.is_dir():
            path = local(ROOT, name + '/index.html')
        data = path.read_bytes()
    except (OSError, ValueError):
        return route.fulfill(status=404)
    route.fulfill(body=data, content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')


def baseline(name):
    return subprocess.check_output(['git', 'show', BASE + ':' + name], cwd=ROOT).decode()


def inventory(page, html, selector):
    return page.evaluate(r"""([html, selector]) => {
      const doc = new DOMParser().parseFromString(html, 'text/html')
      const field = el => [el.dataset.i18n, el.textContent.trim().replace(/\s+/g,' ')]
      const cards = [...doc.querySelectorAll(selector)].map(c => [
        field(c.querySelector('h3')), field(c.querySelector('p[data-i18n$="desc"]')),
        [...c.querySelectorAll('a[href]')].map(a => a.getAttribute('href')).sort(),
        ['cat','date','read','title'].map(k => c.dataset[k])
      ])
      const hooks = ['#blog-grid','#search','#sortBy','.progress .bar','.toc nav',
        '[data-toc-toggle]','[data-reading-time]','[data-share]','#sonrakiYazi',
        '#onerilenler','#announcements','.pdf-object','.fyd-pdf-actions','.toggle.lang',
        '.toggle.theme','[data-i18n="portfolio_intro"]']
      return [cards.sort(), hooks.map(s=>doc.querySelectorAll(s).length),
        [...doc.querySelectorAll('[data-chip]')].map(e=>e.dataset.chip).sort(),
        [...doc.querySelectorAll('#sortBy option')].map(e=>e.value).sort()]
    }""", [html, selector])


def added_posts():
    return json.loads(local(ROOT, 'tests/content_integrity/additions.json').read_text())


def preflight(page):
    pages = {}
    for name, selector, count in [('blog.html', '#blog-grid article.card[data-card]', 14),
                                  ('projects.html', '.fyd-portfolio-grid article.card', 9)]:
        expected = inventory(page, baseline(name), selector)
        cards = expected[0]
        require(len(cards) == count, name + ' pinned count')
        current = inventory(page, local(ROOT, name).read_text(), selector)
        if name == 'blog.html':
            for slug, record in added_posts().items():
                cards.append([[f'posts.{slug}.title', record['title']],
                              [f'posts.{slug}.desc', record['description']],
                              [f'blog/{slug}.html'], [record['category'], record['date'],
                              str(record['minutes']), record['title']]])
            cards.sort()
            current[0].sort()
        require(current == expected, name + ' cards, links, metadata or hooks')
        pages[name] = [c[0][0].split('.')[1] if count == 14 else c[0][0].removesuffix('_title')
                       for c in cards]
        require(len(set(pages[name])) == len(cards), name + ' duplicate key')
    require(sum(len(c[2]) for c in cards) == 14, 'project links')
    for lang in LANGS:
        name = f'data/i18n/index.{lang}.json'
        old = json.loads(baseline(name))
        current = json.loads(local(ROOT, name).read_text())
        for title, desc, *_ in cards:
            for key, _ in (title, desc):
                require(current[key] == old[key], name + ' ' + key)
    for slug in pages['blog.html']:
        name = f'blog/{slug}.html'
        require(inventory(page, baseline('blog/BilimInsani.html' if slug in added_posts() else name), ':not(*)') ==
                inventory(page, local(ROOT, name).read_text(), ':not(*)'), name + ' hooks')
        pages[name] = [slug]
    print(f"Inventory OK: {len(pages['blog.html'])} articles, 9 projects, 14 project links, TR/EN/DE")
    return pages


def asset(page, root, name, project):
    path = local(root, name)
    limit = 150000 if project else 120000
    require(path.is_file(), name + ' missing')
    require(12 <= path.stat().st_size <= limit, name + ' byte budget')
    data = path.read_bytes()
    require(data[:4] == b'RIFF' and data[8:12] == b'WEBP'
            and int.from_bytes(data[4:8], 'little') + 8 == len(data), name + ' WebP')
    size = page.evaluate("""async src => {
        const i = new Image()
        i.src = 'data:image/webp;base64,' + src
        await i.decode()
        return [i.naturalWidth, i.naturalHeight]
    }""", base64.b64encode(data).decode())
    require(size == [1200, 750 if project else 675], name + ' dimensions')
    return data


def images(page, name, keys, lang):
    project = name == 'projects.html'
    article = name.startswith('blog/')
    folder = 'projects' if project else 'blog'
    prefix = 'project_alt' if project else 'cover_alt'
    selector = ('article img[data-i18n^="cover_alt."]' if article else
                '.fyd-portfolio-grid article.card' if project else '#blog-grid [data-card]')
    cards = page.locator(selector)
    require(cards.count() == len(keys), name + ' image slots')
    dictionary = json.loads(local(ROOT, f'data/i18n/common.{lang}.json').read_text())
    raw = page.evaluate("""html => {
        const doc = new DOMParser().parseFromString(html, 'text/html')
        return [...doc.querySelectorAll('img[data-i18n]')].map(i =>
            [i.dataset.i18n, i.getAttribute('src'), i.alt.trim()])
    }""", local(ROOT, name).read_text())
    seen = set()
    for card in cards.all():
        if article:
            key = keys[0]
            img = card
            require(img.evaluate("""i => !i.closest('.content') &&
                !!(document.querySelector('h1').compareDocumentPosition(i) & 4)"""), name)
        else:
            title = card.locator('h3').get_attribute('data-i18n')
            key = title.removesuffix('_title') if project else title.split('.')[1]
            slot = '.project-media' if project else '.card-cover'
            img = card.locator(f'img{slot}, {slot} img')
        seen.add(key)
        src = f'assets/img/{folder}/{key}.webp'
        # New originals retain the author's alt until translations are approved.
        extra = ROOT / 'tests/content_integrity/additions.json'
        if not project and extra.is_file() and key in added_posts():
            label = added_posts()[key]['alt']
        else:
            label = dictionary[prefix][key]
        require(key in keys and label.strip() and img.count() == 1, src)
        paths = {src, '/' + src, ('../' if article else './') + src}
        require(any(k == prefix + '.' + key and url in paths and alt for k, url, alt in raw),
                src + ' unsafe source or missing fallback')
        result = img.evaluate("""async (i, [url, h, key, alt, article]) => {
            const below = i.getBoundingClientRect().top + scrollY >= innerHeight
            const loading = article ? i.loading==='eager' && i.fetchPriority==='high'
              : i.loading==='lazy' || (!below && i.loading==='eager')
            i.scrollIntoView({behavior:'instant'})
            await i.decode()
            const r = i.getBoundingClientRect()
            return loading && i.src===url && i.currentSrc===url &&
              i.getAttribute('width')==='1200' && i.getAttribute('height')===String(h) &&
              i.naturalWidth===1200 && i.naturalHeight===h && i.decoding==='async' &&
              i.alt===alt && i.dataset.i18n===key && i.dataset.i18nAttr==='alt' &&
              r.width>0 && r.height>0 && (!article || r.height<=380) &&
              Math.abs(r.height-r.width*h/1200)<1
        }""", [ORIGIN + src, 750 if project else 675, prefix + '.' + key, label, article])
        require(result, src + ' attributes, layout or load')
    require(seen == set(keys), name + ' missing image')


def strict(page, pages):
    blobs = set()
    for folder, listing in [('blog', 'blog.html'), ('projects', 'projects.html')]:
        names = {f'assets/img/{folder}/{k}.webp' for k in pages[listing]}
        for name in sorted(names):
            blobs.add(asset(page, ROOT, name, folder == 'projects'))
        require({p.relative_to(ROOT).as_posix() for p in (ROOT / 'assets/img' / folder).rglob('*.webp')}
                == names, folder + ' unexpected WebP')
    require(len(blobs) == len(pages['blog.html']) + len(pages['projects.html']), 'duplicate WebP')
    for lang in LANGS:
        for name, keys in pages.items():
            visit(page, name, lang, 'dark')
            images(page, name, keys, lang)
    print(f'Strict OK: {len(blobs)} WebP, {sum(map(len, pages.values()))} references per language')


def visit(page, name, lang, theme):
    page.evaluate("""state => localStorage.fy_portfolio_state=JSON.stringify(state)""",
                  dict(lang=lang, theme=theme))
    page.goto(ORIGIN + name, wait_until='domcontentloaded')
    page.wait_for_function("""([l,t])=>window.readyLang===l &&
        document.documentElement.dataset.theme===t""", arg=[lang, theme])


def regression(page, pages):
    for lang in LANGS:
        for theme in ('light', 'dark'):
            for name in pages:
                visit(page, name, lang, theme)
                for width in WIDTHS:
                    page.set_viewport_size(dict(width=width, height=900))
                    page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))')
                    ok = page.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth &&
                      document.querySelectorAll('h1').length===1 &&
                      [...document.querySelectorAll('h1,.card h3,.btn,.chip')].every(e=>
                        e.scrollWidth<=e.clientWidth+1 && e.scrollHeight<=e.clientHeight+1)""")
                    require(ok, f'{name} {lang} {theme} {width}')
            visit(page, 'blog.html', lang, theme)
            search = page.locator('#search')
            search.fill('Mobbing')
            require(page.locator('[data-card]:visible a[href="blog/MobbingNedir.html"]').count() == 1, 'search')
            require(page.locator('[data-card]:visible').count() == 1, 'search')
            search.fill('')
            search.press('Tab')
            require(page.evaluate("document.activeElement.id==='sortBy'"), 'sort focus')
            for cat, count in [('muh', 1), ('dusunce', 11), ('akademik', 2), ('all', 14)]:
                count += sum(cat == 'all' or post['category'] == cat for post in added_posts().values())
                page.locator(f'[data-chip="{cat}"]').press('Space')
                require(page.locator('[data-card]:visible').count() == count and
                        page.locator('[data-chip][aria-pressed=true]').count() == 1, cat)
            for key in ('date', 'read', 'title'):
                for direction in ('asc', 'desc'):
                    page.select_option('#sortBy', key + ':' + direction)
                    require(page.evaluate("""([k,d]) => [...document.querySelectorAll('[data-card]')]
                      .map(e=>e.dataset[k]).every((v,i,a)=>!i || (d==='asc'?1:-1)*
                      (k==='read'?v-a[i-1]:v.toLowerCase().localeCompare(a[i-1].toLowerCase(),'tr'))>=0)
                    """, [key, direction]), key + direction)
            page.set_viewport_size(dict(width=375, height=850))
            visit(page, 'blog/MobbingNedir.html', lang, theme)
            toggle = page.locator('[data-toc-toggle]')
            toggle.press('Enter')
            require(page.locator('.toc nav').is_visible(), 'TOC open')
            toggle.press('Space')
            require(page.locator('.toc nav').is_hidden(), 'TOC closed')
            page.evaluate("scrollTo({top:document.body.scrollHeight, behavior:'instant'})")
            page.wait_for_function("document.querySelector('.progress .bar').style.width==='100%'")
            page.click('.toggle.theme')
            page.click('.toggle.lang')
            next_lang = LANGS[(LANGS.index(lang)+1) % len(LANGS)]
            page.wait_for_function("l=>window.readyLang===l", arg=next_lang)
            page.click('.fyd-site-nav a[href$="projects.html"]')
            page.wait_for_function("""([l,t])=>window.readyLang===l &&
                document.documentElement.dataset.theme!==t && document.querySelector('.ann-title')""",
                                   arg=[next_lang, theme])
            print(lang, theme, len(pages)*len(WIDTHS), 'layouts and blog controls OK')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--strict', action='store_true')
    parser.add_argument('--browser', action='store_true')
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        page = browser.new_page(service_workers='block', reduced_motion='reduce',
                                viewport=dict(width=375, height=900))
        page.set_default_timeout(6000)
        page.route('**/*', serve)
        page.add_init_script("document.addEventListener('i18n:lang-changed',e=>window.readyLang=e.detail.lang)")
        pages = preflight(page)
        if args.strict or args.browser:
            page.goto(ORIGIN)
        if args.strict:
            strict(page, pages)
        if args.browser:
            regression(page, pages)
        browser.close()
    for command in [['tests/content_integrity/check.py'],
                    ['-m', 'unittest', 'discover', '-s', 'tests/content_integrity', '-v']]:
        subprocess.run([sys.executable, '-B', *command], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
