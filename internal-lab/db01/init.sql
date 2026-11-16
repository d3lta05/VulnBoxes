-- Pinecrest database seed. Runs once at image build time.
CREATE DATABASE IF NOT EXISTS pinecrest;
USE pinecrest;

CREATE TABLE employees (
  id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(80),
  department VARCHAR(40),
  email VARCHAR(80),
  extension VARCHAR(10)
);
INSERT INTO employees (full_name, department, email, extension) VALUES
  ('John Smith',     'IT Operations', 'jsmith@pinecrest.local',  '4410'),
  ('Dana Admin',     'Database',      'dbadmin@pinecrest.local', '4420'),
  ('Priya Patel',    'Finance',       'ppatel@pinecrest.local',  '4501'),
  ('Marcus Lee',     'Dispatch',      'mlee@pinecrest.local',    '4602'),
  ('Ops Team',       'Network',       'ops@pinecrest.local',     '4700');

-- "Temporary" credential vault. What could go wrong?
CREATE TABLE it_accounts (
  id INT AUTO_INCREMENT PRIMARY KEY,
  hostname VARCHAR(40),
  username VARCHAR(40),
  password VARCHAR(80),
  notes VARCHAR(200)
);
INSERT INTO it_accounts (hostname, username, password, notes) VALUES
  ('db01',  'dbadmin', 'Backup2026!',          'nightly dump account - ssh enabled'),
  ('web01', 'jsmith',  'Pinecrest#Summer26',   'portal deploy user'),
  ('printer-02', 'admin', 'admin',             'label printer web UI (decommissioned)');

CREATE TABLE shipments (
  id INT AUTO_INCREMENT PRIMARY KEY,
  tracking VARCHAR(20),
  destination VARCHAR(80),
  status VARCHAR(20)
);
INSERT INTO shipments (tracking, destination, status) VALUES
  ('PC-100231', 'Orlando, FL',      'Delivered'),
  ('PC-100232', 'Tampa, FL',        'In transit'),
  ('PC-100233', 'Jacksonville, FL', 'Lost (again)');

-- Weak remote account used by the intranet portal
CREATE USER 'webapp'@'%' IDENTIFIED BY 'webapp';
GRANT SELECT ON pinecrest.* TO 'webapp'@'%';
FLUSH PRIVILEGES;
