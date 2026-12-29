Last updated: 2026-12-07

# مكتبة cf_units للغة APL

مكتبة cf_units للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cf_units`.

## التثبيت

```
عمار مكتبة تحميل cf_units
```

أو من داخل مشروعك:

```apl
استورد cf_units
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cf_units`، فلازم تكون متسطبة:

```
pip install cf-units
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 44، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كف_ونيتس_إعداد_جلب_خيار` | `cf_units.config.get_option` | دالة |
| `كف_ونيتس_إعداد_جلب_كسمل_مسار` | `cf_units.config.get_xml_path` | دالة |
| `كف_ونيتس_اس_ونيت` | `cf_units.as_unit` | دالة |
| `كف_ونيتس_تاريخ_2_نوم` | `cf_units.date2num` | دالة |
| `كف_ونيتس_تيكس_تي_X_فيسيتور` | `cf_units.tex.TeXVisitor` | دالة |
| `كف_ونيتس_تيكس_تي_X_فيسيتور_جينيريك_فيسيت` | `cf_units.tex.TeXVisitor.generic_visit` | دالة |
| `كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_ديفيد` | `cf_units.tex.TeXVisitor.visit_Divide` | دالة |
| `كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_ريس` | `cf_units.tex.TeXVisitor.visit_Raise` | دالة |
| `كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_شيفت` | `cf_units.tex.TeXVisitor.visit_Shift` | دالة |
| `كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_مولتيبلي` | `cf_units.tex.TeXVisitor.visit_Multiply` | دالة |
| `كف_ونيتس_تيكس_تي_X_فيسيتور_فيسيت_يدينتيفير` | `cf_units.tex.TeXVisitor.visit_Identifier` | دالة |
| `كف_ونيتس_تيكس_تيكس` | `cf_units.tex.tex` | دالة |
| `كف_ونيتس_ديكود_وقت` | `cf_units.decode_time` | دالة |
| `كف_ونيتس_سوبريس_يرورس` | `cf_units.suppress_errors` | دالة |
| `كف_ونيتس_ك_لغة` | `cf_units.c_locale` | دالة |
| `كف_ونيتس_نوم_2_بيدات` | `cf_units.num2pydate` | دالة |
| `كف_ونيتس_نوم_2_تاريخ` | `cf_units.num2date` | دالة |
| `كف_ونيتس_هل_فيرتيكال` | `cf_units.is_vertical` | دالة |
| `كف_ونيتس_هل_وقت` | `cf_units.is_time` | دالة |
| `كف_ونيتس_وتيل_ابروكس_يكوال` | `cf_units.util.approx_equal` | دالة |
| `كف_ونيتس_ونيت` | `cf_units.Unit` | دالة |
| `كف_ونيتس_ونيت_تاريخ_2_نوم` | `cf_units.Unit.date2num` | دالة |
| `كف_ونيتس_ونيت_تشانج_كاليندار` | `cf_units.Unit.change_calendar` | دالة |
| `كف_ونيتس_ونيت_تيتل` | `cf_units.Unit.title` | دالة |
| `كف_ونيتس_ونيت_روت` | `cf_units.Unit.root` | دالة |
| `كف_ونيتس_ونيت_سجل` | `cf_units.Unit.log` | دالة |
| `كف_ونيتس_ونيت_فورمات` | `cf_units.Unit.format` | دالة |
| `كف_ونيتس_ونيت_كونفيرت` | `cf_units.Unit.convert` | دالة |
| `كف_ونيتس_ونيت_نوم_2_بيدات` | `cf_units.Unit.num2pydate` | دالة |
| `كف_ونيتس_ونيت_نوم_2_تاريخ` | `cf_units.Unit.num2date` | دالة |
| `كف_ونيتس_ونيت_هل_ديمينسيونليس` | `cf_units.Unit.is_dimensionless` | دالة |
| `كف_ونيتس_ونيت_هل_فيرتيكال` | `cf_units.Unit.is_vertical` | دالة |
| `كف_ونيتس_ونيت_هل_كونفيرتيبل` | `cf_units.Unit.is_convertible` | دالة |
| `كف_ونيتس_ونيت_هل_لونج_وقت_ينتيرفال` | `cf_units.Unit.is_long_time_interval` | دالة |
| `كف_ونيتس_ونيت_هل_نو_ونيت` | `cf_units.Unit.is_no_unit` | دالة |
| `كف_ونيتس_ونيت_هل_ودونيتس` | `cf_units.Unit.is_udunits` | دالة |
| `كف_ونيتس_ونيت_هل_وقت` | `cf_units.Unit.is_time` | دالة |
| `كف_ونيتس_ونيت_هل_وقت_ريفيرينك` | `cf_units.Unit.is_time_reference` | دالة |
| `كف_ونيتس_ونيت_هل_ونكنون` | `cf_units.Unit.is_unknown` | دالة |
| `كف_ونيتس_ونيت_وفسيت_حسب_وقت` | `cf_units.Unit.offset_by_time` | دالة |
| `كف_ونيتس_ونيت_ينفيرت` | `cf_units.Unit.invert` | دالة |
| `كف_ونيتس_ينكود_تاريخ` | `cf_units.encode_date` | دالة |
| `كف_ونيتس_ينكود_كلوك` | `cf_units.encode_clock` | دالة |
| `كف_ونيتس_ينكود_وقت` | `cf_units.encode_time` | دالة |
| `كف_ونيتس_EPOCH` | `cf_units.EPOCH` | ثابت |
| `كف_ونيتس_UT_ASCII` | `cf_units.UT_ASCII` | ثابت |
| `كف_ونيتس_UT_ISO_8859_1` | `cf_units.UT_ISO_8859_1` | ثابت |
| `كف_ونيتس_UT_NAMES` | `cf_units.UT_NAMES` | ثابت |
| `كف_ونيتس_UT_UTF8` | `cf_units.UT_UTF8` | ثابت |
| `كف_ونيتس_UT_ديفينيتيون` | `cf_units.UT_DEFINITION` | ثابت |
| `كف_ونيتس_UT_لاتين1` | `cf_units.UT_LATIN1` | ثابت |
| `كف_ونيتس_كاليندار_360_DAY` | `cf_units.CALENDAR_360_DAY` | ثابت |
| `كف_ونيتس_كاليندار_365_DAY` | `cf_units.CALENDAR_365_DAY` | ثابت |
| `كف_ونيتس_كاليندار_366_DAY` | `cf_units.CALENDAR_366_DAY` | ثابت |
| `كف_ونيتس_كاليندار_ALL_LEAP` | `cf_units.CALENDAR_ALL_LEAP` | ثابت |
| `كف_ونيتس_كاليندار_NO_LEAP` | `cf_units.CALENDAR_NO_LEAP` | ثابت |
| `كف_ونيتس_كاليندار_بروليبتيك_جريجوريان` | `cf_units.CALENDAR_PROLEPTIC_GREGORIAN` | ثابت |
| `كف_ونيتس_كاليندار_جريجوريان` | `cf_units.CALENDAR_GREGORIAN` | ثابت |
| `كف_ونيتس_كاليندار_جوليان` | `cf_units.CALENDAR_JULIAN` | ثابت |
| `كف_ونيتس_كاليندار_ستاندارد` | `cf_units.CALENDAR_STANDARD` | ثابت |
