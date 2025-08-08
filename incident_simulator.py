import json
from datetime import datetime, timedelta
import random

def generate_brute_force_logs():
    logs = []
    attacker_ip = "192.168.1.105"
    target_user = "admin"
    
    now = datetime.now()

    # Simulate 10 rapid failed attempts from attacker
    for i in range(10):
        log = {
            "timestamp": (now - timedelta(seconds=i * 5)).isoformat(),  # 5 sec apart
            "username": target_user,
            "ip": attacker_ip,
            "status": "FAILURE"
        }
        logs.append(log)

    # Add some normal login noise from other IPs
    normal_ips = ["203.0.113.10", "192.168.1.50"]
    for i in range(10):
        log = {
            "timestamp": (now - timedelta(minutes=i + 1)).isoformat(),
            "username": random.choice(["guest", "user1"]),
            "ip": random.choice(normal_ips),
            "status": random.choice(["SUCCESS", "FAILURE"])
        }
        logs.append(log)

    # Save to file
    with open("attack_logs.json", "w") as f:
        json.dump(logs, f, indent=2)

generate_brute_force_logs()

