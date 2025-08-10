# app/policies/engine.py

import json
from app.alerts.logger import log_alert
from app.alerts.whatsapp_alert import send_whatsapp_alert

POLICY_FILE = "app/policies/policy_config.json"

class PolicyEngine:
    def __init__(self):
        self.rules = self.load_policies()

    def load_policies(self):
        try:
            with open(POLICY_FILE, "r") as f:
                return json.load(f)["policies"]
        except Exception as e:
            print(f"[!] Failed to load policies: {e}")
            return []

    def evaluate(self, event_type, source, data=""):
        for rule in self.rules:
            if rule["event"] == event_type and rule["target"].lower() in source.lower():
                action = rule["action"]
                severity = rule.get("severity", "Medium")
                msg = f"[{severity}] {rule['description']} on {source}"

                log_alert("Policy Triggered", msg)

                if action == "alert":
                    send_whatsapp_alert(msg)
                elif action == "block":
                    print(f"[BLOCKED] {msg}")
