"""Verify every portfolio page, local route, asset and cross-page anchor."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import json

PUBLIC = Path(__file__).resolve().parents[1] / 'public'

class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.images, self.h1, self.jsonld = [], [], [], 0, ''
        self.in_jsonld = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag in ('a', 'link') and 'href' in a: self.refs.append(a['href'])
        if tag in ('img', 'script', 'video', 'source') and 'src' in a: self.refs.append(a['src'])
        if tag == 'video' and 'poster' in a: self.refs.append(a['poster'])
        if tag == 'img': self.images.append(a)
        if tag == 'a' and a.get('target') == '_blank':
            assert {'noopener', 'noreferrer'} <= set(a.get('rel', '').split()), a
        if tag == 'h1': self.h1 += 1
        if tag == 'script' and a.get('type') == 'application/ld+json': self.in_jsonld = True
    def handle_data(self, data):
        if self.in_jsonld: self.jsonld += data
    def handle_endtag(self, tag):
        if tag == 'script': self.in_jsonld = False

for slug in ('kardia', 'nusakala', 'nusaverse'):
    assert (PUBLIC/'projects'/slug/'index.html').is_file(), f'Missing case study: {slug}'
pages = {}
for page in PUBLIC.rglob('*.html'):
    parser = PortfolioParser()
    parser.feed(page.read_text())
    assert len(parser.ids) == len(set(parser.ids)), f'Duplicate IDs: {page}'
    assert parser.h1 == 1, f'Expected one h1: {page}'
    assert all('alt' in image for image in parser.images), f'Missing image alternative: {page}'
    pages[page.resolve()] = parser
assets = set()
for page, parser in pages.items():
    for ref in parser.refs:
        url = urlparse(ref)
        if url.scheme or url.netloc: continue
        if not url.path:
            target = page
        else:
            target = ((PUBLIC / unquote(url.path).lstrip('/')) if url.path.startswith('/') else (page.parent / unquote(url.path))).resolve()
            if target.is_dir(): target /= 'index.html'
        assert target.is_file(), f'Missing local reference in {page}: {ref}'
        if url.fragment:
            assert target in pages and unquote(url.fragment) in pages[target].ids, f'Missing anchor: {ref}'
        assets.add(target)
home = (PUBLIC / 'index.html').read_text()
assert json.loads(pages[(PUBLIC / 'index.html').resolve()].jsonld)['url'] == 'https://rynikz-portfolio.vercel.app/'
assert 'href="mailto:ranggaldrian143@gmail.com"' in home
for slug in ('kardia', 'nusakala', 'nusaverse'):
    assert f'href="/projects/{slug}/"' in home, f'Case study missing from homepage: {slug}'
assert len(list((PUBLIC / 'images/certs').glob('*.pdf'))) == 12
assert len(list((PUBLIC / 'images/awards').glob('*.pdf'))) == 4
assert len(list((PUBLIC / 'images/exp').glob('*.pdf'))) == 4
assert all(f'images/{folder}/' in home for folder in ('certs', 'awards', 'exp'))
print(f'PASS: {len(pages)} pages, {len(assets)} local references, cross-page anchors, image alternatives, one h1 per page, safe links, metadata, and original evidence documents.')
