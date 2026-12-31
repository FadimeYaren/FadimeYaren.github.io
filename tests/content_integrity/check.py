"""Read-only WEB-030 check for original HTML and PDF articles."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
import re
from pathlib import Path
import sys
from urllib.parse import unquote
from xml.etree.ElementTree import Element

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = Path(__file__).with_name("baseline.json")
COMMIT = "556adb1523bd58b76022375fef1efa51952173ab"
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
BLOCK = set("div p br h1 h2 h3 h4 h5 h6 li ul ol blockquote section pre hr".split())


class Document(HTMLParser):
    """Build a small tree, allowing omitted closing tags inside a parent."""

    def __init__(self, path):
        super().__init__()
        self.root = Element("document")
        self.stack = [self.root]
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Element(tag, dict(reversed(attrs)))
        self.stack[-1].append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        parent = self.stack[-1]
        if len(parent):
            parent[-1].tail = (parent[-1].tail or "") + data
        else:
            parent.text = (parent.text or "") + data


def one(nodes, label):
    items = list(nodes)
    if len(items) != 1:
        raise ValueError(f"{label}: expected one match, found {len(items)}")
    return items[0]


def fragments(node):
    yield node.text or ""
    for child in node:
        if child.tag in BLOCK:
            yield " "
        if child.tag not in ("script", "style", "template") and not (
            child.tag == "span" and "badge" in classes(child)
        ):
            yield from fragments(child)
        if child.tag in BLOCK:
            yield " "
        yield child.tail or ""


def normalized(value, label):
    result = " ".join((value or "").split())
    if not result:
        raise ValueError(f"{label}: empty selection")
    return result


def text(node):
    return normalized("".join(fragments(node)), node.tag)


def cards(root):
    doc = Document(root / "blog.html").root
    grid = one(doc.findall(".//*[@id='blog-grid']"), "blog-grid")
    result = {}
    # HTMLParser stores bare attributes as None. XPath treats None as absent.
    for card in grid.iter("article"):
        if "data-card" not in card.attrib:
            continue
        link = one((a for a in card.iter("a") if (a.get("href") or "").startswith("blog/")),
                   "card article link")
        path = link.get("href")
        if path in result:
            raise ValueError(f"duplicate card: {path}")
        result[path] = {
            "card": text(one(card.iter("h3"), "card h3")),
            "data_title": normalized(card.get("data-title", ""), "data-title"),
        }
    return result


I18N_PAGE = "blog/ImageEnhancementForColorBlindness.html"


def classes(node):
    return (node.get("class") or "").split()


def destination(value):
    return unquote((value or "").partition("#")[0])


def require_pair(links, target, label):
    roles = set()
    for link in links:
        if destination(link.get("href")) != target:
            raise ValueError(f"wrong {label} target")
        if "download" in link.attrib:
            roles.add("download")
        elif link.get("target") == "_blank":
            roles.add("open")
    if roles != {"open", "download"}:
        raise ValueError(f"missing {label} open/download pair")


def validate_pdf(post, obj, path, target):
    if ("pdf-object" not in classes(obj) or obj.get("type") != "application/pdf"
            or destination(obj.get("data")) != target):
        raise ValueError("invalid PDF selection")
    require_pair(obj.iter("a"), target, "fallback")

    fallback = set(obj.iter())
    outside = [node for node in post.iter() if node not in fallback]
    rows = [node for node in outside if "i18n-link-or-pdf" in classes(node)]
    if path == I18N_PAGE and not rows:
        raise ValueError("missing i18n PDF controls")

    # script.js binds the first a.open and a.download in each row.
    bound = set()
    for row in rows:
        for role in ("open", "download"):
            if destination(row.get(f"data-{role}-href")) != target:
                raise ValueError(f"wrong data-{role}-href")
            link = next((a for a in row.iter("a") if role in classes(a)), None)
            if (link is None or link in fallback or link in bound
                    or link.get("data-i18n") != f"link_or_pdf.{role}_label"
                    or ("download" in link.attrib) != (role == "download")
                    or ("href" in link.attrib and destination(link.get("href")) != target)):
                raise ValueError(f"invalid i18n {role} control")
            bound.add(link)

    direct = []
    for link in outside:
        if link.tag != "a" or link in bound:
            continue
        href = destination(link.get("href"))
        if (href.lower().split("?")[0].endswith(".pdf") or "download" in link.attrib
                or {"open", "download", "primary", "ghost"}.intersection(classes(link))):
            direct.append(link)
    if path != I18N_PAGE:
        require_pair(direct, target, "external PDF")
    elif any(destination(a.get("href")) != target for a in direct):
        raise ValueError("wrong external PDF target")


def article(root, path, card):
    doc = Document(root / path).root
    post = one(doc.iter("article"), "article")
    record = dict(card, title=text(one(doc.findall("./html/head/title"), "title")),
                  h1=text(one(post.iter("h1"), "article h1")))
    bodies = [d for d in post.iter("div") if "content" in classes(d)]
    objects = list(post.iter("object"))
    if not objects:
        body = text(one(bodies, "article div.content"))
        record["body_sha256"] = hashlib.sha256(body.encode()).hexdigest()
        record["body_chars"] = len(body)
        return record

    obj = one(objects, "PDF object")
    if "/" in record["h1"] or chr(92) in record["h1"]:
        raise ValueError("invalid PDF filename")
    pdf = f"assets/pdfs/{record['h1']}.pdf"
    target = "../" + pdf
    if bodies:
        raise ValueError("ambiguous PDF body")
    validate_pdf(post, obj, path, target)
    record["pdf"] = pdf
    record["pdf_sha256"] = hashlib.sha256((root / pdf).read_bytes()).hexdigest()
    return record


def additions(root):
    path = root / "tests/content_integrity/additions.json"
    # The historical WEB-030 test fixture has no extension manifest.
    if root != ROOT and not path.exists():
        return {}
    extra = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    listing = (root / "blog.html").read_text(encoding="utf-8")
    sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
    cards = re.findall(r"<article\b[^>]*>.*?</article>", listing, re.S)
    for slug, meta in extra.items():
        if not re.fullmatch("[A-Za-z][A-Za-z0-9-]*", slug):
            raise ValueError("invalid slug")
        page = f"blog/{slug}.html"
        img = f"assets/img/blog/{slug}.webp"
        card = one((c for c in cards if f'href="{page}"' in c), page)
        for field, data in [("page", (root / page).read_bytes()), ("card", card.encode()),
                            ("image", (root / img).read_bytes())]:
            if hashlib.sha256(data).hexdigest() != meta[field + "_sha256"]:
                raise ValueError(f"{slug}: changed {field}")
        if sitemap.count(f"<loc>https://fadimeyaren.github.io/{page}</loc>") != 1:
            raise ValueError(f"{slug}: sitemap")
    return extra


def snapshot(root, extra=None):
    extra = extra or {}
    index = cards(root)
    paths = sorted(p.relative_to(root).as_posix() for p in (root / "blog").glob("*.html"))
    if len(paths) != 14 + len(extra) or set(index) != set(paths):
        raise ValueError(f"article/card inventory: {len(paths)} pages, {len(index)} cards, "
                         f"unmatched: {sorted(set(index) ^ set(paths))}")
    records = {}
    for path in paths:
        if Path(path).stem in extra:
            if article(root, path, index[path])["h1"] != extra[Path(path).stem]["title"]:
                raise ValueError(f"{path}: title mismatch")
            continue
        try:
            records[path] = article(root, path, index[path])
        except ValueError as error:
            raise ValueError(f"{path}: {error}") from error
    if len({r["pdf"] for r in records.values() if "pdf" in r}) != 2:
        raise ValueError("expected two distinct PDFs")
    return {"commit": COMMIT, "articles": records}


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate baseline key")
    return fields


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--baseline", type=Path, default=MANIFEST)
    args = parser.parse_args()
    try:
        expected = json.loads(args.baseline.read_text(encoding="utf-8"),
                              object_pairs_hook=unique_fields)
        extra = additions(args.root)
        actual = snapshot(args.root, extra)
        if expected != actual:
            if isinstance(expected, dict) and isinstance(expected.get("articles"), dict):
                for path, record in actual["articles"].items():
                    previous = expected["articles"].get(path)
                    if record != previous:
                        fields = [k for k in record if not isinstance(previous, dict)
                                  or previous.get(k) != record[k]]
                        print(path, "changed:", ", ".join(fields), file=sys.stderr)
            raise ValueError("baseline mismatch")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    n = 14 + len(extra)
    print(f"OK: {n} articles, {n} cards, {n-2} HTML bodies, 2 PDFs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
