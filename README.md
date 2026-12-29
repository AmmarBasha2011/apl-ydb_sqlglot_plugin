Last updated: 2026-12-06

# مكتبة ydb_sqlglot_plugin للغة APL

مكتبة ydb_sqlglot للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ydb_sqlglot`.

## التثبيت

```
عمار مكتبة تحميل ydb_sqlglot_plugin
```

أو من داخل مشروعك:

```apl
استورد ydb_sqlglot
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ydb_sqlglot`، فلازم تكون متسطبة:

```
pip install ydb-sqlglot-plugin
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 26، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يدب_سقلجلوت_يدب_YDB` | `ydb_sqlglot.ydb.YDB` | دالة |
| `يدب_سقلجلوت_يدب_ابلي_الياس_إلى_سيليكت_فروم_تابل` | `ydb_sqlglot.ydb.apply_alias_to_select_from_table` | دالة |
| `يدب_سقلجلوت_يدب_اسوم_وردير_حسب` | `ydb_sqlglot.ydb.AssumeOrderBy` | دالة |
| `يدب_سقلجلوت_يدب_تابل_ناميس_إلى_لوير_كاس` | `ydb_sqlglot.ydb.table_names_to_lower_case` | دالة |
| `يدب_سقلجلوت_يدب_رينام_فونك_نوت_نورماليز` | `ydb_sqlglot.ydb.rename_func_not_normalize` | دالة |
| `يدب_سقلجلوت_يدب_سطّح_حسب` | `ydb_sqlglot.ydb.FlattenBy` | دالة |
| `يدب_سقلجلوت_يدب_سطّح_كولومنس` | `ydb_sqlglot.ydb.FlattenColumns` | دالة |
| `يدب_سقلجلوت_يدب_ماك_دب_اسم_لوير` | `ydb_sqlglot.ydb.make_db_name_lower` | دالة |
| `يدب_سقلجلوت_يدب_يدب_بوستفيكس_استدعاء` | `ydb_sqlglot.ydb.YdbPostfixCall` | دالة |
| `يدب_سقلجلوت_يدب_يدب_بيتويس_روت_يسار` | `ydb_sqlglot.ydb.YdbBitwiseRotLeft` | دالة |
| `يدب_سقلجلوت_يدب_يدب_بيتويس_روت_يمين` | `ydb_sqlglot.ydb.YdbBitwiseRotRight` | دالة |
| `يدب_سقلجلوت_يدب_يدب_جسون_باسينج_عنصر` | `ydb_sqlglot.ydb.YdbJsonPassingItem` | دالة |
| `يدب_سقلجلوت_يدب_يدب_جسون_قيمة` | `ydb_sqlglot.ydb.YdbJsonValue` | دالة |
| `يدب_سقلجلوت_يدب_يدب_جسون_كويري` | `ydb_sqlglot.ydb.YdbJsonQuery` | دالة |
| `يدب_سقلجلوت_يدب_يدب_جسون_يكسيستس` | `ydb_sqlglot.ydb.YdbJsonExists` | دالة |
| `يدب_سقلجلوت_يدب_يدب_حدّث_عند` | `ydb_sqlglot.ydb.YdbUpdateOn` | دالة |
| `يدب_سقلجلوت_يدب_يدب_ستروكت_ليتيرال` | `ydb_sqlglot.ydb.YdbStructLiteral` | دالة |
| `يدب_سقلجلوت_يدب_يدب_سيكونداري_فهرس` | `ydb_sqlglot.ydb.YdbSecondaryIndex` | دالة |
| `يدب_سقلجلوت_يدب_يدب_صف` | `ydb_sqlglot.ydb.YdbTuple` | دالة |
| `يدب_سقلجلوت_يدب_يدب_عند_نص` | `ydb_sqlglot.ydb.YdbAtString` | دالة |
| `يدب_سقلجلوت_يدب_يدب_كولومن_فاميلي` | `ydb_sqlglot.ydb.YdbColumnFamily` | دالة |
| `يدب_سقلجلوت_يدب_يدب_كولومن_فاميلي_كونسترينت` | `ydb_sqlglot.ydb.YdbColumnFamilyConstraint` | دالة |
| `يدب_سقلجلوت_يدب_يدب_لامبدا_بلوك` | `ydb_sqlglot.ydb.YdbLambdaBlock` | دالة |
| `يدب_سقلجلوت_يدب_يدب_مدة_حياة_اكتيون` | `ydb_sqlglot.ydb.YdbTtlAction` | دالة |
| `يدب_سقلجلوت_يدب_يدب_مدة_حياة_بروبيرتي` | `ydb_sqlglot.ydb.YdbTtlProperty` | دالة |
| `يدب_سقلجلوت_يدب_يدب_ناميد_صف_اسيجن` | `ydb_sqlglot.ydb.YdbNamedTupleAssign` | دالة |
| `يدب_سقلجلوت_فيرسيون` | `ydb_sqlglot.VERSION` | ثابت |
| `يدب_سقلجلوت_فيرسيون_فيرسيون` | `ydb_sqlglot.version.VERSION` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_BYTE_سترينجس_سوبورت_يسكابيد_سيكوينسيس` | `ydb_sqlglot.ydb.YDB.BYTE_STRINGS_SUPPORT_ESCAPED_SEQUENCES` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_DATE_فورمات` | `ydb_sqlglot.ydb.YDB.DATE_FORMAT` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_QUOTE_END` | `ydb_sqlglot.ydb.YDB.QUOTE_END` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_QUOTE_START` | `ydb_sqlglot.ydb.YDB.QUOTE_START` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_SAFE_ديفيسيون` | `ydb_sqlglot.ydb.YDB.SAFE_DIVISION` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_TIME_فورمات` | `ydb_sqlglot.ydb.YDB.TIME_FORMAT` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_سترينجس_سوبورت_يسكابيد_سيكوينسيس` | `ydb_sqlglot.ydb.YDB.STRINGS_SUPPORT_ESCAPED_SEQUENCES` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_سوبورتس_كولومن_JOIN_MARKS` | `ydb_sqlglot.ydb.YDB.SUPPORTS_COLUMN_JOIN_MARKS` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_نورماليز_فونكتيونس` | `ydb_sqlglot.ydb.YDB.NORMALIZE_FUNCTIONS` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_يدينتيفير_END` | `ydb_sqlglot.ydb.YDB.IDENTIFIER_END` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_يدينتيفير_START` | `ydb_sqlglot.ydb.YDB.IDENTIFIER_START` | ثابت |
| `يدب_سقلجلوت_يدب_YDB_ينيتكاب_سوبورتس_كوستوم_ديليميتيرس` | `ydb_sqlglot.ydb.YDB.INITCAP_SUPPORTS_CUSTOM_DELIMITERS` | ثابت |
