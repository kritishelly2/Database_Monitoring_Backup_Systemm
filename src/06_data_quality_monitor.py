# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 06 : Data Quality Monitoring
# ==========================================================

from datetime import datetime
from config import *
from database_connection import get_connection

try:

    connection = get_connection()

    cursor = connection.cursor()

    print("=" * 60)
    print("DATA QUALITY MONITORING")
    print("=" * 60)
    print("Checked At :", datetime.now())

    # Total Records
    cursor.execute("SELECT COUNT(*) FROM bank_data")
    total_records = cursor.fetchone()[0]

    # Null Age
    cursor.execute("SELECT COUNT(*) FROM bank_data WHERE age IS NULL")
    null_age = cursor.fetchone()[0]

    # Null Job
    cursor.execute("SELECT COUNT(*) FROM bank_data WHERE job IS NULL")
    null_job = cursor.fetchone()[0]

    # Duplicate Records
    cursor.execute("""
        SELECT COUNT(*) FROM (
            SELECT age, job, marital, education, balance,
                   COUNT(*) AS cnt
            FROM bank_data
            GROUP BY age, job, marital, education, balance
            HAVING COUNT(*) > 1
        ) AS duplicates;
    """)

    duplicate_groups = cursor.fetchone()[0]

    print("\nTotal Records :", total_records)
    print("Null Age      :", null_age)
    print("Null Job      :", null_job)
    print("Duplicate Groups :", duplicate_groups)

    if null_age == 0 and null_job == 0:
        print("\nStatus : PASS")
    else:
        print("\nStatus : ALERT")

    cursor.close()
    connection.close()

except Exception as e:

    print("Data Quality Monitoring Failed")
    print(e)
