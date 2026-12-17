# -*- coding: utf-8 -*-
"""Generate one article from the topic queue, validate it, and publish it.

Provider chain: Groq -> OpenRouter -> Cloudflare Workers AI, same interface.
A block, a rate limit or an auth error on one provider moves the run to the next.

This niche is stricter than paint. A wrong claim about tender rules can cost a
company money, so the validator refuses to publish when the text:
  * invents a money amount or a percentage outside the verified set;
  * cites an article number that is not one of the verified ones;
  * promises a result, a qualification or an approval;
  * never names the كراسة الشروط as the governing document;
  * is too thin, or repeats a published topic.

On any refusal it exits non-zero before writing anything, so the workflow never
commits and the queue never advances.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_page as bp

SITE = bp.SITE
QUEUE = os.path.join(SITE, 'content-queue.json')

# Verified numbers only. Money: the service prices on the site.
ALLOWED_PRICES = {1000, 1500, 2000, 3000}
# Percentages that the law and the regulations actually carry.
ALLOWED_PERCENT = {1.5, 5.0}
# Article numbers that were read and confirmed in the law / the regulations,
# each with the topic it actually covers. An article may only be cited when the
# text also talks about that topic, so a page cannot borrow it for something
# else. (Article 33 was once borrowed for a ban list it does not carry.)
ARTICLE_TOPIC = {
    7: ('طرق التعاقد', 'المناقصة العامة', 'الممارسة', 'الاتفاق المباشر', 'المزايدة'),
    9: ('النشر', 'البوابة', 'بوابة التعاقدات'),
    22: ('التأمين المؤقت', 'تأمين مؤقت'),
    30: ('التأمين المؤقت', 'تأمين مؤقت'),
    33: ('أكثر من عطاء', 'أكثر من عطاء واحد'),
    35: ('مطابق', 'المطابقة', 'غير مطابقة'),
    37: ('الإعلان', 'مبلغ التأمين'),
    40: ('التأمين النهائي', 'تأمين نهائي'),
}
ALLOWED_ARTICLES = set(ARTICLE_TOPIC)
FORBIDDEN_CURRENCY = ('دولار', 'ريال', 'درهم', 'يورو', 'دينار', '£', '$')
FORBIDDEN_CLAIMS = ('مضمون', 'مضمونة', 'بنضمن', 'نضمن لك', 'معتمد من الحكومة',
                    'أول شركة', 'الشركة الوحيدة', 'بنضمن الترسية')

HOUSE = """قواعد البيت اللي مينفعش تتكسر:
- اكتب بالمصري العامي، جمل قصيرة، من غير مبالغات ولا كلام تسويقي.
- الموضوع مناقصات حكومية مصرية. أي معلومة إجرائية لازم تكون مسندة: يا إما لقانون تنظيم التعاقدات رقم 182 لسنة 2018 أو للائحته التنفيذية (قرار وزير المالية 692 لسنة 2019) أو لكراسة الشروط أو لبوابة التعاقدات العامة.
- أرقام المواد المسموح ذكرها فقط: 7، 9، 22، 30، 33، 35، 37، 40. ممنوع ذكر أي رقم مادة تاني.
- النسب المسموح ذكرها فقط: 1.5٪ للتأمين المؤقت (حد أقصى من القيمة التقديرية) و5٪ للتأمين النهائي. ممنوع أي نسبة تانية.
- الأسعار المسموح ذكرها فقط: 1000، 1500، 2000، 3000 جنيه (أسعار الخدمة). ممنوع أي مبلغ تاني بالجنيه.
- ممنوع أي وعد بالترسية أو بالفوز أو بأن الملف "مضمون". ممنوع ادعاء خبرة أو اعتماد أو شركاء.
- لازم تذكر صريح إن كراسة الشروط هي المرجع في تفاصيل كل عملية، وإن القواعد بتختلف من مناقصة للتانية.
- لازم يكون في المقال لينك واحد على الأقل من دول: khidma.html أو malaf-el-sharika.html أو el-ard-el-fanni.html أو el-ard-el-mali.html أو asbab-el-esteb3ad.html
- ممنوع أي عملة غير الجنيه المصري.
"""

SCHEMA = """رجّع JSON فقط بالشكل ده:
{"title": "...", "desc": "...", "kicker": "...", "h1": "...", "lede": "...",
 "sections": [{"h": "...", "p": ["..."], "ul": ["..."], "note": "...", "src": "..."}],
 "cta_h": "...", "cta_p": "..."}
