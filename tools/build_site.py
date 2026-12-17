# -*- coding: utf-8 -*-
"""Build every hand-written page, the index, and the 404 page.

Run: python3 tools/build_site.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_page as bp
import pages
import pages2
import pages3
import pages4
import pages5
import pages6
import pages7
import pages8
import pages9
import pages10
import samples
import seo

INDEX = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ملف شركة وعرض فني للمناقصات — تجهيز مستندات التقديم</title>
<meta name="description" content="تجهيز ملف شركة وعرض فني وعرض مالي للمناقصات المصرية، مبنيين على كراسة الشروط: جدول مطابقة بند بند، مستندات، وتسعير. من ١٠٠٠ جنيه.">
<meta property="og:title" content="ملف المناقصة — ملف شركة وعرض فني">
<meta property="og:description" content="ملف شركة وعرض فني وعرض مالي مبنيين على كراسة الشروط، وجدول مستندات ناقصة قبل التقديم.">
<meta property="og:type" content="website">
<meta name="theme-color" content="#12213c">
<meta name="google-site-verification" content="yfJ2lNZNGzTScIwAPptVbEeMlKb0nPG_ntWzZeNV7j4">
<link rel="canonical" href="%(base)s">
<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%%3E%%3Crect width='64' height='64' rx='14' fill='%%231b2f52'%%3E%%3Cpath d='M20 14h18l10 10v26H20z' fill='%%23f4efe3'%%3E%%3C/path%%3E%%3Cpath d='M38 14v10h10' fill='%%23c8963e'%%3E%%3C/path%%3E%%3Ccircle cx='32' cy='42' r='8' fill='%%23c8963e'%%3E%%3C/circle%%3E%%3C/svg%%3E">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>

<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html">%(mark)s<span>%(brand)s</span></a>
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
    <span class="kicker">للمقاولين والموردين</span>
    <h1>ملف شركة وعرض فني جاهزين للتقديم، مبنيين على كراسة الشروط</h1>
    <p>أغلب العروض اللي بتتستبعد مش بتتستبعد لأن السعر غالي. بتتستبعد لأن الملف مش مطابق: مستند ناقص، بند مش متغطي، تأمين مش مسدد، أو تحفظ على شرط. إحنا بنجهز الملفات دي بالترتيب اللي اللجنة بتقرا بيه.</p>
  </section>

  <section class="grid tools" aria-label="الخدمات">
    <a class="tool-card" href="malaf-el-sharika.html">
      <strong>ملف الشركة</strong>
      <span>بيانات، تصنيف، أعمال سابقة، كوادر، معدات، ومستندات — مرتبين على متطلبات الكراسة.</span>
      <span class="go">إيه اللي بيدخل فيه ←</span>
    </a>
    <a class="tool-card" href="el-ard-el-fanni.html">
      <strong>العرض الفني</strong>
      <span>جدول مطابقة بند بند، منهجية، جدول زمني، كوادر، جودة وسلامة.</span>
      <span class="go">شوف البنية ←</span>
    </a>
    <a class="tool-card" href="el-ard-el-mali.html">
      <strong>العرض المالي</strong>
      <span>تسعير بند بند، جدول كميات، والتأمين المؤقت والنهائي وأساسهم.</span>
      <span class="go">شوف التسعير ←</span>
    </a>
    <a class="tool-card" href="asbab-el-esteb3ad.html">
      <strong>أسباب الاستبعاد</strong>
      <span>الأسباب الشكلية والفنية والمالية اللي بتطيّر العروض، وأساس كل سبب.</span>
      <span class="go">شوف القايمة ←</span>
    </a>
  </section>

  <section class="card" style="border:2px solid var(--teal)">
    <span class="badge">خدمة مدفوعة</span>
    <h2 class="sec" style="margin:6px 0 6px">عندك مناقصة جاية؟</h2>
    <p>مراجعة عرض جاهز ١٬٤٠٠ جنيه · العرض الفني كامل ٢٬٧٠٠ جنيه · العرض الفني + المالي ٤٬١٠٠ جنيه.</p>
    <a class="btn btn-teal" href="khidma-ard-fanni">الأسعار والخطوات</a>
  </section>

  <section class="card">
    <h2 class="sec" style="margin-top:0">ليه المطابقة بتفرق أكتر من السعر؟</h2>
    <p>القانون بيوجب استبعاد العطاءات غير المطابقة للشروط والمواصفات المحددة في كراسة الشروط، والترسية بتتم على الأفضل شروطًا والأقل سعرًا أو حسب نظام النقاط المحدد في شروط الطرح.</p>
    <p>يعني الملف غير المطابق بيتستبعد قبل ما السعر يتقارن أصلًا. عشان كده الترتيب والرد على كل بند مش رفاهية.</p>
    <p class="note src"><strong>المصدر:</strong> قانون تنظيم التعاقدات التي تبرمها الجهات العامة رقم 182 لسنة 2018 — المادة 35.</p>
  </section>

  <section class="card">
    <h2 class="sec" style="margin-top:0">إزاي بنشتغل</h2>
    <ol>
      <li>تبعتلنا كراسة الشروط وأي ملاحق نزلت عليها.</li>
      <li>نطلع قايمة المطلوبات، ونعمل جدول مطابقة، ونقولك الناقص من مستنداتك.</li>
      <li>نجهز الملف ونرتبه على ترتيب الكراسة، ونراجعه على قايمة الاستبعاد.</li>
      <li>تستلم الملف، تراجعه، ونعدل لحد ما يبقى جاهز للتقديم.</li>
    </ol>
    <a class="btn btn-teal" href="khidma-ard-fanni">ابدأ من هنا</a>
  </section>

  <section class="card">
    <h2 class="sec" style="margin-top:0">شرح وأدلة</h2>
    <div class="grid" style="gap:10px" id="articles">
      <a class="tool-card" href="mostanadat-el-tahel.html"><strong>المستندات قبل التقديم</strong><span>قايمة واحدة تجهزها مرة وتستخدمها في كل مناقصة.</span></a>
      <a class="tool-card" href="ezay-te2ra-elan-monakasa.html"><strong>إزاي تقرا إعلان مناقصة</strong><span>الحقول اللي بتحدد إذا كانت العملية تستاهل أصلًا.</span></a>
      <a class="tool-card" href="malaf-nageh-malaf-marefoud.html"><strong>ملف ناجح وملف مرفوض</strong><span>الفرق في جدول، ومراجعة العشر دقايق قبل التسليم.</span></a>
      <a class="tool-card" href="nemozag-malaf-sharika.html"><strong>نموذج ملف شركة</strong><span>الشكل والترتيب اللي بنسلّمه.</span></a>
      <a class="tool-card" href="nemozag-ard-fanni.html"><strong>نموذج عرض فني</strong><span>جدول المطابقة والأقسام جاهزة للتعبئة.</span></a>
    </div>
  </section>

  <section class="card">
    <h2 class="sec" style="margin-top:0">حدود الخدمة — بالوضوح</h2>
    <p>إحنا بنجهز ونرتب ونراجع المستندات. مش مكتب استشارات قانونية، ومش بنقدم نيابة عنك، ومفيش حد يقدر يضمن لك الترسية. المرجع في أي عملية هو كراسة الشروط والجهة، والقانون ولائحته.</p>
  </section>

  <section class="card" style="border:1.5px dashed var(--accent);background:#fffdf7">
    <p style="margin:0 0 4px;font-weight:800;font-size:17px">محتاج حد يكتبلك العرض؟</p>
    <p style="margin:0 0 10px;color:var(--muted);font-size:15px">عرض فني ومالي وملف شركة، مبنيين على كراسة الشروط، ومراجعة قبل التقديم.</p>
    <a class="btn btn-accent" href="khidma-ard-fanni">شوف خدمة إعداد العرض ←</a>
  </section>

  <section class="cta">
    <h2>ابعت الكراسة، وخد رد بالسعر والمدة</h2>
    <p>ابعتلنا على واتساب نوع العملية واسم الجهة والكراسة لو معاك. هنرد عليك بالمطلوب والسعر والمدة قبل أي دفع.</p>
    <p class="price">مراجعة عرض جاهز ١٬٤٠٠ جنيه · العرض الفني كامل ٢٬٧٠٠ · الفني + المالي ٤٬١٠٠</p>
    <a class="btn btn-accent" href="%(wa)s">كلّمنا على واتساب: %(phone)s</a>
    <a class="btn btn-ghost" href="khidma-ard-fanni">الأسعار وخطوات الطلب</a>
    <button class="btn btn-ghost" type="button" data-copy="%(phone)s">انسخ رقم فودافون كاش</button>
    <p class="fine" style="margin:10px 0 0">أو ابعت على الإيميل: <a href="mailto:monaqasat@atomicmail.ai" style="color:#fff;text-decoration:underline">monaqasat@atomicmail.ai</a></p>
    <p class="fine">الدفع فودافون كاش على <strong>%(phone)s</strong> بعد الاتفاق على السعر والشغل المطلوب.</p>
  </section>

</main>

<div class="sticky-cta">
  <div class="who">عندك مناقصة جاية؟<b>واتساب %(phone)s</b></div>
  <a class="btn btn-accent" href="%(wa)s">كلّمنا</a>
</div>

<footer>
  <div class="wrap">
    <p><a href="malaf-el-sharika.html">ملف الشركة</a> · <a href="el-ard-el-fanni.html">العرض الفني</a> · <a href="el-ard-el-mali.html">العرض المالي</a> · <a href="asbab-el-esteb3ad.html">أسباب الاستبعاد</a> · <a href="mostanadat-el-tahel.html">المستندات</a> · <a href="ezay-te2ra-elan-monakasa.html">قراءة الإعلان</a> · <a href="khidma">الباقات</a> · <a href="khidma-ard-fanni">إعداد العرض الفني والمالي</a></p>
    <p>أو ابعت على الإيميل: <a href="mailto:monaqasat@atomicmail.ai">monaqasat@atomicmail.ai</a></p>
    <p>%(disclaimer)s</p>
  </div>
</footer>

<script src="assets/app.js" defer></script>
</body>
</html>
"""

