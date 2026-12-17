"""مولّد تلقائياً — مكتبة simplematch لـ APL.

مكتبة simplematch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simplematch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLEMATCH_FUNCS = {
    "سيمبل_ماتش_إلى_ريجيكس": "simplematch.to_regex",
    "سيمبل_ماتش_تيست": "simplematch.test",
    "سيمبل_ماتش_ريجيستير_نوع": "simplematch.register_type",
    "سيمبل_ماتش_سيمبليماتش_كلي": "simplematch.simplematch_cli",
    "سيمبل_ماتش_طابق": "simplematch.match",
    "سيمبل_ماتش_ماتشير": "simplematch.Matcher",
    "سيمبل_ماتش_ماتشير_تيست": "simplematch.Matcher.test",
    "سيمبل_ماتش_ماتشير_طابق": "simplematch.Matcher.match",
    "سيمبل_ماتش_نوع": "simplematch.Type",
}

SIMPLEMATCH_CONSTS = {
}

IMPORT_MODULES = ['simplematch']
IMPORT_CHECK = r"(?<![\w.])(?:simplematch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLEMATCH_HELP = [
    "# simplematch - مكتبة simplematch للغة APL",
]

_SIMPLEMATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simplematch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLEMATCH_CONSTS:
        return SIMPLEMATCH_CONSTS[word]
    if word in SIMPLEMATCH_FUNCS:
        return SIMPLEMATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLEMATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLEMATCH_TOKEN.sub(_simplematch_replace, text)
