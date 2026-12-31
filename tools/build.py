#!/usr/bin/env python3
"""Build the guide with Python 3 only. Edit content/, not generated pages."""
import argparse
import hashlib
import html
import json
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.words = []
    def handle_data(self, data):
        self.words.append(data)

def plain(value):
    parser = Text()
    parser.feed(value)
    return ' '.join(' '.join(parser.words).split())

def render(template, values):
    for key, value in values.items():
        template = template.replace('@@' + key + '@@', str(value))
    remaining = re.findall(r'@@[A-Z_]+@@', template)
    if remaining:
        raise ValueError('Unresolved fields: ' + ', '.join(remaining))
    return template

def build(destination):
    config = json.loads((ROOT / 'site.json').read_text())
    template = (ROOT / 'templates/page.html').read_text()
    destination.mkdir(parents=True, exist_ok=True)
    if destination != ROOT:
        shutil.copytree(ROOT / 'assets', destination / 'assets', dirs_exist_ok=True)
    downloads = destination / 'downloads'
    downloads.mkdir(exist_ok=True)
    hashes = {}
    for key in ('package', 'validation'):
        source = ROOT / 'packages' / config[key]
        if not source.is_file():
            raise FileNotFoundError('Add release file: ' + str(source))
        shutil.copy2(source, downloads / source.name)
        hashes[source.name] = hashlib.sha256(source.read_bytes()).hexdigest()
    # Existing direct download links continue to work. All aliases use this release.
    for alias in ('VEX_Beginner_Starter.zip', 'VEX_Competition_Starter.zip'):
        shutil.copy2(ROOT / 'packages' / config['package'], downloads / alias)
    (downloads / 'SHA256SUMS.txt').write_text(''.join(f'{v}  {k}\n' for k, v in hashes.items()))
    common = {k.upper(): html.escape(str(v), quote=True) for k, v in config.items() if k != 'pages'}
    search = []
    pages = config['pages']
    for index, page in enumerate(pages):
        content = render((ROOT / 'content' / (page['slug'] + '.html')).read_text(), common)
        content = re.sub(r'(<div class="code-block" data-file="([^"]+)">)',
                         lambda m: m[1] + '<div class="code-header"><span>' + m[2] + '</span></div>', content)
        nav, group = [], None
        for item in pages:
            if item['group'] != group:
                if group is not None:
                    nav.append('</ul>')
                group = item['group']
                nav.append('<p class="nav-group">' + html.escape(group) + '</p><ul>')
            current = ' aria-current="page"' if item['slug'] == page['slug'] else ''
            nav.append(f'<li><a href="{item["slug"]}.html"{current}>{html.escape(item["title"])}</a></li>')
        nav.append('</ul>')
        headings = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', content, flags=re.S)
        toc = '<nav><ul>' + ''.join(f'<li><a href="#{id_}">{html.escape(plain(label))}</a></li>' for id_, label in headings) + '</ul></nav>'
        links = []
        for offset, label in ((-1, 'Previous'), (1, 'Next')):
            other = index + offset
            if 0 <= other < len(pages):
                item = pages[other]
                links.append(f'<a href="{item["slug"]}.html"><small>{label}</small>{html.escape(item["title"])}</a>')
        values = dict(common, PAGE_TITLE=html.escape(page['title']), HEADING=html.escape(config['title'] if page['slug']=='index' else page['title']), DESCRIPTION=html.escape(page['description']), GROUP=html.escape(page['group']), CONTENT=content, NAV=''.join(nav), TOC=toc, PREVIOUS_NEXT=''.join(links))
        output = render(template, values)
        (destination / (page['slug'] + '.html')).write_text(output)
        search.append({'title':page['title'], 'url':page['slug']+'.html', 'text':plain(content)})
        for id_, label in headings:
            section = content.split(f'<h2 id="{id_}">', 1)[1].split('<h2 ', 1)[0]
            search.append({'title':page['title']+' · '+plain(label), 'url':page['slug']+'.html#'+id_, 'text':plain(section)})
    (destination / 'assets/search-index.js').write_text('window.GUIDE_SEARCH = ' + json.dumps(search, ensure_ascii=False).replace('</', '<\\/') + ';\n')
    # Content hashes refresh cached assets whenever styles, scripts, or lessons change.
    for asset in ('style.css', 'site.js', 'search-index.js'):
        asset_path = destination / 'assets' / asset
        version = hashlib.sha256(asset_path.read_bytes()).hexdigest()[:12]
        for page in pages:
            page_path = destination / (page['slug'] + '.html')
            page_path.write_text(page_path.read_text().replace(
                'assets/' + asset + '"', 'assets/' + asset + '?v=' + version + '"'))
    (destination / '.nojekyll').touch()
    print(f'Built {len(pages)} pages in {destination}; search and download aliases updated.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='_site')
    args = parser.parse_args()
    build((ROOT / args.output).resolve())
