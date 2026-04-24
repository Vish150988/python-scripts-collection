
from plyer import notification

def send_notification(title, message):
    \"""Sends a desktop notification. Requires 'plyer'.\"""
    try:
        notification.notify(
            title=title,
            message=message,
            app_name='Python Script',
            timeout=10 # seconds
        )
    except Exception as e:
        print(f"Error sending notification: {e}")

if __name__ == "__main__":
    send_notification("Hello from Python!", "This is a desktop notification.")
