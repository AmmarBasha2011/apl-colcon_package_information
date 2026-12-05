"""مولّد تلقائياً — مكتبة colcon_package_information لـ APL.

مكتبة colcon_package_information للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colcon_package_information، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLCON_PACKAGE_INFORMATION_FUNCS = {
    "كولكون_باكاج_ينفورماتيون_باكاج_اوجمينتاتيون_تشيك_ديبيندينسي_كونسترينت_تشيك_ديبيندينسي_كونسترينت_باكاج_اوجمينتاتيون": "colcon_package_information.package_augmentation.check_dependency_constraint.CheckDependencyConstraintPackageAugmentation",
    "كولكون_باكاج_ينفورماتيون_باكاج_اوجمينتاتيون_تشيك_ديبيندينسي_كونسترينت_تشيك_ديبيندينسي_كونسترينت_باكاج_اوجمينتاتيون_اوجمينت_باكاجيس": "colcon_package_information.package_augmentation.check_dependency_constraint.CheckDependencyConstraintPackageAugmentation.augment_packages",
    "كولكون_باكاج_ينفورماتيون_فيرب_جراف_جراف_فيرب": "colcon_package_information.verb.graph.GraphVerb",
    "كولكون_باكاج_ينفورماتيون_فيرب_جراف_جراف_فيرب_أضف_ارجومينتس": "colcon_package_information.verb.graph.GraphVerb.add_arguments",
    "كولكون_باكاج_ينفورماتيون_فيرب_جراف_جراف_فيرب_مين": "colcon_package_information.verb.graph.GraphVerb.main",
    "كولكون_باكاج_ينفورماتيون_فيرب_قائمة_قائمة_فيرب": "colcon_package_information.verb.list.ListVerb",
    "كولكون_باكاج_ينفورماتيون_فيرب_قائمة_قائمة_فيرب_أضف_ارجومينتس": "colcon_package_information.verb.list.ListVerb.add_arguments",
    "كولكون_باكاج_ينفورماتيون_فيرب_قائمة_قائمة_فيرب_مين": "colcon_package_information.verb.list.ListVerb.main",
    "كولكون_باكاج_ينفورماتيون_فيرب_معلومات_ارجومينت_باكاج_اسم": "colcon_package_information.verb.info.argument_package_name",
    "كولكون_باكاج_ينفورماتيون_فيرب_معلومات_معلومات_فيرب": "colcon_package_information.verb.info.InfoVerb",
    "كولكون_باكاج_ينفورماتيون_فيرب_معلومات_معلومات_فيرب_أضف_ارجومينتس": "colcon_package_information.verb.info.InfoVerb.add_arguments",
    "كولكون_باكاج_ينفورماتيون_فيرب_معلومات_معلومات_فيرب_مين": "colcon_package_information.verb.info.InfoVerb.main",
}

COLCON_PACKAGE_INFORMATION_CONSTS = {
    "كولكون_باكاج_ينفورماتيون_باكاج_اوجمينتاتيون_تشيك_ديبيندينسي_كونسترينت_تشيك_ديبيندينسي_كونسترينت_باكاج_اوجمينتاتيون_بريوريتي": "colcon_package_information.package_augmentation.check_dependency_constraint.CheckDependencyConstraintPackageAugmentation.PRIORITY",
}

IMPORT_MODULES = ['colcon_package_information', 'colcon_package_information.package_augmentation.check_dependency_constraint', 'colcon_package_information.verb.graph', 'colcon_package_information.verb.info', 'colcon_package_information.verb.list']
IMPORT_CHECK = r"(?<![\w.])(?:colcon_package_information)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLCON_PACKAGE_INFORMATION_HELP = [
    "# colcon_package_information - مكتبة colcon_package_information للغة APL",
]

_COLCON_PACKAGE_INFORMATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colcon_package_information_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLCON_PACKAGE_INFORMATION_CONSTS:
        return COLCON_PACKAGE_INFORMATION_CONSTS[word]
    if word in COLCON_PACKAGE_INFORMATION_FUNCS:
        return COLCON_PACKAGE_INFORMATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLCON_PACKAGE_INFORMATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLCON_PACKAGE_INFORMATION_TOKEN.sub(_colcon_package_information_replace, text)
