import pandas as pd
from sqlalchemy import create_engine
from config import DB_URI

engine = create_engine(DB_URI)

def ingest_appointments():
    df = pd.DataFrame({
        "appointment_id": [1, 2, 3, 4, 5],
        "patient_id": [1, 2, 1, 3, 2],
        "doctor_id": [1, 2, 3, 1, 2],
        "treatment": ["ECG", "Skin Check", "MRI", "Consultation", "ECG"],
        "cost": [200, 150, 500, 100, 250],
        "appointment_date": pd.to_datetime([
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
            "2026-01-04",
            "2026-04-26"
        ])
    })

    df.to_sql("staging_appointments", engine, if_exists="replace", index=False)

if __name__ == "__main__":
    ingest_appointments()