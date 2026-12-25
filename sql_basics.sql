CREATE TABLE companies (id INTEGER PRIMARY KEY, name TEXT NOT NULL, city TEXT);

INSERT INTO companies (name, city) VALUES ('Acme AI', 'London');
INSERT INTO companies (name, city) VALUES ('DataWorks', 'Leeds');
INSERT INTO companies (name, city) VALUES ('NeuralPath', 'London');

SELECT * FROM companies;
SELECT name FROM companies WHERE city = 'London';
SELECT name FROM companies ORDER BY name;
SELECT COUNT(*) FROM companies;
SELECT name FROM companies WHERE name LIKE 'A%';

DELETE FROM companies WHERE id = 4;
UPDATE companies SET city = 'Leeds' WHERE id = 6;