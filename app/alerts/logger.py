import os
import time
import logging
from datetime import datetime
from app.alerts.whatsapp_alert import send_whatsapp_alert

# Correct log file path (same used in Flask dashboard & PDF report)
LOG_FILE = "app/dashboard/logs/securevault.log"
ALERT_CACHE = {}

def setup_logger():
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    logging.basicConfig(
        filename=LOG_FILE,
        filemode='a',
        format='%(message)s',
        level=logging.INFO
    )
    # Ensure log file is created with header if empty
    if os.stat(LOG_FILE).st_size == 0:
        with open(LOG_FILE, "a") as f:
            f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] LOG FILE CREATED\n")

setup_logger()

def log_alert(event_type, source, cooldown=10):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = f"[{timestamp}] {event_type}: {source}"
    alert_key = f"{event_type}|{source}"
    now = time.time()

    # Avoid duplicate alerts within cooldown time
    if alert_key in ALERT_CACHE and now - ALERT_CACHE[alert_key] < cooldown:
        return

    ALERT_CACHE[alert_key] = now

    # Log to file and console
    logging.info(message)
    print(f"[ALERT] {message}")

    # Optional: Send WhatsApp alert (disabled by default)
    ENABLE_WHATSAPP = True
    if ENABLE_WHATSAPP:
        send_whatsapp_alert(message)
