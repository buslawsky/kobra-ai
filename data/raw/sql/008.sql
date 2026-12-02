SELECT customer_id,SUM(amount) AS lifetime_total FROM invoice WHERE issued_at>=DATE '2026-01-01' GROUP BY customer_id ORDER BY lifetime_total DESC;
