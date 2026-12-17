# -*- coding: utf-8 -*-
"""One template for every page, and the house rules that keep it honest.

The site talks about public procurement in Egypt. A wrong statement here can
cost a company money, so the rules are structural, not decorative:

  * every page that states a rule carries a source line naming the law, the
    executive regulations or the كراسة الشروط;
  * the site never promises a result (no "بنضمن لك الترسية");
  * the reader is always sent back to the كراسة of that particular tender,
    because the rules that decide the bid are the ones in it.
"""
import os
import urllib.parse

import seo

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = seo.BASE

BRAND = 'ملف المناقصة'
TAGLINE = 'ملف شركة · عرض فني · عرض مالي'
PHONE = '01006950062'
PHONE_INTL = '201006950062'
WA_TEXT = urllib.parse.quote('عايز أعرف تفاصيل خدمة ملف الشركة والعرض الفني للمناقصات')
WA = 'https://wa.me/%s?text=%s' % (PHONE_INTL, WA_TEXT)

NAV = [
    ('malaf-el-sharika.html', 'ملف الشركة'),
    ('el-ard-el-fanni.html', 'العرض الفني'),
    ('el-ard-el-mali.html', 'العرض المالي'),
    ('asbab-el-esteb3ad.html', 'أسباب الاستبعاد'),
    ('khidma-ard-fanni', 'الخدمة والأسعار'),
]

DISCLAIMER = ('المحتوى هنا استرشاد عام مش استشارة قانونية. المرجع في أي عملية هو '
              'قانون تنظيم التعاقدات التي تبرمها الجهات العامة رقم 182 لسنة 2018 '
              'ولائحته التنفيذية وكراسة الشروط الخاصة بالعملية.')

MARK = ('<svg class="brand-mark" viewBox="0 0 32 32" width="26" height="26" aria-hidden="true" '
        'focusable="false"><rect width="32" height="32" rx="8" fill="#1b2f52"/>'
        '<path d="M10 7h9l5 5v13H10z" fill="#f4efe3"/>'
        '<path d="M19 7v5h5" fill="#c8963e"/>'
        '<circle cx="16" cy="21" r="4" fill="#c8963e"/></svg>')

HEAD = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#12213c">
<meta name="google-site-verification" content="yfJ2lNZNGzTScIwAPptVbEeMlKb0nPG_ntWzZeNV7j4">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231b2f52'/%3E%3Cpath d='M20 14h18l10 10v26H20z' fill='%23f4efe3'/%3E%3Cpath d='M38 14v10h10' fill='%23c8963e'/%3E%3Ccircle cx='32' cy='42' r='8' fill='%23c8963e'/%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>

<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html">""" + MARK + """<span>""" + BRAND + """</span></a>
    <nav class="nav-chips" aria-label="أقسام الموقع">
      <a href="malaf-el-sharika.html">ملف الشركة</a>
      <a href="el-ard-el-fanni.html">العرض الفني</a>
      <a href="el-ard-el-mali.html">العرض المالي</a>
      <a href="asbab-el-esteb3ad.html">أسباب الاستبعاد</a>
      <a href="khidma-ard-fanni">الأسعار والخدمة</a>
    </nav>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <span class="kicker">{kicker}</span>
    <h1>{h1}</h1>
    <p>{lede}</p>
  </section>
{body}
  <section class="cta">
    <h2>{cta_h}</h2>
    <p>{cta_p}</p>
    <p class="price">مراجعة عرض جاهز ١٬٤٠٠ جنيه · العرض الفني كامل ٢٬٧٠٠ جنيه · الفني + المالي ٤٬١٠٠ جنيه</p>
    <a class="btn btn-accent" href="{wa}">كلّمنا على واتساب: """ + PHONE + """</a>
    <a class="btn btn-ghost" href="khidma-ard-fanni">الأسعار وخطوات الطلب</a>
    <button class="btn btn-ghost" type="button" data-copy=\"""" + PHONE + """\">انسخ رقم فودافون كاش</button>
    <p class="fine" style="margin:10px 0 0">أو ابعت على الإيميل: <a href="mailto:monaqasat@atomicmail.ai" style="color:#fff;text-decoration:underline">monaqasat@atomicmail.ai</a></p>
    <p class="fine">الدفع فودافون كاش على <strong>""" + PHONE + """</strong> بعد الاتفاق على السعر والشغل المطلوب.</p>
  </section>
</main>

<div class="sticky-cta">
  <div class="who">عندك مناقصة جاية؟<b>واتساب """ + PHONE + """</b></div>
  <a class="btn btn-accent" href="{wa}">كلّمنا</a>
</div>

<footer>
  <div class="wrap">
    <p><a href="index.html">الرئيسية</a> · <a href="malaf-el-sharika.html">ملف الشركة</a> · <a href="el-ard-el-fanni.html">العرض الفني</a> · <a href="el-ard-el-mali.html">العرض المالي</a> · <a href="asbab-el-esteb3ad.html">أسباب الاستبعاد</a> · <a href="mostanadat-el-tahel.html">المستندات</a> · <a href="ezay-te2ra-elan-monakasa.html">قراءة الإعلان</a> · <a href="khidma">الباقات</a> · <a href="khidma-ard-fanni">إعداد العرض الفني والمالي</a></p>
    <p>أو ابعت على الإيميل: <a href="mailto:monaqasat@atomicmail.ai">monaqasat@atomicmail.ai</a></p>
    <p>""" + DISCLAIMER + """</p>
  </div>
</footer>

<script src="assets/app.js" defer></script>
</body>
</html>
"""


