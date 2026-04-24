
import smtplib
from email.mime.text import MIMEText
import os

def send_email(sender_email, sender_password, receiver_email, subject, body):
    \"""Sends a simple email using SMTP.
    NOTE: This requires enabling \""Less secure app access\"" or using app-specific passwords for some email providers (e.g., Gmail).
    \"""
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email

    try:
        # For Gmail: smtp.gmail.com, port 587, use TLS
        # Use SMTP_SSL for port 465, or SMTP with starttls() for 587
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp: 
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print(f"Error sending email: {e}")

if __name__ == "__main__":
    # IMPORTANT: Replace with your actual email credentials and recipient
    # NEVER hardcode passwords in real applications. Use environment variables.
    # For Gmail, you might need an App Password: https://myaccount.google.com/apppasswords
    SENDER_EMAIL = os.environ.get("SENDER_EMAIL", "your_email@gmail.com") # <--- CHANGE THIS OR SET ENV VAR
    SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD", "your_app_password") # <--- CHANGE THIS OR SET ENV VAR
    RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL", "recipient_email@example.com") # <--- CHANGE THIS OR SET ENV VAR

    if SENDER_EMAIL == "your_email@gmail.com" or SENDER_PASSWORD == "your_app_password":
        print("WARNING: Please update SENDER_EMAIL, SENDER_PASSWORD, and RECEIVER_EMAIL in send_simple_email.py (or set environment variables) before running.")
    else:
        send_email(
            SENDER_EMAIL,
            SENDER_PASSWORD,
            RECEIVER_EMAIL,
            "Test Subject from Python",
            "Hello from your Python script!"
        )
