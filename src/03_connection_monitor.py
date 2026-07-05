# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 03 : Database Connection Monitoring
# ==========================================================

from datetime import datetime
from config import *
from database_connection import get_connection

# ==========================================================

try:

    connection = get_connection()

    if connection.is_connected():

        print("=" * 60)
        print("DATABASE CONNECTION STATUS")
        print("=" * 60)

        print("Status      : CONNECTED")
        print("Database    :", DATABASE)
        print("Host        :", HOST)
        print("Port        :", PORT)
        print("Checked At  :", datetime.now())

        connection.close()

except Exception as e:

    print("=" * 60)
    print("DATABASE CONNECTION STATUS")
    print("=" * 60)

    print("Status : FAILED")
    print("Reason :", e)
