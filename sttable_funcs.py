"""مولّد تلقائياً — مكتبة sttable لـ APL.

مكتبة sttable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sttable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STTABLE_FUNCS = {
    "ستابل_بارسير_بارس_نص_تابل": "sttable.parser.parse_str_table",
    "ستابل_بارسير_قسّم_نص_تابل": "sttable.parser.split_str_table",
    "ستابل_بارسير_يكستراكت_قيم_فروم_رو": "sttable.parser.extract_values_from_row",
    "ستابل_تابل_تابل": "sttable.table.Table",
    "ستابل_تابل_تابل_أضف_رو": "sttable.table.Table.add_row",
    "ستابل_تابل_تابل_جلب_رو": "sttable.table.Table.get_row",
    "ستابل_تابل_تابل_جلب_كولومن": "sttable.table.Table.get_column",
}

STTABLE_CONSTS = {
}

IMPORT_MODULES = ['sttable', 'sttable.parser', 'sttable.table']
IMPORT_CHECK = r"(?<![\w.])(?:sttable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STTABLE_HELP = [
    "# sttable - مكتبة sttable للغة APL",
]

_STTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sttable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STTABLE_CONSTS:
        return STTABLE_CONSTS[word]
    if word in STTABLE_FUNCS:
        return STTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STTABLE_TOKEN.sub(_sttable_replace, text)
