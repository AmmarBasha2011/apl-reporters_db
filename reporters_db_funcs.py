"""مولّد تلقائياً — مكتبة reporters_db لـ APL.

مكتبة reporters_db للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reporters_db، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPORTERS_DB_FUNCS = {
    "ريبورتيرس_دب_تاريخ_ووقت_بارسير": "reporters_db.datetime_parser",
    "ريبورتيرس_دب_ماك_كسف_ماك_كسف": "reporters_db.make_csv.make_csv",
    "ريبورتيرس_دب_ماك_كسف_ماك_يديتيونس_قاموس": "reporters_db.make_csv.make_editions_dict",
    "ريبورتيرس_دب_وتيلس_بروسيس_فاريابليس": "reporters_db.utils.process_variables",
    "ريبورتيرس_دب_وتيلس_ريكورسيف_سوبستيتوت": "reporters_db.utils.recursive_substitute",
    "ريبورتيرس_دب_وتيلس_سوبستيتوت_يديتيون": "reporters_db.utils.substitute_edition",
    "ريبورتيرس_دب_وتيلس_سوبستيتوت_يديتيونس": "reporters_db.utils.substitute_editions",
    "ريبورتيرس_دب_وتيلس_سوك_اوت_فارياتيونس_فقط": "reporters_db.utils.suck_out_variations_only",
    "ريبورتيرس_دب_وتيلس_سوك_اوت_فورماتس": "reporters_db.utils.suck_out_formats",
    "ريبورتيرس_دب_وتيلس_سوك_اوت_يديتيونس": "reporters_db.utils.suck_out_editions",
    "ريبورتيرس_دب_وتيلس_ناميس_إلى_ابريفياتيونس": "reporters_db.utils.names_to_abbreviations",
}

REPORTERS_DB_CONSTS = {
}

IMPORT_MODULES = ['reporters_db', 'reporters_db.make_csv', 'reporters_db.utils']
IMPORT_CHECK = r"(?<![\w.])(?:reporters_db)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPORTERS_DB_HELP = [
    "# reporters_db - مكتبة reporters_db للغة APL",
]

_REPORTERS_DB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reporters_db_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPORTERS_DB_CONSTS:
        return REPORTERS_DB_CONSTS[word]
    if word in REPORTERS_DB_FUNCS:
        return REPORTERS_DB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPORTERS_DB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPORTERS_DB_TOKEN.sub(_reporters_db_replace, text)
