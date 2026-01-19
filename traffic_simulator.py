import math
import requests
import time
import random
from datetime import datetime
import pandas as pd
import numpy as np

# ================= CONFIGURATION =================
POWER_BI_URL = "https://api.powerbi.com/beta/e14e73eb-5251-4388-8d67-8f9f2e2d5a46/datasets/76318aec-f3ce-4a25-8d51-b959e6301064/rows?experience=power-bi&key=gRpMBXhU0GoOMio42yZfa7MipKZVZWg2COgH8xLIix7me16kIRVp%2BkLndSO8OKY0oPbGKCUxiBcAqgmd%2BYq8Ng%3D%3D"

WINDOW_SIZE = 10
INTERVAL = 10  # seconds
Z_THRESHOLD = 2

traffic_window = []

# ================= TRAFFIC GENERATOR =================
def generate_traffic():
    chance = random.random()

    if chance < 0.10:
        return random.randint(300, 450)   # spike
    elif chance < 0.15:
        return random.randint(10, 30)     # drop
    else:
        return random.randint(100, 150)   # normal

print("Starting Real-Time Traffic + Anomaly Detection...\n")

# ================= MAIN LOOP =================
while True:
    traffic = generate_traffic()
    timestamp = datetime.utcnow()

    traffic_window.append({
        "timestamp": timestamp,
        "requests_per_min": traffic
    })

    if len(traffic_window) > WINDOW_SIZE:
        traffic_window.pop(0)

    df = pd.DataFrame(traffic_window)

    mean = df["requests_per_min"].mean()
    std = df["requests_per_min"].std()

    if std == 0 or np.isnan(std):
        z_score = 0
    else:
        z_score = (traffic - mean) / std

    # 🔒 FINAL SAFETY CHECK (CRITICAL)
    if math.isnan(z_score) or math.isinf(z_score):
        z_score = 0

    anomaly = 1 if abs(z_score) > Z_THRESHOLD else 0

    status = "🚨 ANOMALY" if anomaly else "Normal"

    print(
        f"[{timestamp}] "
        f"Traffic: {traffic} | "
        f"Z-score: {z_score:.2f} | "
        f"Status: {status}"
    )

    payload = [{
        "timestamp": timestamp.isoformat(),
        "requests_per_min": traffic,
        "z_score": round(z_score, 2),
        "anomaly": anomaly
    }]

    try:
        response = requests.post(POWER_BI_URL, json=payload)
        if response.status_code != 200:
            print("⚠ Power BI response:", response.text)
    except Exception as e:
        print("❌ Power BI push failed:", e)

    time.sleep(INTERVAL)


""" “We simulate live web traffic with realistic fluctuations, including sudden spikes and drops, 
to test real-time anomaly detection and dashboard alerts."""