SELECT o.id, o.customer_id, o.total, o.created_at
FROM customers c
JOIN orders o ON o.customer_id = c.id
WHERE c.city = 'Damascus'
  AND o.created_at >= '2025-01-01'
  AND o.created_at <  '2026-01-01'
ORDER BY o.total DESC;