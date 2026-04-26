from ingestion.ingest_api import ingest_patients
from ingestion.ingest_csv import ingest_doctors
from ingestion.ingest_db import ingest_appointments

from transformation.scd_patient import run_scd
from transformation.load_fact import load_data

from sqlalchemy import create_engine, text
from config import DB_URI


def init_db():
    engine = create_engine(DB_URI)
    with open("sql/create_tables.sql", "r") as f:
        sql = f.read()

    with engine.connect() as conn:
        conn.execute(text(sql))


def run_pipeline():
    init_db()

    ingest_patients()
    ingest_doctors()
    ingest_appointments()
    run_scd()
    load_data()


if __name__ == "__main__":
    run_pipeline()