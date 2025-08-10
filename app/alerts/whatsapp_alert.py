# app/alerts/whatsapp_alert.py

from twilio.rest import Client

# Replace with your actual credentials and number
TWILIO_SID = 'ACd6abdd81c5678c40ea48c545fbc78d5a'
TWILIO_AUTH_TOKEN = 'f74a8bd0e1c0b03a16e9cc821b0fa3a9'
WHATSAPP_FROM = 'whatsapp:+14155238886'
WHATSAPP_TO = 'whatsapp:+918789438938'  # Your verified phone number

client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

def send_whatsapp_alert(message):
    try:
        client.messages.create(
            body=f"📢 [SecureVault Alert] {message}",
            from_=WHATSAPP_FROM,
            to=WHATSAPP_TO
        )
        print(f"[WhatsApp] Alert sent: {message}")
    except Exception as e:
        print(f"[WhatsApp] Failed to send alert: {e}")