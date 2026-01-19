# Real-Time Web Traffic Anomaly Dashboard

## Overview
This project implements a near real-time web traffic monitoring and anomaly detection system using Python and Power BI. A Python-based simulator generates live web traffic data, applies statistical anomaly detection using Z-score analysis, and streams the data to a Power BI dashboard for real-time visualization.

## Key Features
- Real-time web traffic simulation using Python
- Sliding window aggregation of requests per minute
- Statistical anomaly detection using Z-score
- Live streaming to Power BI using Streaming Datasets
- Interactive dashboard with live traffic trends and anomaly indicators

## Technologies Used
- Python
- Pandas
- NumPy
- Power BI (Streaming Dataset & Dashboard)

## How It Works
1. A Python script simulates web traffic and generates requests per minute.
2. A sliding window is maintained to calculate mean and standard deviation.
3. Z-score is computed to detect unusual spikes or drops in traffic.
4. Processed data is streamed to Power BI using REST API.
5. Power BI displays live traffic trends and anomaly counts on a dashboard.

## Dashboard Components
- Live Requests Per Minute (Line Chart)
- Detected Anomalies (Card Visualization)
- Optional Z-score Trend Chart

## Screenshots
Refer to the screenshots folder for:
- Live Power BI Dashboard
- Python anomaly detection output
- Streaming tile configuration

## Use Case
This system can be used for real-time monitoring of website traffic to detect sudden traffic spikes, drops, or abnormal patterns, supporting proactive decision-making.
