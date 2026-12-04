"""مولّد تلقائياً — مكتبة mslex لـ APL.

مكتبة mslex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mslex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSLEX_FUNCS = {
    "مسليكس_اربط": "mslex.join",
    "مسليكس_ستريب_كاريتس_ليك_كمد": "mslex.strip_carets_like_cmd",
    "مسليكس_قسّم": "mslex.split",
    "مسليكس_قسّم_كلي": "mslex.split_cli",
    "مسليكس_قسّم_مسفكرت": "mslex.split_msvcrt",
    "مسليكس_قسّم_وكرت": "mslex.split_ucrt",
    "مسليكس_كوت": "mslex.quote",
    "مسليكس_يكسيبتيونس_MS_ليكس_خطأ": "mslex.exceptions.MSLexError",
}

MSLEX_CONSTS = {
}

IMPORT_MODULES = ['mslex', 'mslex.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:mslex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSLEX_HELP = [
    "# mslex - مكتبة mslex للغة APL",
]

_MSLEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mslex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSLEX_CONSTS:
        return MSLEX_CONSTS[word]
    if word in MSLEX_FUNCS:
        return MSLEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSLEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSLEX_TOKEN.sub(_mslex_replace, text)
