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

CREATE TABLE applications (
  id INTEGER PRIMARY KEY,
  company_id INTEGER NOT NULL,
  role TEXT NOT NULL,
  status TEXT NOT NULL,
  FOREIGN KEY (company_id) REFERENCES companies(id)
);

INSERT INTO applications (company_id, role, status) VALUES (1, 'ML Engineer', 'applied');
INSERT INTO applications (company_id, role, status) VALUES (1, 'Data Analyst', 'rejected');
INSERT INTO applications (company_id, role, status) VALUES (2, 'AI Engineer', 'interview');
INSERT INTO applications (company_id, role, status) VALUES (3, 'Python Developer', 'offer');
INSERT INTO applications (company_id, role, status) VALUES (5, 'ML Engineer', 'applied');

SELECT companies.name, applications.role, applications.status
FROM applications
JOIN companies ON applications.company_id = companies.id;

SELECT status, COUNT(*) FROM applications GROUP BY status;

SELECT companies.name, COUNT(applications.id)
FROM companies
LEFT JOIN applications ON applications.company_id = companies.id
GROUP BY companies.id;

CREATE INDEX idx_applications_company_id ON applications(company_id);

CREATE TABLE interviews (
  id INTEGER PRIMARY KEY,
  application_id INTEGER NOT NULL,
  interview_date TEXT NOT NULL,
  kind TEXT NOT NULL,
  FOREIGN KEY (application_id) REFERENCES applications(id)
);

INSERT INTO interviews (application_id, interview_date, kind) VALUES (3, '2027-01-12', 'phone screen');
INSERT INTO interviews (application_id, interview_date, kind) VALUES (4, '2027-01-20', 'technical');

SELECT companies.name, applications.role, interviews.kind, interviews.interview_date
FROM interviews
JOIN applications ON interviews.application_id = applications.id
JOIN companies ON applications.company_id = companies.id;