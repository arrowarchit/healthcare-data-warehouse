from sqlalchemy import create_engine, text
from config import DB_URI

engine = create_engine(DB_URI)

def run_scd():
    with engine.begin() as conn:
        # expire old
        conn.execute(text("""
        UPDATE dim_patient d
        SET end_date = CURRENT_DATE, is_current = 0
        FROM staging_patients s
        WHERE d.patient_id = s.patient_id
        AND d.is_current = 1
        AND (d.city != s.city OR d.name != s.name);
        """))

        # insert new
        conn.execute(text("""
        INSERT INTO dim_patient (patient_id, name, email, city, start_date, end_date, is_current)
        SELECT s.patient_id, s.name, s.email, s.city, CURRENT_DATE, NULL, 1
        FROM staging_patients s
        LEFT JOIN dim_patient d
        ON s.patient_id = d.patient_id AND d.is_current = 1
        WHERE d.patient_id IS NULL OR d.city != s.city OR d.name != s.name;
        """))

if __name__ == "__main__":
    run_scd()