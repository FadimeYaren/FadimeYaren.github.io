"""Prepare one reviewed editor export locally. Never writes to Git or the network."""
import argparse
import base64
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = 'https://fadimeyaren.github.io/'
ADDITIONS = 'tests/content_integrity/additions.json'
CATEGORIES = {'dusunce': 'Düşünce', 'muh': 'Mühendislik', 'akademik': 'Akademik'}
AUTHOR = 'Fadime Yaren Durmuş'


def require(value, message):
    if not value:
        raise ValueError(message)


def blocks(source):
    """Tiny text grammar. HTML and links are always literal text."""
    words = 0
    result = []
    for block in re.split(r'\n[ \t]*\n+', source.strip()):
        lines = block.splitlines()
        if all(line.startswith('- ') for line in lines):
            tag, items = 'ul', [line[2:] for line in lines]
        elif all(re.match(r'^\d+\. ', line) for line in lines):
            tag, items = 'ol', [line.split(' ', 1)[1] for line in lines]
        else:
            tag, items = 'p', [block]
            for marker, kind in [('### ', 'h3'), ('## ', 'h2'), ('> ', 'blockquote')]:
                if block.startswith(marker):
                    tag, items = kind, [block[len(marker):]]
                    break
        parts = []
        for item in items:
            words += len(item.split())
            text = re.sub(r'\*\*([^*\n]+)\*\*', r'<strong>\1</strong>', escape(item))
            text = re.sub(r'\*([^*\n]+)\*', r'<em>\1</em>', text).replace('\n', '<br>')
            parts.append(f'<li>{text}</li>' if tag in ('ul', 'ol') else text)
        result.append(f'<{tag}>' + ''.join(parts) + f'</{tag}>')
    return '\n          '.join(result), words


def cover(value):
    require(value.startswith('data:image/webp;base64,'), 'WebP gerekli')
    data = base64.b64decode(value.split(',', 1)[1], validate=True)
    require(30 < len(data) <= 120000 and data[:4] == b'RIFF' and data[8:12] == b'WEBP'
            and int.from_bytes(data[4:8], 'little') == len(data)-8, 'Geçersiz WebP')
    # Chromium may precede the lossy frame with VP8X and a colour profile.
    offset = 12
    if data[12:16] == b'VP8X':
        require(data[16:30] == bytes.fromhex('0a000000 20000000 af0400 a20200')
                and data[30:34] == b'ICCP', 'Beklenmeyen WebP profili')
        size = int.from_bytes(data[34:38], 'little')
        offset = 38 + size + size % 2
    frame = data[offset:]
    size = int.from_bytes(frame[4:8], 'little')
    require(frame[:4] == b'VP8 ' and size + 8 + size % 2 == len(frame)
            and frame[11:18] == bytes.fromhex('9d012ab004a302'), 'Geçersiz WebP veya boyut')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        page = browser.new_page()
        require(page.evaluate("""async src => {
          const i = new Image()
          i.src = src
          await i.decode()
          return i.naturalWidth === 1200 && i.naturalHeight === 675
        }""", value), 'Görsel çözümlenemedi')
        browser.close()
    return data


def check(root):
    subprocess.run([sys.executable, '-B', str(ROOT / 'tests/content_integrity/check.py'),
                    '--root', str(root)], check=True)


