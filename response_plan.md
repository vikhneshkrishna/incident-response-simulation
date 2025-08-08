# Incident Response Report: Brute-force Login Attempt

**Incident Type:**  
Brute-force Login Attempt on Linux SSH Service

**Date Detected:**  
2025-08-08

**Detected By:**  
Python Log Monitoring Script (`attack-logs.py`)

**Severity Level:**  
Medium

---

## 1.Detection

**Summary:**  
A brute-force attack was detected. The Python script analyzed a simulated `/var/log/auth.log` file and identified 5 failed login attempts from a single IP address within 20 seconds. This exceeded the defined threshold (5 attempts per minute), triggering an alert.

**Detection Tool Used:**  
- Custom Python script for log analysis

**Sample Detection Output:**
```
[!] Potential brute-force attack detected from IP: 192.168.1.105
    Attempts: 5
    Time Window: 20 seconds
```

**Detection Logic (Simplified):**
```python
if failed_attempts[ip] > 5 within 60 seconds:
    alert(ip)
```

---

## 2. 🧪 Analysis

**Attacker IP Address:**  
`192.168.1.105`


**Number of Failed Attempts:**  
5 in 20 seconds

**Time Window:**  
2025-08-08 16:20:14.072097 to 2025-08-08 16:20:34.072097 (20 seconds)

**Likely Attack Tool:**  
- Hydra or similar brute-force tool

**TTPs (Tactics, Techniques, and Procedures):**  
- MITRE ATT&CK ID: **T1110 – Brute Force**
- Tactic: Initial Access

---

## 3. 🛡️ Containment

**Action Taken:**  
- The script logged the event and printed a real-time warning.
- Manually simulated firewall block using:
```bash
iptables -A INPUT -s 192.168.1.105 -j DROP
```
- Alerted system administrator (simulated)

---

## 4. 🧹 Eradication

- No successful login was detected from the attacker IP.
- Searched the logs for other suspicious IPs or lateral movement attempts — none found.
- Rotated SSH keys and reset passwords for all targeted accounts.
- Verified no new accounts were created.

---

## 5. ♻️ Recovery

- SSH service monitored in real time for another 24 hours.
- No further suspicious activity was detected.
- IP `192.168.1.105` was unblocked after simulated 24-hour watch.
- Incident marked as resolved.

---

## 6. 📚 Lessons Learned

- Implemented account lockout policy (lock user after 5 failed attempts).
- Added real-time log forwarding to a central monitoring system.
- Scheduled regular audit of `/var/log/auth.log`.
- Will upgrade to using a proper SIEM (e.g., Wazuh or ELK Stack) for future monitoring.
- Introduced two-factor authentication (2FA) for all SSH logins.


---

**Prepared by:**  
Vikhnesh Krishna (SOC Analyst Simulation)  
