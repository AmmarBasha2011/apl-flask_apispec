"""مولّد تلقائياً — مكتبة flask_apispec لـ APL.

مكتبة flask_apispec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_apispec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_APISPEC_FUNCS = {
    "فلاسك_ابيسبيك_ابيدوك_ريساورك_كونفيرتير": "flask_apispec.apidoc.ResourceConverter",
    "فلاسك_ابيسبيك_ابيدوك_ريساورك_كونفيرتير_جلب_بارينت": "flask_apispec.apidoc.ResourceConverter.get_parent",
    "فلاسك_ابيسبيك_ابيدوك_ريساورك_كونفيرتير_جلب_وبيراتيونس": "flask_apispec.apidoc.ResourceConverter.get_operations",
    "فلاسك_ابيسبيك_ابيدوك_عرض_كونفيرتير": "flask_apispec.apidoc.ViewConverter",
    "فلاسك_ابيسبيك_ابيدوك_عرض_كونفيرتير_جلب_وبيراتيونس": "flask_apispec.apidoc.ViewConverter.get_operations",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير": "flask_apispec.apidoc.Converter",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير_جلب_باراميتيرس": "flask_apispec.apidoc.Converter.get_parameters",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير_جلب_بارينت": "flask_apispec.apidoc.Converter.get_parent",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير_جلب_ريسبونسيس": "flask_apispec.apidoc.Converter.get_responses",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير_جلب_مسار": "flask_apispec.apidoc.Converter.get_path",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير_جلب_وبيراتيون": "flask_apispec.apidoc.Converter.get_operation",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير_جلب_وبيراتيونس": "flask_apispec.apidoc.Converter.get_operations",
    "فلاسك_ابيسبيك_ابيدوك_كونفيرتير_كونفيرت": "flask_apispec.apidoc.Converter.convert",
    "فلاسك_ابيسبيك_انوتاتيونس_انوتات": "flask_apispec.annotations.annotate",
    "فلاسك_ابيسبيك_انوتاتيونس_دوك": "flask_apispec.annotations.doc",
    "فلاسك_ابيسبيك_انوتاتيونس_فعّل": "flask_apispec.annotations.activate",
    "فلاسك_ابيسبيك_انوتاتيونس_مارشال_ويث": "flask_apispec.annotations.marshal_with",
    "فلاسك_ابيسبيك_انوتاتيونس_وراب_ويث": "flask_apispec.annotations.wrap_with",
    "فلاسك_ابيسبيك_انوتاتيونس_وس_كوارجس": "flask_apispec.annotations.use_kwargs",
    "فلاسك_ابيسبيك_باثس_ارجومينت_إلى_بارام": "flask_apispec.paths.argument_to_param",
    "فلاسك_ابيسبيك_باثس_رول_إلى_بارامس": "flask_apispec.paths.rule_to_params",
    "فلاسك_ابيسبيك_باثس_رول_إلى_مسار": "flask_apispec.paths.rule_to_path",
    "فلاسك_ابيسبيك_عروض_ريساورك_ميتا": "flask_apispec.views.ResourceMeta",
    "فلاسك_ابيسبيك_عروض_ميثود_ريساورك": "flask_apispec.views.MethodResource",
    "فلاسك_ابيسبيك_عروض_ميثود_ريساورك_ميتا": "flask_apispec.views.MethodResourceMeta",
    "فلاسك_ابيسبيك_عروض_ينهيريت": "flask_apispec.views.inherit",
    "فلاسك_ابيسبيك_غلاف_باكيد": "flask_apispec.wrapper.packed",
    "فلاسك_ابيسبيك_غلاف_غلاف": "flask_apispec.wrapper.Wrapper",
    "فلاسك_ابيسبيك_غلاف_غلاف_استدعاء_عرض": "flask_apispec.wrapper.Wrapper.call_view",
    "فلاسك_ابيسبيك_غلاف_غلاف_مارشال_نتيجة": "flask_apispec.wrapper.Wrapper.marshal_result",
    "فلاسك_ابيسبيك_غلاف_ونباك": "flask_apispec.wrapper.unpack",
    "فلاسك_ابيسبيك_غلاف_يدينتيتي": "flask_apispec.wrapper.identity",
    "فلاسك_ابيسبيك_وتيلس_انوتاتيون": "flask_apispec.utils.Annotation",
    "فلاسك_ابيسبيك_وتيلس_انوتاتيون_ريسولف": "flask_apispec.utils.Annotation.resolve",
    "فلاسك_ابيسبيك_وتيلس_انوتاتيون_ميرج": "flask_apispec.utils.Annotation.merge",
    "فلاسك_ابيسبيك_وتيلس_ريسولف_انوتاتيونس": "flask_apispec.utils.resolve_annotations",
    "فلاسك_ابيسبيك_وتيلس_ريسولف_ريساورك": "flask_apispec.utils.resolve_resource",
    "فلاسك_ابيسبيك_وتيلس_ريسولف_ريفس": "flask_apispec.utils.resolve_refs",
    "فلاسك_ابيسبيك_وتيلس_ريسولف_ستشيما": "flask_apispec.utils.resolve_schema",
    "فلاسك_ابيسبيك_وتيلس_ريف": "flask_apispec.utils.Ref",
    "فلاسك_ابيسبيك_وتيلس_ريف_ريسولف": "flask_apispec.utils.Ref.resolve",
    "فلاسك_ابيسبيك_وتيلس_ميرج_ريكورسيف": "flask_apispec.utils.merge_recursive",
    "فلاسك_ابيسبيك_يكستينسيون_فلاسك_ابي_سبيك": "flask_apispec.extension.FlaskApiSpec",
    "فلاسك_ابيسبيك_يكستينسيون_فلاسك_ابي_سبيك_أضف_سواجير_راوتيس": "flask_apispec.extension.FlaskApiSpec.add_swagger_routes",
    "فلاسك_ابيسبيك_يكستينسيون_فلاسك_ابي_سبيك_ريجيستير": "flask_apispec.extension.FlaskApiSpec.register",
    "فلاسك_ابيسبيك_يكستينسيون_فلاسك_ابي_سبيك_ريجيستير_يكسيستينج_ريساورسيس": "flask_apispec.extension.FlaskApiSpec.register_existing_resources",
    "فلاسك_ابيسبيك_يكستينسيون_فلاسك_ابي_سبيك_سواجير_جسون": "flask_apispec.extension.FlaskApiSpec.swagger_json",
    "فلاسك_ابيسبيك_يكستينسيون_فلاسك_ابي_سبيك_سواجير_وي": "flask_apispec.extension.FlaskApiSpec.swagger_ui",
    "فلاسك_ابيسبيك_يكستينسيون_فلاسك_ابي_سبيك_ينيت_اب": "flask_apispec.extension.FlaskApiSpec.init_app",
    "فلاسك_ابيسبيك_يكستينسيون_ماك_ابيسبيك": "flask_apispec.extension.make_apispec",
}

FLASK_APISPEC_CONSTS = {
}

IMPORT_MODULES = ['flask_apispec', 'flask_apispec.annotations', 'flask_apispec.apidoc', 'flask_apispec.extension', 'flask_apispec.paths', 'flask_apispec.utils', 'flask_apispec.views', 'flask_apispec.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:flask_apispec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_APISPEC_HELP = [
    "# flask_apispec - مكتبة flask_apispec للغة APL",
]

_FLASK_APISPEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_apispec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_APISPEC_CONSTS:
        return FLASK_APISPEC_CONSTS[word]
    if word in FLASK_APISPEC_FUNCS:
        return FLASK_APISPEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_APISPEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_APISPEC_TOKEN.sub(_flask_apispec_replace, text)
