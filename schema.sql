CREATE DATABASE IF NOT EXISTS cpts_db
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE cpts_db;

CREATE TABLE IF NOT EXISTS clients (
  client_id INT AUTO_INCREMENT PRIMARY KEY,
  client_name VARCHAR(100) NOT NULL,
  email VARCHAR(120) UNIQUE,
  phone VARCHAR(25),
  company_name VARCHAR(120),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS employees (
  employee_id INT AUTO_INCREMENT PRIMARY KEY,
  employee_name VARCHAR(100) NOT NULL,
  email VARCHAR(120) UNIQUE,
  role VARCHAR(80),
  phone VARCHAR(25)
);

CREATE TABLE IF NOT EXISTS projects (
  project_id INT AUTO_INCREMENT PRIMARY KEY,
  client_id INT NOT NULL,
  project_name VARCHAR(150) NOT NULL,
  description TEXT,
  start_date DATE,
  deadline DATE,
  budget DECIMAL(12,2) NOT NULL DEFAULT 0,
  progress TINYINT UNSIGNED NOT NULL DEFAULT 0,
  status ENUM('Pending','In Progress','Completed','On Hold') NOT NULL DEFAULT 'Pending',
  CONSTRAINT chk_progress CHECK (progress BETWEEN 0 AND 100),
  CONSTRAINT fk_project_client FOREIGN KEY (client_id)
    REFERENCES clients(client_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS project_assignments (
  assignment_id INT AUTO_INCREMENT PRIMARY KEY,
  project_id INT NOT NULL,
  employee_id INT NOT NULL,
  assigned_date DATE,
  UNIQUE KEY uq_project_employee (project_id, employee_id),
  CONSTRAINT fk_assignment_project FOREIGN KEY (project_id)
    REFERENCES projects(project_id) ON DELETE CASCADE,
  CONSTRAINT fk_assignment_employee FOREIGN KEY (employee_id)
    REFERENCES employees(employee_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS payments (
  payment_id INT AUTO_INCREMENT PRIMARY KEY,
  project_id INT NOT NULL,
  amount DECIMAL(12,2) NOT NULL,
  payment_date DATE,
  payment_status ENUM('Paid','Pending','Partial') NOT NULL DEFAULT 'Pending',
  CONSTRAINT chk_payment_amount CHECK (amount > 0),
  CONSTRAINT fk_payment_project FOREIGN KEY (project_id)
    REFERENCES projects(project_id) ON DELETE CASCADE
);

-- Optional sample records (safe to run more than once)
INSERT IGNORE INTO clients (client_name, email, phone, company_name)
VALUES ('Aarav Kumar', 'aarav@example.com', '9876543210', 'Aarav Tech');

INSERT IGNORE INTO employees (employee_name, email, role, phone)
VALUES ('Meera S', 'meera@example.com', 'Developer', '9876501234');
