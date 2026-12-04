# 🌦️ Weather Data Engineering Pipeline

**An end-to-end data engineering pipeline that collects, processes, stores, and prepares weather data for analytics using Python, SeaweedFS, PostgreSQL, and a Medallion Architecture.**

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue?logo=postgresql)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker)
![Storage](https://img.shields.io/badge/Storage-SeaweedFS-green)
![Architecture](https://img.shields.io/badge/Architecture-Medallion-orange)
![Status](https://img.shields.io/badge/Project-Development-yellow)

---


## 🎬 Watch the Pipeline in Action

<div align="center">

### 🌦️ End-to-End Weather Data Engineering Workflow

![Weather Data Pipeline Animation](assets/pipeline-flow.gif)

**Open-Meteo → Python → Bronze → Silver → Gold → PostgreSQL**

*An animated overview of the complete data engineering workflow.*

</div>

### 🔄 How the Pipeline Works

| Stage | Process | Technology |
|---|---|---|
| 01 | Fetch historical weather data | Open-Meteo API |
| 02 | Store raw JSON data | SeaweedFS - Bronze |
| 03 | Clean and validate records | Python + Pandas |
| 04 | Store cleaned Parquet data | SeaweedFS - Silver |
| 05 | Generate daily weather summaries | Apache Spark |
| 06 | Store aggregated datasets | SeaweedFS - Gold |
| 07 | Load dimensional data | PostgreSQL |
| 08 | Schedule and orchestrate workflows | Apache Airflow |

### 🎥 Video Demonstration

A complete project demonstration can be embedded here once recorded.

<!-- Replace YOUR_VIDEO_ID with your YouTube video ID -->

<div align="center">

[![Watch Project Demo](https://img.youtube.com/vi/YOUR_VIDEO_ID/maxresdefault.jpg)](https://www.youtube.com/watch?v=YOUR_VIDEO_ID)

**▶ Watch the Complete Project Demonstration**

</div>


## 📌 Overview

This project implements a weather data engineering pipeline using historical weather data from the **Open-Meteo API**.

The pipeline retrieves weather observations, stores raw data in an S3-compatible data lake, transforms the data through Bronze, Silver, and Gold layers, and prepares analytical data for storage in PostgreSQL.

It also uses DynamoDB Local to maintain dataset metadata, while Docker provides an environment for running the supporting services.

The primary objective is to demonstrate how raw API data can be transformed into structured, analytics-ready datasets through a modular data engineering workflow.

## 🏗️ Architecture

```text
                OPEN-METEO API
                      |
                      ▼
              PYTHON INGESTION
                      |
                      ▼
              RAW JSON DATA
                      |
                      ▼
          SEAWEEDFS - DATA LAKE
                      |
                BRONZE LAYER
               (Raw JSON Data)
                      |
                      ▼
               SILVER LAYER
          (Cleaned & Validated Data)
                      |
                      ▼
                GOLD LAYER
          (Aggregated Parquet Data)
                      |
                      ▼
             POSTGRESQL WAREHOUSE
                      |
                      ▼
              SQL ANALYTICS
```

**Supporting components**

- Docker: Runs local infrastructure and services.
- DynamoDB Local: Stores dataset metadata such as dataset name and source.
- Redis: Supporting infrastructure for the Airflow environment.
- Apache Airflow: Orchestration environment.
- Apache Spark: Distributed data processing environment and learning component.

## ⚙️ Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Data Source | Open-Meteo API | Historical weather data |
| Programming | Python | Pipeline implementation |
| API Integration | Requests | API communication |
| Data Processing | Pandas, NumPy | Cleaning and transformation |
| Data Lake | SeaweedFS | S3-compatible object storage |
| Storage Format | JSON, Parquet | Raw and processed data |
| Data Warehouse | PostgreSQL | Structured analytical storage |
| Metadata | DynamoDB Local | Dataset metadata |
| Querying | SQL | Data analysis |
| Infrastructure | Docker | Container management |
| Orchestration | Apache Airflow | Workflow orchestration environment |
| Processing Environment | Apache Spark | Distributed processing environment |
| Version Control | Git, GitHub | Source code management |

## 🔄 End-to-End Execution Flow

### 1. Data Ingestion — Open-Meteo API

The pipeline starts by requesting historical weather data from Open-Meteo.

Example parameters:

- Latitude: 29.8543
- Longitude: 77.8880
- Start date: 2024-01-01
- End date: 2024-12-31
- Weather model: ERA5

Python Requests is used to communicate with the API.

The API response is stored as JSON.

**Output:** `ingestion_data.json`

### 2. Bronze Layer — Raw Data Storage

The original API response is stored in the Bronze layer without applying analytical transformations.

Storage: SeaweedFS

Format: JSON

Example object path:

```text
bronze/
    weather/
        ingestion_date=2026-11-25/
            ingestion_data.json
```

This layer preserves the original ingested data for traceability and future processing.

### 3. Silver Layer — Data Cleaning

The raw data is processed using Python and Pandas.

Operations include:

- Extracting relevant weather attributes.
- Handling missing values.
- Removing duplicate records.
- Converting timestamps into appropriate datetime formats.
- Structuring data into tabular form.
- Validating data before further processing.

The cleaned dataset is stored in the Silver layer in Parquet format.

### 4. Gold Layer — Analytical Transformation

The Silver dataset is aggregated to produce analytics-ready weather data.

Daily weather metrics include:

- Average temperature.
- Minimum temperature.
- Maximum temperature.
- Total precipitation.

Example output:

```text
date        average_temperature  min_temperature  max_temperature  total_precipitation
2024-01-01  13.16                 11.3              17.6             0.0
2024-01-02  11.97                  9.2              17.0             0.0
2024-01-03  12.39                  9.0              17.8             0.0
```

Storage format: Parquet

Example object:

```text
gold/
    daily_summary_data.parquet
```

### 5. SeaweedFS — Data Lake Storage

SeaweedFS is used as the S3-compatible object storage system.

It stores the three data layers:

- Bronze: Raw JSON data.
- Silver: Cleaned Parquet data.
- Gold: Aggregated Parquet data.

Python's `boto3` library communicates with SeaweedFS through its S3 API.

The project uses a Docker volume named `seaweedfs_data` for persistent storage.

**S3 endpoint:** `http://localhost:8333`

### 6. PostgreSQL — Data Warehouse

PostgreSQL serves as the relational data warehouse for structured analytical data.

The Gold layer provides the analytics-ready dataset that can be loaded into PostgreSQL tables for SQL-based querying.

SQL scripts are maintained in the `sql/` directory.

### 7. DynamoDB Local — Metadata Management

DynamoDB Local is used for dataset metadata management.

The metadata includes:

- Dataset name.
- Data source.

It is important to distinguish this from the actual weather data: weather records are stored in SeaweedFS, not DynamoDB.

### 8. Docker and Orchestration Infrastructure

Docker provides isolated environments for the supporting services.

The local environment includes SeaweedFS, DynamoDB Local, PostgreSQL, and the Airflow-related services.

Apache Airflow provides the workflow orchestration environment. Apache Spark provides a distributed processing environment.

These components are supporting infrastructure; their presence does not imply that every pipeline step is already automated through an Airflow DAG or executed through Spark.

---

## 📁 Project Structure

```text
data-engineering-pipeline/
│
├── config/
│   ├── .env
│   └── logging_config.py
│
├── data/
│   └── ingestion_data.json
│
├── dynamodb-data/
│
├── logs/
│
├── sql/
│   └── warehouse SQL scripts
│
├── src/
│   ├── clean_data.py
│   ├── create_bucket.py
│   ├── fetch_seaweedfs_data.py
│   ├── spark_session.py
│   ├── load_warehouse.py
│   └── ingestion and storage scripts
│
├── .gitignore
├── requirements.txt
├── requirements-lock.txt
└── README.md
```

*The structure above describes the main project components; individual filenames may differ as the implementation evolves.*

## 🚀 Getting Started

### Prerequisites

Install the following:

- Python 3.11+
- Docker Desktop
- Git
- PostgreSQL
- A working internet connection for API ingestion

### 1. Clone the Repository

```bash
git clone https://github.com/yashsinghal11/data-engineering-pipeline.git

cd data-engineering-pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Configure your service credentials and database connection details in `config/.env`.

Example configuration (adapt variable names to your Python scripts):

```env
S3_ENDPOINT_URL=http://localhost:8333
AWS_ACCESS_KEY_ID=your_id
AWS_SECRET_ACCESS_KEY=your_key

S3_BUCKET_NAME=data-lake-practice

POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=weather_db
POSTGRES_USER=your_username
POSTGRES_PASSWORD=your_password
```

Never commit actual credentials to GitHub.

### 5. Start the Supporting Services

Start the Docker containers used by your project.

Check running containers:

```bash
docker ps
```

SeaweedFS S3 API:

```text
http://localhost:8333
```

Airflow interface, when its API server is running:

```text
http://localhost:8080
```

DynamoDB Local:

```text
http://localhost:8000
```

### 6. Execute the Pipeline

Run the project scripts in the following logical order, using the actual ingestion and upload script filenames in your repository:

1. Execute the Open-Meteo ingestion script.
2. Create or verify the SeaweedFS bucket.
3. Upload the raw JSON data into Bronze.
4. Execute the cleaning and transformation script.
5. Store cleaned data in Silver.
6. Generate the daily aggregated Gold dataset.
7. Load the Gold dataset into PostgreSQL.
8. Retrieve and validate stored objects using the SeaweedFS fetch script.

For example, the currently available scripts can be executed as:

```powershell
python -m src.create_bucket
python -m src.clean_data
python -m src.fetch_seaweedfs_data
```

Run ingestion, upload, and warehouse scripts using their actual module names.

## 📥 Fetching Data from SeaweedFS

The project supports retrieving objects from the Bronze, Silver, and Gold layers using `boto3`.

Example:

```python
import boto3
import pandas as pd

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:8333",
    aws_access_key







