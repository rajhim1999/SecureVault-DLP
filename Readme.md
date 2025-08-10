SecureVault - Real-Time Endpoint Data Leakage Prevention System

Overview:

SecureVault is a real-time, rule-based Data Leakage Prevention (DLP) system developed in Python. It monitors endpoint actions such as USB access, clipboard activity, and sensitive file modifications. SecureVault provides real-time alerts through a live dashboard, sends WhatsApp notifications via Twilio, and allows exporting a detailed PDF report containing remediation steps for each alert.


Project Structure:

SecureVault/
├── app/
│   ├── alerts/
│   │   └── whatsapp_alert.py        # Twilio WhatsApp alert script
│   ├── dashboard/
│   │   ├── app.py                   # Flask application
│   │   ├── templates/
│   │   │   └── dashboard.html # HTML UI, CSS: UI Styling, JS: auto-refresh, filtering
├── monitors/
│   ├── clipboard_monitor.py        # Clipboard detection
│   ├── usb_monitor.py              # USB file scanner
│   └── file_monitor.py             # File system watcher
├── logs/
│   └── securevault.log             # Central alert log
├── utils/
│   └── logger.py                   # Core logging function
├── main.py                         # Launches all services
├── requirements.txt                # Dependencies
└── README.md                       # Setup & usage guide


Setup Instructions:

    Prerequisites:-

     * Python 3.10 or higher

     * Admin privileges (required for clipboard access)

     * Twilio account for WhatsApp alert integration


1. Download the Project

    * Download and extract the SecureVault ZIP folder.

2. Create a Virtual Environment (Optional)

     python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install Dependencies

     pip install -r requirements.txt

4. Configure Twilio for WhatsApp Alerts

    Edit app/alerts/whatsapp_alert.py and update the following:

         TWILIO_ACCOUNT_SID = 'your_sid_here'
         TWILIO_AUTH_TOKEN = 'your_token_here'
         FROM = 'whatsapp:+14155238886'
         TO = 'whatsapp:+your_verified_number'

    * Register and verify your number with Twilio Sandbox for WhatsApp.

5. Run SecureVault

     python main.py

     Open your browser and visit: http://127.0.0.1:5000
     
     Or click on Launch.bat for Easy Run


Usage Guide:

    Real-Time Monitoring:-

    * Clipboard Monitor: Copy emails, passwords, or tokens → Triggers alert

    * USB Monitor: Insert a removable drive with sensitive filenames → Logs alert

    * File Monitor: Modify any critical file (e.g., config, .env) → Logs alert


Dashboard:-

    * View live alerts (auto-refreshes every 10 seconds)

    * Filter/search alerts by type or keyword

    * View alert statistics (bar charts via Chart.js)

    * Export detailed PDF report (includes solutions)

WhatsApp Alerts:-

    * Instant push notification for every alert

    * Format: [ALERT] [timestamp] event_type: source


Exported PDF Report:

    * Generated via /export_pdf route on dashboard

    * Includes all alerts, recommended actions, and troubleshooting steps

    * Saved at app/dashboard/logs/SecureVault_Report.pdf


Important Notes:

    * Run as Administrator on Windows to access clipboard events

    * Twilio Sandbox only works with verified WhatsApp numbers

    * Avoid scanning sensitive system folders to prevent false positives


Testing Instructions:

    * Clipboard Test: Copy admin:Password123 → Observe alert

    * USB Test: Insert a drive with files like passwords.csv or confidential.txt

    * File Test: Modify or save changes to files like .env, securevault.log

    * PDF Export: Click on Export PDF to generate a detailed incident report

License:

This project is open-source and intended for academic, research, and internal corporate training use.

