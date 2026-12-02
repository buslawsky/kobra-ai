SELECT project_id,COUNT(*) AS open_count FROM task WHERE completed_at IS NULL GROUP BY project_id HAVING COUNT(*)>=2 ORDER BY open_count DESC;
