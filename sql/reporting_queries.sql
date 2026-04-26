-- total revenue
SELECT SUM(cost) FROM fact_appointments;

-- revenue by doctor
SELECT d.doctor_name, SUM(f.cost)
FROM fact_appointments f
JOIN dim_doctor d ON f.doctor_id = d.doctor_id
GROUP BY d.doctor_name;

-- treatment frequency
SELECT t.treatment_name, COUNT(*)
FROM fact_appointments f
JOIN dim_treatment t ON f.treatment_id = t.treatment_id
GROUP BY t.treatment_name;

-- active patients by city
SELECT city, COUNT(*)
FROM dim_patient
WHERE is_current = 1
GROUP BY city;

SELECT COUNT(*) FROM fact_appointments;


SELECT patient_id, city, start_date, end_date, is_current
FROM dim_patient
WHERE patient_id = 1;

SELECT appointment_id, patient_id, doctor_id, cost, appointment_date
FROM fact_appointments;