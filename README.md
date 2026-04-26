# Healthcare Data Warehouse

## Overview
This project implements a small-scale, production-style data warehouse for healthcare analytics.  
It ingests data from multiple sources, transforms it into a star schema, and enables analytical queries on patient visits, doctor performance, and treatment trends.

---

## Architecture

```
API (Patients)    ┐
CSV (Doctors)     ├──> Staging → Transformation → Data Warehouse → Reporting
DB (Appointments) ┘
```

## Data Model Diagram

![ER Diagram](architecture.png)

### Flow:
1. Ingestion → Data loaded into staging tables  
2. Transformation → SCD Type 2 + dimension modeling  
3. Warehouse → Star schema (fact + dimensions)  
4. Analytics → SQL-based reporting  

---

## Data Model (Star Schema)

### Fact Table
- `fact_appointments`
  - appointment_id
  - patient_id
  - doctor_id
  - treatment_id
  - cost
  - appointment_date

### Dimension Tables
- `dim_patient` (SCD Type 2)
- `dim_doctor`
- `dim_treatment`

---

## Key Features

### 1. Multi-Source Data Ingestion
- API → Patient data  
- CSV → Doctor data  
- Simulated DB → Appointment data  

---

### 2. Slowly Changing Dimensions (SCD Type 2)
- Tracks historical changes in patient attributes  
- Maintains:
  - start_date
  - end_date
  - is_current

Why Type 2?  
Healthcare data requires historical tracking (e.g., patient location or profile changes).

---

### 3. Star Schema Modeling
- Optimized for analytical queries  
- Reduces join complexity  
- Separates facts and dimensions  

---

### 4. Incremental Data Loading
- Uses timestamp-based watermark (`etl_metadata.last_run`)
- Only processes new data:

```sql
WHERE appointment_date > last_run
```

Ensures:
- Efficiency  
- Scalability  
- No duplicate processing  

This behavior was validated by rerunning the pipeline and confirming that only new records were inserted.

---

### 5. Analytical Reporting
Example insights:
- Revenue by doctor  
- Treatment frequency  
- Patient distribution by city  

---

## Setup Instructions (Local)

### 1. Clone Repository

```bash
git clone https://github.com/arrowarchit/healthcare-data-warehouse.git
cd healthcare_dwh
```

---

### 2. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment

Create `.env` file:

```env
DB_URI=postgresql://postgres:postgres@localhost:5432/healthcare_dwh
```

---

### 5. Setup Database

```bash
createdb healthcare_dwh
psql -U postgres -d healthcare_dwh -f sql/create_tables.sql
```

---

### 6. Run Pipeline

```bash
python main.py
```

---

## Docker Setup (Recommended)

This project can also be run using Docker for a fully reproducible environment.

### Run using Docker Compose

```bash
docker-compose up --build
```

This will:
- Start a PostgreSQL database  
- Run the ETL pipeline automatically  

### Configuration

The application connects using:

```env
DB_URI=postgresql://postgres:postgres@db:5432/healthcare_dwh
```

Why Docker?
- Eliminates local setup issues  
- Ensures consistent environment across systems  
- Makes the project portable and production-like  

---

## Validation

Run queries to verify:

```sql
SELECT COUNT(*) FROM fact_appointments;
SELECT * FROM dim_patient;
```

---

## Sample Outputs

### SCD Type 2 (Patient History)
![SCD](screenshots/scd_patient.png)

### Fact Table Data
![Fact Table](screenshots/fact_table.png)

### Reporting Query
![Reporting](screenshots/reporting_query.png)

---

## Design Decisions & Tradeoffs

### SCD Type 2
- Preserves history  
- Increases storage  

---

### Incremental Data Loading
- Efficient and scalable  
- Requires careful timestamp handling  

---

### Star Schema
- Fast analytical queries  
- Not ideal for transactional workloads  

---

## Future Improvements

- Workflow orchestration using Airflow  
- Data quality checks (validation layer)  
- Partitioning for large datasets  
- CDC (Change Data Capture) for real-time ingestion  
- Cloud deployment (BigQuery / Snowflake)

---

## Key Takeaways

This project demonstrates:
- End-to-end ETL pipeline design  
- Data modeling using star schema  
- Handling of slowly changing dimensions  
- Efficient incremental processing  
- Production-style configuration and packaging  

---

## Author
Archit Semwal