This project simulates brute-force login attempts and showcases how a SOC analyst would detect and respond to them. Using Python, it generates synthetic login activity with time-based failure patterns, then analyzes the data to identify suspicious behavior.


Once anomalies are detected (e.g., multiple failures from the same IP in a short time window), a structured incident response log is created, documenting the potential threat — just like in real-world SOC environments.