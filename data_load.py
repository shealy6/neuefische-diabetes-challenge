print("script started")

import os
from dotenv import load_dotenv
import psycopg2
import pandas as pd

load_dotenv()

DATABASE = os.getenv("DATABASE")
USER_DB = os.getenv("USER_DB")
PASSWORD = os.getenv("PASSWORD")
HOST = os.getenv("HOST")
PORT = os.getenv("PORT")

print("env loaded:", DATABASE, USER_DB, HOST, PORT)

# Create connection object conn
conn = psycopg2.connect(
    database=DATABASE, user=USER_DB, password=PASSWORD, host=HOST, port=PORT, connect_timeout=10
)
print("connected")

# cursor allows Python code to execute PostgreSQL commands in a database session
cur = conn.cursor()
cur.execute("SELECT * FROM diabetes.patient LIMIT 10")
rows = cur.fetchall()
for row in rows:
    print(row)

query_string = """
    SELECT *
    FROM diabetes.patient p
    LEFT JOIN diabetes.blood_metrics bd
    ON p.id = bd.patientid
    LEFT JOIN diabetes.skin s
    ON p.id = s.patientid
    LEFT JOIN diabetes.pedigree_outcome po
    ON p.id = po.PatientId
    where bd.measurement_date = '2022-12-13';
"""

df = pd.read_sql(query_string, conn)

count = pd.read_sql("SELECT COUNT(*) FROM diabetes.patient", conn).iloc[0, 0]
print(count)

# close the connection
conn.close()

df.head()

# export the data to a csv-file
df.to_csv("data/data.csv", index=False)
print(df.shape)