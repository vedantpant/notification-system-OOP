from notification_system.base import NotificationSender

class SMSSender(NotificationSender):
    def send_notification(self, message: str, recipient: str) -> None:
        print(f"[SMS] sending '{message}' to {recipient}'s phone number")