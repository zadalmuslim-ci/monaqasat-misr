# -*- coding: utf-8 -*-
"""The two downloadable sample documents.

They are real, printable documents: A4, numbered sections, tables the buyer can
fill, and placeholders in [أقواس] wherever the company's own data goes. No
invented client, no invented certificate, no invented figure.

Build: python3 tools/build_docs.py
Writes: docs-src/*.html then nemozag-malaf-sharika.pdf and nemozag-ard-fanni.pdf
into the site root with headless Chrome.
"""
import os
import subprocess
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(SITE, 'docs-src')

CSS = """
@page { size: A4; margin: 16mm 15mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI","Noto Kufi Arabic",Tahoma,Arial,sans-serif;
       color:#141a2b; font-size:11pt; line-height:1.75; margin:0; }
h1 { font-size:22pt; margin:0 0 6pt; line-height:1.35; }
h2 { font-size:14pt; margin:18pt 0 6pt; padding-bottom:4pt; border-bottom:1.2pt solid #1b2f52; }
h3 { font-size:12pt; margin:12pt 0 4pt; }
p { margin:0 0 7pt; }
ul,ol { margin:0 0 8pt; padding-inline-start:18pt; }
li { margin:3pt 0; }
table { width:100%; border-collapse:collapse; font-size:9.5pt; margin:6pt 0 10pt; }
th,td { border:0.6pt solid #c9cfda; padding:5pt 6pt; text-align:right; vertical-align:top; }
th { background:#eef1f6; font-weight:700; }
.cover { border:1.4pt solid #1b2f52; border-radius:6pt; padding:18pt; margin-bottom:14pt; }
.cover .kicker { color:#b8802f; font-weight:800; font-size:10pt; letter-spacing:.4pt; }
.cover .sub { color:#5a6472; font-size:11pt; margin-top:4pt; }
.cover table { margin-top:12pt; }
.sample { background:#fdf6e7; border:0.8pt solid #eddfc0; color:#6b4d16;
          padding:7pt 9pt; border-radius:5pt; font-size:9.5pt; margin:10pt 0; }
.src { background:#f2f4f8; border:0.8pt solid #d9dfe9; color:#33415c;
       padding:7pt 9pt; border-radius:5pt; font-size:9pt; margin:10pt 0; }
.section { page-break-inside: avoid; }
.break { page-break-before: always; }
.ph { color:#33415c; }
footer { margin-top:14pt; border-top:0.6pt solid #c9cfda; padding-top:6pt;
         color:#5a6472; font-size:8.5pt; }
"""

SAMPLE_NOTE = ('ده نموذج توضيحي بيبنى عليه الملف الحقيقي. كل مكان فيه [أقواس] بيتكتب فيه بيانات الشركة الفعلية، '
               'والمستندات بتترفق في آخر الملف. النموذج مش مستند صادر من جهة رسمية.')

DISCLAIMER = ('المحتوى استرشاد عام مش استشارة قانونية. المرجع في أي عملية هو قانون تنظيم التعاقدات التي تبرمها '
              'الجهات العامة رقم 182 لسنة 2018 ولائحته التنفيذية وكراسة الشروط الخاصة بالعملية.')


def doc_html(title, kicker, h1, meta, body):
    rows = ''.join('<tr><th style="width:32%%">%s</th><td class="ph">%s</td></tr>' % (k, v) for k, v in meta)
    return """<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>%(title)s</title>
<style>%(css)s</style></head><body>
<div class="cover">
  <div class="kicker">%(kicker)s</div>
  <h1>%(h1)s</h1>
  <div class="sub">ملف المناقصة — نموذج توضيحي جاهز للتعبئة</div>
  <table>%(rows)s</table>
</div>
<div class="sample">%(note)s</div>
%(body)s
<footer>%(disc)s<br>ملف المناقصة — واتساب 01006950062</footer>
</body></html>""" % dict(title=title, css=CSS, kicker=kicker, h1=h1, rows=rows,
                         note=SAMPLE_NOTE, body=body, disc=DISCLAIMER)


