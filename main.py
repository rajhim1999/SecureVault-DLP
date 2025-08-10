# main.py

import threading
from app.alerts.logger import log_alert, setup_logger
from app.monitor.file_monitor import start_file_monitoring
from app.monitor.clipboard_monitor import start_clipboard_monitoring
from app.monitor.usb_monitor import start_usb_monitoring
from app.monitor.network_monitor import start_network_monitoring

def run_thread(target, name):
    thread = threading.Thread(target=target, name=name, daemon=True)
    thread.start()
    return thread

def main():
    print("[*] Launching SecureVault DLP System...")
    setup_logger()
    
    log_alert("system_init", "SecureVault system booted")

    # Launch monitoring modules concurrently
    run_thread(start_file_monitoring, "FileMonitor")
    run_thread(start_clipboard_monitoring, "ClipboardMonitor")
    run_thread(start_usb_monitoring, "USBMonitor")

    # 🔧 Change the interface name as needed (e.g., Wi-Fi, Ethernet, etc.)
    run_thread(lambda: start_network_monitoring(interface="Wi-Fi"), "NetworkMonitor")

    try:
        while True:
            pass  # Keep main thread alive
    except KeyboardInterrupt:
        print("[*] Shutting down SecureVault...")

if __name__ == "__main__":
    main()
