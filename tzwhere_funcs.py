"""مولّد تلقائياً — مكتبة tzwhere لـ APL.

مكتبة tzwhere للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tzwhere، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TZWHERE_FUNCS = {
    "تزوهير_تزوهير_اقرأ_تزورلد": "tzwhere.tzwhere.read_tzworld",
    "تزوهير_تزوهير_اقرأ_جسون": "tzwhere.tzwhere.read_json",
    "تزوهير_تزوهير_بريبار_طبّق": "tzwhere.tzwhere.prepareMap",
    "تزوهير_تزوهير_بريبار_طبّق_كونستروكت_شورتكوتس": "tzwhere.tzwhere.prepareMap.construct_shortcuts",
    "تزوهير_تزوهير_تزوهير": "tzwhere.tzwhere.tzwhere",
    "تزوهير_تزوهير_تزوهير_تز_اسم_عند": "tzwhere.tzwhere.tzwhere.tzNameAt",
    "تزوهير_تزوهير_فيتور_كوليكتيون_بوليجونس": "tzwhere.tzwhere.feature_collection_polygons",
}

TZWHERE_CONSTS = {
    "تزوهير_تزوهير_BASE_DIR": "tzwhere.tzwhere.BASE_DIR",
    "تزوهير_تزوهير_تزوهير_افتراضي_بوليجونس": "tzwhere.tzwhere.tzwhere.DEFAULT_POLYGONS",
    "تزوهير_تزوهير_تزوهير_افتراضي_شورتكوتس": "tzwhere.tzwhere.tzwhere.DEFAULT_SHORTCUTS",
    "تزوهير_تزوهير_تزوهير_شورتكوت_ديجريس_لاتيتود": "tzwhere.tzwhere.tzwhere.SHORTCUT_DEGREES_LATITUDE",
    "تزوهير_تزوهير_تزوهير_شورتكوت_ديجريس_لونجيتود": "tzwhere.tzwhere.tzwhere.SHORTCUT_DEGREES_LONGITUDE",
}

IMPORT_MODULES = ['tzwhere', 'tzwhere.tzwhere']
IMPORT_CHECK = r"(?<![\w.])(?:tzwhere)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TZWHERE_HELP = [
    "# tzwhere - مكتبة tzwhere للغة APL",
]

_TZWHERE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tzwhere_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TZWHERE_CONSTS:
        return TZWHERE_CONSTS[word]
    if word in TZWHERE_FUNCS:
        return TZWHERE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TZWHERE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TZWHERE_TOKEN.sub(_tzwhere_replace, text)
