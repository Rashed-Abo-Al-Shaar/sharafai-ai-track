تحسين الاستعلام خطوة بخطوة
المشاكل بالاستعلام الأصلي

1. YEAR(created_at) = 2025: لما تحط دالة على العمود، MySQL ما بيقدر يستخدم index على created_at. بيضطر يحسب YEAR() لكل صف من الـ 5 مليون (Full Table Scan). هاد أكبر سبب للبطء.

2. SELECT *: بيجبر MySQL يقرأ كل الأعمدة من الجدول، وبيمنع استخدام covering index.

3. IN (subquery): بالنسخ الحديثة من MySQL (5.6+) بيتحول غالباً لـ semi-join، بس كتابته كـ JOIN أوضح وأضمن للـ optimizer.

الاستعلام المحسّن
sql
SELECT o.id, o.customer_id, o.total, o.created_at
FROM customers c
JOIN orders o ON o.customer_id = c.id
WHERE c.city = 'Damascus'
  AND o.created_at >= '2025-01-01'
  AND o.created_at <  '2026-01-01'
ORDER BY o.total DESC;

لاحظ إنو استبدلنا YEAR(created_at) = 2025 بـ range (من أول 2025 لحد قبل أول 2026). هيك العمود بيضل "نظيف" وبيقدر يستخدم الـ index. استخدمنا >= و< وليس BETWEEN، لأن BETWEEN '2025-01-01' AND '2025-12-31' بيفوّت الطلبات اللي صارت يوم 31 كانون الأول بعد منتصف الليل.

الـ Indexes المطلوبة
sql
-- 1) للبحث عن زبائن دمشق بسرعة
CREATE INDEX idx_customers_city ON customers (city);

-- 2) للجدول الكبير: customer_id أولاً (equality / join)، ثم created_at (range)
CREATE INDEX idx_orders_customer_created ON orders (customer_id, created_at, total);
في InnoDB، أي secondary index بيحتوي تلقائياً على الـ PK. يعني idx_customers_city فعلياً هو (city, id)، وما في داعي تضيف id بإيدك.
ترتيب أعمدة الـ composite index مهم: العمود يلي عليه = أو join بيجي أول، وبعده العمود يلي عليه range. لو عكسنا الترتيب، الـ range على created_at بيوقف استخدام الأعمدة اللي بعده.
إضافة total بآخر الـ index بتخلي الاستعلام يتنفذ بدون ما يرجع للجدول نفسه (covering index) بشرط ما تطلب أعمدة تانية.
ليش أسرع؟ (مثال بالأرقام)

نفترض فيه 2,000 زبون من دمشق، ولكل واحد حوالي 3 طلبات بسنة 2025:

	قبل	بعد
طريقة الوصول	قراءة 5,000,000 صف وحساب YEAR() لكل صف	2,000 بحث بالـ index، وكل بحث بيقرأ ~3 صفوف
الصفوف المقروءة	~5,000,000	~6,000
الـ Sort	على الناتج	على ~6,000 صف بس
ملاحظات إضافية
ORDER BY total DESC لازم يعمل filesort لأن الـ index ما بيرتب حسب total. بس بعد التحسين الفرز صار على آلاف الصفوف بدل ملايين، فصار رخيص. إذا بتعرض أول صفحة بس، أضف LIMIT 50.
تحقق دايماً بـ EXPLAIN قبل وبعد:
sql
EXPLAIN SELECT ... ;

دور على: type = ref/range (مو ALL)، وkey يكون الـ index الجديد، وExtra فيها Using index إذا صار covering.

إذا بدك أعمدة زيادة من orders، شيل total من الـ index أو اتركه وقبل بالرجوع للجدول. الـ index بيضل مفيد بالحالتين.