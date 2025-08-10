# app/monitor/email_monitor.py

from app.detection.classifier import SensitiveDataClassifier
from app.policies.engine import PolicyEngine
from app.alerts.logger import log_alert

classifier = SensitiveDataClassifier()
classifier.load()
policy_engine = PolicyEngine()

def send_email_with_scan(sender, recipient, subject, body, attachments=[]):
    print(f"[*] Simulating email from {sender} to {recipient}")
    combined_text = f"{subject}\n{body}"

    result = classifier.classify(combined_text)
    if result == "sensitive":
        log_alert("Email content classified as sensitive", recipient)
        policy_engine.evaluate(event_type="email_send", source=body)

    for attachment in attachments:
        if ".env" in attachment.lower() or "confidential" in attachment.lower():
            log_alert("Sensitive file attachment", attachment)
            policy_engine.evaluate(event_type="email_send", source=attachment)
