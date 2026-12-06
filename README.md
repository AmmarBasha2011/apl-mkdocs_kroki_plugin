# مكتبة mkdocs_kroki_plugin للغة APL

مكتبة kroki للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kroki`.

## التثبيت

```
عمار مكتبة تحميل mkdocs_kroki_plugin
```

أو من داخل مشروعك:

```apl
استورد kroki
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kroki`، فلازم تكون متسطبة:

```
pip install mkdocs-kroki-plugin
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 25، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كروكي_إعداد_كروكي_بلوجين_إعداد` | `kroki.config.KrokiPluginConfig` | دالة |
| `كروكي_إعداد_كروكي_بلوجين_إعداد_فاليدات` | `kroki.config.KrokiPluginConfig.validate` | دالة |
| `كروكي_بارسينج_ماركدون_بارسير` | `kroki.parsing.MarkdownParser` | دالة |
| `كروكي_بارسينج_ماركدون_بارسير_ريبلاك_كروكي_بلوكس` | `kroki.parsing.MarkdownParser.replace_kroki_blocks` | دالة |
| `كروكي_بلوجين_كروكي_بلوجين` | `kroki.plugin.KrokiPlugin` | دالة |
| `كروكي_بلوجين_كروكي_بلوجين_عند_إعداد` | `kroki.plugin.KrokiPlugin.on_config` | دالة |
| `كروكي_بلوجين_كروكي_بلوجين_عند_باج_ماركدون` | `kroki.plugin.KrokiPlugin.on_page_markdown` | دالة |
| `كروكي_دياجرام_أنواع_كروكي_دياجرام_أنواع` | `kroki.diagram_types.KrokiDiagramTypes` | دالة |
| `كروكي_دياجرام_أنواع_كروكي_دياجرام_أنواع_جلب_كروكي_نوع` | `kroki.diagram_types.KrokiDiagramTypes.get_kroki_type` | دالة |
| `كروكي_دياجرام_أنواع_كروكي_دياجرام_أنواع_جلب_ملف_يكست` | `kroki.diagram_types.KrokiDiagramTypes.get_file_ext` | دالة |
| `كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة` | `kroki.cache.KrokiCache` | دالة |
| `كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة_جلب` | `kroki.cache.KrokiCache.get` | دالة |
| `كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة_ضبط` | `kroki.cache.KrokiCache.set` | دالة |
| `كروكي_ريندير_كونتينت_رينديرير` | `kroki.render.ContentRenderer` | دالة |
| `كروكي_ريندير_كونتينت_رينديرير_ريندير_كروكي_بلوك` | `kroki.render.ContentRenderer.render_kroki_block` | دالة |
| `كروكي_ستيليس_ستيل_ينجيكتور` | `kroki.styles.StyleInjector` | دالة |
| `كروكي_ستيليس_ستيل_ينجيكتور_ينجيكت` | `kroki.styles.StyleInjector.inject` | دالة |
| `كروكي_كلينت_دونلوديد_كونتينت` | `kroki.client.DownloadedContent` | دالة |
| `كروكي_كلينت_دونلوديد_كونتينت_ساف` | `kroki.client.DownloadedContent.save` | دالة |
| `كروكي_كلينت_كروكي_كلينت` | `kroki.client.KrokiClient` | دالة |
| `كروكي_كلينت_كروكي_كلينت_جلب_يماج_ورل` | `kroki.client.KrokiClient.get_image_url` | دالة |
| `كروكي_كومون_خطأ_نتيجة` | `kroki.common.ErrorResult` | دالة |
| `كروكي_كومون_كروكي_يماج_كونتيكست` | `kroki.common.KrokiImageContext` | دالة |
| `كروكي_كومون_مك_دوكس_يفينت_كونتيكست` | `kroki.common.MkDocsEventContext` | دالة |
| `كروكي_كومون_يماج_سرك` | `kroki.common.ImageSrc` | دالة |
| `كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة_CACHE_TTL_ثوانٍ` | `kroki.cache.KrokiCache.CACHE_TTL_SECONDS` | ثابت |
| `كروكي_كلينت_FILE_بريفيكس` | `kroki.client.FILE_PREFIX` | ثابت |
