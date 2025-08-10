# app/monitor/usb_monitor.py

import time
import os
import psutil
from app.alerts.logger import log_alert
from app.detection.classifier import SensitiveDataClassifier
from app.policies.engine import PolicyEngine

# Initialize classifier and policy engine
classifier = SensitiveDataClassifier()
classifier.load()
policy_engine = PolicyEngine()

previous_devices = set()

def get_connected_usb_drives():
    drives = []
    for part in psutil.disk_partitions(all=False):
        if 'removable' in part.opts or 'media' in part.mountpoint.lower():
            drives.append(part.mountpoint)
    return drives

def scan_usb_contents(mount_path):
    print(f"[*] Scanning USB contents at {mount_path}")
    for root, _, files in os.walk(mount_path):
        for file in files:
            try:
                file_path = os.path.join(root, file)
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                result = classifier.classify(content)
                if result == "sensitive":
                    log_alert("Sensitive file detected on USB", file_path)
                    policy_engine.evaluate(event_type="usb_file", source=file_path)
            except Exception:
                continue  # Skip unreadable files

def start_usb_monitoring():
    global previous_devices
    print("[*] USB monitoring started...")

    try:
        while True:
            current_devices = set(get_connected_usb_drives())
            new_devices = current_devices - previous_devices
            removed_devices = previous_devices - current_devices

            for device in new_devices:
                log_alert("USB device connected", device)
                scan_usb_contents(device)

            for device in removed_devices:
                log_alert("USB device disconnected", device)

            previous_devices = current_devices
            time.sleep(3)

    except KeyboardInterrupt:
        print("[*] USB monitoring stopped.")
