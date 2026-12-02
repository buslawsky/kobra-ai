SELECT p.name,t.title FROM project p JOIN task t ON t.project_id=p.id WHERE t.completed_at IS NULL ORDER BY p.name,t.title;
