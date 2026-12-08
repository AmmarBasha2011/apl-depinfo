"""مولّد تلقائياً — مكتبة depinfo لـ APL.

مكتبة depinfo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية depinfo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEPINFO_FUNCS = {
    "ديبينفو_ابليكاتيون_ديسبلي_ابليكاتيون_ديسبلي_ابليكاتيون": "depinfo.application.display_application.DisplayApplication",
    "ديبينفو_ابليكاتيون_ديسبلي_ابليكاتيون_ديسبلي_ابليكاتيون_شغّل": "depinfo.application.display_application.DisplayApplication.run",
    "ديبينفو_ابليكاتيون_ديسبلي_سيرفيك_ريجيستري_ديسبلي_سيرفيك_ريجيستري": "depinfo.application.display_service_registry.DisplayServiceRegistry",
    "ديبينفو_ابليكاتيون_ديسبلي_سيرفيك_ريجيستري_ديسبلي_سيرفيك_ريجيستري_ديسبلي_سيرفيك": "depinfo.application.display_service_registry.DisplayServiceRegistry.display_service",
    "ديبينفو_ابليكاتيون_ديسبلي_فورمات_اوتو_اسم_ينوم": "depinfo.application.display_format.AutoNameEnum",
    "ديبينفو_ابليكاتيون_ديسبلي_فورمات_ديسبلي_فورمات": "depinfo.application.display_format.DisplayFormat",
    "ديبينفو_ابليكاتيون_كومباتيبيليتي_برينت_ديبيندينسيس": "depinfo.application.compatibility.print_dependencies",
    "ديبينفو_ابليكاتيون_كومباتيبيليتي_شو_فيرسيونس": "depinfo.application.compatibility.show_versions",
    "ديبينفو_ابليكاتيون_مجرد_ديسبلي_سيرفيك_مجرد_ديسبلي_سيرفيك": "depinfo.application.abstract_display_service.AbstractDisplayService",
    "ديبينفو_ابليكاتيون_مجرد_ديسبلي_سيرفيك_مجرد_ديسبلي_سيرفيك_ديسبلي": "depinfo.application.abstract_display_service.AbstractDisplayService.display",
    "ديبينفو_دومين_باكاج_باكاج": "depinfo.domain.package.Package",
    "ديبينفو_دومين_باكاج_باكاج_فروم_اسم": "depinfo.domain.package.Package.from_name",
    "ديبينفو_دومين_بلاتفورم_بلاتفورم": "depinfo.domain.platform.Platform",
    "ديبينفو_دومين_بلاتفورم_بلاتفورم_إنشاء": "depinfo.domain.platform.Platform.create",
    "ديبينفو_دومين_بيثون_بيثون": "depinfo.domain.python.Python",
    "ديبينفو_دومين_بيثون_بيثون_إنشاء": "depinfo.domain.python.Python.create",
    "ديبينفو_دومين_ديبيندينسي_ريبورت_ديبيندينسي_ريبورت": "depinfo.domain.dependency_report.DependencyReport",
    "ديبينفو_دومين_ديبيندينسي_ريبورت_ديبيندينسي_ريبورت_تكرار_ريكويريمينتس": "depinfo.domain.dependency_report.DependencyReport.iter_requirements",
    "ديبينفو_دومين_ديبيندينسي_ريبورت_ديبيندينسي_ريبورت_تكرار_فريد_ريكويريمينتس": "depinfo.domain.dependency_report.DependencyReport.iter_unique_requirements",
    "ديبينفو_دومين_ديبيندينسي_ريبورت_ديبيندينسي_ريبورت_فروم_روت": "depinfo.domain.dependency_report.DependencyReport.from_root",
    "ديبينفو_ينفراستروكتور_ابليكاتيون_سيمبل_ديسبلي_سيرفيك_سيمبل_ديسبلي_سيرفيك": "depinfo.infrastructure.application.simple_display_service.SimpleDisplayService",
    "ديبينفو_ينفراستروكتور_ابليكاتيون_سيمبل_ديسبلي_سيرفيك_سيمبل_ديسبلي_سيرفيك_ديسبلي": "depinfo.infrastructure.application.simple_display_service.SimpleDisplayService.display",
    "ديبينفو_ينفراستروكتور_ابليكاتيون_كلي_بارس_ارجومينتس": "depinfo.infrastructure.application.cli.parse_arguments",
    "ديبينفو_ينفراستروكتور_ابليكاتيون_كلي_مين": "depinfo.infrastructure.application.cli.main",
    "ديبينفو_ينفراستروكتور_ابليكاتيون_ماركدون_تابل_ديسبلي_سيرفيك_ماركدون_تابل_ديسبلي_سيرفيك": "depinfo.infrastructure.application.markdown_table_display_service.MarkdownTableDisplayService",
    "ديبينفو_ينفراستروكتور_ابليكاتيون_ماركدون_تابل_ديسبلي_سيرفيك_ماركدون_تابل_ديسبلي_سيرفيك_ديسبلي": "depinfo.infrastructure.application.markdown_table_display_service.MarkdownTableDisplayService.display",
}

DEPINFO_CONSTS = {
    "ديبينفو_ينفراستروكتور_ابليكاتيون_كلي_MAX_DEPTH": "depinfo.infrastructure.application.cli.MAX_DEPTH",
}

IMPORT_MODULES = ['depinfo', 'depinfo.application.abstract_display_service', 'depinfo.application.compatibility', 'depinfo.application.display_application', 'depinfo.application.display_format', 'depinfo.application.display_service_registry', 'depinfo.domain.dependency_report', 'depinfo.domain.package', 'depinfo.domain.platform', 'depinfo.domain.python', 'depinfo.infrastructure.application.cli', 'depinfo.infrastructure.application.markdown_table_display_service', 'depinfo.infrastructure.application.simple_display_service']
IMPORT_CHECK = r"(?<![\w.])(?:depinfo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEPINFO_HELP = [
    "# depinfo - مكتبة depinfo للغة APL",
]

_DEPINFO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _depinfo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEPINFO_CONSTS:
        return DEPINFO_CONSTS[word]
    if word in DEPINFO_FUNCS:
        return DEPINFO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEPINFO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEPINFO_TOKEN.sub(_depinfo_replace, text)
