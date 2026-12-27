"""Exercise the public CLI using isolated copies, including expected failures."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import check


PAGE = "blog/BilimInsani.html"


IMAGE = "blog/ImageEnhancementForColorBlindness.html"
ROBOT = "blog/MultiRobotCollaborationInAGridBasedEnvironmentUsingReinforcementLearning.html"


class IntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Freeze mutation inputs independently of the working tree and manifest.
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.source = Path(tmp.name)

        def git(*args):
            return subprocess.check_output(["git", *args], cwd=check.ROOT)

        names = git("ls-tree", "-r", "--name-only", check.COMMIT,
                    "--", "blog", "blog.html", "assets/pdfs")
        for name in names.decode().splitlines():
            if name.endswith((".html", ".pdf")):
                file = cls.source / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(git("show", f"{check.COMMIT}:{name}"))

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for directory in ("blog", "assets/pdfs"):
            shutil.copytree(self.source / directory, self.root / directory)
        shutil.copyfile(self.source / "blog.html", self.root / "blog.html")
        self.manifest = self.root / "baseline.json"
        shutil.copyfile(check.MANIFEST, self.manifest)

    def verify(self, error=None):
        before = self.manifest.read_bytes() if self.manifest.exists() else None
        result = subprocess.run(
            [sys.executable, "-B", check.__file__, "--root", str(self.root),
             "--baseline", str(self.manifest)], capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 1 if error else 0, result.stderr or result.stdout)
        if error:
            self.assertIn("FAIL:", result.stderr)
            self.assertIn(error, result.stderr)
        else:
            self.assertIn("14 articles, 14 cards, 12 HTML bodies, 2 PDFs", result.stdout)
        self.assertEqual(before, self.manifest.read_bytes() if self.manifest.exists() else None)

    def replace(self, path, old, new):
        file = self.root / path
        source = file.read_text(encoding="utf-8")
        self.assertIn(old, source)
        file.write_text(source.replace(old, new, 1), encoding="utf-8")

    def test_bare_cards(self):
        grid = check.Document(self.root / "blog.html").root.find(".//*[@id='blog-grid']")
        self.assertEqual([a.attrib["data-card"] for a in grid.iter("article")], [None] * 14)
        self.verify()

    def test_explicit_cards(self):
        file = self.root / "blog.html"
        original = file.read_text(encoding="utf-8")
        self.assertEqual(original.count("data-card "), 14)
        for value in ('""', '"true"', '"false"'):
            with self.subTest(value=value):
                file.write_text(original.replace("data-card ", f"data-card={value} "),
                                encoding="utf-8")
                self.verify()

    def test_formatting(self):
        self.replace(PAGE, "Geçmişten günümüze", "<strong>Geçmi&#351;ten</strong>\n  günümüze")
        self.verify()

    def test_missing_card(self):
        self.replace("blog.html", "data-card ", "")
        self.verify("13 cards")

    def test_card_title(self):
        self.replace("blog.html", ">Neden küfre hayır?</h3>", ">Neden Küfre Hayır?</h3>")
        self.verify("changed: card")

    def test_card_metadata(self):
        self.replace("blog.html", 'data-title="Bilim İnsanı"', 'data-title="Bilim"')
        self.verify("changed: data_title")

    def test_missing_article(self):
        (self.root / PAGE).unlink()
        self.verify("13 pages")

    def test_page_title(self):
        self.replace(PAGE, "<title>Bilim", "<title>bilim")
        self.verify("changed: title")

    def test_heading(self):
        self.replace(PAGE, "<h1>Bilim İnsanı", "<h1>Bilim Insanı")
        self.verify("changed: h1")

    def test_body_changes(self):
        for replacement in ("Geçmisten günümüze", "günümüze Geçmişten",
                            "Geçmişten, günümüze", "geçmişten günümüze"):
            with self.subTest(replacement=replacement):
                self.replace(PAGE, "Geçmişten günümüze", replacement)
                self.verify("body_sha256")
                shutil.copyfile(self.source / PAGE, self.root / PAGE)

    def test_empty_body(self):
        self.replace(PAGE, '<div class="content">', '<div class="content"> </div><div>')
        self.verify("empty selection")

    def test_wrong_body(self):
        self.replace(PAGE, '<div class="content">', '<div class="summary">')
        self.verify("expected one match, found 0")

    def test_ambiguous_body(self):
        self.replace(PAGE, '<div class="content">', '<div class="content"><div class="content">x</div>')
        self.verify("expected one match, found 2")

    def test_pdfs(self):
        files = list((self.root / "assets/pdfs").glob("*.pdf"))
        self.assertEqual(len(files), 2)
        for pdf in files:
            with self.subTest(pdf=pdf.name):
                with pdf.open("ab") as stream:
                    stream.write(b"x")
                self.verify("pdf_sha256")
                shutil.copyfile(self.source / pdf.relative_to(self.root), pdf)

    def test_missing_pdf(self):
        next((self.root / "assets/pdfs").glob("*.pdf")).unlink()
        self.verify(".pdf")

    def test_pdf_target(self):
        self.replace("blog/ImageEnhancementForColorBlindness.html",
                     'data="../assets/pdfs/', 'data="../assets/wrong/')
        self.verify("invalid PDF selection")

    def test_repeated_i18n_row(self):
        source = (self.root / IMAGE).read_text(encoding="utf-8")
        start = source.index('<p class="i18n-link-or-pdf"')
        row = source[start:source.index("</p>", start) + len("</p>")]
        self.replace(IMAGE, "<object", row + "<object")
        self.verify()
        self.replace(IMAGE, "data-download-href=", "removed=")
        self.verify("wrong data-download-href")

    def test_extra_pdf_controls(self):
        for page in (IMAGE, ROBOT):
            target = "../" + json.loads(self.manifest.read_text(encoding="utf-8"))["articles"][page]["pdf"]
            buttons = (f'<a class="btn primary" target="_blank" href="{target}">Open</a>'
                       f'<a class="btn ghost" download href="{target}">Save</a>')
            self.replace(page, "<object", buttons + "<object")
            self.replace(page, "</object>", "</object>" + buttons)
        self.verify()

    def test_four_plain_links_cannot_replace_hooks(self):
        page = self.root / IMAGE
        source = page.read_text(encoding="utf-8")
        start = source.index('<p class="i18n-link-or-pdf"')
        end = source.index("</p>", start) + len("</p>")
        fallback = source.split("<object", 1)[1].split("<p>", 1)[1].split("</p>", 1)[0]
        page.write_text(source[:start] + fallback + source[end:], encoding="utf-8")
        self.verify("missing i18n PDF controls")

    def test_i18n_contract(self):
        for old, new, message in (
            ('class="open"', 'class="other"', "invalid i18n open"),
            ('class="download"', 'class="other"', "invalid i18n download"),
            ("link_or_pdf.open_label", "wrong", "invalid i18n open"),
            ("link_or_pdf.download_label", "wrong", "invalid i18n download"),
            ("data-open-href=", "removed=", "wrong data-open-href"),
            ('data-download-href="../', 'data-download-href="wrong/', "wrong data-download-href"),
            ('class="open"', 'class="open" href="wrong.pdf"', "invalid i18n open"),
        ):
            with self.subTest(old=old, new=new):
                shutil.copyfile(self.source / IMAGE, self.root / IMAGE)
                self.replace(IMAGE, old, new)
                self.verify(message)

    def test_fallback_pair(self):
        for page in (IMAGE, ROBOT):
            for old, new, error in (
                ('target="_blank"', 'target="_self"', "missing fallback"),
                (" download>", ">", "missing fallback"),
                ('href="../assets/pdfs/', 'href="../wrong/', "wrong fallback"),
                ('class="pdf-object"', 'class="other"', "invalid PDF selection"),
            ):
                with self.subTest(page=page, old=old):
                    shutil.copyfile(self.source / page, self.root / page)
                    self.replace(page, old, new)
                    self.verify(error)
                    shutil.copyfile(self.source / page, self.root / page)

    def test_static_pair(self):
        for old, new in (('target="_blank"', 'target="_self"'), (" download>", ">")):
            with self.subTest(old=old):
                page = self.root / ROBOT
                source = (self.source / ROBOT).read_text(encoding="utf-8")
                before, after = source.split("</object>")
                self.assertIn(old, after)
                page.write_text(before + "</object>" + after.replace(old, new, 1), encoding="utf-8")
                self.verify("missing external PDF")

    def test_wrong_extra_target(self):
        for page in (IMAGE, ROBOT):
            with self.subTest(page=page):
                self.replace(page, "</object>", '</object><a href="wrong.pdf">Open</a>')
                self.verify("wrong external PDF target")
                shutil.copyfile(self.source / page, self.root / page)

    def test_missing_baseline(self):
        self.manifest.unlink()
        self.verify("baseline.json")

    def test_corrupt_baseline(self):
        data = json.loads(self.manifest.read_text(encoding="utf-8"))
        del data["articles"][PAGE]
        for bad in ("{", "{}", '{"commit":0,"commit":1}', json.dumps(data)):
            with self.subTest(prefix=bad[:24]):
                self.manifest.write_text(bad, encoding="utf-8")
                self.verify("FAIL:")


if __name__ == "__main__":
    unittest.main()
