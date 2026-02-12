# HDFS Log Anomaly Detection

## Project Overview

This project focuses on detecting anomalous behavior patterns in HDFS (Hadoop Distributed File System) logs using unsupervised machine learning.

Instead of classifying predefined error types, the system identifies statistically unusual patterns in log activity using Isolation Forest. The pipeline processes raw log files, extracts structured features, performs time-based aggregation, and detects anomalous windows of activity.

This project demonstrates:

- End-to-end log processing pipeline
- Feature engineering from unstructured logs
- Time-window based aggregation
- Unsupervised anomaly detection
- Model explainability using SHAP
- Experiment tracking with MLflow

## Pipeline Architecture

The project follows a modular pipeline structure:

1. **Log Ingestion**
   - Read raw HDFS log file
   - Load selected number of lines

2. **Log Parsing**
   - Parse unstructured log lines into structured format
   - Convert logs into Pandas DataFrame

3. **Feature Engineering**
   - Extract Block ID
   - Extract Event Type
   - Time-based window aggregation (1-minute windows)
   - Structural feature generation

4. **Modeling**
   - Isolation Forest for unsupervised anomaly detection
   - Fit and predict anomaly scores

5. **Evaluation**
   - Anomaly ratio
   - Mean anomaly score

6. **Experiment Tracking**
   - MLflow experiment logging
   - Parameter logging
   - Metric logging
   - Model artifact logging

7. **Explainability**
   - SHAP-based model interpretation


## Project Structure

hdfs-log-anomaly-detection/
│
├── data/
│ └── raw/
│ ├── HDFS_2k.log
│ └── LICENSE_LOGHUB.txt
│
├── notebooks/
│ └── exploratory_analysis.ipynb
│
├── src/
│ ├── ingestion/
│ │ ├── log_reader.py
│ │ └── log_parser.py
│ │
│ ├── features/
│ │ ├── event_features.py
│ │ ├── windowing.py
│ │ └── structural_features.py
│ │
│ ├── models/
│ │ └── isolation_forest.py
│ │
│ └── main.py
│
├── requirements.txt
└── README.md

## How to Run

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd hdfs-log-anomaly-detection

python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

pip install -r requirements.txt

python src/main.py

## MLflow Experiment Tracking

This project uses MLflow for experiment tracking.

To launch the MLflow UI:

```bash
mlflow ui

Then open your browser and go to:

http://127.0.0.1:5000

## Dataset

This project uses the HDFS log dataset from LogHub.

LogHub Repository:
https://github.com/logpai/loghub

Paper:
Jieming Zhu, Shilin He, Pinjia He, Jinyang Liu, Michael R. Lyu.
*Loghub: A Large Collection of System Log Datasets for AI-driven Log Analytics.*
ISSRE 2023.

The dataset is included for research and academic purposes as permitted by the original license.

## Key Learnings & Highlights

- Built an end-to-end anomaly detection pipeline from raw unstructured logs.
- Converted unstructured HDFS log lines into structured analytical features.
- Applied time-based window aggregation for behavioral pattern detection.
- Implemented Isolation Forest for unsupervised anomaly detection.
- Interpreted model behavior using SHAP for explainability.
- Integrated MLflow for experiment tracking and model artifact logging.
- Designed modular, production-style project structure instead of notebook-only workflow.
