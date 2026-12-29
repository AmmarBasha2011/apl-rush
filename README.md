Last updated: 2026-12-06

# مكتبة rush للغة APL

مكتبة rush للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rush`.

## التثبيت

```
عمار مكتبة تحميل rush
```

أو من داخل مشروعك:

```apl
استورد rush
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rush`، فلازم تكون متسطبة:

```
pip install rush
```

## الكلمات اللي بتضيفها

**59 عنصراً عربياً** (الدوال: 56، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روش_ثروتل_ثروتل` | `rush.throttle.Throttle` | دالة |
| `روش_ثروتل_ثروتل_اطّلع` | `rush.throttle.Throttle.peek` | دالة |
| `روش_ثروتل_ثروتل_امسح` | `rush.throttle.Throttle.clear` | دالة |
| `روش_ثروتل_ثروتل_تشيك` | `rush.throttle.Throttle.check` | دالة |
| `روش_حد_بيانات_حد_بيانات` | `rush.limit_data.LimitData` | دالة |
| `روش_حد_بيانات_حد_بيانات_اسديكت` | `rush.limit_data.LimitData.asdict` | دالة |
| `روش_حد_بيانات_حد_بيانات_انسخ_ويث` | `rush.limit_data.LimitData.copy_with` | دالة |
| `روش_حد_بيانات_كونفيرت_نص_إلى_تاريخ_ووقت` | `rush.limit_data.convert_str_to_datetime` | دالة |
| `روش_حد_بيانات_ميب_كونفيرت_نص_إلى_تاريخ_ووقت` | `rush.limit_data.maybe_convert_str_to_datetime` | دالة |
| `روش_ستوريس_أساس_أساس_ستور` | `rush.stores.base.BaseStore` | دالة |
| `روش_ستوريس_أساس_أساس_ستور_جلب` | `rush.stores.base.BaseStore.get` | دالة |
| `روش_ستوريس_أساس_أساس_ستور_جلب_ويث_وقت` | `rush.stores.base.BaseStore.get_with_time` | دالة |
| `روش_ستوريس_أساس_أساس_ستور_ضبط` | `rush.stores.base.BaseStore.set` | دالة |
| `روش_ستوريس_أساس_أساس_ستور_ضبط_ويث_وقت` | `rush.stores.base.BaseStore.set_with_time` | دالة |
| `روش_ستوريس_أساس_أساس_ستور_كورينت_وقت` | `rush.stores.base.BaseStore.current_time` | دالة |
| `روش_ستوريس_أساس_أساس_ستور_كومبار_اند_سواب` | `rush.stores.base.BaseStore.compare_and_swap` | دالة |
| `روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور` | `rush.stores.dictionary.DictionaryStore` | دالة |
| `روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور_جلب` | `rush.stores.dictionary.DictionaryStore.get` | دالة |
| `روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور_ضبط` | `rush.stores.dictionary.DictionaryStore.set` | دالة |
| `روش_ستوريس_ديكتيوناري_ديكتيوناري_ستور_كومبار_اند_سواب` | `rush.stores.dictionary.DictionaryStore.compare_and_swap` | دالة |
| `روش_ستوريس_ريديس_بارس` | `rush.stores.redis.parse` | دالة |
| `روش_ستوريس_ريديس_ريديس_ستور` | `rush.stores.redis.RedisStore` | دالة |
| `روش_ستوريس_ريديس_ريديس_ستور_جلب` | `rush.stores.redis.RedisStore.get` | دالة |
| `روش_ستوريس_ريديس_ريديس_ستور_ضبط` | `rush.stores.redis.RedisStore.set` | دالة |
| `روش_ستوريس_ريديس_ريديس_ستور_كورينت_وقت` | `rush.stores.redis.RedisStore.current_time` | دالة |
| `روش_ستوريس_ريديس_ريديس_ستور_كومبار_اند_سواب` | `rush.stores.redis.RedisStore.compare_and_swap` | دالة |
| `روش_كوتا_كوتا` | `rush.quota.Quota` | دالة |
| `روش_كوتا_كوتا_بير_ثانية` | `rush.quota.Quota.per_second` | دالة |
| `روش_كوتا_كوتا_بير_دقيقة` | `rush.quota.Quota.per_minute` | دالة |
| `روش_كوتا_كوتا_بير_ساعة` | `rush.quota.Quota.per_hour` | دالة |
| `روش_كوتا_كوتا_بير_يوم` | `rush.quota.Quota.per_day` | دالة |
| `روش_كونتريب_مزخرف_ثروتل_مزخرف` | `rush.contrib.decorator.ThrottleDecorator` | دالة |
| `روش_كونتريب_مزخرف_ثروتل_مزخرف_نوم_اند_إعادة_محاولة` | `rush.contrib.decorator.ThrottleDecorator.sleep_and_retry` | دالة |
| `روش_كونتريب_مزخرف_ثروتل_يكسيديد` | `rush.contrib.decorator.ThrottleExceeded` | دالة |
| `روش_ليميتيرس_أساس_أساس_ليميتير` | `rush.limiters.base.BaseLimiter` | دالة |
| `روش_ليميتيرس_أساس_أساس_ليميتير_ريسيت` | `rush.limiters.base.BaseLimiter.reset` | دالة |
| `روش_ليميتيرس_أساس_أساس_ليميتير_معدل_حد` | `rush.limiters.base.BaseLimiter.rate_limit` | دالة |
| `روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير` | `rush.limiters.periodic.PeriodicLimiter` | دالة |
| `روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير_ريسيت` | `rush.limiters.periodic.PeriodicLimiter.reset` | دالة |
| `روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير_معدل_حد` | `rush.limiters.periodic.PeriodicLimiter.rate_limit` | دالة |
| `روش_ليميتيرس_بيريوديك_بيريوديك_ليميتير_نتيجة_فروم_كوتا` | `rush.limiters.periodic.PeriodicLimiter.result_from_quota` | دالة |
| `روش_ليميتيرس_جكرا_جينيريك_سيل_راتيليميتير` | `rush.limiters.gcra.GenericCellRatelimiter` | دالة |
| `روش_ليميتيرس_جكرا_جينيريك_سيل_راتيليميتير_ريسيت` | `rush.limiters.gcra.GenericCellRatelimiter.reset` | دالة |
| `روش_ليميتيرس_جكرا_جينيريك_سيل_راتيليميتير_معدل_حد` | `rush.limiters.gcra.GenericCellRatelimiter.rate_limit` | دالة |
| `روش_ليميتيرس_ريديس_جكرا_جينيريك_سيل_راتيليميتير` | `rush.limiters.redis_gcra.GenericCellRatelimiter` | دالة |
| `روش_ليميتيرس_ريديس_جكرا_جينيريك_سيل_راتيليميتير_ريسيت` | `rush.limiters.redis_gcra.GenericCellRatelimiter.reset` | دالة |
| `روش_ليميتيرس_ريديس_جكرا_جينيريك_سيل_راتيليميتير_معدل_حد` | `rush.limiters.redis_gcra.GenericCellRatelimiter.rate_limit` | دالة |
| `روش_نتيجة_معدل_حد_نتيجة` | `rush.result.RateLimitResult` | دالة |
| `روش_نتيجة_معدل_حد_نتيجة_إعادة_محاولة_عند` | `rush.result.RateLimitResult.retry_at` | دالة |
| `روش_نتيجة_معدل_حد_نتيجة_ريسيتس_عند` | `rush.result.RateLimitResult.resets_at` | دالة |
| `روش_يكسيبتيونس_اتوميك_وبيراتيون_خطأ` | `rush.exceptions.AtomicOperationError` | دالة |
| `روش_يكسيبتيونس_بيانات_تشانجيد_ين_ستور_خطأ` | `rush.exceptions.DataChangedInStoreError` | دالة |
| `روش_يكسيبتيونس_روش_خطأ` | `rush.exceptions.RushError` | دالة |
| `روش_يكسيبتيونس_ريديس_ستور_خطأ` | `rush.exceptions.RedisStoreError` | دالة |
| `روش_يكسيبتيونس_ميسماتشيد_بيانات_خطأ` | `rush.exceptions.MismatchedDataError` | دالة |
| `روش_يكسيبتيونس_ينفاليد_ريديس_URL` | `rush.exceptions.InvalidRedisURL` | دالة |
| `روش_حد_بيانات_تاريخ_ووقت_فورمات` | `rush.limit_data.DATETIME_FORMAT` | ثابت |
| `روش_ليميتيرس_ريديس_جكرا_APPLY_راتيليميت_LUA` | `rush.limiters.redis_gcra.APPLY_RATELIMIT_LUA` | ثابت |
| `روش_ليميتيرس_ريديس_جكرا_CHECK_راتيليميت_LUA` | `rush.limiters.redis_gcra.CHECK_RATELIMIT_LUA` | ثابت |
