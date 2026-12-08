"""مولّد تلقائياً — مكتبة langchain_typesafe لـ APL.

مكتبة langchain_typesafe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_typesafe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_TYPESAFE_FUNCS = {
    "لانجتشين_تيبيساف_كلاسيفير_نوع_ساف_كلاسيفير": "langchain_typesafe.classifier.TypeSafeClassifier",
    "لانجتشين_تيبيساف_كلاسيفير_نوع_ساف_كلاسيفير_جلب_لك_ناميسباك": "langchain_typesafe.classifier.TypeSafeClassifier.get_lc_namespace",
    "لانجتشين_تيبيساف_كلاسيفير_نوع_ساف_كلاسيفير_هل_لك_سيرياليزابل": "langchain_typesafe.classifier.TypeSafeClassifier.is_lc_serializable",
    "لانجتشين_تيبيساف_كلينت_بارس_ريسبونس": "langchain_typesafe.client.parse_response",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_API_خطأ": "langchain_typesafe.client.TypeSafeAPIError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_API_ريسبونس_فاليداتيون_خطأ": "langchain_typesafe.client.TypeSafeAPIResponseValidationError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_API_كونيكتيون_خطأ": "langchain_typesafe.client.TypeSafeAPIConnectionError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_API_مهلة_خطأ": "langchain_typesafe.client.TypeSafeAPITimeoutError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_اوثينتيكاتيون_خطأ": "langchain_typesafe.client.TypeSafeAuthenticationError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_باد_ريكويست_خطأ": "langchain_typesafe.client.TypeSafeBadRequestError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_بيرميسيون_دينيد_خطأ": "langchain_typesafe.client.TypeSafePermissionDeniedError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_خطأ": "langchain_typesafe.client.TypeSafeError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_معدل_حد_خطأ": "langchain_typesafe.client.TypeSafeRateLimitError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_نوت_فاوند_خطأ": "langchain_typesafe.client.TypeSafeNotFoundError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_ونبروسيسابل_ينتيتي_خطأ": "langchain_typesafe.client.TypeSafeUnprocessableEntityError",
    "لانجتشين_تيبيساف_كلينت_نوع_ساف_ينتيرنال_سيرفير_خطأ": "langchain_typesafe.client.TypeSafeInternalServerError",
    "لانجتشين_تيبيساف_يكسبيريمينتال_ميدليوار_اوتو_نمط_اوتو_نمط_ميدليوار": "langchain_typesafe.experimental.middleware.auto_mode.AutoModeMiddleware",
    "لانجتشين_تيبيساف_يكسبيريمينتال_ميدليوار_موديل_راوتير_موديل_راوتير_ميدليوار": "langchain_typesafe.experimental.middleware.model_router.ModelRouterMiddleware",
}

LANGCHAIN_TYPESAFE_CONSTS = {
    "لانجتشين_تيبيساف_كلاسيفير_TYPE_تشيكينج": "langchain_typesafe.classifier.TYPE_CHECKING",
    "لانجتشين_تيبيساف_يكسبيريمينتال_ميدليوار_اوتو_نمط_TYPE_تشيكينج": "langchain_typesafe.experimental.middleware.auto_mode.TYPE_CHECKING",
    "لانجتشين_تيبيساف_يكسبيريمينتال_ميدليوار_موديل_راوتير_TYPE_تشيكينج": "langchain_typesafe.experimental.middleware.model_router.TYPE_CHECKING",
}

IMPORT_MODULES = ['langchain_typesafe', 'langchain_typesafe.classifier', 'langchain_typesafe.client', 'langchain_typesafe.experimental.middleware.auto_mode', 'langchain_typesafe.experimental.middleware.model_router']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_typesafe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_TYPESAFE_HELP = [
    "# langchain_typesafe - مكتبة langchain_typesafe للغة APL",
]

_LANGCHAIN_TYPESAFE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_typesafe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_TYPESAFE_CONSTS:
        return LANGCHAIN_TYPESAFE_CONSTS[word]
    if word in LANGCHAIN_TYPESAFE_FUNCS:
        return LANGCHAIN_TYPESAFE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_TYPESAFE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_TYPESAFE_TOKEN.sub(_langchain_typesafe_replace, text)
