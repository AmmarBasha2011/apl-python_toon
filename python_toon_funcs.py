"""مولّد تلقائياً — مكتبة python_toon لـ APL.

مكتبة toon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_TOON_FUNCS = {
    "تون_أنواع_ديكود_خيارات": "toon.types.DecodeOptions",
    "تون_أنواع_ريسولفيد_ينكود_خيارات": "toon.types.ResolvedEncodeOptions",
    "تون_أنواع_ينكود_خيارات": "toon.types.EncodeOptions",
    "تون_بريميتيفيس_تشيك_سكالار_قيم": "toon.primitives.check_scalar_values",
    "تون_بريميتيفيس_فورمات_رقم": "toon.primitives.format_number",
    "تون_بريميتيفيس_فورمات_فيلدس": "toon.primitives.format_fields",
    "تون_بريميتيفيس_فورمات_هيدير": "toon.primitives.format_header",
    "تون_بريميتيفيس_هل_ساف_ونكوتيد": "toon.primitives.is_safe_unquoted",
    "تون_بريميتيفيس_يسكاب_نص": "toon.primitives.escape_string",
    "تون_بريميتيفيس_ينكود_بريميتيف": "toon.primitives.encode_primitive",
    "تون_بريميتيفيس_ينكود_مفتاح": "toon.primitives.encode_key",
    "تون_بريميتيفيس_ينكود_نص_ليتيرال": "toon.primitives.encode_string_literal",
    "تون_ديكودير_تون_ديكود_خطأ": "toon.decoder.ToonDecodeError",
    "تون_ديكودير_ديكود": "toon.decoder.decode",
    "تون_ديكودير_سطر": "toon.decoder.Line",
    "تون_ديكودير_هيدير": "toon.decoder.Header",
    "تون_كلي_ديكود_تون_إلى_جسون": "toon.cli.decode_toon_to_json",
    "تون_كلي_مين": "toon.cli.main",
    "تون_كلي_ينكود_جسون_إلى_تون": "toon.cli.encode_json_to_toon",
    "تون_نورماليز_نورماليز_قيمة": "toon.normalize.normalize_value",
    "تون_نورماليز_هل_اري_من_اريس": "toon.normalize.is_array_of_arrays",
    "تون_نورماليز_هل_اري_من_بريميتيفيس": "toon.normalize.is_array_of_primitives",
    "تون_نورماليز_هل_اري_من_وبجيكتس": "toon.normalize.is_array_of_objects",
    "تون_نورماليز_هل_جسون_اري": "toon.normalize.is_json_array",
    "تون_نورماليز_هل_جسون_بريميتيف": "toon.normalize.is_json_primitive",
    "تون_نورماليز_هل_جسون_وبجيكت": "toon.normalize.is_json_object",
    "تون_وريتير_سطر_وريتير": "toon.writer.LineWriter",
    "تون_وريتير_سطر_وريتير_إلى_نص": "toon.writer.LineWriter.to_string",
    "تون_وريتير_سطر_وريتير_بوش": "toon.writer.LineWriter.push",
    "تون_وريتير_سطر_وريتير_مارك": "toon.writer.LineWriter.mark",
    "تون_وريتير_سطر_وريتير_هويست_إلى_قائمة_عنصر": "toon.writer.LineWriter.hoist_to_list_item",
    "تون_ينكودير_ريسولف_خيارات": "toon.encoder.resolve_options",
    "تون_ينكودير_ينكود": "toon.encoder.encode",
    "تون_ينكوديرس_تكرار_ليفيس": "toon.encoders.iter_leaves",
    "تون_ينكوديرس_ديتيكت_فيلدس": "toon.encoders.detect_fields",
    "تون_ينكوديرس_ديتيكت_كيد_فيلدس": "toon.encoders.detect_keyed_fields",
    "تون_ينكوديرس_ينكود_اري": "toon.encoders.encode_array",
    "تون_ينكوديرس_ينكود_رو": "toon.encoders.encode_row",
    "تون_ينكوديرس_ينكود_فيلد": "toon.encoders.encode_field",
    "تون_ينكوديرس_ينكود_قائمة_عنصر": "toon.encoders.encode_list_item",
    "تون_ينكوديرس_ينكود_قيمة": "toon.encoders.encode_value",
    "تون_ينكوديرس_ينكود_كيد_وبجيكت": "toon.encoders.encode_keyed_object",
    "تون_ينكوديرس_ينكود_وبجيكت_اس_قائمة_عنصر": "toon.encoders.encode_object_as_list_item",
    "تون_ينكوديرس_ينكود_وبجيكت_فيلدس": "toon.encoders.encode_object_fields",
}

PYTHON_TOON_CONSTS = {
    "تون_بريميتيفيس_CLOSE_BRACE": "toon.primitives.CLOSE_BRACE",
    "تون_بريميتيفيس_CLOSE_براكيت": "toon.primitives.CLOSE_BRACKET",
    "تون_بريميتيفيس_COLON": "toon.primitives.COLON",
    "تون_بريميتيفيس_COMMA": "toon.primitives.COMMA",
    "تون_بريميتيفيس_FALSE_ليتيرال": "toon.primitives.FALSE_LITERAL",
    "تون_بريميتيفيس_NULL_ليتيرال": "toon.primitives.NULL_LITERAL",
    "تون_بريميتيفيس_OPEN_BRACE": "toon.primitives.OPEN_BRACE",
    "تون_بريميتيفيس_OPEN_براكيت": "toon.primitives.OPEN_BRACKET",
    "تون_بريميتيفيس_TRUE_ليتيرال": "toon.primitives.TRUE_LITERAL",
    "تون_بريميتيفيس_باكسلاش": "toon.primitives.BACKSLASH",
    "تون_بريميتيفيس_داوبل_QUOTE": "toon.primitives.DOUBLE_QUOTE",
    "تون_ديكودير_COMMA": "toon.decoder.COMMA",
    "تون_ديكودير_FALSE_ليتيرال": "toon.decoder.FALSE_LITERAL",
    "تون_ديكودير_NULL_ليتيرال": "toon.decoder.NULL_LITERAL",
    "تون_ديكودير_PIPE": "toon.decoder.PIPE",
    "تون_ديكودير_TAB": "toon.decoder.TAB",
    "تون_ديكودير_TRUE_ليتيرال": "toon.decoder.TRUE_LITERAL",
    "تون_كونستانتس_CLOSE_BRACE": "toon.constants.CLOSE_BRACE",
    "تون_كونستانتس_CLOSE_براكيت": "toon.constants.CLOSE_BRACKET",
    "تون_كونستانتس_COLON": "toon.constants.COLON",
    "تون_كونستانتس_COMMA": "toon.constants.COMMA",
    "تون_كونستانتس_FALSE_ليتيرال": "toon.constants.FALSE_LITERAL",
    "تون_كونستانتس_LIST_ITEM_بريفيكس": "toon.constants.LIST_ITEM_PREFIX",
    "تون_كونستانتس_LIST_ITEM_ماركير": "toon.constants.LIST_ITEM_MARKER",
    "تون_كونستانتس_NULL_ليتيرال": "toon.constants.NULL_LITERAL",
    "تون_كونستانتس_OPEN_BRACE": "toon.constants.OPEN_BRACE",
    "تون_كونستانتس_OPEN_براكيت": "toon.constants.OPEN_BRACKET",
    "تون_كونستانتس_PIPE": "toon.constants.PIPE",
    "تون_كونستانتس_SPACE": "toon.constants.SPACE",
    "تون_كونستانتس_TAB": "toon.constants.TAB",
    "تون_كونستانتس_TRUE_ليتيرال": "toon.constants.TRUE_LITERAL",
    "تون_كونستانتس_افتراضي_ديليميتير": "toon.constants.DEFAULT_DELIMITER",
    "تون_كونستانتس_باكسلاش": "toon.constants.BACKSLASH",
    "تون_كونستانتس_داوبل_QUOTE": "toon.constants.DOUBLE_QUOTE",
    "تون_كونستانتس_كارياج_ريتورن": "toon.constants.CARRIAGE_RETURN",
    "تون_كونستانتس_نيولين": "toon.constants.NEWLINE",
    "تون_وريتير_LIST_ITEM_بريفيكس": "toon.writer.LIST_ITEM_PREFIX",
    "تون_ينكودير_افتراضي_ديليميتير": "toon.encoder.DEFAULT_DELIMITER",
    "تون_ينكوديرس_LIST_ITEM_بريفيكس": "toon.encoders.LIST_ITEM_PREFIX",
    "تون_ينكوديرس_LIST_ITEM_ماركير": "toon.encoders.LIST_ITEM_MARKER",
}

IMPORT_MODULES = ['toon', 'toon.cli', 'toon.constants', 'toon.decoder', 'toon.encoder', 'toon.encoders', 'toon.normalize', 'toon.primitives', 'toon.types', 'toon.writer']
IMPORT_CHECK = r"(?<![\w.])(?:toon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_TOON_HELP = [
    "# python_toon - مكتبة toon للغة APL",
]

_PYTHON_TOON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_toon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_TOON_CONSTS:
        return PYTHON_TOON_CONSTS[word]
    if word in PYTHON_TOON_FUNCS:
        return PYTHON_TOON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_TOON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_TOON_TOKEN.sub(_python_toon_replace, text)
