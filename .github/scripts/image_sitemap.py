#!/usr/bin/env python3
"""Build sitemap-images.xml: the pictures on each page listed in sitemap.xml.

Google's image sitemap extension (namespace sitemap-image/1.1): one <url> per
page that shows pictures, one <image:image><image:loc> per picture.

What counts as a picture of a page:
- an <img> with real alt text (alt="" marks decoration) and not aria-hidden.
  Inside <picture> only the <img> counts, as Google reads it; the <source>
  crops for other screen sizes are not listed again;
- a <video>'s first frame (poster or data-poster), which Google can't find
  when it is set from CSS.
Left out: pictures on other hosts, anything inside <template>, and anything
robots.txt disallows (the LambdaTest and TestMu pictures), read from
robots.txt itself so the two files can't disagree. Every listed picture must
exist in the repository.

Usage:
    python3 .github/scripts/image_sitemap.py           # write sitemap-images.xml
    python3 .github/scripts/image_sitemap.py --check   # exit 1 if it is stale
"""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, unquote
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parents[2]
HOST = 'rajatg.in'
OUT = ROOT / 'sitemap-images.xml'
SM = '{http://www.sitemaps.org/schemas/sitemap/0.9}'


def page_file(url):
    """https://rajatg.in/ -> index.html, /x.html -> x.html, /beer -> beer.html"""
    path = urlsplit(url).path.lstrip('/')
    if not path:
        return ROOT / 'index.html'
    return ROOT / (path if path.endswith('.html') else path + '.html')


def robots_rules():
    """The rules of the group that applies to every crawler (User-agent: *)."""
    rules, in_star, last_was_agent = [], False, False
    for raw in (ROOT / 'robots.txt').read_text(encoding='utf-8').splitlines():
        line = raw.split('#', 1)[0].strip()
        if ':' not in line:
            continue
        key, value = (part.strip() for part in line.split(':', 1))
        key = key.lower()
        if key == 'user-agent':
            in_star = (in_star and last_was_agent) or value == '*'
            last_was_agent = True
            continue
        last_was_agent = False
        if in_star and key in ('allow', 'disallow') and value:
            rules.append((key == 'allow', value))
    return rules


def allowed(path, rules):
    """RFC 9309: the longest matching rule wins; on a tie, allow wins."""
    best = (-1, True)
    for allow, pattern in rules:
        regex = re.escape(pattern).replace(r'\*', '.*')
        if regex.endswith(r'\$'):
            regex = regex[:-2] + '$'
        if re.match(regex, path):
            best = max(best, (len(pattern), allow))
    return best[1]


class Pictures(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found, self.template = [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'template':
            self.template += 1
        if self.template:
            return
        if tag == 'img' and a.get('src') and (a.get('alt') or '').strip() and a.get('aria-hidden') != 'true':
            self.found.append(a['src'])
        elif tag == 'video' and (a.get('poster') or a.get('data-poster')):
            self.found.append(a.get('poster') or a.get('data-poster'))

    def handle_endtag(self, tag):
        if tag == 'template' and self.template:
            self.template -= 1


def build():
    rules = robots_rules()
    pages = [loc.text.strip() for loc in ET.parse(ROOT / 'sitemap.xml').getroot().iter(SM + 'loc')]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<!-- The pictures on the pages in sitemap.xml. Made by .github/scripts/image_sitemap.py: run it after changing a page. -->',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    total, missing = 0, []
    for page in pages:
        parser = Pictures()
        parser.feed(page_file(page).read_text(encoding='utf-8'))
        pictures = []
        for src in parser.found:
            url = urljoin(page, src.strip())
            parts = urlsplit(url)
            if parts.hostname != HOST or not allowed(parts.path, rules) or url in pictures:
                continue
            if not (ROOT / unquote(parts.path).lstrip('/')).is_file():
                missing.append(f'{page}: {url}')
            pictures.append(url)
        if not pictures:
            continue
        out.append('  <url>')
        out.append(f'    <loc>{escape(page)}</loc>')
        for url in pictures:
            out.append(f'    <image:image><image:loc>{escape(url)}</image:loc></image:image>')
        out.append('  </url>')
        total += len(pictures)
    out.append('</urlset>')
    if missing:
        sys.exit('Pictures listed on a page but missing from the repository:\n  ' + '\n  '.join(missing))
    return '\n'.join(out) + '\n', total


def main():
    text, total = build()
    if '--check' in sys.argv[1:]:
        if not OUT.exists() or OUT.read_text(encoding='utf-8') != text:
            sys.exit('sitemap-images.xml is out of date. Run: python3 .github/scripts/image_sitemap.py')
        print(f'sitemap-images.xml matches the pages ({total} pictures).')
        return
    OUT.write_text(text, encoding='utf-8')
    print(f'sitemap-images.xml: {total} pictures')


if __name__ == '__main__':
    main()
