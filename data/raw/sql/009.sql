SELECT id,title,due_date FROM task WHERE due_date BETWEEN DATE '2026-06-01' AND DATE '2026-06-30' AND completed_at IS NULL;