NOTFOUND = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>الصفحة مش موجودة — ملف المناقصة</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="site-head"><div class="wrap"><a class="brand" href="index.html">%(mark)s<span>%(brand)s</span></a></div></header>
<main class="wrap">
  <section class="hero"><span class="kicker">404</span><h1>الصفحة دي مش موجودة</h1>
  <p>يمكن اللينك قديم أو فيه غلطة. ارجع للرئيسية أو شوف صفحات الشرح.</p></section>
  <section class="card"><a class="btn btn-teal" href="index.html">الرئيسية</a>
  <a class="btn btn-ghost" href="malaf-el-sharika.html">ملف الشركة</a>
  <a class="btn btn-ghost" href="khidma-ard-fanni">الأسعار والخدمة</a></section>
</main>
</body>
</html>
"""


def main():
    made = []
    for t in pages.PAGES + pages2.PAGES + pages3.PAGES + pages4.PAGES + pages5.PAGES + pages6.PAGES + pages7.PAGES + pages8.PAGES + pages9.PAGES + pages10.PAGES + samples.SAMPLES:
        made.append(os.path.basename(bp.render_page(t)))
    ctx = dict(base=seo.BASE, mark=bp.MARK, brand=bp.BRAND, wa=bp.WA,
               phone=bp.PHONE, disclaimer=bp.DISCLAIMER)
    open(os.path.join(bp.SITE, 'index.html'), 'w', encoding='utf-8').write(INDEX % ctx)
    open(os.path.join(bp.SITE, '404.html'), 'w', encoding='utf-8').write(NOTFOUND % ctx)
    for t in pages2.PAGES + pages3.PAGES + pages4.PAGES + pages5.PAGES + pages6.PAGES + pages7.PAGES + pages8.PAGES + pages9.PAGES + pages10.PAGES:
        bp.update_index(t['slug'], t['h1'], t['desc'])
    open(os.path.join(bp.SITE, '.nojekyll'), 'w').close()
    c, n = seo.apply()
    print('pages:', len(made), made)
    print('canonicals added:', c, 'sitemap urls:', n)


if __name__ == '__main__':
    main()
