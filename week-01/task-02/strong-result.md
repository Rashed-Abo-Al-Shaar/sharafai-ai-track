الاستعلام المحسّن
sql
SELECT o.id, o.customer_id, o.total, o.created_at
FROM orders o
JOIN customers c ON c.id = o.customer_id
WHERE c.city = 'Damascus'
  AND o.created_at >= '2025-01-01'
  AND o.created_at <  '2026-01-01'
ORDER BY o.total DESC;
أوامر إنشاء الفهارس
sql
-- فهرس على جدول العملاء: للبحث عن المدينة (يغطي id تلقائياً لأنه المفتاح الأساسي في InnoDB)
CREATE INDEX idx_customers_city ON customers (city);

-- فهرس مركّب على الطلبات: العميل أولاً ثم التاريخ
CREATE INDEX idx_orders_customer_created ON orders (customer_id, created_at);

للتأكد من الخطة بعد الإنشاء:

sql
EXPLAIN SELECT ... ;  -- ابحث عن type = ref/range وعدم ظهور Using filesort الكبير أو Using temporary
الشرح (3 نقاط)
إزالة YEAR(created_at) (Sargable): تطبيق دالة على العمود يمنع MySQL من استخدام أي فهرس عليه، فيقرأ الـ 5 مليون صف كلها (Full Table Scan). استبدلناها بنطاق >= '2025-01-01' AND < '2026-01-01' فيصبح الشرط قابلاً للاستفادة من الفهرس (Range Scan). استخدمنا < للحد الأعلى بدل <= '2025-12-31' حتى لا نفقد طلبات يوم 31 ديسمبر بعد الساعة 00:00:00.
استبدال IN (SELECT ...) بـ JOIN: يبدأ المحسّن من جدول customers ويفلتر على city عبر الفهرس idx_customers_city، ثم لكل عميل يذهب مباشرة إلى orders عبر الفهرس المركّب (customer_id, created_at) الذي يخدم شرط الربط وشرط التاريخ معاً. (ملاحظة: MySQL 5.6+ يحوّل بعض الاستعلامات الفرعية تلقائياً إلى semi-join، لكن كتابة JOIN صراحةً تضمن خطة أوضح وأكثر قابلية للتنبؤ.)
استبدال SELECT * بالأعمدة المطلوبة: يقلل حجم البيانات المنقولة والمقروءة، ويفتح المجال لاستخدام فهرس مغطّي (Covering Index) إذا احتجنا أعمدة قليلة فقط. أما ترتيب أعمدة الفهرس المركّب (customer_id ثم created_at) فهو لأن شرط المساواة/الربط يأتي أولاً ثم شرط النطاق، وهي القاعدة الصحيحة لترتيب الأعمدة.

ملاحظة مهمة: ORDER BY total DESC سيبقى يحتاج عملية ترتيب (filesort) على النتيجة المفلترة، لأن الفهرس الحالي لا يرتّب حسب total. هذا مقبول عادةً لأن عدد الصفوف بعد الفلترة أصغر بكثير. وإن كانت النتيجة ما زالت كبيرة جداً وكنت تعرض الأعلى فقط، فأضف LIMIT 100 ليستفيد MySQL من تحسين top-N sort.