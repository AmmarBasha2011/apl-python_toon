# مكتبة python_toon للغة APL

مكتبة toon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `toon`.

## التثبيت

```
عمار مكتبة تحميل python_toon
```

أو من داخل مشروعك:

```apl
استورد toon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `toon`، فلازم تكون متسطبة:

```
pip install python-toon
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 44، الثوابت: 40).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تون_أنواع_ديكود_خيارات` | `toon.types.DecodeOptions` | دالة |
| `تون_أنواع_ريسولفيد_ينكود_خيارات` | `toon.types.ResolvedEncodeOptions` | دالة |
| `تون_أنواع_ينكود_خيارات` | `toon.types.EncodeOptions` | دالة |
| `تون_بريميتيفيس_تشيك_سكالار_قيم` | `toon.primitives.check_scalar_values` | دالة |
| `تون_بريميتيفيس_فورمات_رقم` | `toon.primitives.format_number` | دالة |
| `تون_بريميتيفيس_فورمات_فيلدس` | `toon.primitives.format_fields` | دالة |
| `تون_بريميتيفيس_فورمات_هيدير` | `toon.primitives.format_header` | دالة |
| `تون_بريميتيفيس_هل_ساف_ونكوتيد` | `toon.primitives.is_safe_unquoted` | دالة |
| `تون_بريميتيفيس_يسكاب_نص` | `toon.primitives.escape_string` | دالة |
| `تون_بريميتيفيس_ينكود_بريميتيف` | `toon.primitives.encode_primitive` | دالة |
| `تون_بريميتيفيس_ينكود_مفتاح` | `toon.primitives.encode_key` | دالة |
| `تون_بريميتيفيس_ينكود_نص_ليتيرال` | `toon.primitives.encode_string_literal` | دالة |
| `تون_ديكودير_تون_ديكود_خطأ` | `toon.decoder.ToonDecodeError` | دالة |
| `تون_ديكودير_ديكود` | `toon.decoder.decode` | دالة |
| `تون_ديكودير_سطر` | `toon.decoder.Line` | دالة |
| `تون_ديكودير_هيدير` | `toon.decoder.Header` | دالة |
| `تون_كلي_ديكود_تون_إلى_جسون` | `toon.cli.decode_toon_to_json` | دالة |
| `تون_كلي_مين` | `toon.cli.main` | دالة |
| `تون_كلي_ينكود_جسون_إلى_تون` | `toon.cli.encode_json_to_toon` | دالة |
| `تون_نورماليز_نورماليز_قيمة` | `toon.normalize.normalize_value` | دالة |
| `تون_نورماليز_هل_اري_من_اريس` | `toon.normalize.is_array_of_arrays` | دالة |
| `تون_نورماليز_هل_اري_من_بريميتيفيس` | `toon.normalize.is_array_of_primitives` | دالة |
| `تون_نورماليز_هل_اري_من_وبجيكتس` | `toon.normalize.is_array_of_objects` | دالة |
| `تون_نورماليز_هل_جسون_اري` | `toon.normalize.is_json_array` | دالة |
| `تون_نورماليز_هل_جسون_بريميتيف` | `toon.normalize.is_json_primitive` | دالة |
| `تون_نورماليز_هل_جسون_وبجيكت` | `toon.normalize.is_json_object` | دالة |
| `تون_وريتير_سطر_وريتير` | `toon.writer.LineWriter` | دالة |
| `تون_وريتير_سطر_وريتير_إلى_نص` | `toon.writer.LineWriter.to_string` | دالة |
| `تون_وريتير_سطر_وريتير_بوش` | `toon.writer.LineWriter.push` | دالة |
| `تون_وريتير_سطر_وريتير_مارك` | `toon.writer.LineWriter.mark` | دالة |
| `تون_وريتير_سطر_وريتير_هويست_إلى_قائمة_عنصر` | `toon.writer.LineWriter.hoist_to_list_item` | دالة |
| `تون_ينكودير_ريسولف_خيارات` | `toon.encoder.resolve_options` | دالة |
| `تون_ينكودير_ينكود` | `toon.encoder.encode` | دالة |
| `تون_ينكوديرس_تكرار_ليفيس` | `toon.encoders.iter_leaves` | دالة |
| `تون_ينكوديرس_ديتيكت_فيلدس` | `toon.encoders.detect_fields` | دالة |
| `تون_ينكوديرس_ديتيكت_كيد_فيلدس` | `toon.encoders.detect_keyed_fields` | دالة |
| `تون_ينكوديرس_ينكود_اري` | `toon.encoders.encode_array` | دالة |
| `تون_ينكوديرس_ينكود_رو` | `toon.encoders.encode_row` | دالة |
| `تون_ينكوديرس_ينكود_فيلد` | `toon.encoders.encode_field` | دالة |
| `تون_ينكوديرس_ينكود_قائمة_عنصر` | `toon.encoders.encode_list_item` | دالة |
| `تون_ينكوديرس_ينكود_قيمة` | `toon.encoders.encode_value` | دالة |
| `تون_ينكوديرس_ينكود_كيد_وبجيكت` | `toon.encoders.encode_keyed_object` | دالة |
| `تون_ينكوديرس_ينكود_وبجيكت_اس_قائمة_عنصر` | `toon.encoders.encode_object_as_list_item` | دالة |
| `تون_ينكوديرس_ينكود_وبجيكت_فيلدس` | `toon.encoders.encode_object_fields` | دالة |
| `تون_بريميتيفيس_CLOSE_BRACE` | `toon.primitives.CLOSE_BRACE` | ثابت |
| `تون_بريميتيفيس_CLOSE_براكيت` | `toon.primitives.CLOSE_BRACKET` | ثابت |
| `تون_بريميتيفيس_COLON` | `toon.primitives.COLON` | ثابت |
| `تون_بريميتيفيس_COMMA` | `toon.primitives.COMMA` | ثابت |
| `تون_بريميتيفيس_FALSE_ليتيرال` | `toon.primitives.FALSE_LITERAL` | ثابت |
| `تون_بريميتيفيس_NULL_ليتيرال` | `toon.primitives.NULL_LITERAL` | ثابت |
| `تون_بريميتيفيس_OPEN_BRACE` | `toon.primitives.OPEN_BRACE` | ثابت |
| `تون_بريميتيفيس_OPEN_براكيت` | `toon.primitives.OPEN_BRACKET` | ثابت |
| `تون_بريميتيفيس_TRUE_ليتيرال` | `toon.primitives.TRUE_LITERAL` | ثابت |
| `تون_بريميتيفيس_باكسلاش` | `toon.primitives.BACKSLASH` | ثابت |
| `تون_بريميتيفيس_داوبل_QUOTE` | `toon.primitives.DOUBLE_QUOTE` | ثابت |
| `تون_ديكودير_COMMA` | `toon.decoder.COMMA` | ثابت |
| `تون_ديكودير_FALSE_ليتيرال` | `toon.decoder.FALSE_LITERAL` | ثابت |
| `تون_ديكودير_NULL_ليتيرال` | `toon.decoder.NULL_LITERAL` | ثابت |
| `تون_ديكودير_PIPE` | `toon.decoder.PIPE` | ثابت |
| `تون_ديكودير_TAB` | `toon.decoder.TAB` | ثابت |
| `تون_ديكودير_TRUE_ليتيرال` | `toon.decoder.TRUE_LITERAL` | ثابت |
| `تون_كونستانتس_CLOSE_BRACE` | `toon.constants.CLOSE_BRACE` | ثابت |
| `تون_كونستانتس_CLOSE_براكيت` | `toon.constants.CLOSE_BRACKET` | ثابت |
| `تون_كونستانتس_COLON` | `toon.constants.COLON` | ثابت |
| `تون_كونستانتس_COMMA` | `toon.constants.COMMA` | ثابت |
| `تون_كونستانتس_FALSE_ليتيرال` | `toon.constants.FALSE_LITERAL` | ثابت |
| `تون_كونستانتس_LIST_ITEM_بريفيكس` | `toon.constants.LIST_ITEM_PREFIX` | ثابت |
| `تون_كونستانتس_LIST_ITEM_ماركير` | `toon.constants.LIST_ITEM_MARKER` | ثابت |
| `تون_كونستانتس_NULL_ليتيرال` | `toon.constants.NULL_LITERAL` | ثابت |
| `تون_كونستانتس_OPEN_BRACE` | `toon.constants.OPEN_BRACE` | ثابت |
| `تون_كونستانتس_OPEN_براكيت` | `toon.constants.OPEN_BRACKET` | ثابت |
| `تون_كونستانتس_PIPE` | `toon.constants.PIPE` | ثابت |
| `تون_كونستانتس_SPACE` | `toon.constants.SPACE` | ثابت |
| `تون_كونستانتس_TAB` | `toon.constants.TAB` | ثابت |
| `تون_كونستانتس_TRUE_ليتيرال` | `toon.constants.TRUE_LITERAL` | ثابت |
| `تون_كونستانتس_افتراضي_ديليميتير` | `toon.constants.DEFAULT_DELIMITER` | ثابت |
| `تون_كونستانتس_باكسلاش` | `toon.constants.BACKSLASH` | ثابت |
| `تون_كونستانتس_داوبل_QUOTE` | `toon.constants.DOUBLE_QUOTE` | ثابت |
| `تون_كونستانتس_كارياج_ريتورن` | `toon.constants.CARRIAGE_RETURN` | ثابت |
| `تون_كونستانتس_نيولين` | `toon.constants.NEWLINE` | ثابت |
| `تون_وريتير_LIST_ITEM_بريفيكس` | `toon.writer.LIST_ITEM_PREFIX` | ثابت |
| `تون_ينكودير_افتراضي_ديليميتير` | `toon.encoder.DEFAULT_DELIMITER` | ثابت |
| `تون_ينكوديرس_LIST_ITEM_بريفيكس` | `toon.encoders.LIST_ITEM_PREFIX` | ثابت |
| `تون_ينكوديرس_LIST_ITEM_ماركير` | `toon.encoders.LIST_ITEM_MARKER` | ثابت |