def plan(root, draft):
    fields = {'slug': 90, 'title': 180, 'alt': 320, 'description': 500, 'date': 10,
              'category': 10, 'tags': 160, 'lang': 2, 'body': 150000, 'cover': 160030}
    require(isinstance(draft, dict) and draft.keys() == fields.keys(), 'Eksik veya fazla alan')
    for k, limit in fields.items():
        v = draft[k]
        require(isinstance(v, str) and len(v) <= limit and (k == 'description' or v.strip())
                and not re.search(r'[\x00-\x08\x0b-\x1f\x7f]', v)
                and (k == 'body' or '\n' not in v), k)
    slug, lang, cat = (draft[k] for k in ('slug', 'lang', 'category'))
    require(re.fullmatch('[A-Za-z][A-Za-z0-9-]*', slug) and
            slug.lower() not in ('constructor', 'prototype', 'index'), 'Geçersiz URL')
    require(lang in ('tr', 'en', 'de') and cat in CATEGORIES, 'Dil veya kategori')
    when = draft['date']
    require(date.fromisoformat(when).isoformat() == when, 'Geçersiz tarih')
    path = f'blog/{slug}.html'
    image = f'assets/img/blog/{slug}.webp'
    for name in [path, image]:
        p = root / name
        require(p.resolve() == p and not any(x.name.lower() == p.name.lower()
                for x in p.parent.iterdir()), 'URL veya görsel zaten var')
    data = cover(draft['cover'])
    title, alt = escape(draft['title']), escape(draft['alt'])
    desc = escape(draft['description'].strip() or draft['title'])
    tags = [s.strip() for s in draft['tags'].split(',')]
    require(all(tags) and len(tags) == len(set(tags)), 'Boş veya tekrarlı etiket')
    content, words = blocks(draft['body'])
    minutes = max(1, (words + 100) // 200)
    category = CATEGORIES[cat]
    badges = f'<span class="badge cat-{cat}" data-i18n="categories.{cat}">{category}</span>'
    badges += ''.join(f'<span class="tag">{escape(s)}</span>' for s in tags)
    attrs = (f'width="1200" height="675" decoding="async" alt="{alt}" '
             f'data-i18n="cover_alt.{slug}" data-i18n-attr="alt"')
    card = f'''        <article class="card" data-card data-cat="{cat}" data-date="{when}" data-read="{minutes}" data-title="{title}">
          <figure class="card-cover"><img src="{image}" {attrs} loading="lazy"></figure>
          <div class="fyd-card-kicker"><span class="fyd-card-stats"><time datetime="{when}">{when}</time> · <span data-card-minutes>{minutes} dk</span></span></div>
          <h3 lang="{lang}" data-i18n="posts.{slug}.title">{title}</h3>
          <p lang="{lang}" data-i18n="posts.{slug}.desc">{desc}</p>
          <div class="meta">{badges}</div>
          <div class="btn-row"><a class="btn primary" href="{path}" data-i18n="btn_open">Yazıyı Aç</a></div>
        </article>'''
    template = (root / 'blog/BilimInsani.html').read_text(encoding='utf8')
    shell = template[template.index('<body'):template.index('      <article>')]
    shell = shell.replace('data-page="BilimInsani"', 'data-page="blog"').replace(
        '<span>Düşünce</span>', f'<span data-i18n="categories.{cat}">{category}</span>')
    end = template[template.index('        <aside id="side">'):]
    page = f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | Blog</title>
  <meta name="author" content="{AUTHOR}">
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{BASE}{path}">
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon.png">
  <meta property="og:site_name" content="{AUTHOR}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{BASE}{path}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="article:published_time" content="{when}">
  <meta property="og:image" content="{BASE}{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="675">
  <meta property="og:image:alt" content="{alt}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{BASE}{image}">
  <meta name="twitter:image:alt" content="{alt}">
  <link rel="stylesheet" href="../styles.css">
  <script defer src="../script.js"></script>
  <script defer src="../assets/announcements.js"></script>
</head>
{shell}      <article>
        <header>
          <h1 lang="{lang}">{title}</h1>
          <div class="meta"><span>{AUTHOR}</span><time data-written datetime="{when}">{when}</time>
            <span data-reading-time>{minutes} dk okuma</span>{badges}</div>
        </header>
        <figure class="fyd-article-cover"><img src="../{image}" {attrs} loading="eager" fetchpriority="high"></figure>
        <div class="content" lang="{lang}">
          {content}
        </div>
{end}'''
    def read(name):
        p = root / name
        require(p.resolve() == p, name)
        return p.read_text(encoding='utf8')

    listing, sitemap = read('blog.html'), read('sitemap.xml')
    marker = '<!-- Cards -->'
    require(listing.count(marker) == sitemap.count('</urlset>') == 1 and
            path not in listing and BASE + path not in sitemap, 'Şablon veya URL çakışması')
    records = json.loads(read(ADDITIONS))
    require(slug not in records, slug)
    records[slug] = dict(title=draft['title'], description=draft['description'].strip() or draft['title'],
                         category=cat, date=when, minutes=minutes, words=words, alt=draft['alt'],
                         card_sha256=hashlib.sha256(card.strip().encode()).hexdigest(),
                         page_sha256=hashlib.sha256(page.encode()).hexdigest(),
                         image_sha256=hashlib.sha256(data).hexdigest())
    print(f'{path} · {words} kelime · {minutes} dk · {len(data)} bayt')
    return {path: page.encode(), image: data,
            'blog.html': listing.replace(marker, marker + '\n' + card + '\n').encode(),
            'sitemap.xml': sitemap.replace('</urlset>', f'  <url><loc>{BASE}{path}</loc></url>\n</urlset>').encode(),
            ADDITIONS: (json.dumps(records, ensure_ascii=False, indent=2) + '\n').encode()}


def prepare(root, draft, apply=False):
    check(root)
    files = plan(root, draft)
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        for folder in ('blog', 'assets/pdfs', 'assets/img/blog'):
            shutil.copytree(root / folder, stage / folder)
        for name, data in files.items():
            p = stage / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        check(stage)
    if not apply:
        print('Ön kontrol başarılı. Dosyalar değiştirilmedi.')
        return
    # Exclusive creation for both new paths. Never open an old article for writing.
    for name, data in files.items():
        with (root / name).open('wb' if name in ('blog.html', 'sitemap.xml', ADDITIONS) else 'xb') as out:
            out.write(data)
    check(root)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('draft', type=Path)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        require(args.draft.name.endswith('.post.json'), 'Yayıma hazırla ile .post.json indirin')
        require(args.draft.stat().st_size <= 1000000, 'Taslak çok büyük')
        prepare(ROOT, json.loads(args.draft.read_text(encoding='utf8')), args.apply)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
