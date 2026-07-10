<div align="center">
  <h1>🚀 Linux System Performance & Network Telemetry Pipeline 🛰️</h1>
  <p><b>Low-Level Kernel Auditing | Time-Series Automation | Infrastructure Observability</b></p>

  <img src="https://img.shields.io/badge/Ubuntu-24.04-orange?style=for-the-badge&logo=ubuntu" />
  <img src="https://img.shields.io/badge/Python-3.12-yellow?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Prometheus-2.45-red?style=for-the-badge&logo=prometheus" />
  <img src="https://img.shields.io/badge/Grafana-10.2-orange?style=for-the-badge&logo=grafana" />

  <br />
  <hr />
</div>

## 📌 Project Overview
This project demonstrates an end-to-end cloud infrastructure monitoring and custom telemetry pipeline built natively on Linux. By engineering a low-level Python collection agent and linking it with a time-series database architecture, the pipeline captures real-time kernel states, network packet interface drops, and flags high-consumption process signatures dynamically.

---

## 🛠️ Technical Implementation & Architecture Components
To bridge the gap between low-level operating system abstractions and visual operations centers, the stack separates duties across three distinct infrastructure layers:

### 1. Data Collection & Kernel Auditing (The Producer)
* **Custom Python Agent:** Developed a native metrics exporter leveraging `psutil` kernel-level hooks. The script tracks hardware boundaries (CPU/RAM) and interface transmission counts, hosting a micro-webserver on port `8000` to share standard open telemetry metrics.

### 2. Runtime Process Tracking & RCA
* **Top 3 Consumer Mapping:** Implemented process tree parsing routines. If the platform experiences load bottlenecks, the agent dynamically extracts the Process ID (PID), application string, and individual resource signatures, enabling fast Root Cause Analysis (RCA).

### 3. Database & Observability Stack
* **Prometheus TSDB:** Configured an industry-standard Time-Series Database to scrape the Python agent endpoint on a tight 2-second sampling interval, logging hardware performance over a continuous timeline.
* **Grafana Visualization:** Engineered interactive telemetry panels querying Prometheus to map performance trends, real-time interface anomalies, and live process matrices.

---

## 📂 Project Architecture Layout
* **`agent.py`:** The core background worker polling the Linux kernel filesystem and exposing Prometheus data points.
* **`dashboard.json`:** The exported configuration model mapping visual panel limits, thresholds, and data queries for easy replication.
* **`requirements.txt`:** Manifest documenting frozen software dependencies for fast environment setups.

---

## 🔄 Project Workflow
1. **Kernel Hook Ingestion:** Querying performance data directly out of OS abstractions (like `/proc/net/dev`) safely without creating runtime system overhead.
2. **Time-Series Data Layering:** Splicing incoming metric points with active timestamps inside Prometheus database segments.
3. **Dashboard Extrapolations:** Configuring customized data panels (Gauges and Tables) to isolate system health flags at a glance.

---

## 🚀 Execution Guide

Make sure your isolated virtual workspace is active before launching the services:

```bash
# 1. Start the core Python Telemetry Agent
python3 agent.py

# 2. Boot up the local Prometheus Data Collector
./prometheus --config.file=prometheus.yml

# 3. Initialize the local Grafana Server service
sudo systemctl start grafana-server
