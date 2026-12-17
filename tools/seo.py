# -*- coding: utf-8 -*-
"""One address for the site, and everything that has to agree with it.

The site lives on Cloudflare Pages. Every page carries a canonical pointing
there, the sitemap lists every real page, and robots.txt points at the sitemap.
Run this after any page is rendered; it is idempotent.
"""
import os
import re

BASE = 'https://monaqasat-misr.pages.dev/'
SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Priority by role, so a service page outranks a guide in the sitemap.
HIGH = {'index': '1.0', 'khidma-ard-fanni': '0.9', 'malaf-el-sharika': '0.9',
        'el-ard-el-fanni': '0.9', 'el-ard-el-mali': '0.8',
        'asbab-el-esteb3ad': '0.8', 'mostanadat-el-tahel': '0.8',
        'ezay-te2ra-elan-monakasa': '0.7', 'malaf-nageh-malaf-marefoud': '0.7'}


def clean_name(name):
    """The address Cloudflare actually serves: /slug, not /slug.html."""
    if name == 'index.html':
        return ''
    return name[:-5] if name.endswith('.html') else name


def _pages():
    out = []
    for name in sorted(os.listdir(SITE)):
        if name.endswith('.html') and name != '404.html':
            out.append(name)
    return out


def priority(name):
    stem = name[:-5]
    return HIGH.get(stem, '0.6')


def add_canonicals():
    """Give every page a canonical for the live address, exactly once."""
    changed = 0
    for name in _pages():
        p = os.path.join(SITE, name)
        s = open(p, encoding='utf-8').read()
        want = '<link rel="canonical" href="%s%s">' % (BASE, clean_name(name))
        if want in s:
            continue
        s = re.sub(r'<link rel="canonical"[^>]*>\n?', '', s)
        s = re.sub(r'<meta name="theme-color"[^>]*>\n', lambda m: m.group(0) + want + '\n', s, count=1)
        if want not in s:
            s = s.replace('</head>', want + '\n</head>', 1)
        open(p, 'w', encoding='utf-8').write(s)
        changed += 1
    return changed


def write_sitemap():
    rows = []
    for name in _pages():
        loc = BASE + clean_name(name)
        rows.append('  <url><loc>%s</loc><priority>%s</priority></url>' % (loc, priority(name)))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + '\n'.join(rows) + '\n</urlset>\n')
    open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)
    return len(rows)


def write_robots():
    txt = 'User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n' % BASE
    open(os.path.join(SITE, 'robots.txt'), 'w', encoding='utf-8').write(txt)


def clean_links():
    """Point every internal link at the address that is served, so no page
    wastes a redirect. Idempotent."""
    changed = 0
    for name in _pages():
        p = os.path.join(SITE, name)
        s = open(p, encoding='utf-8').read()
        before = s
        s = re.sub(r'href="index\.html"', 'href="/"', s)
        s = re.sub(r'href="([a-z0-9-]+)\.html"', r'href="\1"', s)
        if s != before:
            open(p, 'w', encoding='utf-8').write(s)
            changed += 1
    return changed


def apply():
    clean_links()
    c = add_canonicals()
    n = write_sitemap()
    write_robots()
    return c, n


if __name__ == '__main__':
    print('canonicals added: %d, urls in sitemap: %d' % apply())
