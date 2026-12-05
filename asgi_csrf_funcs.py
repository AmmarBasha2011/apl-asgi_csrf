"""مولّد تلقائياً — مكتبة asgi_csrf لـ APL.

مكتبة asgi_csrf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asgi_csrf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASGI_CSRF_FUNCS = {
    "اسجي_كسرف_اسجي_كسرف": "asgi_csrf.asgi_csrf",
    "اسجي_كسرف_اسجي_كسرف_مزخرف": "asgi_csrf.asgi_csrf_decorator",
    "اسجي_كسرف_افتراضي_سيند_كسرف_فيليد": "asgi_csrf.default_send_csrf_failed",
    "اسجي_كسرف_توكين_فاوند": "asgi_csrf.TokenFound",
    "اسجي_كسرف_كوكيس_فروم_سكوب": "asgi_csrf.cookies_from_scope",
    "اسجي_كسرف_ماك_سيكريت": "asgi_csrf.make_secret",
    "اسجي_كسرف_ملف_قبل_توكين": "asgi_csrf.FileBeforeToken",
    "اسجي_كسرف_نو_توكين": "asgi_csrf.NoToken",
    "اسجي_كسرف_يرورس": "asgi_csrf.Errors",
}

ASGI_CSRF_CONSTS = {
    "اسجي_كسرف_ENV_سيكريت": "asgi_csrf.ENV_SECRET",
    "اسجي_كسرف_SCOPE_KEY": "asgi_csrf.SCOPE_KEY",
    "اسجي_كسرف_افتراضي_FORM_INPUT": "asgi_csrf.DEFAULT_FORM_INPUT",
    "اسجي_كسرف_افتراضي_HTTP_هيدير": "asgi_csrf.DEFAULT_HTTP_HEADER",
    "اسجي_كسرف_افتراضي_سيجنينج_ناميسباك": "asgi_csrf.DEFAULT_SIGNING_NAMESPACE",
    "اسجي_كسرف_افتراضي_كوكي_NAME": "asgi_csrf.DEFAULT_COOKIE_NAME",
    "اسجي_كسرف_افتراضي_كوكي_PATH": "asgi_csrf.DEFAULT_COOKIE_PATH",
    "اسجي_كسرف_افتراضي_كوكي_ساميسيت": "asgi_csrf.DEFAULT_COOKIE_SAMESITE",
    "اسجي_كسرف_افتراضي_كوكي_سيكور": "asgi_csrf.DEFAULT_COOKIE_SECURE",
}

IMPORT_MODULES = ['asgi_csrf']
IMPORT_CHECK = r"(?<![\w.])(?:asgi_csrf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASGI_CSRF_HELP = [
    "# asgi_csrf - مكتبة asgi_csrf للغة APL",
]

_ASGI_CSRF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asgi_csrf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASGI_CSRF_CONSTS:
        return ASGI_CSRF_CONSTS[word]
    if word in ASGI_CSRF_FUNCS:
        return ASGI_CSRF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASGI_CSRF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASGI_CSRF_TOKEN.sub(_asgi_csrf_replace, text)
