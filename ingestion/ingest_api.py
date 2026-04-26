import requests
import pandas as pd
from sqlalchemy import create_engine
from config import DB_URI

engine = create_engine(DB_URI)

def ingest_patients():
    url = "https://jsonplaceholder.typicode.com/users"
    data = requests.get(url).json()

    df = pd.DataFrame([{
        "patient_id": d["id"],
        "name": d["name"],
        "email": d["email"],
        "city": d["address"]["city"]
    } for d in data])

    df.loc[0, "city"] = "New City"
    df.to_sql("staging_patients", engine, if_exists="replace", index=False)

if __name__ == "__main__":
    ingest_patients()