PROFILE_BODY = """
<div class="section">
<h2>١. تعريف بالشركة</h2>
<p>اسم الشركة: <span class="ph">[الاسم القانوني كما في السجل التجاري]</span> — تاريخ التأسيس:
<span class="ph">[السنة]</span> — النشاط المسجل: <span class="ph">[النشاط]</span>.</p>
<p>فقرة تعريف قصيرة (٤ إلى ٦ أسطر): مجال الشغل الأساسي، نوع الأعمال اللي بتنفذها، وحجم الأعمال اللي بتقدر عليه.
ممنوع أي رقم أو شهادة مش مدعومة بمستند في الملحق.</p>
</div>

<div class="section">
<h2>٢. البيانات الأساسية</h2>
<table>
<tr><th style="width:34%">البند</th><th>البيان</th><th style="width:26%">المستند</th></tr>
<tr><td>الاسم القانوني</td><td class="ph">[كما في السجل التجاري]</td><td>سجل تجاري</td></tr>
<tr><td>رقم السجل التجاري</td><td class="ph">[الرقم]</td><td>سجل تجاري</td></tr>
<tr><td>رقم البطاقة الضريبية</td><td class="ph">[الرقم]</td><td>بطاقة ضريبية</td></tr>
<tr><td>رقم التأمينات الاجتماعية</td><td class="ph">[الرقم]</td><td>شهادة تأمينات</td></tr>
<tr><td>العنوان القانوني</td><td class="ph">[العنوان]</td><td>—</td></tr>
<tr><td>التليفون / الإيميل</td><td class="ph">[البيانات]</td><td>—</td></tr>
<tr><td>من يمثل الشركة في التوقيع</td><td class="ph">[الاسم والصفة]</td><td>توكيل</td></tr>
</table>
</div>

<div class="section">
<h2>٣. النشاط والتصنيف</h2>
<table>
<tr><th style="width:34%">البند</th><th>البيان</th><th style="width:26%">المستند</th></tr>
<tr><td>النشاط المسجل</td><td class="ph">[النشاط كما في السجل]</td><td>سجل تجاري</td></tr>
<tr><td>مجال التصنيف</td><td class="ph">[المجال] أو «لا ينطبق»</td><td>شهادة تصنيف</td></tr>
<tr><td>الفئة</td><td class="ph">[الفئة] وتاريخ سريان الشهادة</td><td>شهادة تصنيف</td></tr>
<tr><td>ترخيص مزاولة النشاط</td><td class="ph">[الرقم] أو «لا ينطبق»</td><td>صورة الترخيص</td></tr>
</table>
<p class="ph">ملاحظة: الفئة بتحدد الحد الأقصى لقيمة العملية الواحدة، وشروط التصنيف بتتحدث بقرارات من الاتحاد المصري لمقاولي التشييد والبناء — راجع الشهادة قبل التقديم.</p>
</div>

<div class="section">
<h2>٤. الأعمال السابقة</h2>
<table>
<tr><th>اسم العمل</th><th>الجهة</th><th>سنة التنفيذ</th><th>القيمة</th><th>نطاق الشغل</th><th>المستند</th></tr>
<tr><td class="ph">[اسم العمل]</td><td class="ph">[الجهة]</td><td class="ph">[السنة]</td><td class="ph">[القيمة]</td><td class="ph">[البنود]</td><td>مستخلص / شهادة حسن تنفيذ</td></tr>
<tr><td class="ph">[اسم العمل]</td><td class="ph">[الجهة]</td><td class="ph">[السنة]</td><td class="ph">[القيمة]</td><td class="ph">[البنود]</td><td>مستخلص / شهادة حسن تنفيذ</td></tr>
<tr><td class="ph">[اسم العمل]</td><td class="ph">[الجهة]</td><td class="ph">[السنة]</td><td class="ph">[القيمة]</td><td class="ph">[البنود]</td><td>مستخلص / شهادة حسن تنفيذ</td></tr>
<tr><td class="ph">[اسم العمل]</td><td class="ph">[الجهة]</td><td class="ph">[السنة]</td><td class="ph">[القيمة]</td><td class="ph">[البنود]</td><td>مستخلص / شهادة حسن تنفيذ</td></tr>
</table>
<p>كل سطر في الجدول لازم يقابله مستند في الملحق. السطر من غير مستند بيتشال قبل التقديم أحسن ما يتشال في التقييم.</p>
</div>

<div class="section">
<h2>٥. الجهاز الفني</h2>
<table>
<tr><th>الاسم</th><th>المؤهل</th><th>سنة التخرج</th><th>سنوات الخبرة</th><th>الدور في التنفيذ</th><th>المستند</th></tr>
<tr><td class="ph">[الاسم]</td><td class="ph">[المؤهل]</td><td class="ph">[السنة]</td><td class="ph">[السنوات]</td><td class="ph">[المدير الفني]</td><td>صورة المؤهل</td></tr>
<tr><td class="ph">[الاسم]</td><td class="ph">[المؤهل]</td><td class="ph">[السنة]</td><td class="ph">[السنوات]</td><td class="ph">[مهندس تنفيذ]</td><td>صورة المؤهل</td></tr>
<tr><td class="ph">[الاسم]</td><td class="ph">[المؤهل]</td><td class="ph">[السنة]</td><td class="ph">[السنوات]</td><td class="ph">[مراقب جودة]</td><td>صورة المؤهل</td></tr>
</table>
</div>

<div class="section">
<h2>٦. المعدات</h2>
<table>
<tr><th>المعدة</th><th>العدد</th><th>سنة الصنع</th><th>ملك / إيجار</th><th>المستند</th></tr>
<tr><td class="ph">[المعدة]</td><td class="ph">[العدد]</td><td class="ph">[السنة]</td><td class="ph">[ملك/إيجار]</td><td>رخصة أو عقد إيجار</td></tr>
<tr><td class="ph">[المعدة]</td><td class="ph">[العدد]</td><td class="ph">[السنة]</td><td class="ph">[ملك/إيجار]</td><td>رخصة أو عقد إيجار</td></tr>
</table>
</div>

<div class="section">
<h2>٧. الملاءة المالية</h2>
<ul>
<li>آخر ميزانية معتمدة: <span class="ph">[التاريخ]</span> — المستند: <span class="ph">[نسخة الميزانية]</span>.</li>
<li>خطاب بنكي أو بيان مركز مالي: <span class="ph">[لو الكراسة بتطلبه]</span>.</li>
</ul>
</div>

<div class="section">
<h2>٨. الشهادات والاعتمادات</h2>
<table>
<tr><th>الشهادة</th><th>الجهة المانحة</th><th>تاريخ الانتهاء</th><th>المستند</th></tr>
<tr><td class="ph">[الشهادة]</td><td class="ph">[الجهة]</td><td class="ph">[التاريخ]</td><td>صورة الشهادة</td></tr>
</table>
<p>لو مفيش شهادة مطلوبة، اكتب «لا يوجد» بصراحة، ما تسيبش خانة فاضية.</p>
</div>

<div class="section">
<h2>٩. المستندات المرفقة</h2>
<ol>
<li>السجل التجاري.</li>
<li>البطاقة الضريبية.</li>
<li>شهادة التأمينات الاجتماعية.</li>
<li>شهادة التصنيف (لو مطلوبة).</li>
<li>الميزانية.</li>
<li>التوكيل بالتوقيع.</li>
<li>التأمين المؤقت (لو مطلوب مع المظروف).</li>
<li><span class="ph">[أي مستند إضافي بتطلبه الكراسة]</span>.</li>
</ol>
<div class="src"><strong>المصدر:</strong> ترتيب الأقسام نموذج عام. كراسة الشروط هي اللي بتحدد المستندات المطلوبة وترتيبها وعدد النسخ، وأي اختلاف بينها وبين النموذج ده يتحسم لصالح الكراسة (اللائحة التنفيذية — المادة 33).</div>
</div>
"""

