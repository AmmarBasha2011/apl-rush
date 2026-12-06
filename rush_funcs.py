"""مولّد تلقائياً — مكتبة rush لـ APL.

مكتبة rush للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rush، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUSH_FUNCS = {
    "روش_ثروتل_ثروتل": "rush.throttle.Throttle",
    "روش_ثروتل_ثروتل_اطّلع": "rush.throttle.Throttle.peek",
    "روش_ثروتل_ثروتل_امسح": "rush.throttle.Throttle.clear",
    "روش_ثروتل_ثروتل_تشيك": "rush.throttle.Throttle.check",
    "روش_حد_بيانات_حد_بيانات": "rush.limit_data.LimitData",
    "روش_حد_بيانات_حد_بيانات_اسديكت": "rush.limit_data.LimitData.asdict",
    "روش_حد_بيانات_حد_بيانات_انسخ_ويث": "rush.limit_data.LimitData.copy_with",
    "روش_حد_بيانات_كونفيرت_نص_إلى_تاريخ_ووقت": "rush.limit_data.convert_str_to_datetime",
    "روش_حد_بيانات_ميب_كونفيرت_نص_إلى_تاريخ_ووقت": "rush.limit_data.maybe_convert_str_to_datetime",
    "روش_ستوريس_أساس_أساس_ستور": "rush.stores.base.BaseStore",
    "روش_ستوريس_أساس_أساس_ستور_جلب": "rush.stores.base.BaseStore.get",
    "روش_ستوريس_أساس_أساس_ستور_جلب_ويث_وقت": "rush.stores.base.BaseStore.get_with_time",
    "روش_ستوريس_أساس_أساس_ستور_ضبط": "rush.stores.base.BaseStore.set",
    "روش_ستوريس_أساس_أساس_ستور_ضبط_ويث_وقت": "rush.stores.base.BaseStore.set_with_time",
    "روش_ستوريس_أساس_أساس_ستور_كورينت_وقت": "rush.stores.base.BaseStore.current_time",
    "روش_ستوريس_أساس_أساس_ستور_كومبار_اند_سواب": "rush.stores.base.BaseStore.compare_and_swap",
    "روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور": "rush.stores.dictionary.DictionaryStore",
    "روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور_جلب": "rush.stores.dictionary.DictionaryStore.get",
    "روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور_ضبط": "rush.stores.dictionary.DictionaryStore.set",
    "روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور_كومبار_اند_سواب": "rush.stores.dictionary.DictionaryStore.compare_and_swap",
    "روش_ستوريس_ريديس_بارس": "rush.stores.redis.parse",
    "روش_ستوريس_ريديس_ريديس_ستور": "rush.stores.redis.RedisStore",
    "روش_ستوريس_ريديس_ريديس_ستور_جلب": "rush.stores.redis.RedisStore.get",
    "روش_ستوريس_ريديس_ريديس_ستور_ضبط": "rush.stores.redis.RedisStore.set",
    "روش_ستوريس_ريديس_ريديس_ستور_كورينت_وقت": "rush.stores.redis.RedisStore.current_time",
    "روش_ستوريس_ريديس_ريديس_ستور_كومبار_اند_سواب": "rush.stores.redis.RedisStore.compare_and_swap",
    "روش_كوتا_كوتا": "rush.quota.Quota",
    "روش_كوتا_كوتا_بير_ثانية": "rush.quota.Quota.per_second",
    "روش_كوتا_كوتا_بير_دقيقة": "rush.quota.Quota.per_minute",
    "روش_كوتا_كوتا_بير_ساعة": "rush.quota.Quota.per_hour",
    "روش_كوتا_كوتا_بير_يوم": "rush.quota.Quota.per_day",
    "روش_كونتريب_مزخرف_ثروتل_مزخرف": "rush.contrib.decorator.ThrottleDecorator",
    "روش_كونتريب_مزخرف_ثروتل_مزخرف_نوم_اند_إعادة_محاولة": "rush.contrib.decorator.ThrottleDecorator.sleep_and_retry",
    "روش_كونتريب_مزخرف_ثروتل_يكسيديد": "rush.contrib.decorator.ThrottleExceeded",
    "روش_ليميتيرس_أساس_أساس_ليميتير": "rush.limiters.base.BaseLimiter",
    "روش_ليميتيرس_أساس_أساس_ليميتير_ريسيت": "rush.limiters.base.BaseLimiter.reset",
    "روش_ليميتيرس_أساس_أساس_ليميتير_معدل_حد": "rush.limiters.base.BaseLimiter.rate_limit",
    "روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير": "rush.limiters.periodic.PeriodicLimiter",
    "روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير_ريسيت": "rush.limiters.periodic.PeriodicLimiter.reset",
    "روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير_معدل_حد": "rush.limiters.periodic.PeriodicLimiter.rate_limit",
    "روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير_نتيجة_فروم_كوتا": "rush.limiters.periodic.PeriodicLimiter.result_from_quota",
    "روش_ليميتيرس_جكرا_جينيريك_سيل_راتيليميتير": "rush.limiters.gcra.GenericCellRatelimiter",
    "روش_ليميتيرس_جكرا_جينيريك_سيل_راتيليميتير_ريسيت": "rush.limiters.gcra.GenericCellRatelimiter.reset",
    "روش_ليميتيرس_جكرا_جينيريك_سيل_راتيليميتير_معدل_حد": "rush.limiters.gcra.GenericCellRatelimiter.rate_limit",
    "روش_ليميتيرس_ريديس_جكرا_جينيريك_سيل_راتيليميتير": "rush.limiters.redis_gcra.GenericCellRatelimiter",
    "روش_ليميتيرس_ريديس_جكرا_جينيريك_سيل_راتيليميتير_ريسيت": "rush.limiters.redis_gcra.GenericCellRatelimiter.reset",
    "روش_ليميتيرس_ريديس_جكرا_جينيريك_سيل_راتيليميتير_معدل_حد": "rush.limiters.redis_gcra.GenericCellRatelimiter.rate_limit",
    "روش_نتيجة_معدل_حد_نتيجة": "rush.result.RateLimitResult",
    "روش_نتيجة_معدل_حد_نتيجة_إعادة_محاولة_عند": "rush.result.RateLimitResult.retry_at",
    "روش_نتيجة_معدل_حد_نتيجة_ريسيتس_عند": "rush.result.RateLimitResult.resets_at",
    "روش_يكسيبتيونس_اتوميك_وبيراتيون_خطأ": "rush.exceptions.AtomicOperationError",
    "روش_يكسيبتيونس_بيانات_تشانجيد_ين_ستور_خطأ": "rush.exceptions.DataChangedInStoreError",
    "روش_يكسيبتيونس_روش_خطأ": "rush.exceptions.RushError",
    "روش_يكسيبتيونس_ريديس_ستور_خطأ": "rush.exceptions.RedisStoreError",
    "روش_يكسيبتيونس_ميسماتشيد_بيانات_خطأ": "rush.exceptions.MismatchedDataError",
    "روش_يكسيبتيونس_ينفاليد_ريديس_URL": "rush.exceptions.InvalidRedisURL",
}

RUSH_CONSTS = {
    "روش_حد_بيانات_تاريخ_ووقت_فورمات": "rush.limit_data.DATETIME_FORMAT",
    "روش_ليميتيرس_ريديس_جكرا_APPLY_راتيليميت_LUA": "rush.limiters.redis_gcra.APPLY_RATELIMIT_LUA",
    "روش_ليميتيرس_ريديس_جكرا_CHECK_راتيليميت_LUA": "rush.limiters.redis_gcra.CHECK_RATELIMIT_LUA",
}

IMPORT_MODULES = ['rush', 'rush.contrib.decorator', 'rush.exceptions', 'rush.limit_data', 'rush.limiters.base', 'rush.limiters.gcra', 'rush.limiters.periodic', 'rush.limiters.redis_gcra', 'rush.quota', 'rush.result', 'rush.stores.base', 'rush.stores.dictionary', 'rush.stores.redis', 'rush.throttle']
IMPORT_CHECK = r"(?<![\w.])(?:rush)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUSH_HELP = [
    "# rush - مكتبة rush للغة APL",
]

_RUSH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rush_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUSH_CONSTS:
        return RUSH_CONSTS[word]
    if word in RUSH_FUNCS:
        return RUSH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUSH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUSH_TOKEN.sub(_rush_replace, text)
