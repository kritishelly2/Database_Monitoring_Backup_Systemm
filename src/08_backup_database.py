# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE 08 : Automatic Database Backup
# ==========================================================

import subprocess
import os
from datetime import datetime

# ===========================
# DATABASE CONFIGURATION
# ===========================

from config import *

# ===========================
# CREATE BACKUP FOLDER
# ===========================

os.makedirs(BACKUP_FOLDER, exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

backup_file = os.path.join(
    BACKUP_FOLDER,
    f"{DATABASE}_{timestamp}.sql"
)

# ===========================
# BACKUP COMMAND
# ===========================

command = [
    MYSQLDUMP_PATH,
    "-h", HOST,
    "-P", str(PORT),
    "-u", USER,
    f"-p{PASSWORD}",
    DATABASE
]

try:

    with open(backup_file, "w", encoding="utf-8") as output:

        subprocess.run(
            command,
            stdout=output,
            check=True
        )

    print("="*60)
    print("DATABASE BACKUP SUCCESSFUL")
    print("="*60)

    print("Backup File:")
    print(backup_file)

except Exception as e:

    print("Backup Failed")
    print(e)