ثلاثة أقسام على الأقل، وكل قسم فيه فقرة أو قايمة حقيقية. الطول الكلي 1300 حرف على الأقل.
في قسم واحد على الأقل لازم تحط في src المصدر بالاسم (القانون أو اللائحة أو بوابة التعاقدات العامة).
استخدم الأرقام العربية الهندية (٠١٢٣٤٥٦٧٨٩) في النص."""


def normalize(s):
    return s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))


def _post(url, body, headers, attempts=3):
    headers = dict(headers)
    headers.setdefault('User-Agent', 'Mozilla/5.0 (X11; Linux x86_64) monaqasat-site/1.0')
    headers.setdefault('Content-Type', 'application/json')
    last = None
    for i in range(attempts):
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503, 504) and i < attempts - 1:
                last = exc
                time.sleep(20 * (i + 1))
                continue
            raise
    raise last


def _parse(text):
    text = text.strip()
    if text.startswith('```'):
        text = re.sub(r'^```[a-z]*\n?', '', text)
        text = re.sub(r'\n?```$', '', text)
    return json.loads(text)


def call_groq(prompt, key):
    data = _post('https://api.groq.com/openai/v1/chat/completions',
                 {'model': os.environ.get('GROQ_MODEL', 'qwen/qwen3.8-27b'),
                  'messages': [{'role': 'user', 'content': prompt}],
                  'temperature': 0.6, 'max_tokens': 1800,
                  'response_format': {'type': 'json_object'}},
                 {'Authorization': 'Bearer ' + key})
    return _parse(data['choices'][0]['message']['content'])


def call_openrouter(prompt, key):
    data = _post('https://openrouter.ai/api/v1/chat/completions',
                 {'model': os.environ.get('OPENROUTER_MODEL',
                                          'meta-llama/llama-3.3-70b-instruct:free'),
                  'messages': [{'role': 'user', 'content': prompt}],
                  'temperature': 0.6, 'max_tokens': 1800},
                 {'Authorization': 'Bearer ' + key,
                  'HTTP-Referer': bp.seo.BASE,
                  'X-Title': 'monaqasat-misr'})
    return _parse(data['choices'][0]['message']['content'])


def call_cloudflare(prompt, key):
    acct = os.environ.get('CLOUDFLARE_ACCOUNT_ID', '').strip()
    if not acct:
        raise RuntimeError('CLOUDFLARE_ACCOUNT_ID missing')
    model = os.environ.get('CLOUDFLARE_MODEL', '@cf/meta/llama-3.3-70b-instruct-fp8-fast')
    data = _post('https://api.cloudflare.com/client/v4/accounts/%s/ai/run/%s' % (acct, model),
                 {'messages': [{'role': 'user', 'content': prompt}], 'max_tokens': 1800},
                 {'Authorization': 'Bearer ' + key})
    if not data.get('success', True):
        raise RuntimeError('cloudflare error: %s' % str(data.get('errors'))[:200])
    res = data['result']
    text = res.get('response') if isinstance(res, dict) else res
    return _parse(text)


CHAIN = [
    ('groq', 'MODEL_API_KEY', call_groq),
    ('openrouter', 'OPENROUTER_API_KEY', call_openrouter),
    ('cloudflare', 'CLOUDFLARE_API_TOKEN', call_cloudflare),
]


def call_model(topic):
    prompt = (HOUSE + '\n\nالموضوع: ' + topic['title'] + '\nالسؤال اللي بيجاوب عليه: '
              + topic.get('question', topic['title']) + '\n\n' + SCHEMA)
    tried = []
    for name, env, fn in CHAIN:
        key = os.environ.get(env, '').strip()
        if not key:
            tried.append(name + ':no-key')
            continue
        try:
            page = fn(prompt, key)
            print('provider used:', name)
            return page
        except urllib.error.HTTPError as exc:
            tried.append('%s:%s' % (name, exc.code))
            print('provider %s failed with HTTP %s, moving on' % (name, exc.code))
        except Exception as exc:  # noqa: BLE001
            tried.append('%s:%s' % (name, str(exc)[:60]))
            print('provider %s failed (%s), moving on' % (name, str(exc)[:120]))
    raise SystemExit('every provider failed: ' + ' | '.join(tried))


def _flat_text(t):
    parts = [t.get('lede', ''), t.get('cta_p', '')]
    for s in t.get('sections') or []:
        for k in ('h', 'p', 'ul', 'ol', 'note', 'src'):
            v = s.get(k)
            if isinstance(v, list):
                parts.extend(str(x) for x in v)
            elif v:
                parts.append(str(v))
    return ' '.join(parts)


def validate(t, topic):
    errors = []
    if bp.slug_exists(topic['slug']):
        errors.append('slug already published: ' + topic['slug'])
    if bp.index_has(topic['title']) or bp.index_has(t.get('h1', '')):
        errors.append('topic already on the index')
    sections = t.get('sections') or []
    if len(sections) < 3:
        errors.append('fewer than 3 sections')
    text = _flat_text(t)
    if len(text) < 1300:
        errors.append('too thin: %d chars' % len(text))

    for cur in FORBIDDEN_CURRENCY:
        if cur in text:
            errors.append('forbidden currency: ' + cur)
    for claim in FORBIDDEN_CLAIMS:
        if claim in text:
            errors.append('forbidden claim: ' + claim)

    norm = normalize(text)

    # Money: only the service prices may appear before "جنيه".
    for m in re.finditer(r'(\d[\d,\.]*)\s*(?:جنيه|ج(?![\u0621-\u064A]))', norm):
        val = float(m.group(1).replace(',', ''))
        if val not in ALLOWED_PRICES:
            errors.append('invented price: %s' % m.group(0).strip())

    # Percentages: only the ones the law carries.
    for m in re.finditer(r'(\d+(?:\.\d+)?)\s*(?:%|٪)', norm):
        if float(m.group(1)) not in ALLOWED_PERCENT:
            errors.append('unverified percentage: %s' % m.group(0).strip())

    # Article citations: only the ones that were read, and only about the
    # topic that article actually covers.
    for m in re.finditer(r'(?:المادة|مادة)\s*\(?\s*(\d+)', norm):
        num = int(m.group(1))
        if num not in ALLOWED_ARTICLES:
            errors.append('unverified article number: %s' % m.group(0).strip())
            continue
        if not any(k in text for k in ARTICLE_TOPIC[num]):
            errors.append('article %d cited outside its subject' % num)

    # The governing document has to be named, and the source line has to exist.
    if 'كراسة الشروط' not in text:
        errors.append('never names كراسة الشروط as the governing document')
    srcs = ' '.join(str(s.get('src', '')) for s in sections)
    if not any(k in srcs for k in ('قانون', 'اللائحة', 'البوابة')):
        errors.append('no source line (قانون / اللائحة / البوابة)')

    if not any(x in text for x in ('khidma.html', 'malaf-el-sharika.html', 'el-ard-el-fanni.html',
                                   'el-ard-el-mali.html', 'asbab-el-esteb3ad.html')):
        errors.append('no link to a service or guide page')
    return errors


def main():
    queue = json.load(open(QUEUE, encoding='utf-8'))
    # Topics whose core is a legal rule are written by hand; the model only
    # takes the safer general ones.
    topic = next((t for t in queue['topics']
                  if t.get('status') != 'done' and t.get('mode') != 'hand'
                  and not bp.slug_exists(t['slug'])), None)
    if not topic:
        print('queue empty: every topic is published')
        return 0
    print('topic:', topic['slug'])
    page = call_model(topic)
    page['slug'] = topic['slug']
    for k in ('title', 'desc', 'kicker', 'h1', 'lede', 'sections', 'cta_h', 'cta_p'):
        if not page.get(k):
            print('REFUSED: missing field', k)
            return 1
    errors = validate(page, topic)
    if errors:
        print('REFUSED to publish:')
        for e in errors:
            print(' -', e)
        return 1
    bp.render_page(page)
    bp.update_index(topic['slug'], page['h1'], page.get('desc', ''))
    bp.update_sitemap(topic['slug'])
    topic['status'] = 'done'
    topic['published_title'] = page['h1']
    json.dump(queue, open(QUEUE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('PUBLISHED', topic['slug'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
