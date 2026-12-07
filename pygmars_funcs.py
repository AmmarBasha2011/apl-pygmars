"""مولّد تلقائياً — مكتبة pygmars لـ APL.

مكتبة pygmars للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygmars، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGMARS_FUNCS = {
    "بيجمارس_اس_توكين_لابيل": "pygmars.as_token_label",
    "بيجمارس_بارس_بارس_نص": "pygmars.parse.ParseString",
    "بيجمارس_بارس_بارس_نص_إلى_تري": "pygmars.parse.ParseString.to_tree",
    "بيجمارس_بارس_بارس_نص_ابلي_ترانسفورم": "pygmars.parse.ParseString.apply_transform",
    "بيجمارس_بارس_بارس_نص_فاليدات": "pygmars.parse.ParseString.validate",
    "بيجمارس_بارس_بارس_نص_هل_فاليد": "pygmars.parse.ParseString.is_valid",
    "بيجمارس_بارس_بارسير": "pygmars.parse.Parser",
    "بيجمارس_بارس_بارسير_بارس": "pygmars.parse.Parser.parse",
    "بيجمارس_بارس_رول": "pygmars.parse.Rule",
    "بيجمارس_بارس_رول_بارس": "pygmars.parse.Rule.parse",
    "بيجمارس_بارس_رول_فاليدات": "pygmars.parse.Rule.validate",
    "بيجمارس_بارس_رول_فروم_جرامار": "pygmars.parse.Rule.from_grammar",
    "بيجمارس_بارس_رول_فروم_نص": "pygmars.parse.Rule.from_string",
    "بيجمارس_بارس_لابيل_باتيرن_إلى_ريجيكس": "pygmars.parse.label_pattern_to_regex",
    "بيجمارس_بارس_يملك_بالانسيد_نون_نيستيد_كورلي_براسيس": "pygmars.parse.has_balanced_non_nested_curly_braces",
    "بيجمارس_تري_تري": "pygmars.tree.Tree",
    "بيجمارس_تري_تري_برينت": "pygmars.tree.Tree.pprint",
    "بيجمارس_تري_تري_بفورمات": "pygmars.tree.Tree.pformat",
    "بيجمارس_تري_تري_فروم_نص": "pygmars.tree.Tree.from_string",
    "بيجمارس_تري_تري_ليفيس": "pygmars.tree.Tree.leaves",
    "بيجمارس_توكين": "pygmars.Token",
    "بيجمارس_توكين_إلى_قاموس": "pygmars.Token.to_dict",
    "بيجمارس_توكين_فروم_أسطر": "pygmars.Token.from_lines",
    "بيجمارس_توكين_فروم_بيجمينتس_توكينس": "pygmars.Token.from_pygments_tokens",
    "بيجمارس_توكين_فروم_قيمة_لابيل_توبليس": "pygmars.Token.from_value_label_tuples",
    "بيجمارس_توكين_فروم_نص": "pygmars.Token.from_string",
    "بيجمارس_توكين_فروم_نومبيريد_أسطر": "pygmars.Token.from_numbered_lines",
    "بيجمارس_كونفيرت_بيجمينتس_توكين_إلى_لابيل": "pygmars.convert_pygments_token_to_label",
    "بيجمارس_ليكس_ليكسير": "pygmars.lex.Lexer",
    "بيجمارس_ليكس_ليكسير_توكينيز": "pygmars.lex.Lexer.tokenize",
    "بيجمارس_ليكس_ليكسير_ليكس_توكينس": "pygmars.lex.Lexer.lex_tokens",
    "بيجمارس_ليكس_ليكسير_ليكس_سترينجس": "pygmars.lex.Lexer.lex_strings",
    "بيجمارس_ليكس_ليكسير_ليكس_نص": "pygmars.lex.Lexer.lex_string",
    "بيجمارس_ليكس_ينفاليد_ليكسير_ماتشير": "pygmars.lex.InvalidLexerMatcher",
}

PYGMARS_CONSTS = {
    "بيجمارس_بارس_بارس_نص_LABEL": "pygmars.parse.ParseString.LABEL",
    "بيجمارس_بارس_بارس_نص_LABEL_CHARS": "pygmars.parse.ParseString.LABEL_CHARS",
}

IMPORT_MODULES = ['pygmars', 'pygmars.lex', 'pygmars.parse', 'pygmars.tree']
IMPORT_CHECK = r"(?<![\w.])(?:pygmars)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGMARS_HELP = [
    "# pygmars - مكتبة pygmars للغة APL",
]

_PYGMARS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygmars_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGMARS_CONSTS:
        return PYGMARS_CONSTS[word]
    if word in PYGMARS_FUNCS:
        return PYGMARS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGMARS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGMARS_TOKEN.sub(_pygmars_replace, text)
