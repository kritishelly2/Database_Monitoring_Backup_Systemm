# Database Monitoring & Backup Automation System

## Overview

This project is a Python and MySQL-based Database Monitoring & Backup Automation System developed using a real-world banking dataset (45,211 records). It automates database monitoring, logging, backup generation, and health report creation.

---

## Tech Stack

- Python
- MySQL
- Pandas
- MySQL Connector
- Schedule Library

---

## Dataset

- UCI Bank Marketing Dataset
- Total Records: 45,211

---

## Features

- ETL Pipeline (CSV → MySQL)
- Database Connection Monitoring
- Table Status Monitoring
- Row Count Monitoring
- Data Quality Monitoring
- Logging
- Automatic Database Backup
- Health Report Generation
- Scheduler

---

## Project Structure

```text
Database_Monitoring_Backup_System
│
├── backup
├── database
├── logs
├── reports
├── sql
├── src
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How to Run

1. Install the required libraries

```
pip install -r requirements.txt
```

2. Run the project

```
python main.py
```

---

## Author

Kriti Shelly