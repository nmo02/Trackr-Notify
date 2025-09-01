from typing import List, Dict, Any
from config import (
    NOTIFY_VIA_EMAIL, SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS,
    EMAIL_TO, EMAIL_FROM, EMAIL_SUBJECT
)

def _format_summary(new_entries: List[Dict[str, Any]]) -> str:
    if not new_entries:
        return "No new job openings today."
    lines = ["New job openings today:\n"]
    for e in new_entries:
        line = f"- {e.get('title','(no title)')}"
        if e.get("company"):
            line += f" @ {e['company']}"
        if e.get("opening_date"):
            line += f" (Opening: {e['opening_date']})"
        if e.get("closing_date"):
            line += f" — Closes: {e['closing_date']}"
        if e.get("url"):
            line += f"\n  {e['url']}"
        lines.append(line)
    return "\n".join(lines)

def notify(new_entries: List[Dict[str, Any]]) -> None:
    body = _format_summary(new_entries)

    if not NOTIFY_VIA_EMAIL:
        print(body)
        return

    # email path
    from email.mime.text import MIMEText
    import smtplib

    msg = MIMEText(body, _charset="utf-8")
    msg["Subject"] = EMAIL_SUBJECT
    msg["From"] = EMAIL_FROM
    msg["To"] = ", ".join(EMAIL_TO)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as s:
        s.starttls()
        s.login(SMTP_USER, SMTP_PASS)
        s.sendmail(EMAIL_FROM, EMAIL_TO, msg.as_string())
