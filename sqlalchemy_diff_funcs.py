"""مولّد تلقائياً — مكتبة sqlalchemy_diff لـ APL.

مكتبة sqlalchemydiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemydiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_DIFF_FUNCS = {
    "سقلالتشيميديف_اب_فيرسيون": "sqlalchemydiff.app_version",
    "سقلالتشيميديف_كومبارير_كومبار_نتيجة": "sqlalchemydiff.comparer.CompareResult",
    "سقلالتشيميديف_كومبارير_كومبار_نتيجة_فرّغ_نتيجة": "sqlalchemydiff.comparer.CompareResult.dump_result",
    "سقلالتشيميديف_كومبارير_كومبار_نتيجة_فرّغ_يرورس": "sqlalchemydiff.comparer.CompareResult.dump_errors",
    "سقلالتشيميديف_كومبارير_كومبارير": "sqlalchemydiff.comparer.Comparer",
    "سقلالتشيميديف_كومبارير_كومبارير_فروم_بارامس": "sqlalchemydiff.comparer.Comparer.from_params",
    "سقلالتشيميديف_كومبارير_كومبارير_كومبار": "sqlalchemydiff.comparer.Comparer.compare",
    "سقلالتشيميديف_كونيكتيون_DB_كونيكتيون_فاكتوري": "sqlalchemydiff.connection.DBConnectionFactory",
    "سقلالتشيميديف_كونيكتيون_DB_كونيكتيون_فاكتوري_إنشاء_ينجين": "sqlalchemydiff.connection.DBConnectionFactory.create_engine",
    "سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور": "sqlalchemydiff.inspection.base.BaseInspector",
    "سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور_ديف": "sqlalchemydiff.inspection.base.BaseInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور_ميتا": "sqlalchemydiff.inspection.base.BaseInspectorMeta",
    "سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.base.BaseInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ميكسينس_ديف_ميكسين": "sqlalchemydiff.inspection.mixins.DiffMixin",
    "سقلالتشيميديف_ينسبيكتيون_يجنور_تابل_يجنور_سبيك": "sqlalchemydiff.inspection.ignore.TableIgnoreSpec",
    "سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_سبيك_فاكتوري": "sqlalchemydiff.inspection.ignore.IgnoreSpecFactory",
    "سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_سبيك_فاكتوري_إنشاء_سبيكس": "sqlalchemydiff.inspection.ignore.IgnoreSpecFactory.create_specs",
    "سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_كلاوسيس": "sqlalchemydiff.inspection.ignore.IgnoreClauses",
    "سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_كلاوسيس_هل_كلاوس": "sqlalchemydiff.inspection.ignore.IgnoreClauses.is_clause",
    "سقلالتشيميديف_ينسبيكتيون_يجنور_ينوم_يجنور_سبيك": "sqlalchemydiff.inspection.ignore.EnumIgnoreSpec",
    "سقلالتشيميديف_ينسبيكتيون_يكسيبتيونس_سقلالتشيميديف_استثناء": "sqlalchemydiff.inspection.exceptions.SqlalchemydiffException",
    "سقلالتشيميديف_ينسبيكتيون_يكسيبتيونس_ونكنون_ينسبيكتور": "sqlalchemydiff.inspection.exceptions.UnknownInspector",
    "سقلالتشيميديف_ينسبيكتيون_يكسيبتيونس_ينسبيكتور_نوت_سوبورتيد": "sqlalchemydiff.inspection.exceptions.InspectorNotSupported",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_بريماري_مفاتيح_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.PrimaryKeysInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_بريماري_مفاتيح_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.PrimaryKeysInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_بريماري_مفاتيح_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.PrimaryKeysInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تابليس_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.TablesInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تابليس_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.TablesInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تابليس_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.TablesInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تشيك_كونسترينتس_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.CheckConstraintsInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تشيك_كونسترينتس_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.CheckConstraintsInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تشيك_كونسترينتس_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.CheckConstraintsInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فريد_كونسترينتس_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.UniqueConstraintsInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فريد_كونسترينتس_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.UniqueConstraintsInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فريد_كونسترينتس_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.UniqueConstraintsInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فوريجن_مفاتيح_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.ForeignKeysInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فوريجن_مفاتيح_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.ForeignKeysInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فوريجن_مفاتيح_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.ForeignKeysInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_كولومنس_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.ColumnsInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_كولومنس_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.ColumnsInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_كولومنس_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.ColumnsInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينديكسيس_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.IndexesInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينديكسيس_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.IndexesInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينديكسيس_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.IndexesInspector.inspect",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينومس_ينسبيكتور": "sqlalchemydiff.inspection.inspectors.EnumsInspector",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينومس_ينسبيكتور_ديف": "sqlalchemydiff.inspection.inspectors.EnumsInspector.diff",
    "سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينومس_ينسبيكتور_ينسبيكت": "sqlalchemydiff.inspection.inspectors.EnumsInspector.inspect",
}

SQLALCHEMY_DIFF_CONSTS = {
}

IMPORT_MODULES = ['sqlalchemydiff', 'sqlalchemydiff.comparer', 'sqlalchemydiff.connection', 'sqlalchemydiff.inspection.base', 'sqlalchemydiff.inspection.exceptions', 'sqlalchemydiff.inspection.ignore', 'sqlalchemydiff.inspection.inspectors', 'sqlalchemydiff.inspection.mixins']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemydiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_DIFF_HELP = [
    "# sqlalchemy_diff - مكتبة sqlalchemydiff للغة APL",
]

_SQLALCHEMY_DIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_diff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_DIFF_CONSTS:
        return SQLALCHEMY_DIFF_CONSTS[word]
    if word in SQLALCHEMY_DIFF_FUNCS:
        return SQLALCHEMY_DIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_DIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_DIFF_TOKEN.sub(_sqlalchemy_diff_replace, text)
