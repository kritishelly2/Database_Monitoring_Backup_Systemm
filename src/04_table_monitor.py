# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 04 : Table Status Monitoring
# ==========================================================

from datetime import datetime
from config import *
from database_connection import get_connection

REQUIRED_TABLES = ["bank_data"]

try:
    connection = get_connection()

    cursor = connection.cursor()

    print("=" * 60)
    print("TABLE STATUS MONITORING")
    print("=" * 60)
    print("Checked At:", datetime.now())

    cursor.execute("SHOW TABLES;")
    existing_tables = [table[0] for table in cursor.fetchall()]

    for table in REQUIRED_TABLES:
        if table in existing_tables:
            print(f"Status: PASS | Table Found: {table}")
        else:
            print(f"Status: ALERT | Missing Table: {table}")

    cursor.close()
    connection.close()

except Exception as e:
    print("Table Monitoring Failed")
    print(e)
