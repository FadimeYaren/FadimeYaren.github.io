"""Synthetic WebP files and pages exist only inside a temporary directory."""
import base64
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check


class Fixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name).resolve()
        change = patch.object(check, 'ROOT', cls.root)
        change.start()
        cls.addClassCleanup(change.stop)
        pw = check.sync_playwright().start()
        cls.addClassCleanup(pw.stop)
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        cls.addClassCleanup(browser.close)
        cls.page = browser.new_page(viewport=dict(width=375, height=900))
        cls.page.route('**/*', check.serve)
        cls.page.goto(check.ORIGIN)
        cls.pages = {}
        labels = {}
        (cls.root / 'blog').mkdir()
        (cls.root / 'data/i18n').mkdir(parents=True)
        for project in (False, True):
            folder = 'projects' if project else 'blog'
            listing = folder + '.html'
            prefix = 'project_alt' if project else 'cover_alt'
            labels[prefix] = {}
            (cls.root / 'assets/img' / folder).mkdir(parents=True)
            cls.pages[listing] = []
            cards = []
            height = 750 if project else 675
            for n in range(9 if project else 14):
                key = ('proj_' if project else 'slug') + str(n)
                cls.pages[listing].append(key)
                labels[prefix][key] = key
                src = f'assets/img/{folder}/{key}.webp'
                encoded = cls.page.evaluate("""([h,n])=>{
                    const c=document.createElement('canvas')
                    c.width=1200
                    c.height=h
                    const ctx=c.getContext('2d')
                    ctx.fillStyle='rgb('+n*16+',0,0)'
                    ctx.fillRect(0,0,1200,h)
                    return c.toDataURL('image/webp').split(',')[1]
                }""", [height, n])
                (cls.root / src).write_bytes(base64.b64decode(encoded))
                attrs = (f'src="/{src}" width="1200" height="{height}" decoding="async" '
                         f'alt="{key}" data-i18n="{prefix}.{key}" data-i18n-attr="alt"')
                slot = 'project-media' if project else 'card-cover'
                title = key + '_title' if project else f'posts.{key}.title'
                cards.append(f'<article data-card class="card"><h3 data-i18n="{title}">T</h3>'
                             f'<img class="{slot}" loading="lazy" {attrs}></article>')
                if not project:
                    name = f'blog/{key}.html'
                    cls.pages[name] = [key]
                    cls.write(name, f'<article><h1>T</h1><img {attrs} loading="eager" '
                              'fetchpriority="high" style="max-width:100%"></article>')
            cls.write(listing, '<main id="blog-grid" class="fyd-portfolio-grid">' +
                      ''.join(cards) + '</main>')
        for lang in check.LANGS:
            (cls.root / f'data/i18n/common.{lang}.json').write_text(json.dumps(labels))

    @classmethod
    def write(cls, name, body):
        (cls.root / name).write_text("""<style>img{width:100%;height:auto}</style>
            <script>const s=JSON.parse(localStorage.fy_portfolio_state)
            window.readyLang=s.lang
            document.documentElement.dataset.theme=s.theme</script>""" + body)

    def test_full_strict(self):
        check.strict(self.page, self.pages)

    def test_binary(self):
        sample = (self.root / 'assets/img/blog/slug0.webp').read_bytes()
        for bad in (b'not WebP data', sample[:-3], sample + bytes(120000),
                    (self.root / 'assets/img/projects/proj_0.webp').read_bytes()):
            (self.root / 'bad.webp').write_bytes(bad)
            with self.assertRaises(ValueError):
                check.asset(self.page, self.root, 'bad.webp', False)
        with self.assertRaises(ValueError):
            check.local(self.root, '../escape')
        (self.root / 'alias').symlink_to('bad.webp')
        with self.assertRaises(ValueError):
            check.local(self.root, 'alias')

    def test_reference(self):
        name = 'blog/slug0.html'
        file = self.root / name
        original = file.read_text()
        self.addCleanup(file.write_text, original)
        for old, new in [('alt="slug0"', 'alt=""'), ('/assets/', '/../assets/'),
                         ('width="1200"', 'width="10"'), ('async', 'sync'), ('max-width:100%', 'height:80px'),
                         ('eager', 'lazy'), ('high', 'low'), ('slug0.webp', 'slug1.webp')]:
            with self.subTest(new=new):
                file.write_text(original.replace(old, new))
                check.visit(self.page, name, 'tr', 'dark')
                with self.assertRaises(ValueError):
                    check.images(self.page, name, ['slug0'], 'tr')


if __name__ == '__main__':
    unittest.main()
