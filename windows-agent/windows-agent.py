import psutil
import requests
import time
import subprocess
import logging

CENTRAL = "http://<EC2_PUBLIC_IP>:5000"

logging.basicConfig(
    filename="windows_agent.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logging.info("Windows agent started")

while True:
    try:
        cpu = psutil.cpu_percent()
        logging.info(f"CPU usage: {cpu}%")

        requests.post(
            f"{CENTRAL}/api/metrics",
            json={"server": "windows", "cpu": cpu},
            timeout=5
        )

        cmd = requests.get(
            f"{CENTRAL}/api/commands/windows",
            timeout=5
        ).json()

        if cmd["action"] == "FIX":
            logging.warning("FIX command received")
            subprocess.run(
                ["powershell", "Restart-Service Spooler -Force"],
                shell=True
            )
            logging.info("Fix executed")

    except Exception as e:
        logging.error(f"Error: {e}")

    time.sleep(10)
