=== 00-Inbox/voice-notes-idea.md ===
---
id: 20261119-01
title: فكرة: ملاحظات صوتية
type: note
tags: [idea]
status: active
kind: opinion
sensitivity: internal
source: المستخدم
created: 2026-11-19
updated: 2026-11-19
links: []
---

## الخلاصة
فكرة غير مصنّفة بعد: تحويل الملاحظات الصوتية إلى نص قبل الحفظ.

=== 01-Projects/booking-app.md ===
---
id: 20261102-02
title: تطبيق حجوزات
type: project
tags: [mobile, booking]
status: waiting
kind: mixed
sensitivity: internal
source: المستخدم
created: 2026-11-02
updated: 2026-11-03
links: [pdpl-notes]
---

## الخلاصة
تطبيق حجز مواعيد لعيادات. بانتظار موافقة العميل على العرض.

## المحتوى
- يحتاج تخزين بيانات شخصية للمراجعين [حقيقة] (2026-11-03)

## مرتبط بـ
- [[pdpl-notes]] — التطبيق يعالج بيانات شخصية

## أسئلة مفتوحة
- أين تُستضاف البيانات؟

=== 01-Projects/store-project.md ===
---
id: 20261102-01
title: متجر إلكتروني للعميل
type: project
tags: [nextjs, ecommerce]
status: active
kind: mixed
sensitivity: internal
source: المستخدم
created: 2026-11-02
updated: 2026-11-18
links: [client-store-owner, nextjs-caching, decision-postgres, web-performance]
---

## الخلاصة
متجر Next.js لبيع منتجات محلية. التسليم نهاية ديسمبر.

## المحتوى
- الصفحة الرئيسية بطيئة على الجوال [حقيقة] (2026-11-12)
- العميل يريد الدفع عند الاستلام [حقيقة] (2026-11-04)
- أتوقع أن التخزين المؤقت يحل البطء [افتراض] (2026-11-12)

## المهام التالية
- قياس الأداء قبل وبعد التخزين المؤقت

## مرتبط بـ
- [[client-store-owner]] — صاحب المشروع
- [[nextjs-caching]] — حل مرشح للبطء
- [[decision-postgres]] — قاعدة بيانات المشروع
- [[web-performance]] — المجال الذي يتبعه

## أسئلة مفتوحة
- هل البطء من الصور أم من الاستعلامات؟

=== 02-Areas/web-performance.md ===
---
id: 20261102-03
title: أداء الويب
type: area
tags: [performance]
status: active
kind: mixed
sensitivity: public
source: المستخدم
created: 2026-11-02
updated: 2026-11-12
links: [nextjs-caching, store-project]
---

## الخلاصة
مجال مستمر: قياس السرعة وتحسينها في كل مشروع.

## المحتوى
- أقيس دائمًا قبل أي تحسين [رأي] (2026-11-02)

## مرتبط بـ
- [[nextjs-caching]] — تقنية ضمن المجال
- [[store-project]] — المشروع الذي يطبّقها الآن

=== 03-Resources/nextjs-caching.md ===
---
id: 20261105-01
title: التخزين المؤقت في Next.js
type: resource
tags: [nextjs, caching, performance]
status: active
kind: assumption
sensitivity: public
source: مقال قرأه المستخدم (الرابط غير محفوظ)
created: 2026-11-05
updated: 2026-11-12
links: [store-project, web-performance]
---

## الخلاصة
التخزين المؤقت للصفحات والبيانات يقلّل زمن الاستجابة.

## المحتوى
- قرأت أن التحسين قد يصل 40% [افتراض] (2026-11-05)

## مرتبط بـ
- [[store-project]] — المشروع يعاني بطء الصفحات
- [[web-performance]] — يتبع هذا المجال

## أسئلة مفتوحة
- ما مصدر نسبة 40%؟

=== 03-Resources/pdpl-notes.md ===
---
id: 20261106-01
title: ملاحظات عن حماية البيانات الشخصية
type: resource
tags: [privacy, compliance]
status: active
kind: assumption
sensitivity: internal
source: ملاحظات المستخدم من ورشة عمل
created: 2026-11-06
updated: 2026-11-06
links: [booking-app]
---

## الخلاصة
نقاط للتحقق منها قبل معالجة بيانات شخصية في أي تطبيق.

## المحتوى
- يجب مراجعة متطلبات الموافقة والاحتفاظ بالبيانات مع مختص [افتراض] (2026-11-06)

## مرتبط بـ
- [[booking-app]] — أول مشروع يحتاج هذه المراجعة

=== 05-People/client-store-owner.md ===
---
id: 20261104-01
title: صاحب المتجر (عميل خيالي)
type: person
tags: [client]
status: active
kind: fact
sensitivity: confidential
source: المستخدم
created: 2026-11-04
updated: 2026-11-04
links: [store-project]
---

## الخلاصة
عميل مشروع المتجر. يفضّل التواصل برسائل قصيرة.

## المحتوى
- يراجع التسليمات كل خميس [حقيقة] (2026-11-04)

