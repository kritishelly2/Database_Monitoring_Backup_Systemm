# ==========================================================
# PROJECT CONFIGURATION
# Database Monitoring & Backup Automation System
# ==========================================================

HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = "mysql@123"
DATABASE = "bank_monitoring"

EXPECTED_MIN_ROWS = 45000

LOG_FILE = "../logs/database_monitoring.log"
BACKUP_FOLDER = "../backup"
REPORT_FOLDER = "../reports"

MYSQLDUMP_PATH = r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysqldump.exe"
