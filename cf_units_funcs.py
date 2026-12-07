"""مولّد تلقائياً — مكتبة cf_units لـ APL.

مكتبة cf_units للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cf_units، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CF_UNITS_FUNCS = {
    "كف_ونيتس_إعداد_جلب_خيار": "cf_units.config.get_option",
    "كف_ونيتس_إعداد_جلب_كسمل_مسار": "cf_units.config.get_xml_path",
    "كف_ونيتس_اس_ونيت": "cf_units.as_unit",
    "كف_ونيتس_تاريخ_2_نوم": "cf_units.date2num",
    "كف_ونيتس_تيكس_تي_X_فيسيتور": "cf_units.tex.TeXVisitor",
    "كف_ونيتس_تيكس_تي_X_فيسيتور_جينيريك_فيسيت": "cf_units.tex.TeXVisitor.generic_visit",
    "كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_ديفيد": "cf_units.tex.TeXVisitor.visit_Divide",
    "كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_ريس": "cf_units.tex.TeXVisitor.visit_Raise",
    "كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_شيفت": "cf_units.tex.TeXVisitor.visit_Shift",
    "كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_مولتيبلي": "cf_units.tex.TeXVisitor.visit_Multiply",
    "كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_يدينتيفير": "cf_units.tex.TeXVisitor.visit_Identifier",
    "كف_ونيتس_تيكس_تيكس": "cf_units.tex.tex",
    "كف_ونيتس_ديكود_وقت": "cf_units.decode_time",
    "كف_ونيتس_سوبريس_يرورس": "cf_units.suppress_errors",
    "كف_ونيتس_ك_لغة": "cf_units.c_locale",
    "كف_ونيتس_نوم_2_بيدات": "cf_units.num2pydate",
    "كف_ونيتس_نوم_2_تاريخ": "cf_units.num2date",
    "كف_ونيتس_هل_فيرتيكال": "cf_units.is_vertical",
    "كف_ونيتس_هل_وقت": "cf_units.is_time",
    "كف_ونيتس_وتيل_ابروكس_يكوال": "cf_units.util.approx_equal",
    "كف_ونيتس_ونيت": "cf_units.Unit",
    "كف_ونيتس_ونيت_تاريخ_2_نوم": "cf_units.Unit.date2num",
    "كف_ونيتس_ونيت_تشانج_كاليندار": "cf_units.Unit.change_calendar",
    "كف_ونيتس_ونيت_تيتل": "cf_units.Unit.title",
    "كف_ونيتس_ونيت_روت": "cf_units.Unit.root",
    "كف_ونيتس_ونيت_سجل": "cf_units.Unit.log",
    "كف_ونيتس_ونيت_فورمات": "cf_units.Unit.format",
    "كف_ونيتس_ونيت_كونفيرت": "cf_units.Unit.convert",
    "كف_ونيتس_ونيت_نوم_2_بيدات": "cf_units.Unit.num2pydate",
    "كف_ونيتس_ونيت_نوم_2_تاريخ": "cf_units.Unit.num2date",
    "كف_ونيتس_ونيت_هل_ديمينسيونليس": "cf_units.Unit.is_dimensionless",
    "كف_ونيتس_ونيت_هل_فيرتيكال": "cf_units.Unit.is_vertical",
    "كف_ونيتس_ونيت_هل_كونفيرتيبل": "cf_units.Unit.is_convertible",
    "كف_ونيتس_ونيت_هل_لونج_وقت_ينتيرفال": "cf_units.Unit.is_long_time_interval",
    "كف_ونيتس_ونيت_هل_نو_ونيت": "cf_units.Unit.is_no_unit",
    "كف_ونيتس_ونيت_هل_ودونيتس": "cf_units.Unit.is_udunits",
    "كف_ونيتس_ونيت_هل_وقت": "cf_units.Unit.is_time",
    "كف_ونيتس_ونيت_هل_وقت_ريفيرينك": "cf_units.Unit.is_time_reference",
    "كف_ونيتس_ونيت_هل_ونكنون": "cf_units.Unit.is_unknown",
    "كف_ونيتس_ونيت_وفسيت_حسب_وقت": "cf_units.Unit.offset_by_time",
    "كف_ونيتس_ونيت_ينفيرت": "cf_units.Unit.invert",
    "كف_ونيتس_ينكود_تاريخ": "cf_units.encode_date",
    "كف_ونيتس_ينكود_كلوك": "cf_units.encode_clock",
    "كف_ونيتس_ينكود_وقت": "cf_units.encode_time",
}

CF_UNITS_CONSTS = {
    "كف_ونيتس_EPOCH": "cf_units.EPOCH",
    "كف_ونيتس_UT_ASCII": "cf_units.UT_ASCII",
    "كف_ونيتس_UT_ISO_8859_1": "cf_units.UT_ISO_8859_1",
    "كف_ونيتس_UT_NAMES": "cf_units.UT_NAMES",
    "كف_ونيتس_UT_UTF8": "cf_units.UT_UTF8",
    "كف_ونيتس_UT_ديفينيتيون": "cf_units.UT_DEFINITION",
    "كف_ونيتس_UT_لاتين1": "cf_units.UT_LATIN1",
    "كف_ونيتس_كاليندار_360_DAY": "cf_units.CALENDAR_360_DAY",
    "كف_ونيتس_كاليندار_365_DAY": "cf_units.CALENDAR_365_DAY",
    "كف_ونيتس_كاليندار_366_DAY": "cf_units.CALENDAR_366_DAY",
    "كف_ونيتس_كاليندار_ALL_LEAP": "cf_units.CALENDAR_ALL_LEAP",
    "كف_ونيتس_كاليندار_NO_LEAP": "cf_units.CALENDAR_NO_LEAP",
    "كف_ونيتس_كاليندار_بروليبتيك_جريجوريان": "cf_units.CALENDAR_PROLEPTIC_GREGORIAN",
    "كف_ونيتس_كاليندار_جريجوريان": "cf_units.CALENDAR_GREGORIAN",
    "كف_ونيتس_كاليندار_جوليان": "cf_units.CALENDAR_JULIAN",
    "كف_ونيتس_كاليندار_ستاندارد": "cf_units.CALENDAR_STANDARD",
}

IMPORT_MODULES = ['cf_units', 'cf_units.config', 'cf_units.tex', 'cf_units.util']
IMPORT_CHECK = r"(?<![\w.])(?:cf_units)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CF_UNITS_HELP = [
    "# cf_units - مكتبة cf_units للغة APL",
]

_CF_UNITS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cf_units_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CF_UNITS_CONSTS:
        return CF_UNITS_CONSTS[word]
    if word in CF_UNITS_FUNCS:
        return CF_UNITS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CF_UNITS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CF_UNITS_TOKEN.sub(_cf_units_replace, text)
