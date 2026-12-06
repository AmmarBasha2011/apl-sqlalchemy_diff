# مكتبة sqlalchemy_diff للغة APL

مكتبة sqlalchemydiff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlalchemydiff`.

## التثبيت

```
عمار مكتبة تحميل sqlalchemy_diff
```

أو من داخل مشروعك:

```apl
استورد sqlalchemydiff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlalchemydiff`، فلازم تكون متسطبة:

```
pip install sqlalchemy-diff
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 47، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقلالتشيميديف_اب_فيرسيون` | `sqlalchemydiff.app_version` | دالة |
| `سقلالتشيميديف_كومبارير_كومبار_نتيجة` | `sqlalchemydiff.comparer.CompareResult` | دالة |
| `سقلالتشيميديف_كومبارير_كومبار_نتيجة_فرّغ_نتيجة` | `sqlalchemydiff.comparer.CompareResult.dump_result` | دالة |
| `سقلالتشيميديف_كومبارير_كومبار_نتيجة_فرّغ_يرورس` | `sqlalchemydiff.comparer.CompareResult.dump_errors` | دالة |
| `سقلالتشيميديف_كومبارير_كومبارير` | `sqlalchemydiff.comparer.Comparer` | دالة |
| `سقلالتشيميديف_كومبارير_كومبارير_فروم_بارامس` | `sqlalchemydiff.comparer.Comparer.from_params` | دالة |
| `سقلالتشيميديف_كومبارير_كومبارير_كومبار` | `sqlalchemydiff.comparer.Comparer.compare` | دالة |
| `سقلالتشيميديف_كونيكتيون_DB_كونيكتيون_فاكتوري` | `sqlalchemydiff.connection.DBConnectionFactory` | دالة |
| `سقلالتشيميديف_كونيكتيون_DB_كونيكتيون_فاكتوري_إنشاء_ينجين` | `sqlalchemydiff.connection.DBConnectionFactory.create_engine` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور` | `sqlalchemydiff.inspection.base.BaseInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.base.BaseInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور_ميتا` | `sqlalchemydiff.inspection.base.BaseInspectorMeta` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_أساس_أساس_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.base.BaseInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ميكسينس_ديف_ميكسين` | `sqlalchemydiff.inspection.mixins.DiffMixin` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يجنور_تابل_يجنور_سبيك` | `sqlalchemydiff.inspection.ignore.TableIgnoreSpec` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_سبيك_فاكتوري` | `sqlalchemydiff.inspection.ignore.IgnoreSpecFactory` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_سبيك_فاكتوري_إنشاء_سبيكس` | `sqlalchemydiff.inspection.ignore.IgnoreSpecFactory.create_specs` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_كلاوسيس` | `sqlalchemydiff.inspection.ignore.IgnoreClauses` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يجنور_يجنور_كلاوسيس_هل_كلاوس` | `sqlalchemydiff.inspection.ignore.IgnoreClauses.is_clause` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يجنور_ينوم_يجنور_سبيك` | `sqlalchemydiff.inspection.ignore.EnumIgnoreSpec` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يكسيبتيونس_سقلالتشيميديف_استثناء` | `sqlalchemydiff.inspection.exceptions.SqlalchemydiffException` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يكسيبتيونس_ونكنون_ينسبيكتور` | `sqlalchemydiff.inspection.exceptions.UnknownInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_يكسيبتيونس_ينسبيكتور_نوت_سوبورتيد` | `sqlalchemydiff.inspection.exceptions.InspectorNotSupported` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_بريماري_مفاتيح_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.PrimaryKeysInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_بريماري_مفاتيح_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.PrimaryKeysInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_بريماري_مفاتيح_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.PrimaryKeysInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تابليس_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.TablesInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تابليس_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.TablesInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تابليس_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.TablesInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تشيك_كونسترينتس_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.CheckConstraintsInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تشيك_كونسترينتس_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.CheckConstraintsInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_تشيك_كونسترينتس_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.CheckConstraintsInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فريد_كونسترينتس_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.UniqueConstraintsInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فريد_كونسترينتس_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.UniqueConstraintsInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فريد_كونسترينتس_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.UniqueConstraintsInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فوريجن_مفاتيح_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.ForeignKeysInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فوريجن_مفاتيح_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.ForeignKeysInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_فوريجن_مفاتيح_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.ForeignKeysInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_كولومنس_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.ColumnsInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_كولومنس_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.ColumnsInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_كولومنس_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.ColumnsInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينديكسيس_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.IndexesInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينديكسيس_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.IndexesInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينديكسيس_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.IndexesInspector.inspect` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينومس_ينسبيكتور` | `sqlalchemydiff.inspection.inspectors.EnumsInspector` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينومس_ينسبيكتور_ديف` | `sqlalchemydiff.inspection.inspectors.EnumsInspector.diff` | دالة |
| `سقلالتشيميديف_ينسبيكتيون_ينسبيكتورس_ينومس_ينسبيكتور_ينسبيكت` | `sqlalchemydiff.inspection.inspectors.EnumsInspector.inspect` | دالة |
