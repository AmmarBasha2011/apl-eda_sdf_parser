"""مولّد تلقائياً — مكتبة eda_sdf_parser لـ APL.

مكتبة sdf_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sdf_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDA_SDF_PARSER_FUNCS = {
    "سدف_بارسير_بارسير_SDF": "sdf_parser.parser.SDF",
    "سدف_بارسير_بارسير_SDF_بارسير": "sdf_parser.parser.SDFParser",
    "سدف_بارسير_بارسير_SDF_بارسير_اقرأ": "sdf_parser.parser.SDFParser.read",
    "سدف_بارسير_بارسير_SDF_بارسير_بارس_سطر": "sdf_parser.parser.SDFParser.parse_line",
    "سدف_بارسير_بارسير_SDF_بارسير_ريسيت": "sdf_parser.parser.SDFParser.reset",
    "سدف_بارسير_وتيلس_فورمات_ينتريس": "sdf_parser.utils.format_entries",
}

EDA_SDF_PARSER_CONSTS = {
}

IMPORT_MODULES = ['sdf_parser', 'sdf_parser.parser', 'sdf_parser.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sdf_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDA_SDF_PARSER_HELP = [
    "# eda_sdf_parser - مكتبة sdf_parser للغة APL",
]

_EDA_SDF_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eda_sdf_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDA_SDF_PARSER_CONSTS:
        return EDA_SDF_PARSER_CONSTS[word]
    if word in EDA_SDF_PARSER_FUNCS:
        return EDA_SDF_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDA_SDF_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDA_SDF_PARSER_TOKEN.sub(_eda_sdf_parser_replace, text)
