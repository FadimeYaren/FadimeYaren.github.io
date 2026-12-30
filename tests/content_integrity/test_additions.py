"""The immutable 14-post archive and the supplemental manifest are independent."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import check


class NewPosts(unittest.TestCase):
    def test_required_originals(self):
        extra = check.additions(check.ROOT)
        for slug, title, words in [
            ('daha-fazlasi-daha-mi-dogrudur', 'Daha Fazlası Daha mı Doğrudur?', 385),
            ('sunnet-sunnet-olarak-kalmali', 'Sünnet Sünnet Olarak Kalmalı', 318),
        ]:
            record = extra[slug]
            self.assertEqual((record['title'], record['date'], record['category']),
                             (title, '2026-12-30', 'dusunce'))
            doc = check.Document(check.ROOT / f'blog/{slug}.html').root
            body = check.one(doc.findall(".//div[@class='content']"), slug)
            self.assertEqual(len(check.text(body).split()), words)
            self.assertEqual(record['minutes'], 2)
            self.assertIn('Din', [check.text(s) for s in doc.findall(".//span[@class='tag']")])
        self.assertEqual(json.loads(check.MANIFEST.read_text(encoding='utf8')),
                         check.snapshot(check.ROOT, extra))

    def test_mutations(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ('assets/img/blog', 'blog'):
                shutil.copytree(check.ROOT / folder, root / folder)
            for name in ('blog.html', 'sitemap.xml', 'tests/content_integrity/additions.json'):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(check.ROOT / name, root / name)
            check.additions(root)
            for name, find in [('blog.html', b'Din</span>'),
                               ('blog/daha-fazlasi-daha-mi-dogrudur.html', b'<strong>'),
                               ('blog/sunnet-sunnet-olarak-kalmali.html', b'<p>'),
                               ('assets/img/blog/sunnet-sunnet-olarak-kalmali.webp', b'RIFF'),
                               ('sitemap.xml', b'sunnet-sunnet-olarak-kalmali')]:
                with self.subTest(name=name):
                    file = root / name
                    original = file.read_bytes()
                    self.assertIn(find, original)
                    file.write_bytes(original.replace(find, b'changed'))
                    with self.assertRaises(ValueError):
                        check.additions(root)
                    file.write_bytes(original)
