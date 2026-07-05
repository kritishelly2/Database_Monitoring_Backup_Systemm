# 🚀 Database Monitoring & Backup Automation System

![Architecture](database_monitoring_architecture.png)

## 📌 Project Overview

The **Database Monitoring & Backup Automation System** is an end-to-end Python and MySQL project that automates database health monitoring, data validation, logging, backup generation, and reporting using a real-world banking dataset.

The project simulates how production databases are monitored in enterprise environments by continuously checking database availability, validating data quality, generating SQL backups, and producing health reports.

---

# ✨ Features

- ETL Pipeline (CSV → MySQL)
- Database Connection Monitoring
- Table Status Monitoring
- Row Count Validation
- Data Quality Monitoring
- Automatic Logging
- SQL Database Backup
- Database Health Report Generation
- Centralized Configuration
- Reusable Database Connection Module
- Automated Scheduler

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Automation & Monitoring |
| MySQL | Database |
| Pandas | ETL Pipeline |
| mysql-connector-python | MySQL Connectivity |
| Schedule | Task Scheduling |

---

# 📊 Dataset

**Dataset:** UCI Bank Marketing Dataset

- Records: **45,211**
- Database: **MySQL**
- Table: **bank_data**

---

# 🏗 System Architecture

```
CSV Dataset
      │
      ▼
Python ETL
      │
      ▼
MySQL Database
      │
      ▼
Monitoring Engine
      ├── Connection Monitor
      ├── Table Monitor
      ├── Row Count Monitor
      ├── Data Quality Monitor
      ├── Logging
      ├── Backup
      └── Health Report
```

---

# 📂 Project Structure

```text
Database_Monitoring_Backup_System
│
├── backup/
├── database/
│   └── dataset/
│       └── bank-full.csv
│
├── logs/
├── reports/
├── sql/
│
├── src/
│   ├── config.py
│   ├── database_connection.py
│   ├── 01_load_dataset.py
│   ├── 02_import_mysql.py
│   ├── 03_connection_monitor.py
│   ├── 04_table_monitor.py
│   ├── 05_row_count_monitor.py
│   ├── 06_data_quality_monitor.py
│   ├── 07_logging_monitor.py
│   ├── 08_backup_database.py
│   ├── 09_generate_health_report.py
│   ├── 10_scheduler.py
│   └── main.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/kritishelly2/Database_Monitoring_Backup_System.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Configure MySQL credentials in

```
src/config.py
```

Run the project

```bash
cd src

python main.py
```

---

# 📈 Output

The project automatically generates

- Database Monitoring Logs
- SQL Backup Files
- Database Health Report

---

# 🔮 Future Enhancements

- Email Alerts
- Dashboard using Streamlit
- Docker Deployment
- Cloud Database Monitoring
- Performance Metrics Dashboard

---

# 👩‍💻 Author

**Kriti Shelly**

B.Tech (Information Technology)

IGDTUW

Interested in Data Engineering, Data Analytics and Automation.
