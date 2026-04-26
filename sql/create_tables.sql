-- STAGING
CREATE TABLE IF NOT EXISTS staging_patients (
    patient_id INT,
    name TEXT,
    email TEXT,
    city TEXT
);

CREATE TABLE IF NOT EXISTS staging_doctors (
    doctor_id INT,
    doctor_name TEXT,
    specialization TEXT,
    hospital TEXT
);

CREATE TABLE IF NOT EXISTS staging_appointments (
    appointment_id INT,
    patient_id INT,
    doctor_id INT,
    treatment TEXT,
    cost FLOAT,
    appointment_date DATE
);

-- DIMENSIONS
CREATE TABLE IF NOT EXISTS dim_patient (
    patient_sk SERIAL PRIMARY KEY,
    patient_id INT,
    name TEXT,
    email TEXT,
    city TEXT,
    start_date DATE,
    end_date DATE,
    is_current INT
);

CREATE TABLE IF NOT EXISTS dim_doctor (
    doctor_id INT PRIMARY KEY,
    doctor_name TEXT,
    specialization TEXT,
    hospital TEXT
);

CREATE TABLE IF NOT EXISTS dim_treatment (
    treatment_id SERIAL PRIMARY KEY,
    treatment_name TEXT UNIQUE
);

-- FACT
CREATE TABLE IF NOT EXISTS fact_appointments (
    appointment_id INT PRIMARY KEY,
    patient_id INT,
    doctor_id INT,
    treatment_id INT,
    cost FLOAT,
    appointment_date DATE
);

-- METADATA
CREATE TABLE IF NOT EXISTS etl_metadata (
    id INT PRIMARY KEY,
    last_run TIMESTAMP
);

INSERT INTO etl_metadata (id, last_run)
VALUES (1, '2000-01-01')
ON CONFLICT (id) DO NOTHING;