OFFER_BODY = """
<div class="section">
<h2>١. خطاب تقديم العرض</h2>
<p>السيد رئيس لجنة <span class="ph">[اسم اللجنة]</span> — <span class="ph">[الجهة]</span>.</p>
<p>الموضوع: تقديم عرض فني ومالي للعملية رقم <span class="ph">[رقم العملية]</span> — <span class="ph">[اسم العملية]</span>.</p>
<p>بالإشارة إلى كراسة الشروط والمواصفات الخاصة بالعملية المذكورة وأي ملاحق أو تعديلات نزلت عليها، نتشرف بتقديم عرضنا الفني والمالي وفقًا لأحكامها.</p>
<ul>
<li>سريان العرض: <span class="ph">[المدة المطلوبة في الكراسة]</span>.</li>
<li>مدة التنفيذ المعروضة: <span class="ph">[المدة]</span>.</li>
<li>التأمين المؤقت: <span class="ph">[المبلغ وصورته]</span>.</li>
<li>الاسم والصفة والتوقيع والختم: <span class="ph">[البيانات]</span>.</li>
</ul>
</div>

<div class="section">
<h2>٢. جدول المطابقة</h2>
<p>سطر لكل مطلوب في كراسة الشروط. الجدول ده بيورّي اللجنة إنك قريت كل بند، وبيوريك انت البنود اللي لسه من غير رد.</p>
<table>
<tr><th style="width:12%">بند الكراسة</th><th>المطلوب</th><th>ردنا</th><th style="width:12%">الصفحة</th></tr>
<tr><td class="ph">[رقم]</td><td class="ph">[ملخص المطلوب]</td><td>مطابق</td><td class="ph">[رقم]</td></tr>
<tr><td class="ph">[رقم]</td><td class="ph">[ملخص المطلوب]</td><td>مطابق مع توضيح: <span class="ph">[التوضيح]</span></td><td class="ph">[رقم]</td></tr>
<tr><td class="ph">[رقم]</td><td class="ph">[ملخص المطلوب]</td><td>غير مطابق — <span class="ph">[السبب]</span></td><td class="ph">[رقم]</td></tr>
<tr><td class="ph">[رقم]</td><td class="ph">[مدة التنفيذ المطلوبة]</td><td>المدة المعروضة: <span class="ph">[المدة]</span></td><td class="ph">[رقم]</td></tr>
<tr><td class="ph">[رقم]</td><td class="ph">[الضمان المطلوب]</td><td>الضمان المعروض: <span class="ph">[المدة]</span></td><td class="ph">[رقم]</td></tr>
<tr><td class="ph">[رقم]</td><td class="ph">[مواصفة مادة]</td><td>البديل المعروض: <span class="ph">[المواصفة]</span></td><td class="ph">[رقم]</td></tr>
</table>
<div class="src">البنود غير المطابقة بتتكتب صريح. القانون بيوجب استبعاد العطاءات غير المطابقة للشروط والمواصفات المحددة في كراسة الشروط (قانون 182 لسنة 2018 — المادة 35).</div>
</div>

<div class="section">
<h2>٣. فهمنا لنطاق العمل</h2>
<p>فقرة قصيرة: إيه اللي هيتنفذ، فين، وفي أي مدة، وإيه اللي مش داخل في النطاق. الهدف إن اللجنة تشوف إنك فاهم الشغل، مش إنك بتكرر نص الكراسة.</p>
</div>

<div class="section">
<h2>٤. المنهجية والجدول الزمني</h2>
<p>المنهجية معناها: هتنفذ إزاي، بإيه، وبأي ترتيب.</p>
<table>
<tr><th>المرحلة</th><th>المدة</th><th>المخرَج</th></tr>
<tr><td class="ph">[التجهيز والتوريد]</td><td class="ph">[المدة]</td><td class="ph">[المخرَج]</td></tr>
<tr><td class="ph">[التنفيذ]</td><td class="ph">[المدة]</td><td class="ph">[المخرَج]</td></tr>
<tr><td class="ph">[الاختبارات والتسليم]</td><td class="ph">[المدة]</td><td class="ph">[المخرَج]</td></tr>
</table>
<p>مجموع المدد لازم يكون في حدود المدة اللي حددتها الكراسة. الجدول الأطول من المطلوب معناه عرض غير مطابق.</p>
</div>

<div class="section">
<h2>٥. الكوادر</h2>
<table>
<tr><th>الاسم</th><th>الدور</th><th>المؤهل</th><th>سنوات الخبرة</th><th>المستند</th></tr>
<tr><td class="ph">[الاسم]</td><td class="ph">[المدير الفني]</td><td class="ph">[المؤهل]</td><td class="ph">[السنوات]</td><td>صورة المؤهل</td></tr>
<tr><td class="ph">[الاسم]</td><td class="ph">[مهندس تنفيذ]</td><td class="ph">[المؤهل]</td><td class="ph">[السنوات]</td><td>صورة المؤهل</td></tr>
</table>
</div>

<div class="section">
<h2>٦. المعدات المستخدمة في التنفيذ</h2>
<table>
<tr><th>المعدة</th><th>العدد</th><th>ملك / إيجار</th><th>المستند</th></tr>
<tr><td class="ph">[المعدة]</td><td class="ph">[العدد]</td><td class="ph">[ملك/إيجار]</td><td>رخصة أو عقد إيجار</td></tr>
</table>
</div>

<div class="section">
<h2>٧. خطة الجودة</h2>
<ul>
<li>مين بيراجع: <span class="ph">[الاسم والصفة]</span>.</li>
<li>على إيه: <span class="ph">[بنود المراجعة والاختبارات]</span>.</li>
<li>امتى: <span class="ph">[مراحل المراجعة]</span>.</li>
<li>إجراء عدم المطابقة: <span class="ph">[الخطوات]</span>.</li>
</ul>
</div>

<div class="section">
<h2>٨. السلامة والصحة المهنية</h2>
<ul>
<li>المخاطر المتوقعة في نوع الشغل ده: <span class="ph">[المخاطر]</span>.</li>
<li>إجراءات التعامل: <span class="ph">[الإجراءات]</span>.</li>
<li>مسؤول السلامة: <span class="ph">[الاسم والصفة]</span>.</li>
</ul>
</div>

<div class="section">
<h2>٩. الضمان والصيانة</h2>
<table>
<tr><th>البند</th><th>المعروض</th></tr>
<tr><td>مدة الضمان</td><td class="ph">[المدة]</td></tr>
<tr><td>ما يغطيه الضمان</td><td class="ph">[التغطية]</td></tr>
<tr><td>ما لا يغطيه</td><td class="ph">[الاستثناءات]</td></tr>
<tr><td>زمن الاستجابة للصيانة</td><td class="ph">[المدة]</td></tr>
</table>
</div>

<div class="section">
<h2>١٠. ملاحظات</h2>
<p class="ph">[أي توضيح أو تحفظ مشروع — والتحفظات على شروط الكراسة بتتحسب على العرض كله، فراجعها قبل الكتابة.]</p>
<div class="src"><strong>المصدر:</strong> الشكل النهائي للعرض بيتبع ترتيب كراسة الشروط، ولو الكراسة طلبت نماذج موقعة معينة فهي اللي تتستخدم. المرجع في التقييم كراسة الشروط والقانون ولائحته.</div>
</div>
"""

