"""مولّد تلقائياً — مكتبة ijson لـ APL.

قراءة JSON متدفقة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ijson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IJSON_FUNCS = {
    "آي_جيسون_ادابتيرس_تكرار_ريدير": "ijson.adapters.IterReader",
    "آي_جيسون_ادابتيرس_تكرار_ريدير_اقرأ": "ijson.adapters.IterReader.read",
    "آي_جيسون_ادابتيرس_فروم_تكرار": "ijson.adapters.from_iter",
    "آي_جيسون_ادابتيرس_يتير_ريدير": "ijson.adapters.AiterReader",
    "آي_جيسون_ادابتيرس_يتير_ريدير_اقرأ": "ijson.adapters.AiterReader.read",
    "آي_جيسون_باكيندس_YAJL_يمبورت_خطأ": "ijson.backends.YAJLImportError",
    "آي_جيسون_باكيندس_بيثون_بارس_قيمة": "ijson.backends.python.parse_value",
    "آي_جيسون_باكيندس_بيثون_بارس_نص": "ijson.backends.python.parse_string",
    "آي_جيسون_باكيندس_بيثون_باسيك_بارس_باسيكورو": "ijson.backends.python.basic_parse_basecoro",
    "آي_جيسون_باكيندس_بيثون_ليكسير": "ijson.backends.python.Lexer",
    "آي_جيسون_باكيندس_بيثون_وتف_8_ينكودير": "ijson.backends.python.utf8_encoder",
    "آي_جيسون_باكيندس_بيثون_ونيكسبيكتيد_سيمبول": "ijson.backends.python.UnexpectedSymbol",
    "آي_جيسون_باكيندس_جد_ياجل_كتيبيس": "ijson.backends.find_yajl_ctypes",
    "آي_جيسون_باكيندس_جد_ياجل_كفي": "ijson.backends.find_yajl_cffi",
    "آي_جيسون_باكيندس_جلب_ياجل_فيرسيون": "ijson.backends.get_yajl_version",
    "آي_جيسون_باكيندس_ريكوير_فيرسيون": "ijson.backends.require_version",
    "آي_جيسون_باكيندس_ياجل_2_باسيك_بارس_باسيكورو": "ijson.backends.yajl2.basic_parse_basecoro",
    "آي_جيسون_باكيندس_ياجل_2_ك_بارس_اسينك": "ijson.backends.yajl2_c.parse_async",
    "آي_جيسون_باكيندس_ياجل_2_ك_بارس_باسيكورو": "ijson.backends.yajl2_c.parse_basecoro",
    "آي_جيسون_باكيندس_ياجل_2_ك_بارس_جين": "ijson.backends.yajl2_c.parse_gen",
    "آي_جيسون_باكيندس_ياجل_2_ك_باسيك_بارس_اسينك": "ijson.backends.yajl2_c.basic_parse_async",
    "آي_جيسون_باكيندس_ياجل_2_ك_باسيك_بارس_باسيكورو": "ijson.backends.yajl2_c.basic_parse_basecoro",
    "آي_جيسون_باكيندس_ياجل_2_ك_باسيك_بارس_جين": "ijson.backends.yajl2_c.basic_parse_gen",
    "آي_جيسون_باكيندس_ياجل_2_ك_عناصر_اسينك": "ijson.backends.yajl2_c.items_async",
    "آي_جيسون_باكيندس_ياجل_2_ك_عناصر_باسيكورو": "ijson.backends.yajl2_c.items_basecoro",
    "آي_جيسون_باكيندس_ياجل_2_ك_عناصر_جين": "ijson.backends.yajl2_c.items_gen",
    "آي_جيسون_باكيندس_ياجل_2_ك_كفيتيمس_اسينك": "ijson.backends.yajl2_c.kvitems_async",
    "آي_جيسون_باكيندس_ياجل_2_ك_كفيتيمس_باسيكورو": "ijson.backends.yajl2_c.kvitems_basecoro",
    "آي_جيسون_باكيندس_ياجل_2_ك_كفيتيمس_جين": "ijson.backends.yajl2_c.kvitems_gen",
    "آي_جيسون_باكيندس_ياجل_2_كفي_ألحق_يفينت_إلى_كتكس": "ijson.backends.yajl2_cffi.append_event_to_ctx",
    "آي_جيسون_باكيندس_ياجل_2_كفي_باسيك_بارس_باسيكورو": "ijson.backends.yajl2_cffi.basic_parse_basecoro",
    "آي_جيسون_باكيندس_ياجل_2_كفي_كونتينير": "ijson.backends.yajl2_cffi.Container",
    "آي_جيسون_باكيندس_ياجل_2_كفي_ياجل_بارس": "ijson.backends.yajl2_cffi.yajl_parse",
    "آي_جيسون_باكيندس_ياجل_2_كفي_ياجل_ينيت": "ijson.backends.yajl2_cffi.yajl_init",
    "آي_جيسون_بينتشمارك_إحصاءات": "ijson.benchmark.stats",
    "آي_جيسون_بينتشمارك_اسينك_ريدير": "ijson.benchmark.AsyncReader",
    "آي_جيسون_بينتشمارك_اسينك_ريدير_أغلق": "ijson.benchmark.AsyncReader.close",
    "آي_جيسون_بينتشمارك_اسينك_ريدير_اقرأ": "ijson.benchmark.AsyncReader.read",
    "آي_جيسون_بينتشمارك_بارس_باكيندس": "ijson.benchmark.parse_backends",
    "آي_جيسون_بينتشمارك_بارس_بينتشماركس": "ijson.benchmark.parse_benchmarks",
    "آي_جيسون_بينتشمارك_بروجريس_ميساج": "ijson.benchmark.progress_message",
    "آي_جيسون_بينتشمارك_بيج_ديسيمال_وبجيكت": "ijson.benchmark.big_decimal_object",
    "آي_جيسون_بينتشمارك_بيج_صحيح_وبجيكت": "ijson.benchmark.big_int_object",
    "آي_جيسون_بينتشمارك_بيج_لونجستر_وبجيكت": "ijson.benchmark.big_longstr_object",
    "آي_جيسون_بينتشمارك_بيج_منطقي_وبجيكت": "ijson.benchmark.big_bool_object",
    "آي_جيسون_بينتشمارك_بيج_نص_وبجيكت": "ijson.benchmark.big_str_object",
    "آي_جيسون_بينتشمارك_بيج_نول_وبجيكت": "ijson.benchmark.big_null_object",
    "آي_جيسون_بينتشمارك_بينتشمارك": "ijson.benchmark.benchmark",
    "آي_جيسون_بينتشمارك_حمّل_باكيندس": "ijson.benchmark.load_backends",
    "آي_جيسون_بينتشمارك_شغّل_بينتشماركس": "ijson.benchmark.run_benchmarks",
    "آي_جيسون_بينتشمارك_لونج_قائمة": "ijson.benchmark.long_list",
    "آي_جيسون_بينتشمارك_مين": "ijson.benchmark.main",
    "آي_جيسون_بينتشمارك_وبجيكت_ويث_10_مفاتيح": "ijson.benchmark.object_with_10_keys",
    "آي_جيسون_بينتشمارك_وسيط": "ijson.benchmark.median",
    "آي_جيسون_بينتشمارك_يمبتي_ليستس": "ijson.benchmark.empty_lists",
    "آي_جيسون_بينتشمارك_يمبتي_وبجيكتس": "ijson.benchmark.empty_objects",
    "آي_جيسون_جلب_باكيند": "ijson.get_backend",
    "آي_جيسون_فرّغ_إلى_نص": "ijson.dump.to_string",
    "آي_جيسون_فرّغ_فرّغ": "ijson.dump.dump",
    "آي_جيسون_كومبات_بايتات_ريدير": "ijson.compat.bytes_reader",
    "آي_جيسون_كومبات_وتف_8_ريدير": "ijson.compat.utf8reader",
    "آي_جيسون_كومبات_وتف_8_ريدير_اقرأ": "ijson.compat.utf8reader.read",
    "آي_جيسون_كومون_JSON_خطأ": "ijson.common.JSONError",
    "آي_جيسون_كومون_بارس": "ijson.common.parse",
    "آي_جيسون_كومون_بارس_باسيكورو": "ijson.common.parse_basecoro",
    "آي_جيسون_كومون_باكيند_كابابيليتيس": "ijson.common.BackendCapabilities",
    "آي_جيسون_كومون_رقم": "ijson.common.number",
    "آي_جيسون_كومون_عناصر": "ijson.common.items",
    "آي_جيسون_كومون_عناصر_باسيكورو": "ijson.common.items_basecoro",
    "آي_جيسون_كومون_كفيتيمس": "ijson.common.kvitems",
    "آي_جيسون_كومون_كفيتيمس_باسيكورو": "ijson.common.kvitems_basecoro",
    "آي_جيسون_كومون_ملف_ساورك": "ijson.common.file_source",
    "آي_جيسون_كومون_وبجيكت_بويلدير": "ijson.common.ObjectBuilder",
    "آي_جيسون_كومون_وبجيكت_بويلدير_يفينت": "ijson.common.ObjectBuilder.event",
    "آي_جيسون_كومون_يس_اسينك_ملف": "ijson.common.is_async_file",
    "آي_جيسون_كومون_يس_اويتابليفونكتيون": "ijson.common.is_awaitablefunction",
    "آي_جيسون_كومون_يس_ملف": "ijson.common.is_file",
    "آي_جيسون_كومون_يس_يتيرابل": "ijson.common.is_iterable",
    "آي_جيسون_كومون_ينتيجير_ور_ديسيمال": "ijson.common.integer_or_decimal",
    "آي_جيسون_كومون_ينتيجير_ور_عشري": "ijson.common.integer_or_float",
    "آي_جيسون_كومون_ينريتش_باكيند": "ijson.common.enrich_backend",
    "آي_جيسون_كومون_ينكومبليت_JSON_خطأ": "ijson.common.IncompleteJSONError",
    "آي_جيسون_وتيلس_35_اسينك_يتيرابل": "ijson.utils35.async_iterable",
    "آي_جيسون_وتيلس_35_سيندابل_ديكوي": "ijson.utils35.sendable_deque",
    "آي_جيسون_وتيلس_35_سيندابل_ديكوي_سيند": "ijson.utils35.sendable_deque.send",
    "آي_جيسون_وتيلس_35_وتف_8_ريدير_اسينك": "ijson.utils35.utf8reader_async",
    "آي_جيسون_وتيلس_35_وتف_8_ريدير_اسينك_اقرأ": "ijson.utils35.utf8reader_async.read",
    "آي_جيسون_وتيلس_سلسلة": "ijson.utils.chain",
    "آي_جيسون_وتيلس_سيندابل_قائمة": "ijson.utils.sendable_list",
    "آي_جيسون_وتيلس_سيندابل_قائمة_سيند": "ijson.utils.sendable_list.send",
    "آي_جيسون_وتيلس_كوراوتين": "ijson.utils.coroutine",
    "آي_جيسون_وتيلس_كوروس_2_جين": "ijson.utils.coros2gen",
}

IJSON_CONSTS = {
    "آي_جيسون_باكيندس_ياجل_2_YAJL_ALLOW_كومينتس": "ijson.backends.yajl2.YAJL_ALLOW_COMMENTS",
    "آي_جيسون_باكيندس_ياجل_2_YAJL_مولتيبل_قيم": "ijson.backends.yajl2.YAJL_MULTIPLE_VALUES",
    "آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_ALLOW_كومينتس": "ijson.backends.yajl2_cffi.YAJL_ALLOW_COMMENTS",
    "آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_ERROR": "ijson.backends.yajl2_cffi.YAJL_ERROR",
    "آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_OK": "ijson.backends.yajl2_cffi.YAJL_OK",
    "آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_كانسيليد": "ijson.backends.yajl2_cffi.YAJL_CANCELLED",
    "آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_مولتيبل_قيم": "ijson.backends.yajl2_cffi.YAJL_MULTIPLE_VALUES",
    "آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_ينسوفيسينت_DATA": "ijson.backends.yajl2_cffi.YAJL_INSUFFICIENT_DATA",
}

IMPORT_MODULES = ['ijson', 'ijson.adapters', 'ijson.backends', 'ijson.backends.python', 'ijson.backends.yajl2', 'ijson.backends.yajl2_c', 'ijson.backends.yajl2_cffi', 'ijson.benchmark', 'ijson.common', 'ijson.compat', 'ijson.dump', 'ijson.utils', 'ijson.utils35']
IMPORT_CHECK = r"(?<![\w.])(?:ijson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IJSON_HELP = [
    "# ijson - قراءة JSON متدفقة",
]

_IJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ijson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IJSON_CONSTS:
        return IJSON_CONSTS[word]
    if word in IJSON_FUNCS:
        return IJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IJSON_TOKEN.sub(_ijson_replace, text)
