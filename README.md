# AI-Powered Server Log Anomaly Detector

A Python-based Machine Learning utility designed to monitor **Nginx Linux Server Logs** and detect cybersecurity threats (DDoS, Web Scanners, and Brute-force attacks) using Unsupervised Learning (**Isolation Forest**).

## Features
- **Log Parsing Engine:** Utilizes advanced regular expressions (`re`) to convert raw text server logs into structured data frames via `pandas`.
- **Machine Learning Core:** Trains an `Isolation Forest` anomaly detection model from `scikit-learn` without needing manual labeling.
- **Cybersecurity Automated Response:** Extracts and flags bad IPs that display abnormal interaction payloads (e.g., rapid error spikes, massive or tiny byte distributions).

## Core Technologies
- Python 3
- Pandas
- Scikit-Learn (Machine Learning)

## How to Setup and Run

1. **Install required machine learning packages:**
   ```bash
   pip install pandas scikit-learn