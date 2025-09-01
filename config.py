# ---- Trackr endpoint (your URL) ----
TRACKR_API_URL = (
    "https://api.the-trackr.com/programmes"
    "?region=UK&industry=Technology&season=2026&type=graduate-programmes"
)

# ---- Local storage for state between runs ----
DATA_FILE = "previous_openings.json"   # created automatically on first run

# ---- Notification settings ----
NOTIFY_VIA_EMAIL = False               # set True to send email via SMTP
SMTP_HOST = "smtp.example.com"
SMTP_PORT = 587
SMTP_USER = "you@example.com"
SMTP_PASS = "app_password_here"
EMAIL_TO   = ["you@example.com"]       # list of recipients
EMAIL_FROM = "you@example.com"         # sender
EMAIL_SUBJECT = "Trackr: New UK Technology Graduate Openings Today"
