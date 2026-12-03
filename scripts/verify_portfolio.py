"""Check real asset references, navigation, and semantic metadata without dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import json

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'

class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs, self.images, self.h1, self.jsonld = [], [], [], 0, ''
        self.in_jsonld = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag in ('a', 'link') and 'href' in a: self.refs.append(a['href'])
        if tag in ('img','script') and 'src' in a: self.refs.append(a['src'])
        if tag == 'img': self.images.append(a)
        if tag == 'a' and a.get('target') == '_blank':
            assert {'noopener','noreferrer'} <= set(a.get('rel','').split()), a
        if tag == 'h1': self.h1 += 1
        if tag == 'script' and a.get('type') == 'application/ld+json': self.in_jsonld = True
    def handle_data(self, data):
        if self.in_jsonld: self.jsonld += data
    def handle_endtag(self, tag):
        if tag == 'script': self.in_jsonld = False

p = PortfolioParser()
p.feed((PUBLIC/'index.html').read_text())
assert len(p.ids) == len(set(p.ids)), 'Duplicate IDs'
assert p.h1 == 1, 'Expected one h1'
assert all('alt' in a for a in p.images), 'Missing image alternative'
local = set()
for ref in p.refs:
    url = urlparse(ref)
    if url.scheme or url.netloc: continue
    if ref.startswith('#'):
        assert ref[1:] in p.ids, f'Missing anchor: {ref}'
    elif url.path:
        target = PUBLIC / unquote(url.path).lstrip('/')
        assert target.is_file(), f'Missing asset: {ref}'
        local.add(target)
assert json.loads(p.jsonld)['url'] == 'https://rynikz-portfolio.vercel.app/'
assert 'href="mailto:ranggaldrian143@gmail.com"' in (PUBLIC/'index.html').read_text()
assert len(list((PUBLIC/'images/certs').glob('*.pdf'))) == 12
assert len(list((PUBLIC/'images/awards').glob('*.pdf'))) == 4
assert len(list((PUBLIC/'images/exp').glob('*.pdf'))) == 4
print(f'PASS: {len(local)} local assets, {len(p.ids)} anchors, image alternatives, single h1, metadata, safe new-tab links, and original documents.')