## مرتبط بـ
- [[store-project]] — مشروعه

=== 06-Decisions/decision-postgres.md ===
---
id: 20261110-01
title: اختيار PostgreSQL لقاعدة بيانات المتجر
type: decision
tags: [database]
status: done
kind: opinion
sensitivity: internal
source: المستخدم
created: 2026-11-10
updated: 2026-11-10
links: [store-project]
---

## القرار
استخدام PostgreSQL بدل MongoDB.

## السياق
بيانات الطلبات والمخزون مترابطة.

## البدائل المدروسة
- MongoDB

## السبب
العلاقات والمعاملات أهم من مرونة المخطط في هذا المشروع.

## النتيجة المتوقعة
استعلامات تقارير أبسط.

## تاريخ المراجعة
2026-12-10

## النتيجة الفعلية

## مرتبط بـ
- [[store-project]] — المشروع المعني

=== 07-Reviews/2026-W47.md ===
---
id: 20261120-01
title: مراجعة الأسبوع 47
type: review
tags: [weekly]
status: done
kind: mixed
sensitivity: internal
source: المستخدم
created: 2026-11-20
updated: 2026-11-20
links: [store-project, booking-app]
---

## الجديد
- صفحة [[nextjs-caching]] وقرار [[decision-postgres]].

## المشاريع والقرارات
- [[booking-app]] راكد منذ 17 يومًا.

## الفجوات
- نسبة 40% في [[nextjs-caching]] بلا مصدر.

## الأولويات
- [[store-project]]: قياس الأداء.
- [[booking-app]]: متابعة العميل.

=== 08-Index/CHANGELOG.md ===
# CHANGELOG

- 2026-11-02 | /start | PROFILE | تأسيس المكتبة
- 2026-11-05 | /capture | nextjs-caching | صفحة جديدة
- 2026-11-10 | /decision | decision-postgres | قرار جديد
- 2026-11-20 | /review | 2026-W47 | مراجعة أسبوعية

=== 08-Index/INDEX.md ===
# INDEX

| id | title | folder | type | tags | status | sensitivity | updated | description |
|---|---|---|---|---|---|---|---|---|
| 20261119-01 | [[voice-notes-idea]] فكرة: ملاحظات صوتية | 00-Inbox | note | idea | active | internal | 2026-11-19 | فكرة غير مصنّفة بعد: تحويل الملاحظات الصوتية إلى نص قبل الحفظ. |
| 20261102-01 | [[store-project]] متجر إلكتروني للعميل | 01-Projects | project | nextjs, ecommerce | active | internal | 2026-11-18 | متجر Next.js لبيع منتجات محلية. التسليم نهاية ديسمبر. |
| 20261102-02 | [[booking-app]] تطبيق حجوزات | 01-Projects | project | mobile, booking | waiting | internal | 2026-11-03 | تطبيق حجز مواعيد لعيادات. بانتظار موافقة العميل على العرض. |
| 20261102-03 | [[web-performance]] أداء الويب | 02-Areas | area | performance | active | public | 2026-11-12 | مجال مستمر: قياس السرعة وتحسينها في كل مشروع. |
| 20261105-01 | [[nextjs-caching]] التخزين المؤقت في Next.js | 03-Resources | resource | nextjs, caching, performance | active | public | 2026-11-12 | التخزين المؤقت للصفحات والبيانات يقلّل زمن الاستجابة. |
| 20261106-01 | [[pdpl-notes]] ملاحظات عن حماية البيانات الشخصية | 03-Resources | resource | privacy, compliance | active | internal | 2026-11-06 | نقاط للتحقق منها قبل معالجة بيانات شخصية في أي تطبيق. |
| 20261104-01 | [[client-store-owner]] صاحب المتجر (عميل خيالي) | 05-People | person | client | active | confidential | 2026-11-04 | عميل مشروع المتجر. يفضّل التواصل برسائل قصيرة. |
| 20261110-01 | [[decision-postgres]] اختيار PostgreSQL لقاعدة بيانات المتجر | 06-Decisions | decision | database | done | internal | 2026-11-10 | استخدام PostgreSQL بدل MongoDB. |
| 20261120-01 | [[2026-W47]] مراجعة الأسبوع 47 | 07-Reviews | review | weekly | done | internal | 2026-11-20 | صفحة [[nextjs-caching]] وقرار [[decision-postgres]]. |

=== 08-Index/PROFILE.md ===
# PROFILE

مكتبة نموذجية خيالية للتجربة. الأسماء والأرقام فيها غير حقيقية.

- الدور: مطوّر ويب مستقل
- المشاريع النشطة: متجر إلكتروني لعميل، تطبيق حجوزات
- المجالات: أداء الويب، حماية البيانات
- نوع المحتوى: ملاحظات اجتماعات، روابط مقالات، لقطات شاشة
- الهدف: قرارات تقنية أسرع وتسعير أدق
- وضع التشغيل: A
- قراءة الصور: نعم · جلب الروابط: نعم · الجدولة: لا
