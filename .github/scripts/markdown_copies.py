#!/usr/bin/env python3
"""Markdown copies of pages, for AI agents and other text readers.

Each copy is generated from its page's HTML, so it says exactly what the page
says: the main content in reading order, with absolute links and image
addresses. Interactive controls, the section index and anything hidden from
screen readers stay out; what is drawn as an image role keeps its spoken label.

After changing one of these pages, regenerate its copy:

    python3 .github/scripts/markdown_copies.py

Pull requests run it with --check, which fails when a committed copy no longer
matches its page. Standard library only (Python 3.9+).
"""
import argparse
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://rajatg.in/'

# (page, its Markdown copy). The copy sits beside the page, its name the page's
# with .md in place of .html; each page links to it in its <head>.
PAGES = [
    ('beer.html', 'beer.md'),
    ('library-pulse-plugin.html', 'library-pulse-plugin.md'),
    ('library-pulse-privacy-policy.html', 'library-pulse-privacy-policy.md'),
    ('library-pulse-terms-of-service.html', 'library-pulse-terms-of-service.md'),
    ('lenskart-eye-test.html', 'lenskart-eye-test.md'),
]

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
# never content: scripts, controls, the page's own navigation
SKIP_TAGS = {'script', 'style', 'template', 'noscript', 'svg', 'nav', 'button', 'input', 'select', 'option',
             'textarea', 'canvas', 'iframe', 'dotlottie-player'}
# UI on particular pages: a style table's live count, a calculator's live answers,
# its input fields and the explorer's filter controls (their data is in the tables)
# md-copy: the page's own link to its Markdown copy, which the copy doesn't need
SKIP_CLASSES = {'count', 'calc-out', 'explorer-tools', 'skip-link', 'cs-index', 'md-copy'}
BLOCK = {'p', 'div', 'section', 'article', 'header', 'footer', 'aside', 'figure', 'figcaption', 'blockquote', 'ul', 'ol',
         'li', 'dl', 'dt', 'dd', 'table', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
         'pre', 'hr', 'form', 'main', 'video', 'picture', 'label'}


class Node:
    def __init__(self, tag, attrs=None, parent=None):
        self.tag, self.attrs, self.parent, self.children = tag, dict(attrs or {}), parent, []

    def cls(self):
        return set((self.attrs.get('class') or '').split())

    def find_all(self, pred):
        for c in self.children:
            if isinstance(c, Node):
                if pred(c):
                    yield c
                yield from c.find_all(pred)

    def find(self, pred):
        return next(self.find_all(pred), None)


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('#root')
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs, self.stack[-1]))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def skipped(n):
    a = n.attrs
    return (n.tag in SKIP_TAGS or a.get('aria-hidden') == 'true' or 'hidden' in a
            or n.cls() & SKIP_CLASSES or (n.tag == 'label' and 'field' in n.cls()))


def squash(s):
    return re.sub(r'\s+', ' ', s)


