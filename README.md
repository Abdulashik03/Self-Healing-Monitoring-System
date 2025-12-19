# Self-Healing Infrastructure Monitoring System

## 📌 Overview
A pull-based self-healing monitoring system that automatically detects high CPU usage on Linux and Windows servers and performs recovery actions without downtime.

## 🏗 Architecture
- Central Server: AWS EC2 (Flask API + Dashboard)
- Agents: Linux (VMware) & Windows (Laptop)
- Database: SQLite
- Model: Pull-based self-healing

## ⚙️ Features
- CPU monitoring using Python agents
- Automatic alert generation
- Auto-healing with cooldown protection
- Cross-platform support (Linux & Windows)
- Web dashboard for visibility

## 🛠 Technologies Used
- Python, Flask
- AWS EC2
- Linux & Windows
- SQLite
- psutil
- REST APIs

## 🔄 Workflow
1. Agents collect CPU metrics
2. Metrics sent to central server
3. Alert triggered when threshold exceeded
4. Recovery action executed automatically
5. Cooldown prevents repeated fixes

## ▶️ How to Run
### Backend
```bash
cd backend
python app.py