def _sec(s):
    out = ['  <section class="card">']
    if s.get('h'):
        out.append('    <h2 class="sec" style="margin-top:0">%s</h2>' % s['h'])
    for p in s.get('p', []):
        out.append('    <p>%s</p>' % p)
    if s.get('ul'):
        out.append('    <ul>')
        out.extend('      <li>%s</li>' % li for li in s['ul'])
        out.append('    </ul>')
    if s.get('ol'):
        out.append('    <ol>')
        out.extend('      <li>%s</li>' % li for li in s['ol'])
        out.append('    </ol>')
    if s.get('table'):
        t = s['table']
        out.append('    <div class="scroll">\n      <table>\n        <thead><tr>' +
                   ''.join('<th>%s</th>' % h for h in t['head']) + '</tr></thead>\n        <tbody>')
        for row in t['rows']:
            out.append('          <tr>' + ''.join('<td>%s</td>' % c for c in row) + '</tr>')
        out.append('        </tbody>\n      </table>\n    </div>')
    if s.get('note'):
        out.append('    <p class="note">%s</p>' % s['note'])
    if s.get('src'):
        out.append('    <p class="note src"><strong>المصدر:</strong> %s</p>' % s['src'])
    out.append('  </section>\n')
    return '\n'.join(out)


SERVICE_BOX = """  <section class="card" style="border:1.5px dashed var(--accent);background:#fffdf7">
    <p style="margin:0 0 4px;font-weight:800;font-size:17px">محتاج حد يكتبلك العرض؟</p>
    <p style="margin:0 0 10px;color:var(--muted);font-size:15px">عرض فني ومالي وملف شركة، مبنيين على كراسة الشروط، ومراجعة قبل التقديم.</p>
    <a class="btn btn-accent" href="khidma-ard-fanni">شوف خدمة إعداد العرض ←</a>
  </section>
"""


DL = ('  <section class="card" style="border:2px solid var(--accent)">\n'
      '    <span class="badge">ملف جاهز للتحميل</span>\n'
      '    <h2 class="sec" style="margin:6px 0 6px">%s</h2>\n'
      '    <p>%s</p>\n'
      '    <a class="btn btn-accent" href="%s" download>حمّل النموذج PDF</a>\n'
      '    <a class="btn btn-ghost" href="%s" target="_blank" rel="noopener">افتحه في تاب جديد</a>\n'
      '  </section>\n')


def render_page(t):
    body = '\n'.join(_sec(s) for s in t['sections'])
    if not t.get('no_box'):
        body = body + SERVICE_BOX
    d = t.get('download')
    if d:
        body = (DL % (d['h'], d['p'], d['file'], d['file'])) + body
    html = HEAD.format(title=t['title'], desc=t['desc'], og_title=t.get('og_title', t['h1']),
                       kicker=t['kicker'], h1=t['h1'], lede=t['lede'], body=body,
                       cta_h=t['cta_h'], cta_p=t['cta_p'], wa=WA)
    path = os.path.join(SITE, t['slug'] + '.html')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(html)
    return path


def update_index(slug, title, desc=''):
    """Add one article card to the index, once."""
    p = os.path.join(SITE, 'index.html')
    s = open(p, encoding='utf-8').read()
    if 'href="%s.html"' % slug in s:
        return False
    card = ('      <a class="tool-card" href="%s.html"><strong>%s</strong><span>%s</span></a>\n'
            % (slug, title, desc))
    marker = 'id="articles">\n'
    if marker not in s:
        return False
    s = s.replace(marker, marker + card, 1)
    open(p, 'w', encoding='utf-8').write(s)
    return True


def update_sitemap(slug=None):
    seo.write_sitemap()
    seo.write_robots()
    seo.add_canonicals()
    return True


def slug_exists(slug):
    return os.path.exists(os.path.join(SITE, slug + '.html'))


def index_has(title):
    p = os.path.join(SITE, 'index.html')
    s = open(p, encoding='utf-8').read()
    return bool(title) and title.strip() in s
