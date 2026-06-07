import random
import time
from datetime import datetime

# Configuration
NUM_LOGS = 1000
FILE_NAME = "nginx_access.log"

ips = ["192.168.1.10", "10.0.0.5", "172.16.0.2", "192.168.1.15"]
malicious_ips = ["45.227.254.10", "185.220.101.5"]  # Simulated attackers
methods = ["GET", "POST"]
normal_paths = ["/index.html", "/about", "/api/v1/products", "/contact", "/assets/style.css"]
attack_paths = ["/wp-admin.php", "/admin/config.php", "/etc/passwd", "' OR '1'='1"]

print(f"[*] Generating {NUM_LOGS} simulated server logs...")

with open(FILE_NAME, "w") as f:
    for i in range(NUM_LOGS):
        # 90% Normal traffic, 10% Attack traffic
        is_attack = random.random() < 0.10
        
        if is_attack:
            ip = random.choice(malicious_ips)
            path = random.choice(attack_paths)
            status = random.choice([404, 403, 500])
            bytes_sent = random.randint(100, 500)
        else:
            ip = random.choice(ips)
            path = random.choice(normal_paths)
            status = random.choice([200, 301])
            bytes_sent = random.randint(2000, 50000)
            
        timestamp = datetime.now().strftime("%d/%b/%Y:%H:%M:%S +0000")
        log_line = f'{ip} - - [{timestamp}] "{random.choice(methods)} {path} HTTP/1.1" {status} {bytes_sent}\n'
        f.write(log_line)

print(f"[✓] Log file '{FILE_NAME}' created successfully!")