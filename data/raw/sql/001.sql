CREATE TABLE project (id INTEGER PRIMARY KEY, name VARCHAR(120) NOT NULL, status VARCHAR(20) NOT NULL CHECK(status IN ('planned','active','done')));
