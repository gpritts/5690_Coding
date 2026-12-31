#!/usr/bin/env python3
"""Check the generated guide. Python standard library only; no network needed."""
import hashlib
import json
import re
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.ids, self.links, self.errors = path, set(), [], []
        self.h1 = self.current = self.main = self.labels = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                self.errors.append(f'duplicate ID {attrs["id"]}')
            self.ids.add(attrs['id'])
        if tag == 'h1': self.h1 += 1
        if tag == 'main': self.main += 1
        if attrs.get('aria-current') == 'page': self.current += 1
        if tag == 'label': self.labels += 1
        if tag == 'img' and not attrs.get('alt'): self.errors.append('image missing alt')
        for key in ('href','src'):
            if key in attrs: self.links.append(attrs[key])

def check(folder):
    config = json.loads((ROOT / 'site.json').read_text())
    pages, errors = {}, []
    for item in config['pages']:
        path = folder / (item['slug'] + '.html')
        parser = Page(path)
        source = path.read_text()
        parser.feed(source)
        pages[path.resolve()] = parser
        errors += [f'{path.name}: {message}' for message in parser.errors]
        for test, message in ((parser.h1 == 1, 'one h1'), (parser.main == 1, 'one main'), (parser.current == 1, 'one active nav item'), (parser.labels >= 1, 'search label'), ('@@' not in source, 'resolved placeholders'), (config['version'] in source, 'current version')):
            if not test: errors.append(f'{path.name}: expected {message}')
        # Legacy names are allowed in the migration table, not copyable examples.
        for block in re.findall(r'<pre><code[^>]*>(.*?)</code></pre>', source, flags=re.S):
            if re.search(r'(?<![.\w])(?:moveLinear|moveRotate|moveLinearHeading|userDrive|moveStop)\s*\(', block):
                errors.append(f'{path.name}: old free-function syntax in example')
    links = 0
    for path, parser in pages.items():
        for link in parser.links:
            url = urlsplit(link)
            if url.scheme or url.netloc: continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            links += 1
            if not target.is_file(): errors.append(f'{path.name}: missing {link}')
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(f'{path.name}: missing anchor {link}')
    package = (ROOT / 'packages' / config['package']).read_bytes()
    for name in (config['package'], 'VEX_Beginner_Starter.zip', 'VEX_Competition_Starter.zip'):
        if (folder / 'downloads' / name).read_bytes() != package: errors.append(f'download mismatch: {name}')
    for key in ('package', 'validation'):
        name = config[key]
        source = ROOT / 'packages' / name
        delivered = folder / 'downloads' / name
        if source.read_bytes() != delivered.read_bytes(): errors.append(f'changed artifact: {name}')
        with zipfile.ZipFile(delivered) as archive:
            if archive.testzip(): errors.append(f'corrupt ZIP: {name}')
    expected = ''.join(f'{hashlib.sha256((ROOT / "packages" / config[key]).read_bytes()).hexdigest()}  {config[key]}\n' for key in ('package','validation'))
    if (folder / 'downloads/SHA256SUMS.txt').read_text() != expected: errors.append('checksum mismatch')
    index = (folder / 'assets/search-index.js').read_text()
    data = json.loads(index.removeprefix('window.GUIDE_SEARCH = ').strip().removesuffix(';'))
    if len({item['url'].split('#')[0] for item in data}) != len(pages): errors.append('search missing pages')
    for item in data:
        url = urlsplit(item['url']); target = (folder / url.path).resolve()
        if target not in pages or (url.fragment and url.fragment not in pages[target].ids): errors.append('bad search destination: '+item['url'])
    if errors:
        print('\n'.join(errors)); raise SystemExit(1)
    print(f'PASS: {len(pages)} pages, {links} local links, {len(data)} search entries, download aliases and ZIP integrity.')
    print('External logo and links, actual VEX SDK builds, and robot accuracy are not covered.')

if __name__ == '__main__':
    check((ROOT / (sys.argv[1] if len(sys.argv)>1 else '_site')).resolve())
