import smtplib
from email.mime.text import MIMEText
import os

def send_email(receiver, summary):

    sender = os.getenv("EMAIL_SENDER")
    password = os.getenv("EMAIL_PASSWORD")

    msg = MIMEText(summary)

    msg["Subject"] = "Sales Insight Report"
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP("smtp.gmail.com", 587) as server:

        server.starttls()

        server.login(sender, password)

        server.send_message(msg)