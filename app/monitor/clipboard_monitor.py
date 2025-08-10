# app/monitor/clipboard_monitor.py

import time
import pyperclip
import re
from app.alerts.logger import log_alert

SENSITIVE_PATTERNS = {
    "Credit Card": r"\b(?:\d[ -]*?){13,16}\b",
    "Email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "Password-like": r"(?=.*[A-Z])(?=.*[0-9])(?=.*[!@#$%^&*()_+=-]).{8,}"
}

def check_clipboard_for_sensitive_data(text):
    for label, pattern in SENSITIVE_PATTERNS.items():
        if re.search(pattern, text):
            log_alert(f"Sensitive {label} detected in clipboard", "CLIPBOARD")
            return

def start_clipboard_monitoring():
    last_text = ""
    print("[*] Clipboard monitoring started...")
    try:
        while True:
            current_text = pyperclip.paste()
            if current_text != last_text:
                check_clipboard_for_sensitive_data(current_text)
                last_text = current_text
            time.sleep(1)
    except KeyboardInterrupt:
        print("[*] Clipboard monitoring stopped.")
