This project scrapes the Trackr Tech Graduate roles page and is designed to notify you of any new jobs openings once a day

## Setup

1) Create a virtual environment and install the requirements:

```
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt

```
2) Create a .env file in the main project folder
```
# SMTP settings
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USER=you@example.com
SMTP_PASS=your_app_password_here

# Email addresses
EMAIL_FROM=you@example.com
EMAIL_TO=recipient1@example.com,recipient2@example.com

# Enable or disable email
NOTIFY_VIA_EMAIL=True
```

3) Run `python main.py` to start the scraper.

## To Automate

In `run_scraper.bat` replace the directory with your directory and then run it as a basic task in Windows Task Scheduler, setting trigger as daily. This is done by selecting Action: Start a Program and then point it to the file.
