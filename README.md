# مكتبة ijson للغة APL

قراءة JSON متدفقة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ijson`.

## التثبيت

```
عمار مكتبة تحميل ijson
```

أو من داخل مشروعك:

```apl
استورد ijson
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ijson`، فلازم تكون متسطبة:

```
pip install ijson
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 92، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `آي_جيسون_ادابتيرس_تكرار_ريدير` | `ijson.adapters.IterReader` | دالة |
| `آي_جيسون_ادابتيرس_تكرار_ريدير_اقرأ` | `ijson.adapters.IterReader.read` | دالة |
| `آي_جيسون_ادابتيرس_فروم_تكرار` | `ijson.adapters.from_iter` | دالة |
| `آي_جيسون_ادابتيرس_يتير_ريدير` | `ijson.adapters.AiterReader` | دالة |
| `آي_جيسون_ادابتيرس_يتير_ريدير_اقرأ` | `ijson.adapters.AiterReader.read` | دالة |
| `آي_جيسون_باكيندس_YAJL_يمبورت_خطأ` | `ijson.backends.YAJLImportError` | دالة |
| `آي_جيسون_باكيندس_بيثون_بارس_قيمة` | `ijson.backends.python.parse_value` | دالة |
| `آي_جيسون_باكيندس_بيثون_بارس_نص` | `ijson.backends.python.parse_string` | دالة |
| `آي_جيسون_باكيندس_بيثون_باسيك_بارس_باسيكورو` | `ijson.backends.python.basic_parse_basecoro` | دالة |
| `آي_جيسون_باكيندس_بيثون_ليكسير` | `ijson.backends.python.Lexer` | دالة |
| `آي_جيسون_باكيندس_بيثون_وتف_8_ينكودير` | `ijson.backends.python.utf8_encoder` | دالة |
| `آي_جيسون_باكيندس_بيثون_ونيكسبيكتيد_سيمبول` | `ijson.backends.python.UnexpectedSymbol` | دالة |
| `آي_جيسون_باكيندس_جد_ياجل_كتيبيس` | `ijson.backends.find_yajl_ctypes` | دالة |
| `آي_جيسون_باكيندس_جد_ياجل_كفي` | `ijson.backends.find_yajl_cffi` | دالة |
| `آي_جيسون_باكيندس_جلب_ياجل_فيرسيون` | `ijson.backends.get_yajl_version` | دالة |
| `آي_جيسون_باكيندس_ريكوير_فيرسيون` | `ijson.backends.require_version` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_باسيك_بارس_باسيكورو` | `ijson.backends.yajl2.basic_parse_basecoro` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_بارس_اسينك` | `ijson.backends.yajl2_c.parse_async` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_بارس_باسيكورو` | `ijson.backends.yajl2_c.parse_basecoro` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_بارس_جين` | `ijson.backends.yajl2_c.parse_gen` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_باسيك_بارس_اسينك` | `ijson.backends.yajl2_c.basic_parse_async` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_باسيك_بارس_باسيكورو` | `ijson.backends.yajl2_c.basic_parse_basecoro` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_باسيك_بارس_جين` | `ijson.backends.yajl2_c.basic_parse_gen` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_عناصر_اسينك` | `ijson.backends.yajl2_c.items_async` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_عناصر_باسيكورو` | `ijson.backends.yajl2_c.items_basecoro` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_عناصر_جين` | `ijson.backends.yajl2_c.items_gen` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_كفيتيمس_اسينك` | `ijson.backends.yajl2_c.kvitems_async` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_كفيتيمس_باسيكورو` | `ijson.backends.yajl2_c.kvitems_basecoro` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_ك_كفيتيمس_جين` | `ijson.backends.yajl2_c.kvitems_gen` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_كفي_ألحق_يفينت_إلى_كتكس` | `ijson.backends.yajl2_cffi.append_event_to_ctx` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_كفي_باسيك_بارس_باسيكورو` | `ijson.backends.yajl2_cffi.basic_parse_basecoro` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_كفي_كونتينير` | `ijson.backends.yajl2_cffi.Container` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_كفي_ياجل_بارس` | `ijson.backends.yajl2_cffi.yajl_parse` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_كفي_ياجل_ينيت` | `ijson.backends.yajl2_cffi.yajl_init` | دالة |
| `آي_جيسون_بينتشمارك_إحصاءات` | `ijson.benchmark.stats` | دالة |
| `آي_جيسون_بينتشمارك_اسينك_ريدير` | `ijson.benchmark.AsyncReader` | دالة |
| `آي_جيسون_بينتشمارك_اسينك_ريدير_أغلق` | `ijson.benchmark.AsyncReader.close` | دالة |
| `آي_جيسون_بينتشمارك_اسينك_ريدير_اقرأ` | `ijson.benchmark.AsyncReader.read` | دالة |
| `آي_جيسون_بينتشمارك_بارس_باكيندس` | `ijson.benchmark.parse_backends` | دالة |
| `آي_جيسون_بينتشمارك_بارس_بينتشماركس` | `ijson.benchmark.parse_benchmarks` | دالة |
| `آي_جيسون_بينتشمارك_بروجريس_ميساج` | `ijson.benchmark.progress_message` | دالة |
| `آي_جيسون_بينتشمارك_بيج_ديسيمال_وبجيكت` | `ijson.benchmark.big_decimal_object` | دالة |
| `آي_جيسون_بينتشمارك_بيج_صحيح_وبجيكت` | `ijson.benchmark.big_int_object` | دالة |
| `آي_جيسون_بينتشمارك_بيج_لونجستر_وبجيكت` | `ijson.benchmark.big_longstr_object` | دالة |
| `آي_جيسون_بينتشمارك_بيج_منطقي_وبجيكت` | `ijson.benchmark.big_bool_object` | دالة |
| `آي_جيسون_بينتشمارك_بيج_نص_وبجيكت` | `ijson.benchmark.big_str_object` | دالة |
| `آي_جيسون_بينتشمارك_بيج_نول_وبجيكت` | `ijson.benchmark.big_null_object` | دالة |
| `آي_جيسون_بينتشمارك_بينتشمارك` | `ijson.benchmark.benchmark` | دالة |
| `آي_جيسون_بينتشمارك_حمّل_باكيندس` | `ijson.benchmark.load_backends` | دالة |
| `آي_جيسون_بينتشمارك_شغّل_بينتشماركس` | `ijson.benchmark.run_benchmarks` | دالة |
| `آي_جيسون_بينتشمارك_لونج_قائمة` | `ijson.benchmark.long_list` | دالة |
| `آي_جيسون_بينتشمارك_مين` | `ijson.benchmark.main` | دالة |
| `آي_جيسون_بينتشمارك_وبجيكت_ويث_10_مفاتيح` | `ijson.benchmark.object_with_10_keys` | دالة |
| `آي_جيسون_بينتشمارك_وسيط` | `ijson.benchmark.median` | دالة |
| `آي_جيسون_بينتشمارك_يمبتي_ليستس` | `ijson.benchmark.empty_lists` | دالة |
| `آي_جيسون_بينتشمارك_يمبتي_وبجيكتس` | `ijson.benchmark.empty_objects` | دالة |
| `آي_جيسون_جلب_باكيند` | `ijson.get_backend` | دالة |
| `آي_جيسون_فرّغ_إلى_نص` | `ijson.dump.to_string` | دالة |
| `آي_جيسون_فرّغ_فرّغ` | `ijson.dump.dump` | دالة |
| `آي_جيسون_كومبات_بايتات_ريدير` | `ijson.compat.bytes_reader` | دالة |
| `آي_جيسون_كومبات_وتف_8_ريدير` | `ijson.compat.utf8reader` | دالة |
| `آي_جيسون_كومبات_وتف_8_ريدير_اقرأ` | `ijson.compat.utf8reader.read` | دالة |
| `آي_جيسون_كومون_JSON_خطأ` | `ijson.common.JSONError` | دالة |
| `آي_جيسون_كومون_بارس` | `ijson.common.parse` | دالة |
| `آي_جيسون_كومون_بارس_باسيكورو` | `ijson.common.parse_basecoro` | دالة |
| `آي_جيسون_كومون_باكيند_كابابيليتيس` | `ijson.common.BackendCapabilities` | دالة |
| `آي_جيسون_كومون_رقم` | `ijson.common.number` | دالة |
| `آي_جيسون_كومون_عناصر` | `ijson.common.items` | دالة |
| `آي_جيسون_كومون_عناصر_باسيكورو` | `ijson.common.items_basecoro` | دالة |
| `آي_جيسون_كومون_كفيتيمس` | `ijson.common.kvitems` | دالة |
| `آي_جيسون_كومون_كفيتيمس_باسيكورو` | `ijson.common.kvitems_basecoro` | دالة |
| `آي_جيسون_كومون_ملف_ساورك` | `ijson.common.file_source` | دالة |
| `آي_جيسون_كومون_وبجيكت_بويلدير` | `ijson.common.ObjectBuilder` | دالة |
| `آي_جيسون_كومون_وبجيكت_بويلدير_يفينت` | `ijson.common.ObjectBuilder.event` | دالة |
| `آي_جيسون_كومون_يس_اسينك_ملف` | `ijson.common.is_async_file` | دالة |
| `آي_جيسون_كومون_يس_اويتابليفونكتيون` | `ijson.common.is_awaitablefunction` | دالة |
| `آي_جيسون_كومون_يس_ملف` | `ijson.common.is_file` | دالة |
| `آي_جيسون_كومون_يس_يتيرابل` | `ijson.common.is_iterable` | دالة |
| `آي_جيسون_كومون_ينتيجير_ور_ديسيمال` | `ijson.common.integer_or_decimal` | دالة |
| `آي_جيسون_كومون_ينتيجير_ور_عشري` | `ijson.common.integer_or_float` | دالة |
| `آي_جيسون_كومون_ينريتش_باكيند` | `ijson.common.enrich_backend` | دالة |
| `آي_جيسون_كومون_ينكومبليت_JSON_خطأ` | `ijson.common.IncompleteJSONError` | دالة |
| `آي_جيسون_وتيلس_35_اسينك_يتيرابل` | `ijson.utils35.async_iterable` | دالة |
| `آي_جيسون_وتيلس_35_سيندابل_ديكوي` | `ijson.utils35.sendable_deque` | دالة |
| `آي_جيسون_وتيلس_35_سيندابل_ديكوي_سيند` | `ijson.utils35.sendable_deque.send` | دالة |
| `آي_جيسون_وتيلس_35_وتف_8_ريدير_اسينك` | `ijson.utils35.utf8reader_async` | دالة |
| `آي_جيسون_وتيلس_35_وتف_8_ريدير_اسينك_اقرأ` | `ijson.utils35.utf8reader_async.read` | دالة |
| `آي_جيسون_وتيلس_سلسلة` | `ijson.utils.chain` | دالة |
| `آي_جيسون_وتيلس_سيندابل_قائمة` | `ijson.utils.sendable_list` | دالة |
| `آي_جيسون_وتيلس_سيندابل_قائمة_سيند` | `ijson.utils.sendable_list.send` | دالة |
| `آي_جيسون_وتيلس_كوراوتين` | `ijson.utils.coroutine` | دالة |
| `آي_جيسون_وتيلس_كوروس_2_جين` | `ijson.utils.coros2gen` | دالة |
| `آي_جيسون_باكيندس_ياجل_2_YAJL_ALLOW_كومينتس` | `ijson.backends.yajl2.YAJL_ALLOW_COMMENTS` | ثابت |
| `آي_جيسون_باكيندس_ياجل_2_YAJL_مولتيبل_قيم` | `ijson.backends.yajl2.YAJL_MULTIPLE_VALUES` | ثابت |
| `آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_ALLOW_كومينتس` | `ijson.backends.yajl2_cffi.YAJL_ALLOW_COMMENTS` | ثابت |
| `آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_ERROR` | `ijson.backends.yajl2_cffi.YAJL_ERROR` | ثابت |
| `آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_OK` | `ijson.backends.yajl2_cffi.YAJL_OK` | ثابت |
| `آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_كانسيليد` | `ijson.backends.yajl2_cffi.YAJL_CANCELLED` | ثابت |
| `آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_مولتيبل_قيم` | `ijson.backends.yajl2_cffi.YAJL_MULTIPLE_VALUES` | ثابت |
| `آي_جيسون_باكيندس_ياجل_2_كفي_YAJL_ينسوفيسينت_DATA` | `ijson.backends.yajl2_cffi.YAJL_INSUFFICIENT_DATA` | ثابت |
