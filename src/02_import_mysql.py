# ==========================================================
# MODULE 02 : IMPORT REAL BANKING DATASET INTO MYSQL
# ==========================================================

import pandas as pd
import mysql.connector

# 1. Load CSV dataset
dataset_path = "../database/dataset/bank-full.csv"
df = pd.read_csv(dataset_path, sep=";")

print("Dataset Loaded Successfully")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mysql@123",
    database="bank_monitoring",
    port=3306
)

cursor = connection.cursor()

print("Connected to MySQL")

# 3. Clear old data before inserting
cursor.execute("DELETE FROM bank_data")
connection.commit()

# 4. Insert records into MySQL table
insert_query = """
INSERT INTO bank_data (
    age, job, marital, education, default_status, balance,
    housing, loan, contact, day, month, duration, campaign,
    pdays, previous, poutcome, deposit
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

for index, row in df.iterrows():
    values = (
        int(row["age"]),
        row["job"],
        row["marital"],
        row["education"],
        row["default"],
        int(row["balance"]),
        row["housing"],
        row["loan"],
        row["contact"],
        int(row["day"]),
        row["month"],
        int(row["duration"]),
        int(row["campaign"]),
        int(row["pdays"]),
        int(row["previous"]),
        row["poutcome"],
        row["y"]
    )

    cursor.execute(insert_query, values)

connection.commit()

print("Data Imported Successfully into MySQL")
print("Total Records Inserted:", len(df))

cursor.close()
connection.close()
