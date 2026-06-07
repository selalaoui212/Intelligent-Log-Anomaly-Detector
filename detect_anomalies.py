import re
import pandas as pd
from sklearn.ensemble import IsolationForest

LOG_FILE = "nginx_access.log"

def parse_logs(file_path):
    """Parses Nginx access log file into a Structured Pandas DataFrame"""
    log_pattern = r'(?P<ip>[\d\.]+) - - \[(?P<date>.*?)\] "(?P<method>\w+) (?P<path>.*?) HTTP\/1\.1" (?P<status>\d+) (?P<bytes>\d+)'
    
    data = []
    with open(file_path, "r") as f:
        for line in f:
            match = re.match(log_pattern, line)
            if match:
                data.append(match.groupdict())
                
    df = pd.DataFrame(data)
    df['status'] = df['status'].astype(int)
    df['bytes'] = df['bytes'].astype(int)
    return df

if __name__ == "__main__":
    print("[*] Parsing server logs...")
    df = parse_logs(LOG_FILE)
    
    # Feature Engineering: Convert categorical data to numeric for ML model
    # We use 'status' and 'bytes' as simple indicators of anomalous behaviour
    X = df[['status', 'bytes']]
    
    print("[*] Training Isolation Forest Machine Learning model...")
    # contamination=0.1 means we expect roughly 10% anomalies
    model = IsolationForest(contamination=0.1, random_state=42)
    df['anomaly_score'] = model.fit_predict(X)
    
    # Isolation Forest outputs -1 for anomalies and 1 for normal data
    anomalies = df[df['anomaly_score'] == -1]
    
    print("\n====================================================")
    print(f" [!] DETECTED ANOMALIES: {len(anomalies)} suspicious requests")
    print("====================================================")
    
    # Display the unique malicious IPs detected by the AI
    suspicious_ips = anomalies['ip'].unique()
    print(f"Suspicious IPs flagged for blocking: {suspicious_ips}")
    print("\nSample of flagged malicious behavior:")
    print(anomalies[['ip', 'path', 'status', 'bytes']].head(10).to_string(index=False))