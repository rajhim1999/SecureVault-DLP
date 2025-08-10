# app/detection/patterns.py

SENSITIVE_PATTERNS = {
    "Credit Card": r"\b(?:\d[ -]*?){13,16}\b",
    "Email": r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+",
    "Password-like": r"(?=.*[A-Z])(?=.*[0-9])(?=.*[!@#$%^&*()_+=-]).{8,}",
    "API Key": r"(?:AIza[0-9A-Za-z-_]{35}|sk_live_[0-9a-zA-Z]{24,})"
}
