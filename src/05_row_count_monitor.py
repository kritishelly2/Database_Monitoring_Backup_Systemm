# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 05 : Row Count Monitoring
# ==========================================================

from datetime import datetime
from config import *
from database_connection import get_connection

try:

    connection = get_connection()

    cursor = connection.cursor()

    print("=" * 60)
    print("ROW COUNT MONITORING")
    print("=" * 60)

    print("Checked At :", datetime.now())

    cursor.execute("SELECT COUNT(*) FROM bank_data")

    total_rows = cursor.fetchone()[0]

    print("\nCurrent Rows :", total_rows)

    if total_rows >= EXPECTED_MIN_ROWS:
        print("Status : PASS")
    else:
        print("Status : ALERT")
        print("Reason : Unexpected drop in row count")

    cursor.close()
    connection.close()

except Exception as e:

    print("Row Count Monitoring Failed")
    print(e)
