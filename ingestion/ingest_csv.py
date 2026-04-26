import pandas as pd
from sqlalchemy import create_engine
from config import DB_URI

engine = create_engine(DB_URI)

def ingest_doctors():
    df = pd.read_csv("data/doctors.csv")
    df.to_sql("staging_doctors", engine, if_exists="replace", index=False)

if __name__ == "__main__":
    ingest_doctors()