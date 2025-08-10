# test_email_demo.py

from app.monitor.email_monitor import send_email_with_scan

send_email_with_scan(
    sender="admin@company.com",
    recipient="security@corp.com",
    subject="Team Secrets",
    body="""
        Hello Team,

        Please do not share this externally:
        - API Key: sk_live_abcd1234
        - Credit Card: 4111-1111-1111-1111

        Regards,
        Admin
    """,
    attachments=["credentials.env"]
)
