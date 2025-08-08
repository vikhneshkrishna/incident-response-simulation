import json
from datetime import datetime, timedelta
from collections import defaultdict

# Load logs
with open("attack_logs.json", "r") as f:
    logs = json.load(f)

# Convert timestamps
for entry in logs:
    entry["timestamp"] = datetime.fromisoformat(entry["timestamp"])

# Group failed attempts by IP
failed_attempts = defaultdict(list)
for entry in logs:
    if entry["status"] == "FAILURE":
        failed_attempts[entry["ip"]].append(entry["timestamp"])

print(f"Total failed attempts: {sum(len(v) for v in failed_attempts.values())}")

# Detect brute-force
threshold = 5
window = timedelta(seconds=60)

print("\n🚨 Potential brute-force detections:\n")

for ip, times in failed_attempts.items():
    times.sort()
    for i in range(len(times) - threshold + 1):
        start = times[i]
        end = times[i + threshold - 1]
        if end - start <= window:
            print(f"- IP: {ip}")
            print(f"  Attempts: {threshold}")
            print(f"  Time Window: {start} to {end} ({(end - start).seconds} seconds)\n")
            break  # Report once per IP
