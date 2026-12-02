-- Local task board schema, examples, and reports.
CREATE TABLE project(id INTEGER PRIMARY KEY,name VARCHAR(100) NOT NULL,created_at DATE NOT NULL);
CREATE TABLE task(id INTEGER PRIMARY KEY,project_id INTEGER NOT NULL REFERENCES project(id),title VARCHAR(160) NOT NULL,priority INTEGER NOT NULL CHECK(priority BETWEEN 1 AND 3),completed_at TIMESTAMP NULL,due_date DATE NULL);
INSERT INTO project(id,name,created_at) VALUES(1,'Garden refresh',DATE '2026-05-01');
INSERT INTO task(id,project_id,title,priority,due_date) VALUES(1,1,'Prepare planting plan',3,DATE '2026-06-10'),(2,1,'Collect seed trays',2,DATE '2026-06-12'),(3,1,'Label tool shelves',1,NULL);
SELECT p.name AS project,t.title,t.priority,t.due_date FROM project p JOIN task t ON t.project_id=p.id WHERE t.completed_at IS NULL ORDER BY t.priority DESC,t.due_date;
SELECT project_id,COUNT(*) AS open_tasks FROM task WHERE completed_at IS NULL GROUP BY project_id HAVING COUNT(*)>0;
