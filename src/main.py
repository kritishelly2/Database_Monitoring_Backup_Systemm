# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MAIN EXECUTION FILE
# ==========================================================

import subprocess
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

modules = [
    ("Connection Monitoring", "03_connection_monitor.py"),
    ("Table Status Monitoring", "04_table_monitor.py"),
    ("Row Count Monitoring", "05_row_count_monitor.py"),
    ("Data Quality Monitoring", "06_data_quality_monitor.py"),
    ("Logging", "07_logging_monitor.py"),
    ("Database Backup", "08_backup_database.py"),
    ("Health Report", "09_generate_health_report.py")
]

print("=" * 70)
print("DATABASE MONITORING & BACKUP AUTOMATION SYSTEM")
print("=" * 70)

success_count = 0

for index, (name, file_name) in enumerate(modules, start=1):
    print(f"\n[{index}/7] Running {name}...")

    file_path = os.path.join(BASE_DIR, file_name)

    result = subprocess.run(
        [sys.executable, file_path],
        cwd=BASE_DIR,
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.stderr:
        print("ERROR OUTPUT:")
        print(result.stderr)

    if result.returncode == 0:
        print(f"[PASS] {name}")
        success_count += 1
    else:
        print(f"[FAIL] {name}")

print("\n" + "=" * 70)

if success_count == len(modules):
    print("OVERALL SYSTEM STATUS : HEALTHY")
else:
    print("OVERALL SYSTEM STATUS : ALERT")

print("=" * 70)
