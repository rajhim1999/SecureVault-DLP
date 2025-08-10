# app/monitor/file_monitor.py

import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from app.alerts.logger import log_alert
from app.detection.classifier import SensitiveDataClassifier

WATCH_PATH = "."  # Monitor current directory and subfolders
classifier = SensitiveDataClassifier()
classifier.load()

class FileActivityHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory:
            self.analyze_file(event.src_path, "File modified")

    def on_created(self, event):
        if not event.is_directory:
            self.analyze_file(event.src_path, "File created")

    def on_deleted(self, event):
        if not event.is_directory:
            log_alert("File deleted", event.src_path)

    def analyze_file(self, file_path, event_type):
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            result = classifier.classify(content)
            if result == "sensitive":
                log_alert(f"{event_type}: Sensitive content detected", file_path)
        except Exception as e:
            print(f"[!] Error reading {file_path}: {e}")

def start_file_monitoring():
    event_handler = FileActivityHandler()
    observer = Observer()
    observer.schedule(event_handler, path=WATCH_PATH, recursive=True)
    observer.start()
    print("[*] File monitoring started...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
