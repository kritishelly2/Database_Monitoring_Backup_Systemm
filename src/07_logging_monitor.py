# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 07 : Logging Monitoring Results
# ==========================================================


import os

from datetime import datetime
from config import *
from database_connection import get_connection

os.makedirs("../logs", exist_ok=True)

def write_log(message):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{datetime.now()} - {message}\n")

try:
    connection = get_connection()

    cursor = connection.cursor()

    write_log("Database connection successful.")

    cursor.execute("SHOW TABLES;")
    tables = cursor.fetchall()
    write_log(f"Tables found: {tables}")

    cursor.execute("SELECT COUNT(*) FROM bank_data;")
    total_rows = cursor.fetchone()[0]
    write_log(f"bank_data row count: {total_rows}")

    if total_rows >= 45000:
        write_log("Row count status: PASS")
    else:
        write_log("Row count status: ALERT - Row count below threshold")

    print("Logging completed successfully.")
    print("Check logs/database_monitoring.log")

    cursor.close()
    connection.close()

except Exception as e:
    write_log(f"ERROR: {e}")
    print("Logging failed")
    print(e)
