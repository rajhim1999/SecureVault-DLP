from flask import Flask, render_template, request, send_file, jsonify
from fpdf import FPDF
import os
from collections import Counter
from datetime import datetime

app = Flask(__name__)
LOG_PATH = "logs/securevault.log"

# Ensure logs/ directory and log file exist
if not os.path.exists("logs"):
    os.makedirs("logs")
if not os.path.exists(LOG_PATH):
    with open(LOG_PATH, "w") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] System initialized: LOG FILE CREATED\n")

@app.route("/")
def index():
    return render_template("dashboard.html")

@app.route("/api/alerts")
def get_alerts_api():
    try:
        with open(LOG_PATH, "r") as file:
            alerts = [line.strip() for line in file if line.strip()]
        print(f"[DEBUG] Loaded {len(alerts)} alerts from log.")
    except FileNotFoundError:
        alerts = []
    return jsonify(alerts=alerts)

@app.route("/export_pdf")
def export_pdf():
    from fpdf import FPDF
    import os
    from datetime import datetime

    LOG_PATH = "logs/securevault.log"
    if not os.path.exists(LOG_PATH):
        return "Log file missing", 404

    # Read and reverse alerts (newest first)
    with open(LOG_PATH, "r", encoding="utf-8") as f:
        alerts = [line.strip() for line in f.readlines() if line.strip()]
    alerts.reverse()

    # Match function
    def match_key(alert):
        for key in detailed_map:
            if key in alert.lower():
                return key
        return None

    # Fix encoding
    def clean(text):
        return text.encode('latin-1', 'replace').decode('latin-1')

    # Detailed remediation map
    detailed_map = {
        "system_init": {
            "action": "Confirm audit logging and monitoring systems are enabled.",
            "troubleshoot": [
                "Ensure securevault.log is created in the correct directory.",
                "Verify log file rotation and disk space usage."
            ]
        },
        "usb device connected": {
            "action": "Enable USB monitoring policies for removable media.",
            "troubleshoot": [
                "Use Windows Group Policy to disable write permissions.",
                "Use USBGuard or DeviceLock to whitelist trusted devices."
            ]
        },
        "sensitive file detected on usb": {
            "action": "Block export of files tagged as confidential.",
            "troubleshoot": [
                "Match file against DLP pattern rules (e.g., regex).",
                "Log file hashes to detect tampering.",
                "Restrict access to sensitive directories."
            ]
        },
        "file modified": {
            "action": "Track file integrity with real-time alerts.",
            "troubleshoot": [
                "Install file integrity monitoring (FIM) tools like OSSEC.",
                "Use auditd or sysmon to trace modification processes.",
                "Add version control on config & secret files."
            ]
        },
        "clipboard": {
            "action": "Prevent sensitive info from being copied to clipboard.",
            "troubleshoot": [
                "Use GPO to disable clipboard access in RDP or browser sessions.",
                "Apply regex scanners to block PII like passwords, API keys.",
                "Clear clipboard history periodically."
            ]
        },
        "email": {
            "action": "Monitor outbound communication for data leaks.",
            "troubleshoot": [
                "Use SMTP proxy/DLP filter to scan email body & attachments.",
                "Flag email to external domains with keyword matches.",
                "Enable outbound firewall rules for untrusted protocols."
            ]
        },
        "logger.py": {
            "action": "Restrict access to application logs and source code.",
            "troubleshoot": [
                "Move log files outside public folders.",
                "Set file system ACLs (Access Control Lists).",
                "Encrypt or obfuscate logs with sensitive data."
            ]
        }
    }

    # Generate PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, clean("SecureVault Enhanced Incident Report"), ln=True, align="C")
    pdf.ln(5)
    pdf.set_font("Arial", "I", 11)
    pdf.cell(200, 10, clean(f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"), ln=True, align="C")
    pdf.ln(10)

    # Summary
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 10, clean("Summary of Detected Alerts"), ln=True)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, clean(f"Total Alerts: {len(alerts)}"), ln=True)
    pdf.ln(10)

    # Details
    pdf.set_font("Arial", "B", 13)
    pdf.cell(0, 10, clean("Detailed Alerts and Remediation Steps"), ln=True)
    pdf.set_font("Arial", size=11)
    pdf.ln(5)

    for alert in alerts:
        pdf.multi_cell(0, 10, clean(alert))
        key = match_key(alert)
        if key and key in detailed_map:
            section = detailed_map[key]
            pdf.set_text_color(50, 100, 180)
            pdf.multi_cell(0, 8, clean(f"👉 Recommended Action: {section['action']}"))
            pdf.set_text_color(100, 100, 100)
            pdf.multi_cell(0, 8, clean("🔧 Troubleshooting Steps:"))
            for step in section["troubleshoot"]:
                pdf.multi_cell(0, 8, clean(f"   • {step}"))
            pdf.set_text_color(0, 0, 0)
        else:
            pdf.set_text_color(180, 0, 0)
            pdf.multi_cell(0, 8, clean("⚠ No recommendation available."))
            pdf.set_text_color(0, 0, 0)
        pdf.ln(3)

    output_path = os.path.join("logs", "SecureVault_Report.pdf")
    pdf.output(output_path)

    return send_file(output_path, as_attachment=True)

@app.route("/api/alert_counts")
def alert_counts():
    if not os.path.exists(LOG_PATH):
        return jsonify(counts={})

    counts = Counter()
    with open(LOG_PATH, "r") as file:
        for line in file:
            if line.strip():
                category = line.split(":")[0].strip()
                counts[category] += 1

    return jsonify(dict(counts))

if __name__ == "__main__":
    print("✅ Flask app is starting on http://127.0.0.1:5000 ...")
    app.run(debug=True, port=5000)
