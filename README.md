# Weather data Pipeline

## 1. Overview
This project is a cloud-based data engineering pipeline that extracts data from **Open-Meteo**, stores raw data in **AWS S3 Cloud Storage**.
The goal is to demonstrate ELT pipeline and data engineering concepts including data extraction, containerization, cloud storage.

## 2. Architecture
```mermaid
flowchart LR
A[Open-Meteo API]
B[Dockerized Python Pipeline]
C[Raw JSON Files]
D[Amazon S3 Data Lake]

A --> B --> C --> D
```


## 3. Tech Stack

* Python
* Requests
* Docker
* Amazon S3
* Boto3
* Git
* GitHub

Planned Additions:

* PostgreSQL
* dbt
* GitHub Actions
* AWS RDS


## 4. Project Structure 
```text
weather-data-pipeline/
|
|--extract.py
|--upload_to_s3.py
|--.dockerignore
|--pipeline.py
|--.gitignore
|--Dockerfile
|--README.md
|--requirements.txt
```


## 5. Setup Instructions
## Installation

### Clone repository

```bash
git clone <repo-url>
cd weather-data-pipeline
```
### Install dependencies
pip install -r requirements.txt

### Environment Variables
Create a `.env` file:

```env
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=ap-south-1
BUCKET_NAME=your_bucket
```

### Docker Usage

Build image
```bash
docker build -t meteo-pipeline .
```

Run container
```bash
docker run --env-file .env meteo-pipeline
```





