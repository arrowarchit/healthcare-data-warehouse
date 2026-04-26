from sqlalchemy import create_engine, text
from config import DB_URI

engine = create_engine(DB_URI)

def load_data():
    with engine.begin() as conn:
        # load doctors
        conn.execute(text("""
        INSERT INTO dim_doctor
        SELECT * FROM staging_doctors
        ON CONFLICT (doctor_id) DO NOTHING;
        """))

        # load treatments
        conn.execute(text("""
        INSERT INTO dim_treatment (treatment_name)
        SELECT DISTINCT treatment FROM staging_appointments
        ON CONFLICT (treatment_name) DO NOTHING;
        """))

        # incremental load
        last_run = conn.execute(text(
            "SELECT last_run FROM etl_metadata WHERE id=1"
        )).scalar()

        conn.execute(text(f"""
        INSERT INTO fact_appointments
        SELECT a.appointment_id,
               a.patient_id,
               a.doctor_id,
               t.treatment_id,
               a.cost,
               a.appointment_date
        FROM staging_appointments a
        JOIN dim_treatment t
          ON a.treatment = t.treatment_name
        WHERE a.appointment_date > '{last_run}'
        ON CONFLICT (appointment_id) DO NOTHING;
        """))

        # update metadata
        conn.execute(text("""
        UPDATE etl_metadata
        SET last_run = CURRENT_TIMESTAMP
        WHERE id=1;
        """))

if __name__ == "__main__":
    load_data()