DOCS = [
    dict(out='nemozag-malaf-sharika', title='نموذج ملف شركة — ملف المناقصة',
         kicker='نموذج توضيحي · ملف شركة',
         h1='ملف شركة للتقديم في المناقصات',
         meta=[('اسم العملية', '[اسم العملية كما ورد في الإعلان]'),
               ('الجهة', '[اسم الجهة]'),
               ('اسم الشركة', '[الاسم القانوني]'),
               ('تاريخ التقديم', '[التاريخ]')],
         body=PROFILE_BODY),
    dict(out='nemozag-ard-fanni', title='نموذج عرض فني — ملف المناقصة',
         kicker='نموذج توضيحي · عرض فني',
         h1='عرض فني مبني على كراسة الشروط',
         meta=[('اسم العملية', '[اسم العملية]'),
               ('رقم العملية', '[الرقم]'),
               ('الجهة', '[اسم الجهة]'),
               ('مدة التنفيذ المعروضة', '[المدة]')],
         body=OFFER_BODY),
]


def build():
    os.makedirs(SRC, exist_ok=True)
    made = []
    for d in DOCS:
        html = doc_html(d['title'], d['kicker'], d['h1'], d['meta'], d['body'])
        src = os.path.join(SRC, d['out'] + '.html')
        open(src, 'w', encoding='utf-8').write(html)
        pdf = os.path.join(SITE, d['out'] + '.pdf')
        cmd = ['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu',
               '--no-pdf-header-footer', '--print-to-pdf=' + pdf, 'file://' + src]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        ok = os.path.exists(pdf)
        made.append((d['out'] + '.pdf', os.path.getsize(pdf) if ok else 0, r.returncode))
        if not ok:
            print(r.stderr[-500:])
    for m in made:
        print('%-32s %8d bytes  exit=%s' % m)
    return made


if __name__ == '__main__':
    sys.exit(0 if all(m[1] > 5000 for m in build()) else 1)
