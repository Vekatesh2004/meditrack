-- MediTrack Database Schema
-- Run this on your RDS MySQL instance to create the database and tables

CREATE DATABASE IF NOT EXISTS meditrack;
USE meditrack;

CREATE TABLE IF NOT EXISTS equipment (
    equipment_id INT PRIMARY KEY AUTO_INCREMENT,
    equipment_name VARCHAR(100) NOT NULL,
    serial_number VARCHAR(50) UNIQUE NOT NULL,
    department VARCHAR(100) NOT NULL,
    purchase_date DATE NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'Active'
);

CREATE TABLE IF NOT EXISTS maintenance_log (
    log_id INT PRIMARY KEY AUTO_INCREMENT,
    equipment_id INT NOT NULL,
    maintenance_date DATE NOT NULL,
    technician_name VARCHAR(100) NOT NULL,
    issue_reported TEXT NOT NULL,
    resolution_notes TEXT NOT NULL,
    next_due_date DATE NOT NULL,
    FOREIGN KEY (equipment_id) REFERENCES equipment(equipment_id) ON DELETE CASCADE
);

-- Seed data for testing (includes an overdue maintenance record)
INSERT INTO equipment (equipment_name, serial_number, department, purchase_date, status) VALUES
('Ventilator', 'VNT-2023-001', 'ICU', '2023-01-15', 'Active'),
('Infusion Pump', 'INF-2023-002', 'Emergency', '2023-03-20', 'Active'),
('Defibrillator', 'DEF-2022-001', 'Cardiology', '2022-06-10', 'Under Maintenance'),
('Patient Monitor', 'MON-2024-001', 'Pediatrics', '2024-01-05', 'Active'),
('Ultrasound Machine', 'ULT-2021-003', 'Radiology', '2021-11-30', 'Decommissioned');

INSERT INTO maintenance_log (equipment_id, maintenance_date, technician_name, issue_reported, resolution_notes, next_due_date) VALUES
(1, '2024-06-01', 'Rajesh Kumar', 'Routine calibration check', 'Calibration completed successfully. All parameters within range.', '2024-12-01'),
(2, '2024-08-15', 'Priya Sharma', 'Flow rate inconsistency', 'Replaced flow sensor. Tested at multiple rates.', '2025-02-15'),
(3, '2025-01-10', 'Amit Patel', 'Battery not holding charge', 'Battery replacement ordered. Unit temporarily out of service.', '2025-04-10'),
(1, '2024-12-01', 'Rajesh Kumar', 'Scheduled 6-month maintenance', 'Full inspection done. Filter replaced.', '2025-06-01');
