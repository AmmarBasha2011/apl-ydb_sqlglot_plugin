"""مولّد تلقائياً — مكتبة ydb_sqlglot_plugin لـ APL.

مكتبة ydb_sqlglot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ydb_sqlglot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YDB_SQLGLOT_PLUGIN_FUNCS = {
    "يدب_سقلجلوت_يدب_YDB": "ydb_sqlglot.ydb.YDB",
    "يدب_سقلجلوت_يدب_ابلي_الياس_إلى_سيليكت_فروم_تابل": "ydb_sqlglot.ydb.apply_alias_to_select_from_table",
    "يدب_سقلجلوت_يدب_اسوم_وردير_حسب": "ydb_sqlglot.ydb.AssumeOrderBy",
    "يدب_سقلجلوت_يدب_تابل_ناميس_إلى_لوير_كاس": "ydb_sqlglot.ydb.table_names_to_lower_case",
    "يدب_سقلجلوت_يدب_رينام_فونك_نوت_نورماليز": "ydb_sqlglot.ydb.rename_func_not_normalize",
    "يدب_سقلجلوت_يدب_سطّح_حسب": "ydb_sqlglot.ydb.FlattenBy",
    "يدب_سقلجلوت_يدب_سطّح_كولومنس": "ydb_sqlglot.ydb.FlattenColumns",
    "يدب_سقلجلوت_يدب_ماك_دب_اسم_لوير": "ydb_sqlglot.ydb.make_db_name_lower",
    "يدب_سقلجلوت_يدب_يدب_بوستفيكس_استدعاء": "ydb_sqlglot.ydb.YdbPostfixCall",
    "يدب_سقلجلوت_يدب_يدب_بيتويس_روت_يسار": "ydb_sqlglot.ydb.YdbBitwiseRotLeft",
    "يدب_سقلجلوت_يدب_يدب_بيتويس_روت_يمين": "ydb_sqlglot.ydb.YdbBitwiseRotRight",
    "يدب_سقلجلوت_يدب_يدب_جسون_باسينج_عنصر": "ydb_sqlglot.ydb.YdbJsonPassingItem",
    "يدب_سقلجلوت_يدب_يدب_جسون_قيمة": "ydb_sqlglot.ydb.YdbJsonValue",
    "يدب_سقلجلوت_يدب_يدب_جسون_كويري": "ydb_sqlglot.ydb.YdbJsonQuery",
    "يدب_سقلجلوت_يدب_يدب_جسون_يكسيستس": "ydb_sqlglot.ydb.YdbJsonExists",
    "يدب_سقلجلوت_يدب_يدب_حدّث_عند": "ydb_sqlglot.ydb.YdbUpdateOn",
    "يدب_سقلجلوت_يدب_يدب_ستروكت_ليتيرال": "ydb_sqlglot.ydb.YdbStructLiteral",
    "يدب_سقلجلوت_يدب_يدب_سيكونداري_فهرس": "ydb_sqlglot.ydb.YdbSecondaryIndex",
    "يدب_سقلجلوت_يدب_يدب_صف": "ydb_sqlglot.ydb.YdbTuple",
    "يدب_سقلجلوت_يدب_يدب_عند_نص": "ydb_sqlglot.ydb.YdbAtString",
    "يدب_سقلجلوت_يدب_يدب_كولومن_فاميلي": "ydb_sqlglot.ydb.YdbColumnFamily",
    "يدب_سقلجلوت_يدب_يدب_كولومن_فاميلي_كونسترينت": "ydb_sqlglot.ydb.YdbColumnFamilyConstraint",
    "يدب_سقلجلوت_يدب_يدب_لامبدا_بلوك": "ydb_sqlglot.ydb.YdbLambdaBlock",
    "يدب_سقلجلوت_يدب_يدب_مدة_حياة_اكتيون": "ydb_sqlglot.ydb.YdbTtlAction",
    "يدب_سقلجلوت_يدب_يدب_مدة_حياة_بروبيرتي": "ydb_sqlglot.ydb.YdbTtlProperty",
    "يدب_سقلجلوت_يدب_يدب_ناميد_صف_اسيجن": "ydb_sqlglot.ydb.YdbNamedTupleAssign",
}

YDB_SQLGLOT_PLUGIN_CONSTS = {
    "يدب_سقلجلوت_فيرسيون": "ydb_sqlglot.VERSION",
    "يدب_سقلجلوت_فيرسيون_فيرسيون": "ydb_sqlglot.version.VERSION",
    "يدب_سقلجلوت_يدب_YDB_BYTE_سترينجس_سوبورت_يسكابيد_سيكوينسيس": "ydb_sqlglot.ydb.YDB.BYTE_STRINGS_SUPPORT_ESCAPED_SEQUENCES",
    "يدب_سقلجلوت_يدب_YDB_DATE_فورمات": "ydb_sqlglot.ydb.YDB.DATE_FORMAT",
    "يدب_سقلجلوت_يدب_YDB_QUOTE_END": "ydb_sqlglot.ydb.YDB.QUOTE_END",
    "يدب_سقلجلوت_يدب_YDB_QUOTE_START": "ydb_sqlglot.ydb.YDB.QUOTE_START",
    "يدب_سقلجلوت_يدب_YDB_SAFE_ديفيسيون": "ydb_sqlglot.ydb.YDB.SAFE_DIVISION",
    "يدب_سقلجلوت_يدب_YDB_TIME_فورمات": "ydb_sqlglot.ydb.YDB.TIME_FORMAT",
    "يدب_سقلجلوت_يدب_YDB_سترينجس_سوبورت_يسكابيد_سيكوينسيس": "ydb_sqlglot.ydb.YDB.STRINGS_SUPPORT_ESCAPED_SEQUENCES",
    "يدب_سقلجلوت_يدب_YDB_سوبورتس_كولومن_JOIN_MARKS": "ydb_sqlglot.ydb.YDB.SUPPORTS_COLUMN_JOIN_MARKS",
    "يدب_سقلجلوت_يدب_YDB_نورماليز_فونكتيونس": "ydb_sqlglot.ydb.YDB.NORMALIZE_FUNCTIONS",
    "يدب_سقلجلوت_يدب_YDB_يدينتيفير_END": "ydb_sqlglot.ydb.YDB.IDENTIFIER_END",
    "يدب_سقلجلوت_يدب_YDB_يدينتيفير_START": "ydb_sqlglot.ydb.YDB.IDENTIFIER_START",
    "يدب_سقلجلوت_يدب_YDB_ينيتكاب_سوبورتس_كوستوم_ديليميتيرس": "ydb_sqlglot.ydb.YDB.INITCAP_SUPPORTS_CUSTOM_DELIMITERS",
}

IMPORT_MODULES = ['ydb_sqlglot', 'ydb_sqlglot.version', 'ydb_sqlglot.ydb']
IMPORT_CHECK = r"(?<![\w.])(?:ydb_sqlglot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YDB_SQLGLOT_PLUGIN_HELP = [
    "# ydb_sqlglot_plugin - مكتبة ydb_sqlglot للغة APL",
]

_YDB_SQLGLOT_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ydb_sqlglot_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YDB_SQLGLOT_PLUGIN_CONSTS:
        return YDB_SQLGLOT_PLUGIN_CONSTS[word]
    if word in YDB_SQLGLOT_PLUGIN_FUNCS:
        return YDB_SQLGLOT_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YDB_SQLGLOT_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YDB_SQLGLOT_PLUGIN_TOKEN.sub(_ydb_sqlglot_plugin_replace, text)
