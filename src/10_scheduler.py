# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 10 : Scheduler
# ==========================================================

import schedule
import subprocess
import time

def run_monitoring():

    print("=" * 60)
    print("RUNNING DATABASE MONITORING SYSTEM")
    print("=" * 60)

    subprocess.run(["python", "main.py"])

print("Scheduler Started...")
print("Monitoring will run every 1 minute.")
print("Press CTRL + C to stop.\n")

schedule.every(1).minutes.do(run_monitoring)

run_monitoring()

while True:
    schedule.run_pending()
    time.sleep(1)
