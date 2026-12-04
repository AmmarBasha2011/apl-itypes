"""مولّد تلقائياً — مكتبة itypes لـ APL.

مكتبة itypes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية itypes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITYPES_FUNCS = {
    "يتيبيس_إلى_موتابل": "itypes.to_mutable",
    "يتيبيس_إلى_يموتابل": "itypes.to_immutable",
    "يتيبيس_قائمة": "itypes.List",
    "يتيبيس_قائمة_احذف": "itypes.List.delete",
    "يتيبيس_قائمة_احذف_ين": "itypes.List.delete_in",
    "يتيبيس_قائمة_جلب_ين": "itypes.List.get_in",
    "يتيبيس_قائمة_ضبط": "itypes.List.set",
    "يتيبيس_قائمة_ضبط_ين": "itypes.List.set_in",
    "يتيبيس_قاموس": "itypes.Dict",
    "يتيبيس_قاموس_احذف": "itypes.Dict.delete",
    "يتيبيس_قاموس_احذف_ين": "itypes.Dict.delete_in",
    "يتيبيس_قاموس_جلب_ين": "itypes.Dict.get_in",
    "يتيبيس_قاموس_ضبط": "itypes.Dict.set",
    "يتيبيس_قاموس_ضبط_ين": "itypes.Dict.set_in",
    "يتيبيس_وبجيكت": "itypes.Object",
}

ITYPES_CONSTS = {
}

IMPORT_MODULES = ['itypes']
IMPORT_CHECK = r"(?<![\w.])(?:itypes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITYPES_HELP = [
    "# itypes - مكتبة itypes للغة APL",
]

_ITYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _itypes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITYPES_CONSTS:
        return ITYPES_CONSTS[word]
    if word in ITYPES_FUNCS:
        return ITYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITYPES_TOKEN.sub(_itypes_replace, text)
