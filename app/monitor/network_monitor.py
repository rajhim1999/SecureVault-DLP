# app/monitor/network_monitor.py

import pyshark
import re
import asyncio
from app.detection.patterns import SENSITIVE_PATTERNS
from app.alerts.logger import log_alert

def scan_packet_for_sensitive_data(packet):
    try:
        payload = str(packet)
        for label, pattern in SENSITIVE_PATTERNS.items():
            if re.search(pattern, payload, re.IGNORECASE):
                log_alert(f"Sensitive {label} detected in network upload", packet.highest_layer)
                break
    except Exception:
        pass

def start_network_monitoring(interface="Wi-Fi"):
    print(f"[*] Starting network monitoring on interface: {interface}")
    try:
        asyncio.set_event_loop(asyncio.new_event_loop())  # fix threading issue
        capture = pyshark.LiveCapture(interface=interface, display_filter="http or smtp or ftp")
        for packet in capture.sniff_continuously():
            scan_packet_for_sensitive_data(packet)
    except Exception as e:
        print(f"[!] Error: {e}")
