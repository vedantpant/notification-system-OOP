from notification_system.base import NotificationSender

class EmailSender(NotificationSender):
    def send_notification(self,message: str, recipient: str) -> None:
        print(f"[email] sending '{message}' to {recipient}@gmail.com")
