"""مولّد تلقائياً — مكتبة mkdocs_kroki_plugin لـ APL.

مكتبة kroki للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kroki، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_KROKI_PLUGIN_FUNCS = {
    "كروكي_إعداد_كروكي_بلوجين_إعداد": "kroki.config.KrokiPluginConfig",
    "كروكي_إعداد_كروكي_بلوجين_إعداد_فاليدات": "kroki.config.KrokiPluginConfig.validate",
    "كروكي_بارسينج_ماركدون_بارسير": "kroki.parsing.MarkdownParser",
    "كروكي_بارسينج_ماركدون_بارسير_ريبلاك_كروكي_بلوكس": "kroki.parsing.MarkdownParser.replace_kroki_blocks",
    "كروكي_بلوجين_كروكي_بلوجين": "kroki.plugin.KrokiPlugin",
    "كروكي_بلوجين_كروكي_بلوجين_عند_إعداد": "kroki.plugin.KrokiPlugin.on_config",
    "كروكي_بلوجين_كروكي_بلوجين_عند_باج_ماركدون": "kroki.plugin.KrokiPlugin.on_page_markdown",
    "كروكي_دياجرام_أنواع_كروكي_دياجرام_أنواع": "kroki.diagram_types.KrokiDiagramTypes",
    "كروكي_دياجرام_أنواع_كروكي_دياجرام_أنواع_جلب_كروكي_نوع": "kroki.diagram_types.KrokiDiagramTypes.get_kroki_type",
    "كروكي_دياجرام_أنواع_كروكي_دياجرام_أنواع_جلب_ملف_يكست": "kroki.diagram_types.KrokiDiagramTypes.get_file_ext",
    "كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة": "kroki.cache.KrokiCache",
    "كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة_جلب": "kroki.cache.KrokiCache.get",
    "كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة_ضبط": "kroki.cache.KrokiCache.set",
    "كروكي_ريندير_كونتينت_رينديرير": "kroki.render.ContentRenderer",
    "كروكي_ريندير_كونتينت_رينديرير_ريندير_كروكي_بلوك": "kroki.render.ContentRenderer.render_kroki_block",
    "كروكي_ستيليس_ستيل_ينجيكتور": "kroki.styles.StyleInjector",
    "كروكي_ستيليس_ستيل_ينجيكتور_ينجيكت": "kroki.styles.StyleInjector.inject",
    "كروكي_كلينت_دونلوديد_كونتينت": "kroki.client.DownloadedContent",
    "كروكي_كلينت_دونلوديد_كونتينت_ساف": "kroki.client.DownloadedContent.save",
    "كروكي_كلينت_كروكي_كلينت": "kroki.client.KrokiClient",
    "كروكي_كلينت_كروكي_كلينت_جلب_يماج_ورل": "kroki.client.KrokiClient.get_image_url",
    "كروكي_كومون_خطأ_نتيجة": "kroki.common.ErrorResult",
    "كروكي_كومون_كروكي_يماج_كونتيكست": "kroki.common.KrokiImageContext",
    "كروكي_كومون_مك_دوكس_يفينت_كونتيكست": "kroki.common.MkDocsEventContext",
    "كروكي_كومون_يماج_سرك": "kroki.common.ImageSrc",
}

MKDOCS_KROKI_PLUGIN_CONSTS = {
    "كروكي_ذاكرة_مؤقتة_كروكي_ذاكرة_مؤقتة_CACHE_TTL_ثوانٍ": "kroki.cache.KrokiCache.CACHE_TTL_SECONDS",
    "كروكي_كلينت_FILE_بريفيكس": "kroki.client.FILE_PREFIX",
}

IMPORT_MODULES = ['kroki', 'kroki.cache', 'kroki.client', 'kroki.common', 'kroki.config', 'kroki.diagram_types', 'kroki.parsing', 'kroki.plugin', 'kroki.render', 'kroki.styles']
IMPORT_CHECK = r"(?<![\w.])(?:kroki)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_KROKI_PLUGIN_HELP = [
    "# mkdocs_kroki_plugin - مكتبة kroki للغة APL",
]

_MKDOCS_KROKI_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_kroki_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_KROKI_PLUGIN_CONSTS:
        return MKDOCS_KROKI_PLUGIN_CONSTS[word]
    if word in MKDOCS_KROKI_PLUGIN_FUNCS:
        return MKDOCS_KROKI_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_KROKI_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_KROKI_PLUGIN_TOKEN.sub(_mkdocs_kroki_plugin_replace, text)
