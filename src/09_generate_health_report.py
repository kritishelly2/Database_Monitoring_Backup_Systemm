# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 09 : Generate Database Health Report
# ==========================================================

import os
from datetime import datetime

from config import *
from database_connection import get_connection

os.makedirs(REPORT_FOLDER, exist_ok=True)

report_file = os.path.join(REPORT_FOLDER, "database_health_report.txt")

try:

    connection = get_connection()

    cursor = connection.cursor()

    # Total Records
    cursor.execute("SELECT COUNT(*) FROM bank_data")
    total_records = cursor.fetchone()[0]

    # Null Age
    cursor.execute("SELECT COUNT(*) FROM bank_data WHERE age IS NULL")
    null_age = cursor.fetchone()[0]

    # Null Job
    cursor.execute("SELECT COUNT(*) FROM bank_data WHERE job IS NULL")
    null_job = cursor.fetchone()[0]

    # Duplicate Groups
    cursor.execute("""
        SELECT COUNT(*) FROM (
            SELECT age, job, marital, education, balance
            FROM bank_data
            GROUP BY age, job, marital, education, balance
            HAVING COUNT(*) > 1
        ) AS duplicates;
    """)
    duplicate_groups = cursor.fetchone()[0]

    # Overall Status
    if total_records >= 45000 and null_age == 0 and null_job == 0:
        overall_status = "HEALTHY"
    else:
        overall_status = "ALERT"

    # Write Report
    with open(report_file, "w", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write("DATABASE HEALTH REPORT\n")
        file.write("=" * 60 + "\n\n")

        file.write(f"Generated At      : {datetime.now()}\n")
        file.write(f"Database          : {DATABASE}\n")
        file.write(f"Connection Status : CONNECTED\n")
        file.write(f"Table Status      : bank_data FOUND\n")
        file.write(f"Total Records     : {total_records}\n")
        file.write(f"Null Age          : {null_age}\n")
        file.write(f"Null Job          : {null_job}\n")
        file.write(f"Duplicate Groups  : {duplicate_groups}\n")
        file.write(f"Overall Status    : {overall_status}\n")

    print("=" * 60)
    print("DATABASE HEALTH REPORT GENERATED")
    print("=" * 60)
    print("Report Saved At:")
    print(report_file)

    cursor.close()
    connection.close()

except Exception as e:
    print("Report Generation Failed")
    print(e)
