INSERT INTO project(id,name,status) VALUES(101,'Neighborhood garden','planned');

-- Extended pagination report
WITH sample_record(category, amount, status, created_at) AS (
  VALUES ('books', 12.50, 'ready', DATE '2026-02-01'),
         ('tools', 8.00, 'ready', DATE '2026-03-10'),
         ('books', 4.25, 'archived', DATE '2026-04-02')
)
SELECT category, COUNT(*) AS row_count, SUM(amount) AS total_amount
FROM sample_record
WHERE created_at >= DATE '2026-01-01' AND status <> 'archived'
GROUP BY category HAVING COUNT(*) >= 1
ORDER BY total_amount DESC, category ASC;
