"""Run directly with python3 -B tools/blog/test_prepare.py."""
import base64
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import prepare as blog
from playwright.sync_api import sync_playwright


class EditorTests(unittest.TestCase):
    def check_home_navigation(self, root):
        # Serve only the temporary listing and article, including the real root redirect.
        origin = 'https://site.invalid/'
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
            page = browser.new_page(java_script_enabled=False)
            page.set_default_timeout(8000)
            page.route('**/*', lambda route: route.abort())
            page.route(origin, lambda route: route.fulfill(path=blog.ROOT / 'index.html'))
            for path in ('blog.html', 'blog/ozgun-icerik.html'):
                page.route(origin + path, lambda route: route.fulfill(path=root / route.request.url[len(origin):]))
            page.goto(origin)
            page.wait_for_url(origin + 'blog.html')
            page.click('#blog-grid a[href="blog/ozgun-icerik.html"]')
            page.wait_for_url(origin + 'blog/ozgun-icerik.html')
            self.assertEqual(page.locator('link[rel="icon"]').evaluate('link => link.href'),
                             origin + 'favicon.png')
            self.assertEqual(page.locator('meta[property="og:site_name"]').get_attribute('content'),
                             blog.AUTHOR)
            page.click('header a.brand')
            page.wait_for_url(origin + 'blog.html')
            browser.close()

    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            for name in ('blog', 'assets/img/blog', 'assets/pdfs', 'tests/content_integrity'):
                shutil.copytree(blog.ROOT / name, root / name)
            for name in ('blog.html', 'sitemap.xml'):
                shutil.copyfile(blog.ROOT / name, root / name)

            with sync_playwright() as pw:
                browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
                page = browser.new_page(viewport=dict(width=320, height=800))
                page.set_default_timeout(6000)
                editor = Path(__file__).parent
                page.route('**/*', lambda route: route.abort())
                for name in ('editor.js', 'editor.html'):
                    page.route('https://site.invalid/' + name,
                               lambda route: route.fulfill(path=editor / route.request.url.split('/')[-1]))
                page.goto('https://site.invalid/editor.html')
                body = ('## Başlık\n\n**Kalın** ve *italik*\n\n> Alıntı\n\n- Bir\n- İki\n\n'
                        '1. Başla\n2. Bitir\n\n<em>Metin</em> [örnek](javascript:void)')
                for name, value in dict(title='Özgün İçerik', tags='Din, Deneme',
                                        body=body, alt='Deneme kapağı').items():
                    page.fill(f'[name={name}]', value)
                self.assertEqual(page.input_value('[name=slug]'), 'ozgun-icerik')
                page.set_input_files('#image', dict(name='test.svg', mimeType='image/svg+xml',
                                                    buffer=b'<svg/>'))
                page.wait_for_function("document.querySelector('#status').textContent.includes('Açılamadı')")
                page.set_input_files('#image', root / 'assets/img/blog/BilimInsani.webp')
                page.wait_for_selector('#paper img')
                page.locator('#zoom').press('ArrowRight')
                for id_ in ['dark', 'phone', 'card']:
                    page.click('#' + id_)
                self.assertEqual(page.locator('#paper.dark.phone.card img').count(), 1)
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
                with page.expect_download() as saved:
                    page.click('#save')
                saved.value.save_as(root / 'example.draft.json')
                page.reload()
                page.set_input_files('#load', root / 'example.draft.json')
                page.wait_for_selector('#paper img')
                self.assertEqual(page.input_value('[name=body]'), body)
                with page.expect_download() as output:
                    page.click('.primary')
                draft = json.loads(output.value.path().read_bytes())
                browser.close()

            for field, bad in [('slug', '../outside'), ('slug', 'biliminsani'),
                               ('date', '2026-02-30'), ('category', 'new'), ('title', ' '),
                               ('lang', 'xx'), ('cover', 'data:image/svg+xml;base64,QQ=='),
                               ('cover', 'data:image/webp;base64,' + base64.b64encode(bytes(120001)).decode())]:
                with self.subTest(field=field), self.assertRaises(ValueError):
                    blog.plan(root, {**draft, field: bad})
            original = (root / 'blog.html').read_bytes()
            blog.prepare(root, draft)
            self.assertEqual(original, (root / 'blog.html').read_bytes())
            blog.prepare(root, draft, apply=True)
            self.check_home_navigation(root)
            generated = (root / 'blog/ozgun-icerik.html').read_text()
            for part in ['<strong>Kalın</strong>', '<em>italik</em>', '<ol>', '<ul>',
                         '<blockquote>', '<h2>', '&lt;em&gt;Metin&lt;/em&gt;']:
                self.assertIn(part, generated)
            self.assertNotIn('href="javascript:', generated)
            with self.assertRaises(ValueError):
                blog.plan(root, draft)
            self.assertEqual((root / 'blog/ozgun-icerik.html').read_text(), generated)

    def test_corrupt_image(self):
        with self.assertRaises(ValueError):
            blog.cover('data:image/webp;base64,' + base64.b64encode(bytes(100)).decode())


if __name__ == '__main__':
    unittest.main()
