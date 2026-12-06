SELECT o.id, o.customer_id, o.total, o.created_at
FROM orders o
JOIN customers c ON c.id = o.customer_id
WHERE c.city = 'Damascus'
  AND o.created_at >= '2025-01-01'
  AND o.created_at <  '2026-01-01'
ORDER BY o.total DESC;

-- فهرس على جدول العملاء: للبحث عن المدينة (يغطي id تلقائياً لأنه المفتاح الأساسي في InnoDB)
CREATE INDEX idx_customers_city ON customers (city);

-- فهرس مركّب على الطلبات: العميل أولاً ثم التاريخ
CREATE INDEX idx_orders_customer_created ON orders (customer_id, created_at);

EXPLAIN SELECT ... ;  -- ابحث عن type = ref/range وعدم ظهور Using filesort الكبير أو Using temporary