class Renderer:
    def __init__(self, page_url):
        self.page_url = page_url

    def url(self, href):
        if href.startswith('#'):
            return self.page_url + href
        return urljoin(SITE, href)

    # ── inline ──────────────────────────────────────────────────────
    def inline(self, node):
        out, prev = [], None
        for c in node.children:
            if isinstance(c, str):
                out.append(squash(c))
                prev = None if c.strip() else prev
                continue
            if skipped(c):
                continue
            t = c.tag
            # two spans with nothing between them are laid out apart (a flex row): keep their words apart
            if t == 'span' and prev == 'span' and out and out[-1] and not out[-1][-1].isspace():
                out.append(' ')
            prev = t
            if t == 'br':
                out.append('\n')
            elif t in ('strong', 'b'):
                inner = self.inline(c).strip()
                if inner:
                    out.append(self.wrap(self.inline(c), '**'))
            elif t in ('em', 'i'):
                inner = self.inline(c).strip()
                if inner:
                    out.append(self.wrap(self.inline(c), '*'))
            elif t == 'code':
                out.append('`' + self.inline(c).strip() + '`')
            elif t == 'a':
                text = self.inline(c).strip()
                href = c.attrs.get('href')
                out.append(f'[{text}]({self.url(href)})' if href and text else text)
            elif t == 'img':
                out.append(self.image(c))
            elif t == 'span' and c.attrs.get('role') == 'img':
                out.append(c.attrs.get('aria-label', ''))
            else:
                out.append(self.inline(c))
        return ''.join(out)

    @staticmethod
    def wrap(text, mark):
        # keep the spaces outside the marks: "a **b** c", never "a** b **c"
        lead = text[:len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        return f'{lead}{mark}{text.strip()}{mark}{trail}'

    def image(self, img):
        src = img.attrs.get('src', '')
        return f'![{squash(img.attrs.get("alt", "")).strip()}]({self.url(src)})' if src else ''

    def text(self, node):
        """inline content as one clean line (or lines, where the page breaks them)"""
        s = self.inline(node)
        s = '\n'.join(squash(line).strip() for line in s.split('\n'))
        return s.strip()

    # ── blocks ──────────────────────────────────────────────────────
    def blocks(self, node):
        """the node's children as a list of Markdown blocks"""
        out, run = [], Node('#run')
        def flush():
            t = self.text(run)
            if t:
                out.append(t)
            run.children = []
        for c in node.children:
            if isinstance(c, str):
                run.children.append(c)
            elif skipped(c):
                continue
            elif c.tag in BLOCK or (c.tag == 'span' and c.attrs.get('role') == 'img'):
                flush()
                out.extend(self.block(c))
            else:
                run.children.append(c)
        flush()
        return [b for b in out if b.strip()]

    def block(self, n):
        t, cls = n.tag, n.cls()
        if t in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            return ['#' * int(t[1]) + ' ' + self.text(n)]
        if n.attrs.get('role') == 'img':
            # a drawing in HTML: its spoken label, then any words printed on it
            label = squash(n.attrs.get('aria-label', '')).strip()
            printed = self.blocks(n)
            out = [f'*Figure: {label}*'] if label else []
            if printed:
                out.append('\n'.join('> ' + line for b in printed for line in b.split('\n')))
            return out
        if t == 'p':
            if 'said' in cls:
                return ['> ' + self.text(n)]
            if 'label' in cls and 'aside-label' not in cls:
                t2 = self.text(n)
                return [f'*{t2}*'] if t2 else []
            links = [c for c in n.children if isinstance(c, Node) and not skipped(c)]
            loose = ''.join(c for c in n.children if isinstance(c, str)).strip()
            if len(links) > 1 and not loose and all(c.tag == 'a' for c in links):
                return ['\n'.join('- ' + self.inline_one(c) for c in links)]
            return [self.text(n)]
        if t in ('ul', 'ol'):
            return [self.listing(n)]
        if t == 'dl':
            return self.deflist(n)
        if t == 'blockquote':
            return [self.quote(self.blocks(n))]
        if t == 'aside':
            label = n.find(lambda x: 'aside-label' in x.cls())
            body = self.blocks(n)
            if label is not None:
                lt = self.text(label)
                body = [b for b in body if b != lt]
                body.insert(0, f'**{lt}**')
            return [self.quote(body)]
        if t == 'figure':
            return self.figure(n)
        if t == 'figcaption':
            return [self.wrap_caption(self.text(n))]
        if t == 'table':
            return [self.table(n)]
        if t == 'video':
            return [self.video(n)]
        if t == 'hr':
            return ['---']
        if t == 'pre':
            return ['```\n' + self.raw(n).strip('\n') + '\n```']
        return self.blocks(n)

    def inline_one(self, node):
        holder = Node('#holder')
        holder.children = [node]
        return self.text(holder)

    def raw(self, node):
        return ''.join(c if isinstance(c, str) else self.raw(c) for c in node.children)

    @staticmethod
    def quote(blocks):
        lines = []
        for i, b in enumerate(blocks):
            if i:
                lines.append('>')
            lines.extend('> ' + line if line else '>' for line in b.split('\n'))
        return '\n'.join(lines)

    @staticmethod
    def wrap_caption(text):
        return f'*{text}*' if text else ''

    def figure(self, n):
        out = []
        for c in n.children:
            if not isinstance(c, Node) or skipped(c):
                continue
            if c.tag == 'img':
                out.append(self.image(c))
            elif c.tag == 'picture':
                img = c.find(lambda x: x.tag == 'img')
                if img is not None:
                    out.append(self.image(img))
            elif c.tag == 'figcaption':
                out.append(self.wrap_caption(self.text(c)))
            else:
                out.extend(self.block(c) if c.tag in BLOCK or c.attrs.get('role') == 'img' else [self.inline_one(c)])
        return [b for b in out if b]

    def video(self, n):
        src = next((s.attrs.get('src') for s in n.find_all(lambda x: x.tag == 'source')), None) or n.attrs.get('src')
        poster = n.attrs.get('poster') or n.attrs.get('data-poster')
        name = src.rsplit('/', 1)[-1] if src else 'video'
        line = f'Video: [{name}]({self.url(src)})' if src else 'Video'
        if poster:
            line += f' (first frame: {self.url(poster)})'
        return line

    def listing(self, n, depth=0):
        lines, k = [], 0
        ordered = n.tag == 'ol'
        start = int(n.attrs.get('start', '1') or 1)
        for li in n.children:
            if not isinstance(li, Node) or li.tag != 'li' or skipped(li):
                continue
            marker = f'{start + k}.' if ordered else '-'
            k += 1
            pad = ' ' * (len(marker) + 1)
            head, rest = Node('#head'), []
            for c in li.children:
                if isinstance(c, Node) and c.tag in ('ul', 'ol') and not skipped(c):
                    rest.append(('list', c))
                elif isinstance(c, Node) and c.tag in BLOCK and c.tag not in ('ul', 'ol') and not skipped(c):
                    rest.append(('block', c))
                else:
                    head.children.append(c)
            first = self.text(head)
            body = []   # (is it a nested list, its Markdown)
            for kind, c in rest:
                if kind == 'list':
                    body.append((True, self.listing(c, depth + 1)))
                elif c.tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
                    # a card's title (a finding, a pain point): a bold line, not a heading inside a list
                    body.append((False, f'**{self.text(c)}**'))
                else:
                    body.extend((False, b) for b in self.block(c))
            if not first and body:
                first, body = body[0][1], body[1:]
            lines.append(marker + ' ' + first.replace('\n', '\n' + pad))
            for nested, b in body:
                if not nested:
                    lines.append('')   # a paragraph or a picture inside the item stands apart from the line above
                lines.append('\n'.join(pad + line if line else '' for line in b.split('\n')))
        return '\n'.join(lines)

    def deflist(self, n):
        cls = n.cls()
        items = []
        for c in n.children:
            if not isinstance(c, Node) or skipped(c):
                continue
            if c.tag == 'div':
                dt = c.find(lambda x: x.tag == 'dt')
                dds = [d for d in c.children if isinstance(d, Node) and d.tag == 'dd']
                items.append((dt, dds))
            elif c.tag == 'dt':
                items.append((c, []))
            elif c.tag == 'dd' and items:
                items[-1][1].append(c)
        out, simple = [], []
        for dt, dds in items:
            term = self.text(dt) if dt is not None else ''
            rich = any(isinstance(x, Node) and x.tag in BLOCK for d in dds for x in d.children)
            if rich:
                if simple:
                    out.append('\n'.join(simple)); simple = []
                parts = []
                for d in dds:
                    parts.extend(self.blocks(d))
                # a numbered step whose detail opens with its own heading: the number joins the heading
                if parts and parts[0].startswith('#'):
                    hashes, title = parts[0].split(' ', 1)
                    parts[0] = f'{hashes} {term} · {title}' if term else parts[0]
                elif term:
                    parts.insert(0, f'**{term}**')
                out.extend(parts)
            else:
                detail = ' '.join(self.text(d) for d in dds).strip()
                sep = ' ' if ('figures' in cls or term.endswith(':') or not detail) else ': '
                simple.append(f'- **{term}**{sep}{detail}'.rstrip())
        if simple:
            out.append('\n'.join(simple))
        return out

    def table(self, n):
        rows = [tr for tr in n.find_all(lambda x: x.tag == 'tr') if not skipped(tr)]   # a hidden row is UI (an empty-search message)
        grid = []
        for tr in rows:
            cells = [c for c in tr.children if isinstance(c, Node) and c.tag in ('th', 'td')]
            grid.append([self.cell(c) for c in cells])
        if not grid:
            return ''
        width = max(len(r) for r in grid)
        grid = [r + [''] * (width - len(r)) for r in grid]
        head, body = grid[0], grid[1:]
        lines = ['| ' + ' | '.join(head) + ' |', '|' + '|'.join(' --- ' for _ in head) + '|']
        lines += ['| ' + ' | '.join(r) + ' |' for r in body]
        return '\n'.join(lines)

    def cell(self, c):
        # a style's row head is three spans with no space between them: code, name, description
        code = c.find(lambda x: 'code' in x.cls() and x.tag == 'span')
        name = c.find(lambda x: 'name' in x.cls() and x.tag == 'span')
        desc = c.find(lambda x: 'desc' in x.cls() and x.tag == 'span')
        if code is not None and name is not None:
            s = f'**{self.text(code)} {self.text(name)}**'
            if desc is not None:
                s += ' ' + self.text(desc)
        else:
            s = ' '.join(b.replace('\n', ' ') for b in self.blocks(c)) if any(
                isinstance(x, Node) and x.tag in BLOCK for x in c.children) else self.text(c).replace('\n', '<br>')
        return s.replace('|', '\\|')


def meta(root, name):
    m = root.find(lambda x: x.tag == 'meta' and x.attrs.get('name') == name)
    return squash(m.attrs.get('content', '')).strip() if m is not None else ''


def convert(page):
    tb = TreeBuilder()
    tb.feed((ROOT / page).read_text(encoding='utf-8'))
    root = tb.root
    canon = root.find(lambda x: x.tag == 'link' and x.attrs.get('rel') == 'canonical')
    url = canon.attrs['href'] if canon is not None else SITE + page
    main = root.find(lambda x: x.tag == 'main')
    h1 = main.find(lambda x: x.tag == 'h1')
    r = Renderer(url)
    title = r.text(h1)
    h1.parent.children.remove(h1)
    head = [f'# {title}']
    desc = meta(root, 'description')
    if desc:
        head.append(f'> {desc}')
    author = meta(root, 'author')
    head.append(f'This is a Markdown copy of <{url}>, made from the page itself for AI agents and other text readers. '
                f'If the two ever differ, the page is right.' + (f' Author: {author}.' if author else ''))
    body = r.blocks(main)
    text = '\n\n'.join(head + body).strip() + '\n'
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--check', action='store_true', help='fail if a committed copy differs from its page')
    args = ap.parse_args()
    stale = []
    for page, md in PAGES:
        text = convert(page)
        path = ROOT / md
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8') != text:
                stale.append(md)
        else:
            path.write_text(text, encoding='utf-8')
            print(f'{md}: {len(text.split())} words')
    if stale:
        print('Out of date: ' + ', '.join(stale))
        print('Run: python3 .github/scripts/markdown_copies.py, then commit the copies.')
        sys.exit(1)
    if args.check:
        print(f'All {len(PAGES)} Markdown copies match their pages.')


if __name__ == '__main__':
    main()
